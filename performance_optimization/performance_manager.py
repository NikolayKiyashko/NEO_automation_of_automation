"""
NEO Framework - Performance Manager
Main orchestrator for performance optimization and monitoring
"""

import asyncio
import argparse
import json
import time
from typing import Dict, Any, List, Optional
from datetime import datetime
from pathlib import Path
import subprocess
import threading
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TimeElapsedColumn
from rich import print as rprint

from performance_profiler import PerformanceProfiler
from optimization_engine import PerformanceOptimizationEngine
from performance_dashboard import MetricsCollector, PerformanceDashboard


class PerformanceManager:
    """Main performance management orchestrator"""
    
    def __init__(self):
        self.console = Console()
        self.profiler = PerformanceProfiler()
        self.optimizer = PerformanceOptimizationEngine()
        self.metrics_collector = MetricsCollector()
        self.dashboard = None
        
        self.performance_history = []
        self.optimization_history = []
        
    def run_comprehensive_performance_analysis(self, duration: int = 300) -> Dict[str, Any]:
        """Run comprehensive performance analysis"""
        
        self.console.print(Panel(
            "NEO Framework - Comprehensive Performance Analysis\n"
            f"Duration: {duration} seconds ({duration//60} minutes)",
            title="🔬 Performance Analysis",
            style="blue bold"
        ))
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TimeElapsedColumn(),
            console=self.console,
        ) as progress:
            
            # Start profiling
            task1 = progress.add_task("Starting performance profiling...", total=100)
            
            self.console.print("[CHECK] Starting performance profiler...")
            analysis = self.profiler.run_comprehensive_profiling(duration=duration)
            
            progress.update(task1, advance=50, description="Performance profiling completed")
            
            # Analyze optimization opportunities
            task2 = progress.add_task("Analyzing optimization opportunities...", total=100)
            
            self.console.print("[TARGET] Analyzing optimization opportunities...")
            opportunities = self.optimizer.analyze_optimization_opportunities()
            
            progress.update(task2, advance=100, description="Optimization analysis completed")
            
            # Generate comprehensive report
            progress.update(task1, advance=100, description="Generating comprehensive report...")
        
        # Combine results
        comprehensive_report = {
            "timestamp": datetime.now().isoformat(),
            "analysis_duration": duration,
            "performance_analysis": analysis,
            "optimization_opportunities": opportunities,
            "recommendations": self._generate_comprehensive_recommendations(analysis, opportunities),
            "action_plan": self._create_action_plan(opportunities)
        }
        
        # Save report
        report_filename = f"comprehensive_performance_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_filename, 'w') as f:
            json.dump(comprehensive_report, f, indent=2)
        
        self.console.print(f"📄 Comprehensive report saved to {report_filename}")
        
        # Display summary
        self._display_analysis_summary(comprehensive_report)
        
        return comprehensive_report
    
    def implement_automatic_optimizations(self, risk_level: str = "low") -> Dict[str, Any]:
        """Implement automatic optimizations based on risk level"""
        
        self.console.print(Panel(
            f"Implementing automatic optimizations (Risk level: {risk_level})",
            title="⚡ Automatic Optimization",
            style="green bold"
        ))
        
        # Get optimization opportunities
        opportunities = self.optimizer.analyze_optimization_opportunities()
        
        # Filter by risk level
        risk_levels = {
            "low": ["low"],
            "medium": ["low", "medium"],
            "high": ["low", "medium", "high"]
        }
        
        allowed_risks = risk_levels.get(risk_level, ["low"])
        
        # Get strategies to implement
        strategies_to_implement = []
        for strategy in opportunities["recommended_strategies"]:
            if strategy["risk_level"] in allowed_risks:
                strategies_to_implement.append(strategy["strategy"])
        
        if not strategies_to_implement:
            self.console.print("[WARN] No strategies found for the specified risk level")
            return {"implemented": 0, "strategies": []}
        
        self.console.print(f"[TARGET] Found {len(strategies_to_implement)} strategies to implement:")
        for strategy in strategies_to_implement:
            self.console.print(f"  • {strategy}")
        
        # Implement strategies
        implementation_results = []
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            console=self.console,
        ) as progress:
            
            for i, strategy_name in enumerate(strategies_to_implement):
                task = progress.add_task(f"Implementing {strategy_name}...", total=100)
                
                try:
                    results = self.optimizer.implement_optimization_strategy(strategy_name)
                    implementation_results.extend(results)
                    
                    successful = len([r for r in results if r.success])
                    self.console.print(f"[OK] {strategy_name}: {successful}/{len(results)} services optimized")
                    
                    progress.update(task, advance=100, description=f"{strategy_name} completed")
                    
                except Exception as e:
                    self.console.print(f"[FAIL] {strategy_name} failed: {e}")
                    progress.update(task, advance=100, description=f"{strategy_name} failed")
        
        # Generate implementation report
        implementation_report = {
            "timestamp": datetime.now().isoformat(),
            "risk_level": risk_level,
            "strategies_attempted": len(strategies_to_implement),
            "total_implementations": len(implementation_results),
            "successful_implementations": len([r for r in implementation_results if r.success]),
            "failed_implementations": len([r for r in implementation_results if not r.success]),
            "results": [r.__dict__ for r in implementation_results],
            "performance_improvements": self._calculate_total_improvements(implementation_results)
        }
        
        # Save implementation report
        impl_filename = f"optimization_implementation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(impl_filename, 'w') as f:
            json.dump(implementation_report, f, indent=2)
        
        self.console.print(f"📄 Implementation report saved to {impl_filename}")
        
        # Display implementation summary
        self._display_implementation_summary(implementation_report)
        
        return implementation_report
    
    def start_performance_monitoring(self, dashboard_port: int = 5000) -> None:
        """Start continuous performance monitoring with dashboard"""
        
        self.console.print(Panel(
            f"Starting performance monitoring with web dashboard\n"
            f"Dashboard URL: http://localhost:{dashboard_port}",
            title="[STATS] Performance Monitoring",
            style="cyan bold"
        ))
        
        # Start metrics collection
        self.metrics_collector.start_collection(interval=15)
        
        # Start dashboard
        self.dashboard = PerformanceDashboard(self.metrics_collector)
        
        self.console.print("[START] Performance monitoring started")
        self.console.print(f"🌐 Dashboard available at http://localhost:{dashboard_port}")
        self.console.print("Press Ctrl+C to stop monitoring")
        
        try:
            self.dashboard.run(host='0.0.0.0', port=dashboard_port, debug=False)
        except KeyboardInterrupt:
            self.console.print("\n⏹️ Stopping performance monitoring...")
            self.metrics_collector.stop_collection()
            self.console.print("[OK] Performance monitoring stopped")
    
    def run_performance_benchmarks(self, iterations: int = 3) -> Dict[str, Any]:
        """Run performance benchmarks"""
        
        self.console.print(Panel(
            f"Running performance benchmarks ({iterations} iterations)",
            title="🏃 Performance Benchmarks",
            style="yellow bold"
        ))
        
        benchmark_results = {
            "timestamp": datetime.now().isoformat(),
            "iterations": iterations,
            "services": {},
            "summary": {}
        }
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            console=self.console,
        ) as progress:
            
            for service_name in self.optimizer.services.keys():
                task = progress.add_task(f"Benchmarking {service_name}...", total=iterations)
                
                service_results = []
                
                for i in range(iterations):
                    try:
                        result = self.profiler.profile_specific_service(service_name, load_test=True)
                        service_results.append(result)
                        
                        progress.update(task, advance=1, description=f"Benchmarking {service_name} ({i+1}/{iterations})")
                        
                    except Exception as e:
                        self.console.print(f"[WARN] Benchmark failed for {service_name}: {e}")
                
                benchmark_results["services"][service_name] = service_results
        
        # Calculate summary statistics
        benchmark_results["summary"] = self._calculate_benchmark_summary(benchmark_results["services"])
        
        # Save benchmark results
        benchmark_filename = f"performance_benchmarks_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(benchmark_filename, 'w') as f:
            json.dump(benchmark_results, f, indent=2)
        
        self.console.print(f"📄 Benchmark results saved to {benchmark_filename}")
        
        # Display benchmark summary
        self._display_benchmark_summary(benchmark_results)
        
        return benchmark_results
    
    def optimize_specific_service(self, service_name: str, strategies: List[str] = None) -> Dict[str, Any]:
        """Optimize specific service with selected strategies"""
        
        if service_name not in self.optimizer.services:
            raise ValueError(f"Unknown service: {service_name}")
        
        self.console.print(Panel(
            f"Optimizing {service_name}",
            title="[TARGET] Service Optimization",
            style="green bold"
        ))
        
        # Profile service before optimization
        self.console.print("[STATS] Profiling service before optimization...")
        before_profile = self.profiler.profile_specific_service(service_name, load_test=True)
        
        # Get available strategies if none specified
        if strategies is None:
            opportunities = self.optimizer.analyze_optimization_opportunities()
            service_opportunities = opportunities["services"].get(service_name, {}).get("optimization_opportunities", [])
            strategies = [opp["strategy"] for opp in service_opportunities]
        
        if not strategies:
            self.console.print(f"[WARN] No optimization strategies available for {service_name}")
            return {"error": "No strategies available"}
        
        self.console.print(f"[START] Implementing {len(strategies)} strategies:")
        for strategy in strategies:
            self.console.print(f"  • {strategy}")
        
        # Implement strategies
        optimization_results = []
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console,
        ) as progress:
            
            for strategy in strategies:
                task = progress.add_task(f"Implementing {strategy}...", total=100)
                
                try:
                    results = self.optimizer.implement_optimization_strategy(strategy, [service_name])
                    optimization_results.extend(results)
                    
                    if results and results[0].success:
                        self.console.print(f"[OK] {strategy} implemented successfully")
                    else:
                        self.console.print(f"[FAIL] {strategy} failed")
                    
                    progress.update(task, advance=100)
                    
                except Exception as e:
                    self.console.print(f"[FAIL] {strategy} failed: {e}")
                    progress.update(task, advance=100)
        
        # Profile service after optimization
        self.console.print("[STATS] Profiling service after optimization...")
        time.sleep(5)  # Wait for changes to take effect
        after_profile = self.profiler.profile_specific_service(service_name, load_test=True)
        
        # Generate service optimization report
        service_report = {
            "timestamp": datetime.now().isoformat(),
            "service": service_name,
            "strategies_implemented": strategies,
            "before_profile": before_profile,
            "after_profile": after_profile,
            "optimization_results": [r.__dict__ for r in optimization_results],
            "performance_comparison": self._compare_service_performance(before_profile, after_profile)
        }
        
        # Save service report
        service_filename = f"service_optimization_{service_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(service_filename, 'w') as f:
            json.dump(service_report, f, indent=2)
        
        self.console.print(f"📄 Service optimization report saved to {service_filename}")
        
        # Display service optimization summary
        self._display_service_optimization_summary(service_report)
        
        return service_report
    
    def rollback_optimizations(self, service_name: str = None) -> Dict[str, Any]:
        """Rollback optimizations for specific service or all services"""
        
        if service_name:
            services_to_rollback = [service_name]
            title = f"Rolling back optimizations for {service_name}"
        else:
            services_to_rollback = list(self.optimizer.services.keys())
            title = "Rolling back all optimizations"
        
        self.console.print(Panel(title, title="[UPDATE] Rollback", style="red bold"))
        
        rollback_results = {
            "timestamp": datetime.now().isoformat(),
            "services_attempted": len(services_to_rollback),
            "successful_rollbacks": 0,
            "failed_rollbacks": 0,
            "results": {}
        }
        
        for svc in services_to_rollback:
            self.console.print(f"[UPDATE] Rolling back {svc}...")
            
            # Get implemented strategies for this service
            implemented_strategies = set()
            for result in self.optimizer.optimization_results:
                if result.success:  # Only rollback successful implementations
                    implemented_strategies.add(result.strategy_name)
            
            service_rollback_results = {}
            
            for strategy in implemented_strategies:
                try:
                    success = self.optimizer.rollback_optimization(svc, strategy)
                    service_rollback_results[strategy] = success
                    
                    if success:
                        self.console.print(f"  [OK] Rolled back {strategy}")
                    else:
                        self.console.print(f"  [FAIL] Failed to rollback {strategy}")
                        
                except Exception as e:
                    self.console.print(f"  [FAIL] Rollback error for {strategy}: {e}")
                    service_rollback_results[strategy] = False
            
            rollback_results["results"][svc] = service_rollback_results
            
            if any(service_rollback_results.values()):
                rollback_results["successful_rollbacks"] += 1
            else:
                rollback_results["failed_rollbacks"] += 1
        
        # Save rollback report
        rollback_filename = f"rollback_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(rollback_filename, 'w') as f:
            json.dump(rollback_results, f, indent=2)
        
        self.console.print(f"📄 Rollback report saved to {rollback_filename}")
        
        # Display rollback summary
        self._display_rollback_summary(rollback_results)
        
        return rollback_results
    
    def _generate_comprehensive_recommendations(self, analysis: Dict[str, Any], opportunities: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate comprehensive optimization recommendations"""
        
        recommendations = []
        
        # Performance-based recommendations
        performance_score = analysis.get("performance_score", 0)
        
        if performance_score < 0.7:
            recommendations.append({
                "priority": "high",
                "category": "performance",
                "title": "Critical Performance Issues",
                "description": f"Overall performance score is {performance_score:.1%}, indicating significant issues",
                "actions": [
                    "Implement response caching immediately",
                    "Optimize database queries",
                    "Add connection pooling",
                    "Consider horizontal scaling"
                ],
                "expected_impact": "40-60% performance improvement"
            })
        
        # Bottleneck-based recommendations
        bottlenecks = analysis.get("bottlenecks", [])
        critical_bottlenecks = [b for b in bottlenecks if b["severity"] == "critical"]
        
        if critical_bottlenecks:
            recommendations.append({
                "priority": "high",
                "category": "bottlenecks",
                "title": "Address Critical Bottlenecks",
                "description": f"Found {len(critical_bottlenecks)} critical bottlenecks",
                "actions": [b["recommendations"][0] for b in critical_bottlenecks[:3]],
                "expected_impact": "30-50% performance improvement"
            })
        
        # Opportunity-based recommendations
        high_impact_strategies = opportunities["priority_matrix"]["high_impact_low_risk"]
        
        if high_impact_strategies:
            recommendations.append({
                "priority": "medium",
                "category": "optimization",
                "title": "Implement High-Impact Optimizations",
                "description": f"Found {len(high_impact_strategies)} high-impact, low-risk optimizations",
                "actions": [f"Implement {strategy}" for strategy in high_impact_strategies],
                "expected_impact": "25-40% performance improvement"
            })
        
        return recommendations
    
    def _create_action_plan(self, opportunities: Dict[str, Any]) -> Dict[str, Any]:
        """Create action plan based on opportunities"""
        
        action_plan = {
            "immediate_actions": [],
            "short_term_actions": [],
            "long_term_actions": []
        }
        
        # Immediate actions (high impact, low risk)
        for strategy in opportunities["priority_matrix"]["high_impact_low_risk"]:
            action_plan["immediate_actions"].append({
                "action": f"Implement {strategy}",
                "timeline": "1-2 days",
                "risk": "low",
                "impact": "high"
            })
        
        # Short-term actions (high impact, medium risk)
        for strategy in opportunities["priority_matrix"]["high_impact_high_risk"]:
            action_plan["short_term_actions"].append({
                "action": f"Plan and implement {strategy}",
                "timeline": "1-2 weeks",
                "risk": "medium-high",
                "impact": "high"
            })
        
        # Long-term actions
        action_plan["long_term_actions"].append({
            "action": "Implement continuous performance monitoring",
            "timeline": "ongoing",
            "risk": "low",
            "impact": "medium"
        })
        
        action_plan["long_term_actions"].append({
            "action": "Regular performance reviews and optimizations",
            "timeline": "monthly",
            "risk": "low",
            "impact": "medium"
        })
        
        return action_plan
    
    def _display_analysis_summary(self, report: Dict[str, Any]):
        """Display analysis summary"""
        
        analysis = report["performance_analysis"]
        opportunities = report["optimization_opportunities"]
        
        # Performance summary table
        table = Table(title="Performance Analysis Summary")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="magenta")
        table.add_column("Status", style="green")
        
        performance_score = analysis.get("performance_score", 0)
        status = "🟢 Good" if performance_score > 0.8 else "🟡 Fair" if performance_score > 0.6 else "🔴 Poor"
        
        table.add_row("Performance Score", f"{performance_score:.1%}", status)
        table.add_row("Bottlenecks Found", str(len(analysis.get("bottlenecks", []))), "")
        table.add_row("Services Analyzed", str(len(opportunities.get("services", {}))), "")
        table.add_row("Optimization Opportunities", str(len(opportunities.get("recommended_strategies", []))), "")
        
        self.console.print(table)
        
        # Recommendations
        recommendations = report.get("recommendations", [])
        if recommendations:
            self.console.print("\n[INFO] Key Recommendations:")
            for i, rec in enumerate(recommendations[:3], 1):
                self.console.print(f"  {i}. {rec['title']} - {rec['expected_impact']}")
    
    def _display_implementation_summary(self, report: Dict[str, Any]):
        """Display implementation summary"""
        
        table = Table(title="Optimization Implementation Summary")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="magenta")
        
        table.add_row("Strategies Attempted", str(report["strategies_attempted"]))
        table.add_row("Total Implementations", str(report["total_implementations"]))
        table.add_row("Successful", str(report["successful_implementations"]))
        table.add_row("Failed", str(report["failed_implementations"]))
        
        success_rate = report["successful_implementations"] / max(report["total_implementations"], 1) * 100
        table.add_row("Success Rate", f"{success_rate:.1f}%")
        
        self.console.print(table)
        
        # Performance improvements
        improvements = report.get("performance_improvements", {})
        if improvements:
            self.console.print(f"\n📈 Average Performance Improvement: {improvements.get('average_improvement', 0):.1f}%")
    
    def _display_benchmark_summary(self, report: Dict[str, Any]):
        """Display benchmark summary"""
        
        summary = report.get("summary", {})
        
        table = Table(title="Performance Benchmark Summary")
        table.add_column("Service", style="cyan")
        table.add_column("Avg Response Time", style="magenta")
        table.add_column("Throughput", style="green")
        table.add_column("Status", style="yellow")
        
        for service, metrics in summary.items():
            if isinstance(metrics, dict):
                response_time = metrics.get("avg_response_time", 0)
                throughput = metrics.get("avg_throughput", 0)
                
                status = "🟢 Good" if response_time < 1.0 else "🟡 Fair" if response_time < 2.0 else "🔴 Poor"
                
                table.add_row(
                    service,
                    f"{response_time:.3f}s",
                    f"{throughput:.1f} req/s",
                    status
                )
        
        self.console.print(table)
    
    def _display_service_optimization_summary(self, report: Dict[str, Any]):
        """Display service optimization summary"""
        
        service = report["service"]
        comparison = report.get("performance_comparison", {})
        
        self.console.print(f"\n[TARGET] Optimization Summary for {service}:")
        
        if comparison:
            for metric, data in comparison.items():
                if isinstance(data, dict) and "improvement" in data:
                    improvement = data["improvement"]
                    if improvement > 0:
                        self.console.print(f"  📈 {metric}: {improvement:.1f}% improvement")
                    elif improvement < 0:
                        self.console.print(f"  📉 {metric}: {abs(improvement):.1f}% regression")
                    else:
                        self.console.print(f"  ➡️ {metric}: No change")
    
    def _display_rollback_summary(self, report: Dict[str, Any]):
        """Display rollback summary"""
        
        table = Table(title="Rollback Summary")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="magenta")
        
        table.add_row("Services Attempted", str(report["services_attempted"]))
        table.add_row("Successful Rollbacks", str(report["successful_rollbacks"]))
        table.add_row("Failed Rollbacks", str(report["failed_rollbacks"]))
        
        success_rate = report["successful_rollbacks"] / max(report["services_attempted"], 1) * 100
        table.add_row("Success Rate", f"{success_rate:.1f}%")
        
        self.console.print(table)
    
    def _calculate_total_improvements(self, results: List) -> Dict[str, Any]:
        """Calculate total performance improvements"""
        
        successful_results = [r for r in results if hasattr(r, 'success') and r.success and hasattr(r, 'improvement_percentage')]
        
        if not successful_results:
            return {"average_improvement": 0.0, "total_implementations": 0}
        
        improvements = [r.improvement_percentage for r in successful_results if r.improvement_percentage > 0]
        
        return {
            "average_improvement": sum(improvements) / len(improvements) if improvements else 0.0,
            "total_implementations": len(successful_results),
            "positive_improvements": len(improvements)
        }
    
    def _calculate_benchmark_summary(self, services: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate benchmark summary statistics"""
        
        summary = {}
        
        for service_name, results in services.items():
            if not results:
                continue
            
            # Extract metrics from results
            response_times = []
            throughputs = []
            
            for result in results:
                if "load_test" in result and result["load_test"]:
                    load_test = result["load_test"]
                    if "avg_response_time" in load_test:
                        response_times.append(load_test["avg_response_time"])
                    if "throughput" in load_test:
                        throughputs.append(load_test["throughput"])
            
            if response_times or throughputs:
                summary[service_name] = {
                    "avg_response_time": sum(response_times) / len(response_times) if response_times else 0,
                    "avg_throughput": sum(throughputs) / len(throughputs) if throughputs else 0,
                    "iterations": len(results)
                }
        
        return summary
    
    def _compare_service_performance(self, before: Dict[str, Any], after: Dict[str, Any]) -> Dict[str, Any]:
        """Compare service performance before and after optimization"""
        
        comparison = {}
        
        # Compare load test results if available
        before_load = before.get("load_test", {})
        after_load = after.get("load_test", {})
        
        if before_load and after_load:
            metrics_to_compare = ["avg_response_time", "throughput", "success_rate"]
            
            for metric in metrics_to_compare:
                if metric in before_load and metric in after_load:
                    before_val = before_load[metric]
                    after_val = after_load[metric]
                    
                    if before_val > 0:
                        if metric == "avg_response_time":
                            # Lower is better for response time
                            improvement = (before_val - after_val) / before_val * 100
                        else:
                            # Higher is better for throughput and success rate
                            improvement = (after_val - before_val) / before_val * 100
                        
                        comparison[metric] = {
                            "before": before_val,
                            "after": after_val,
                            "improvement": improvement
                        }
        
        return comparison


def main():
    """Main CLI interface"""
    
    parser = argparse.ArgumentParser(description="NEO Framework Performance Manager")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Analysis command
    analysis_parser = subparsers.add_parser('analyze', help='Run performance analysis')
    analysis_parser.add_argument('--duration', type=int, default=300, help='Analysis duration in seconds')
    
    # Optimization command
    optimize_parser = subparsers.add_parser('optimize', help='Run automatic optimizations')
    optimize_parser.add_argument('--risk-level', choices=['low', 'medium', 'high'], default='low', help='Risk level for optimizations')
    optimize_parser.add_argument('--service', help='Optimize specific service')
    optimize_parser.add_argument('--strategies', nargs='+', help='Specific strategies to implement')
    
    # Monitoring command
    monitor_parser = subparsers.add_parser('monitor', help='Start performance monitoring')
    monitor_parser.add_argument('--port', type=int, default=5000, help='Dashboard port')
    
    # Benchmark command
    benchmark_parser = subparsers.add_parser('benchmark', help='Run performance benchmarks')
    benchmark_parser.add_argument('--iterations', type=int, default=3, help='Number of benchmark iterations')
    
    # Rollback command
    rollback_parser = subparsers.add_parser('rollback', help='Rollback optimizations')
    rollback_parser.add_argument('--service', help='Service to rollback (default: all)')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # Initialize performance manager
    manager = PerformanceManager()
    
    try:
        if args.command == 'analyze':
            manager.run_comprehensive_performance_analysis(duration=args.duration)
        
        elif args.command == 'optimize':
            if args.service:
                manager.optimize_specific_service(args.service, args.strategies)
            else:
                manager.implement_automatic_optimizations(risk_level=args.risk_level)
        
        elif args.command == 'monitor':
            manager.start_performance_monitoring(dashboard_port=args.port)
        
        elif args.command == 'benchmark':
            manager.run_performance_benchmarks(iterations=args.iterations)
        
        elif args.command == 'rollback':
            manager.rollback_optimizations(service_name=args.service)
        
    except KeyboardInterrupt:
        print("\n⏹️ Operation cancelled by user")
    except Exception as e:
        print(f"[FAIL] Error: {e}")


if __name__ == "__main__":
    main()
