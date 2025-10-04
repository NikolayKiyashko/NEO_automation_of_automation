"""
NEO Framework - Performance Dashboard
Real-time performance monitoring and visualization dashboard
"""

import asyncio
import json
import time
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import threading
import queue
import statistics
from dataclasses import dataclass, asdict
from pathlib import Path
import requests
import psutil
import sqlite3
from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import plotly.graph_objs as go
import plotly.utils


@dataclass
class RealTimeMetrics:
    """Real-time performance metrics"""
    timestamp: str
    service: str
    response_time: float
    throughput: float
    error_rate: float
    cpu_usage: float
    memory_usage: float
    active_connections: int
    queue_size: int


@dataclass
class PerformanceAlert:
    """Performance alert"""
    timestamp: str
    service: str
    alert_type: str  # warning, critical, resolved
    metric: str
    current_value: float
    threshold_value: float
    description: str
    severity: int  # 1-5, 5 being most severe


class MetricsCollector:
    """Real-time metrics collection system"""
    
    def __init__(self):
        self.services = {
            "neo-core": "http://localhost:8000",
            "neo-parser": "http://localhost:8001",
            "neo-generator": "http://localhost:8002",
            "neo-runner": "http://localhost:8003",
            "neo-ci": "http://localhost:8004"
        }
        
        self.metrics_queue = queue.Queue(maxsize=1000)
        self.alerts_queue = queue.Queue(maxsize=100)
        
        self.collection_thread = None
        self.collecting = False
        
        # Performance thresholds
        self.thresholds = {
            "response_time_warning": 1.0,
            "response_time_critical": 3.0,
            "cpu_warning": 70.0,
            "cpu_critical": 90.0,
            "memory_warning": 256.0,  # MB
            "memory_critical": 512.0,  # MB
            "error_rate_warning": 0.01,
            "error_rate_critical": 0.05
        }
        
        # Initialize database
        self._init_database()
    
    def _init_database(self):
        """Initialize SQLite database for metrics storage"""
        
        self.db_path = "performance_metrics.db"
        
        with sqlite3.connect(self.db_path) as conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS metrics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    service TEXT NOT NULL,
                    response_time REAL,
                    throughput REAL,
                    error_rate REAL,
                    cpu_usage REAL,
                    memory_usage REAL,
                    active_connections INTEGER,
                    queue_size INTEGER
                )
            ''')
            
            conn.execute('''
                CREATE TABLE IF NOT EXISTS alerts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    service TEXT NOT NULL,
                    alert_type TEXT NOT NULL,
                    metric TEXT NOT NULL,
                    current_value REAL,
                    threshold_value REAL,
                    description TEXT,
                    severity INTEGER
                )
            ''')
    
    def start_collection(self, interval: int = 10):
        """Start real-time metrics collection"""
        
        if self.collecting:
            return
        
        self.collecting = True
        self.collection_thread = threading.Thread(
            target=self._collection_loop,
            args=(interval,),
            daemon=True
        )
        self.collection_thread.start()
        
        print(f"[STATS] Started metrics collection with {interval}s interval")
    
    def stop_collection(self):
        """Stop metrics collection"""
        self.collecting = False
        if self.collection_thread:
            self.collection_thread.join(timeout=5)
        print("⏹️ Stopped metrics collection")
    
    def _collection_loop(self, interval: int):
        """Main metrics collection loop"""
        
        while self.collecting:
            try:
                # Collect metrics from all services
                current_time = datetime.now().isoformat()
                
                for service_name, base_url in self.services.items():
                    metrics = self._collect_service_metrics(service_name, base_url, current_time)
                    
                    if metrics:
                        # Add to queue for real-time dashboard
                        try:
                            self.metrics_queue.put_nowait(metrics)
                        except queue.Full:
                            # Remove oldest metric if queue is full
                            try:
                                self.metrics_queue.get_nowait()
                                self.metrics_queue.put_nowait(metrics)
                            except queue.Empty:
                                pass
                        
                        # Store in database
                        self._store_metrics(metrics)
                        
                        # Check for alerts
                        alerts = self._check_alerts(metrics)
                        for alert in alerts:
                            try:
                                self.alerts_queue.put_nowait(alert)
                            except queue.Full:
                                try:
                                    self.alerts_queue.get_nowait()
                                    self.alerts_queue.put_nowait(alert)
                                except queue.Empty:
                                    pass
                            
                            self._store_alert(alert)
                
                time.sleep(interval)
                
            except Exception as e:
                print(f"[WARN] Metrics collection error: {e}")
                time.sleep(interval)
    
    def _collect_service_metrics(self, service_name: str, base_url: str, timestamp: str) -> Optional[RealTimeMetrics]:
        """Collect metrics from individual service"""
        
        try:
            # Measure response time
            start_time = time.time()
            response = requests.get(f"{base_url}/health", timeout=5)
            response_time = time.time() - start_time
            
            # Basic throughput calculation (simplified)
            throughput = 1.0 / response_time if response_time > 0 else 0.0
            
            # Error rate (0 if successful, 1 if failed)
            error_rate = 0.0 if response.status_code == 200 else 1.0
            
            # System metrics
            cpu_usage = psutil.cpu_percent()
            memory = psutil.virtual_memory()
            memory_usage = memory.used / 1024 / 1024  # MB
            
            # Connection metrics (simplified)
            active_connections = len(psutil.net_connections())
            queue_size = 0  # Would be service-specific
            
            return RealTimeMetrics(
                timestamp=timestamp,
                service=service_name,
                response_time=response_time,
                throughput=throughput,
                error_rate=error_rate,
                cpu_usage=cpu_usage,
                memory_usage=memory_usage,
                active_connections=active_connections,
                queue_size=queue_size
            )
            
        except Exception as e:
            # Return error metrics
            return RealTimeMetrics(
                timestamp=timestamp,
                service=service_name,
                response_time=10.0,  # Max timeout
                throughput=0.0,
                error_rate=1.0,
                cpu_usage=psutil.cpu_percent(),
                memory_usage=psutil.virtual_memory().used / 1024 / 1024,
                active_connections=0,
                queue_size=0
            )
    
    def _store_metrics(self, metrics: RealTimeMetrics):
        """Store metrics in database"""
        
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute('''
                    INSERT INTO metrics (
                        timestamp, service, response_time, throughput, error_rate,
                        cpu_usage, memory_usage, active_connections, queue_size
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    metrics.timestamp, metrics.service, metrics.response_time,
                    metrics.throughput, metrics.error_rate, metrics.cpu_usage,
                    metrics.memory_usage, metrics.active_connections, metrics.queue_size
                ))
        except Exception as e:
            print(f"[WARN] Failed to store metrics: {e}")
    
    def _check_alerts(self, metrics: RealTimeMetrics) -> List[PerformanceAlert]:
        """Check metrics against thresholds and generate alerts"""
        
        alerts = []
        current_time = datetime.now().isoformat()
        
        # Response time alerts
        if metrics.response_time > self.thresholds["response_time_critical"]:
            alerts.append(PerformanceAlert(
                timestamp=current_time,
                service=metrics.service,
                alert_type="critical",
                metric="response_time",
                current_value=metrics.response_time,
                threshold_value=self.thresholds["response_time_critical"],
                description=f"Response time {metrics.response_time:.2f}s exceeds critical threshold",
                severity=5
            ))
        elif metrics.response_time > self.thresholds["response_time_warning"]:
            alerts.append(PerformanceAlert(
                timestamp=current_time,
                service=metrics.service,
                alert_type="warning",
                metric="response_time",
                current_value=metrics.response_time,
                threshold_value=self.thresholds["response_time_warning"],
                description=f"Response time {metrics.response_time:.2f}s exceeds warning threshold",
                severity=3
            ))
        
        # CPU usage alerts
        if metrics.cpu_usage > self.thresholds["cpu_critical"]:
            alerts.append(PerformanceAlert(
                timestamp=current_time,
                service=metrics.service,
                alert_type="critical",
                metric="cpu_usage",
                current_value=metrics.cpu_usage,
                threshold_value=self.thresholds["cpu_critical"],
                description=f"CPU usage {metrics.cpu_usage:.1f}% exceeds critical threshold",
                severity=4
            ))
        elif metrics.cpu_usage > self.thresholds["cpu_warning"]:
            alerts.append(PerformanceAlert(
                timestamp=current_time,
                service=metrics.service,
                alert_type="warning",
                metric="cpu_usage",
                current_value=metrics.cpu_usage,
                threshold_value=self.thresholds["cpu_warning"],
                description=f"CPU usage {metrics.cpu_usage:.1f}% exceeds warning threshold",
                severity=2
            ))
        
        # Memory usage alerts
        if metrics.memory_usage > self.thresholds["memory_critical"]:
            alerts.append(PerformanceAlert(
                timestamp=current_time,
                service=metrics.service,
                alert_type="critical",
                metric="memory_usage",
                current_value=metrics.memory_usage,
                threshold_value=self.thresholds["memory_critical"],
                description=f"Memory usage {metrics.memory_usage:.1f}MB exceeds critical threshold",
                severity=4
            ))
        elif metrics.memory_usage > self.thresholds["memory_warning"]:
            alerts.append(PerformanceAlert(
                timestamp=current_time,
                service=metrics.service,
                alert_type="warning",
                metric="memory_usage",
                current_value=metrics.memory_usage,
                threshold_value=self.thresholds["memory_warning"],
                description=f"Memory usage {metrics.memory_usage:.1f}MB exceeds warning threshold",
                severity=2
            ))
        
        # Error rate alerts
        if metrics.error_rate > self.thresholds["error_rate_critical"]:
            alerts.append(PerformanceAlert(
                timestamp=current_time,
                service=metrics.service,
                alert_type="critical",
                metric="error_rate",
                current_value=metrics.error_rate,
                threshold_value=self.thresholds["error_rate_critical"],
                description=f"Error rate {metrics.error_rate:.2%} exceeds critical threshold",
                severity=5
            ))
        elif metrics.error_rate > self.thresholds["error_rate_warning"]:
            alerts.append(PerformanceAlert(
                timestamp=current_time,
                service=metrics.service,
                alert_type="warning",
                metric="error_rate",
                current_value=metrics.error_rate,
                threshold_value=self.thresholds["error_rate_warning"],
                description=f"Error rate {metrics.error_rate:.2%} exceeds warning threshold",
                severity=3
            ))
        
        return alerts
    
    def _store_alert(self, alert: PerformanceAlert):
        """Store alert in database"""
        
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute('''
                    INSERT INTO alerts (
                        timestamp, service, alert_type, metric, current_value,
                        threshold_value, description, severity
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    alert.timestamp, alert.service, alert.alert_type, alert.metric,
                    alert.current_value, alert.threshold_value, alert.description, alert.severity
                ))
        except Exception as e:
            print(f"[WARN] Failed to store alert: {e}")
    
    def get_recent_metrics(self, service: str = None, hours: int = 1) -> List[Dict[str, Any]]:
        """Get recent metrics from database"""
        
        try:
            with sqlite3.connect(self.db_path) as conn:
                since_time = (datetime.now() - timedelta(hours=hours)).isoformat()
                
                if service:
                    cursor = conn.execute('''
                        SELECT * FROM metrics 
                        WHERE service = ? AND timestamp > ?
                        ORDER BY timestamp DESC
                    ''', (service, since_time))
                else:
                    cursor = conn.execute('''
                        SELECT * FROM metrics 
                        WHERE timestamp > ?
                        ORDER BY timestamp DESC
                    ''', (since_time,))
                
                columns = [desc[0] for desc in cursor.description]
                return [dict(zip(columns, row)) for row in cursor.fetchall()]
                
        except Exception as e:
            print(f"[WARN] Failed to get recent metrics: {e}")
            return []
    
    def get_recent_alerts(self, hours: int = 24) -> List[Dict[str, Any]]:
        """Get recent alerts from database"""
        
        try:
            with sqlite3.connect(self.db_path) as conn:
                since_time = (datetime.now() - timedelta(hours=hours)).isoformat()
                
                cursor = conn.execute('''
                    SELECT * FROM alerts 
                    WHERE timestamp > ?
                    ORDER BY timestamp DESC, severity DESC
                ''', (since_time,))
                
                columns = [desc[0] for desc in cursor.description]
                return [dict(zip(columns, row)) for row in cursor.fetchall()]
                
        except Exception as e:
            print(f"[WARN] Failed to get recent alerts: {e}")
            return []


class PerformanceDashboard:
    """Real-time performance dashboard web application"""
    
    def __init__(self, metrics_collector: MetricsCollector):
        self.metrics_collector = metrics_collector
        self.app = Flask(__name__)
        self.app.config['SECRET_KEY'] = 'neo-performance-dashboard'
        self.socketio = SocketIO(self.app, cors_allowed_origins="*")
        
        self._setup_routes()
        self._setup_socketio_events()
        
        # Start background task for real-time updates
        self.update_thread = None
        self.updating = False
    
    def _setup_routes(self):
        """Setup Flask routes"""
        
        @self.app.route('/')
        def index():
            return render_template('dashboard.html')
        
        @self.app.route('/api/metrics/current')
        def get_current_metrics():
            """Get current metrics for all services"""
            
            current_metrics = {}
            
            # Get latest metrics from queue
            recent_metrics = []
            while not self.metrics_collector.metrics_queue.empty():
                try:
                    metrics = self.metrics_collector.metrics_queue.get_nowait()
                    recent_metrics.append(asdict(metrics))
                except queue.Empty:
                    break
            
            # Group by service
            for metrics in recent_metrics[-len(self.metrics_collector.services):]:  # Latest for each service
                service = metrics['service']
                current_metrics[service] = metrics
            
            return jsonify(current_metrics)
        
        @self.app.route('/api/metrics/history')
        def get_metrics_history():
            """Get historical metrics"""
            
            service = request.args.get('service')
            hours = int(request.args.get('hours', 1))
            
            metrics = self.metrics_collector.get_recent_metrics(service, hours)
            
            return jsonify(metrics)
        
        @self.app.route('/api/alerts/current')
        def get_current_alerts():
            """Get current alerts"""
            
            current_alerts = []
            while not self.metrics_collector.alerts_queue.empty():
                try:
                    alert = self.metrics_collector.alerts_queue.get_nowait()
                    current_alerts.append(asdict(alert))
                except queue.Empty:
                    break
            
            return jsonify(current_alerts)
        
        @self.app.route('/api/alerts/history')
        def get_alerts_history():
            """Get historical alerts"""
            
            hours = int(request.args.get('hours', 24))
            alerts = self.metrics_collector.get_recent_alerts(hours)
            
            return jsonify(alerts)
        
        @self.app.route('/api/performance/summary')
        def get_performance_summary():
            """Get performance summary"""
            
            # Get recent metrics for summary
            recent_metrics = self.metrics_collector.get_recent_metrics(hours=1)
            
            if not recent_metrics:
                return jsonify({"error": "No recent metrics available"})
            
            # Calculate summary statistics
            response_times = [m['response_time'] for m in recent_metrics if m['response_time']]
            throughputs = [m['throughput'] for m in recent_metrics if m['throughput']]
            error_rates = [m['error_rate'] for m in recent_metrics if m['error_rate'] is not None]
            
            summary = {
                "total_services": len(self.metrics_collector.services),
                "avg_response_time": statistics.mean(response_times) if response_times else 0,
                "max_response_time": max(response_times) if response_times else 0,
                "avg_throughput": statistics.mean(throughputs) if throughputs else 0,
                "avg_error_rate": statistics.mean(error_rates) if error_rates else 0,
                "total_requests": len(recent_metrics),
                "healthy_services": len([m for m in recent_metrics if m['error_rate'] == 0])
            }
            
            return jsonify(summary)
        
        @self.app.route('/api/charts/response_time')
        def get_response_time_chart():
            """Get response time chart data"""
            
            service = request.args.get('service')
            hours = int(request.args.get('hours', 1))
            
            metrics = self.metrics_collector.get_recent_metrics(service, hours)
            
            if not metrics:
                return jsonify({"error": "No metrics available"})
            
            # Prepare data for Plotly
            if service:
                # Single service chart
                timestamps = [m['timestamp'] for m in metrics]
                response_times = [m['response_time'] for m in metrics]
                
                trace = go.Scatter(
                    x=timestamps,
                    y=response_times,
                    mode='lines+markers',
                    name=f'{service} Response Time',
                    line=dict(color='blue')
                )
                
                layout = go.Layout(
                    title=f'{service} Response Time',
                    xaxis=dict(title='Time'),
                    yaxis=dict(title='Response Time (seconds)'),
                    hovermode='closest'
                )
                
                fig = go.Figure(data=[trace], layout=layout)
            else:
                # Multi-service chart
                services = list(set(m['service'] for m in metrics))
                traces = []
                
                colors = ['blue', 'red', 'green', 'orange', 'purple']
                
                for i, svc in enumerate(services):
                    svc_metrics = [m for m in metrics if m['service'] == svc]
                    timestamps = [m['timestamp'] for m in svc_metrics]
                    response_times = [m['response_time'] for m in svc_metrics]
                    
                    trace = go.Scatter(
                        x=timestamps,
                        y=response_times,
                        mode='lines+markers',
                        name=f'{svc}',
                        line=dict(color=colors[i % len(colors)])
                    )
                    traces.append(trace)
                
                layout = go.Layout(
                    title='Response Time by Service',
                    xaxis=dict(title='Time'),
                    yaxis=dict(title='Response Time (seconds)'),
                    hovermode='closest'
                )
                
                fig = go.Figure(data=traces, layout=layout)
            
            return jsonify(json.loads(plotly.utils.PlotlyJSONEncoder().encode(fig)))
    
    def _setup_socketio_events(self):
        """Setup SocketIO events for real-time updates"""
        
        @self.socketio.on('connect')
        def handle_connect():
            print('📡 Client connected to dashboard')
            emit('status', {'msg': 'Connected to NEO Performance Dashboard'})
        
        @self.socketio.on('disconnect')
        def handle_disconnect():
            print('📡 Client disconnected from dashboard')
        
        @self.socketio.on('request_metrics')
        def handle_metrics_request():
            """Handle request for current metrics"""
            
            current_metrics = {}
            
            # Get latest metrics
            recent_metrics = []
            temp_queue = queue.Queue()
            
            while not self.metrics_collector.metrics_queue.empty():
                try:
                    metrics = self.metrics_collector.metrics_queue.get_nowait()
                    recent_metrics.append(metrics)
                    temp_queue.put(metrics)  # Keep for queue
                except queue.Empty:
                    break
            
            # Restore queue
            while not temp_queue.empty():
                try:
                    self.metrics_collector.metrics_queue.put_nowait(temp_queue.get_nowait())
                except queue.Full:
                    break
            
            # Send latest metrics for each service
            for metrics in recent_metrics[-len(self.metrics_collector.services):]:
                current_metrics[metrics.service] = asdict(metrics)
            
            emit('metrics_update', current_metrics)
        
        @self.socketio.on('request_alerts')
        def handle_alerts_request():
            """Handle request for current alerts"""
            
            current_alerts = []
            temp_queue = queue.Queue()
            
            while not self.metrics_collector.alerts_queue.empty():
                try:
                    alert = self.metrics_collector.alerts_queue.get_nowait()
                    current_alerts.append(asdict(alert))
                    temp_queue.put(alert)  # Keep for queue
                except queue.Empty:
                    break
            
            # Restore queue
            while not temp_queue.empty():
                try:
                    self.metrics_collector.alerts_queue.put_nowait(temp_queue.get_nowait())
                except queue.Full:
                    break
            
            emit('alerts_update', current_alerts)
    
    def start_real_time_updates(self):
        """Start background thread for real-time updates"""
        
        if self.updating:
            return
        
        self.updating = True
        self.update_thread = threading.Thread(target=self._update_loop, daemon=True)
        self.update_thread.start()
        
        print("📡 Started real-time dashboard updates")
    
    def _update_loop(self):
        """Background loop for pushing real-time updates"""
        
        while self.updating:
            try:
                # Push metrics updates
                current_metrics = {}
                
                # Get latest metrics without consuming queue
                temp_metrics = []
                while not self.metrics_collector.metrics_queue.empty():
                    try:
                        metrics = self.metrics_collector.metrics_queue.get_nowait()
                        temp_metrics.append(metrics)
                    except queue.Empty:
                        break
                
                # Restore queue and prepare data
                for metrics in temp_metrics:
                    try:
                        self.metrics_collector.metrics_queue.put_nowait(metrics)
                        current_metrics[metrics.service] = asdict(metrics)
                    except queue.Full:
                        break
                
                if current_metrics:
                    self.socketio.emit('metrics_update', current_metrics)
                
                # Push alert updates
                current_alerts = []
                temp_alerts = []
                
                while not self.metrics_collector.alerts_queue.empty():
                    try:
                        alert = self.metrics_collector.alerts_queue.get_nowait()
                        temp_alerts.append(alert)
                        current_alerts.append(asdict(alert))
                    except queue.Empty:
                        break
                
                # Restore alerts queue
                for alert in temp_alerts:
                    try:
                        self.metrics_collector.alerts_queue.put_nowait(alert)
                    except queue.Full:
                        break
                
                if current_alerts:
                    self.socketio.emit('alerts_update', current_alerts)
                
                time.sleep(2)  # Update every 2 seconds
                
            except Exception as e:
                print(f"[WARN] Dashboard update error: {e}")
                time.sleep(5)
    
    def run(self, host: str = '0.0.0.0', port: int = 5000, debug: bool = False):
        """Run the dashboard application"""
        
        # Start real-time updates
        self.start_real_time_updates()
        
        print(f"[START] Starting NEO Performance Dashboard on http://{host}:{port}")
        self.socketio.run(self.app, host=host, port=port, debug=debug)


# HTML Template for Dashboard
DASHBOARD_HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NEO Performance Dashboard</title>
    <script src="https://cdn.socket.io/4.0.0/socket.io.min.js"></script>
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background-color: #f5f5f5; }
        .header { text-align: center; margin-bottom: 30px; }
        .metrics-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; margin-bottom: 30px; }
        .metric-card { background: white; border-radius: 8px; padding: 20px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        .metric-title { font-weight: bold; color: #333; margin-bottom: 10px; }
        .metric-value { font-size: 24px; font-weight: bold; margin-bottom: 5px; }
        .metric-unit { color: #666; font-size: 14px; }
        .status-good { color: #28a745; }
        .status-warning { color: #ffc107; }
        .status-critical { color: #dc3545; }
        .alerts-section { margin-top: 30px; }
        .alert { padding: 10px; margin: 5px 0; border-radius: 4px; }
        .alert-warning { background-color: #fff3cd; border: 1px solid #ffeaa7; }
        .alert-critical { background-color: #f8d7da; border: 1px solid #f5c6cb; }
        .charts-section { margin-top: 30px; }
        .chart-container { background: white; border-radius: 8px; padding: 20px; margin: 20px 0; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
    </style>
</head>
<body>
    <div class="header">
        <h1>[START] NEO Framework Performance Dashboard</h1>
        <p>Real-time performance monitoring and alerts</p>
    </div>

    <div class="metrics-grid" id="metrics-grid">
        <!-- Metrics cards will be populated by JavaScript -->
    </div>

    <div class="alerts-section">
        <h2>🚨 Active Alerts</h2>
        <div id="alerts-container">
            <!-- Alerts will be populated by JavaScript -->
        </div>
    </div>

    <div class="charts-section">
        <h2>[STATS] Performance Charts</h2>
        <div class="chart-container">
            <div id="response-time-chart"></div>
        </div>
    </div>

    <script>
        const socket = io();
        
        socket.on('connect', function() {
            console.log('Connected to dashboard');
            socket.emit('request_metrics');
            socket.emit('request_alerts');
        });

        socket.on('metrics_update', function(metrics) {
            updateMetricsDisplay(metrics);
        });

        socket.on('alerts_update', function(alerts) {
            updateAlertsDisplay(alerts);
        });

        function updateMetricsDisplay(metrics) {
            const grid = document.getElementById('metrics-grid');
            grid.innerHTML = '';

            for (const [service, data] of Object.entries(metrics)) {
                const card = document.createElement('div');
                card.className = 'metric-card';
                
                const statusClass = getStatusClass(data.response_time, data.error_rate);
                
                card.innerHTML = `
                    <div class="metric-title">${service.toUpperCase()}</div>
                    <div class="metric-value ${statusClass}">${data.response_time.toFixed(3)}</div>
                    <div class="metric-unit">seconds response time</div>
                    <hr>
                    <div>Throughput: ${data.throughput.toFixed(2)} req/s</div>
                    <div>CPU: ${data.cpu_usage.toFixed(1)}%</div>
                    <div>Memory: ${data.memory_usage.toFixed(1)} MB</div>
                    <div>Error Rate: ${(data.error_rate * 100).toFixed(2)}%</div>
                `;
                
                grid.appendChild(card);
            }
        }

        function updateAlertsDisplay(alerts) {
            const container = document.getElementById('alerts-container');
            container.innerHTML = '';

            if (alerts.length === 0) {
                container.innerHTML = '<p>[OK] No active alerts</p>';
                return;
            }

            alerts.forEach(alert => {
                const alertDiv = document.createElement('div');
                alertDiv.className = `alert alert-${alert.alert_type}`;
                alertDiv.innerHTML = `
                    <strong>${alert.service}</strong> - ${alert.description}
                    <small style="float: right;">${new Date(alert.timestamp).toLocaleTimeString()}</small>
                `;
                container.appendChild(alertDiv);
            });
        }

        function getStatusClass(responseTime, errorRate) {
            if (errorRate > 0 || responseTime > 3.0) return 'status-critical';
            if (responseTime > 1.0) return 'status-warning';
            return 'status-good';
        }

        // Request updates every 5 seconds
        setInterval(() => {
            socket.emit('request_metrics');
            socket.emit('request_alerts');
        }, 5000);

        // Load response time chart
        fetch('/api/charts/response_time?hours=1')
            .then(response => response.json())
            .then(data => {
                if (!data.error) {
                    Plotly.newPlot('response-time-chart', data.data, data.layout);
                }
            });
    </script>
</body>
</html>
'''


if __name__ == "__main__":
    # Create templates directory and file
    templates_dir = Path("templates")
    templates_dir.mkdir(exist_ok=True)
    
    with open(templates_dir / "dashboard.html", "w") as f:
        f.write(DASHBOARD_HTML_TEMPLATE)
    
    # Start the performance monitoring system
    print("[START] Starting NEO Framework Performance Monitoring System")
    
    # Initialize metrics collector
    collector = MetricsCollector()
    collector.start_collection(interval=10)
    
    # Initialize and run dashboard
    dashboard = PerformanceDashboard(collector)
    
    try:
        dashboard.run(host='0.0.0.0', port=5000, debug=False)
    except KeyboardInterrupt:
        print("\n⏹️ Shutting down performance monitoring...")
        collector.stop_collection()
        print("[OK] Performance monitoring stopped")
