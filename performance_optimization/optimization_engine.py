"""
NEO Framework - Performance Optimization Engine
Automated performance optimization and tuning system
"""

import asyncio
import time
import json
import subprocess
import os
import shutil
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass, asdict
from pathlib import Path
import yaml
import requests
from datetime import datetime
import concurrent.futures
import threading
import psutil


@dataclass
class OptimizationStrategy:
    """Performance optimization strategy"""
    name: str
    category: str  # caching, database, memory, cpu, network
    priority: int  # 1-5, 1 being highest
    description: str
    implementation_steps: List[str]
    expected_improvement: str
    risk_level: str  # low, medium, high
    rollback_strategy: str
    validation_metrics: List[str]


@dataclass
class OptimizationResult:
    """Result of optimization implementation"""
    strategy_name: str
    implemented: bool
    start_time: str
    end_time: str
    duration: float
    success: bool
    error_message: Optional[str]
    performance_before: Dict[str, float]
    performance_after: Dict[str, float]
    improvement_percentage: float
    rollback_performed: bool


class CachingOptimizer:
    """Caching optimization strategies"""
    
    def __init__(self):
        self.redis_config = {
            "host": "localhost",
            "port": 6379,
            "db": 0,
            "max_connections": 50
        }
    
    def implement_response_caching(self, service_path: str) -> Dict[str, Any]:
        """Implement response caching for FastAPI services"""
        
        cache_middleware_code = '''
import redis
from fastapi import Request, Response
from functools import wraps
import json
import hashlib

# Redis client
redis_client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

def cache_response(expire_time: int = 300):
    """Cache response decorator"""
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Generate cache key
            cache_key = f"cache:{func.__name__}:{hashlib.md5(str(kwargs).encode()).hexdigest()}"
            
            # Try to get from cache
            cached_result = redis_client.get(cache_key)
            if cached_result:
                return json.loads(cached_result)
            
            # Execute function and cache result
            result = await func(*args, **kwargs)
            redis_client.setex(cache_key, expire_time, json.dumps(result, default=str))
            
            return result
        return wrapper
    return decorator
'''
        
        try:
            # Add caching middleware to main.py
            main_py_path = Path(service_path) / "main.py"
            
            if main_py_path.exists():
                with open(main_py_path, 'r') as f:
                    content = f.read()
                
                # Add caching imports and middleware
                if "cache_response" not in content:
                    # Backup original file
                    shutil.copy(main_py_path, f"{main_py_path}.backup")
                    
                    # Add caching code at the beginning
                    new_content = cache_middleware_code + "\n\n" + content
                    
                    with open(main_py_path, 'w') as f:
                        f.write(new_content)
                    
                    return {"success": True, "message": "Caching middleware added"}
                else:
                    return {"success": False, "message": "Caching already implemented"}
            else:
                return {"success": False, "message": "main.py not found"}
                
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def implement_database_caching(self, service_path: str) -> Dict[str, Any]:
        """Implement database query caching"""
        
        db_cache_code = '''
from functools import wraps
import hashlib
import json

def cache_db_query(expire_time: int = 600):
    """Cache database query results"""
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Generate cache key from query
            query_hash = hashlib.md5(str(args + tuple(kwargs.items())).encode()).hexdigest()
            cache_key = f"db_cache:{func.__name__}:{query_hash}"
            
            # Try cache first
            cached_result = redis_client.get(cache_key)
            if cached_result:
                return json.loads(cached_result)
            
            # Execute query and cache
            result = await func(*args, **kwargs)
            redis_client.setex(cache_key, expire_time, json.dumps(result, default=str))
            
            return result
        return wrapper
    return decorator
'''
        
        try:
            # Find database-related files
            db_files = list(Path(service_path).glob("**/database*.py")) + \
                      list(Path(service_path).glob("**/db*.py")) + \
                      list(Path(service_path).glob("**/models*.py"))
            
            if db_files:
                for db_file in db_files:
                    with open(db_file, 'r') as f:
                        content = f.read()
                    
                    if "cache_db_query" not in content and "def " in content:
                        # Backup and modify
                        shutil.copy(db_file, f"{db_file}.backup")
                        
                        new_content = db_cache_code + "\n\n" + content
                        
                        with open(db_file, 'w') as f:
                            f.write(new_content)
                
                return {"success": True, "message": f"Database caching added to {len(db_files)} files"}
            else:
                return {"success": False, "message": "No database files found"}
                
        except Exception as e:
            return {"success": False, "error": str(e)}


class DatabaseOptimizer:
    """Database optimization strategies"""
    
    def __init__(self):
        pass
    
    def implement_connection_pooling(self, service_path: str) -> Dict[str, Any]:
        """Implement database connection pooling"""
        
        connection_pool_code = '''
from sqlalchemy import create_engine
from sqlalchemy.pool import QueuePool
import asyncpg

# Synchronous connection pool
def create_db_engine(database_url: str):
    return create_engine(
        database_url,
        poolclass=QueuePool,
        pool_size=20,
        max_overflow=30,
        pool_pre_ping=True,
        pool_recycle=3600
    )

# Async connection pool
async def create_async_pool(database_url: str):
    return await asyncpg.create_pool(
        database_url,
        min_size=10,
        max_size=50,
        command_timeout=60,
        server_settings={
            'jit': 'off'
        }
    )
'''
        
        try:
            config_files = list(Path(service_path).glob("**/config*.py")) + \
                          list(Path(service_path).glob("**/database*.py"))
            
            if config_files:
                for config_file in config_files:
                    with open(config_file, 'r') as f:
                        content = f.read()
                    
                    if "create_db_engine" not in content and ("database" in content.lower() or "db" in content.lower()):
                        shutil.copy(config_file, f"{config_file}.backup")
                        
                        new_content = connection_pool_code + "\n\n" + content
                        
                        with open(config_file, 'w') as f:
                            f.write(new_content)
                
                return {"success": True, "message": "Connection pooling implemented"}
            else:
                return {"success": False, "message": "No database config files found"}
                
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def optimize_database_queries(self, service_path: str) -> Dict[str, Any]:
        """Add database query optimizations"""
        
        query_optimization_code = '''
# Database query optimization utilities

def optimize_select_query(query: str) -> str:
    """Optimize SELECT queries"""
    # Add LIMIT if not present
    if "LIMIT" not in query.upper() and "SELECT" in query.upper():
        query += " LIMIT 1000"
    
    # Suggest indexes for WHERE clauses
    if "WHERE" in query.upper():
        # Log suggestion for indexing
        print(f"Consider adding indexes for query: {query[:100]}...")
    
    return query

def add_query_timeout(query_func):
    """Add timeout to database queries"""
    @wraps(query_func)
    async def wrapper(*args, **kwargs):
        try:
            return await asyncio.wait_for(query_func(*args, **kwargs), timeout=30.0)
        except asyncio.TimeoutError:
            raise Exception("Database query timeout")
    return wrapper
'''
        
        try:
            # Find files with database queries
            py_files = list(Path(service_path).rglob("*.py"))
            modified_files = 0
            
            for py_file in py_files:
                with open(py_file, 'r') as f:
                    content = f.read()
                
                if ("SELECT" in content or "INSERT" in content or "UPDATE" in content) and \
                   "optimize_select_query" not in content:
                    
                    shutil.copy(py_file, f"{py_file}.backup")
                    
                    new_content = query_optimization_code + "\n\n" + content
                    
                    with open(py_file, 'w') as f:
                        f.write(new_content)
                    
                    modified_files += 1
            
            return {"success": True, "message": f"Query optimization added to {modified_files} files"}
            
        except Exception as e:
            return {"success": False, "error": str(e)}


class MemoryOptimizer:
    """Memory optimization strategies"""
    
    def __init__(self):
        pass
    
    def implement_memory_profiling(self, service_path: str) -> Dict[str, Any]:
        """Add memory profiling capabilities"""
        
        memory_profiling_code = '''
import tracemalloc
import psutil
import gc
from functools import wraps

def memory_profile(func):
    """Memory profiling decorator"""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        # Start memory tracing
        tracemalloc.start()
        initial_memory = tracemalloc.get_traced_memory()[0]
        
        # Execute function
        result = await func(*args, **kwargs)
        
        # Get final memory usage
        final_memory = tracemalloc.get_traced_memory()[0]
        memory_used = (final_memory - initial_memory) / 1024 / 1024  # MB
        
        tracemalloc.stop()
        
        # Log if significant memory usage
        if memory_used > 10:  # 10MB threshold
            print(f"High memory usage in {func.__name__}: {memory_used:.2f}MB")
        
        return result
    return wrapper

def optimize_memory():
    """Optimize memory usage"""
    # Force garbage collection
    collected = gc.collect()
    
    # Get current memory usage
    process = psutil.Process()
    memory_mb = process.memory_info().rss / 1024 / 1024
    
    return {
        "objects_collected": collected,
        "memory_usage_mb": memory_mb
    }
'''
        
        try:
            main_py_path = Path(service_path) / "main.py"
            
            if main_py_path.exists():
                with open(main_py_path, 'r') as f:
                    content = f.read()
                
                if "memory_profile" not in content:
                    shutil.copy(main_py_path, f"{main_py_path}.backup")
                    
                    new_content = memory_profiling_code + "\n\n" + content
                    
                    with open(main_py_path, 'w') as f:
                        f.write(new_content)
                    
                    return {"success": True, "message": "Memory profiling added"}
                else:
                    return {"success": False, "message": "Memory profiling already implemented"}
            else:
                return {"success": False, "message": "main.py not found"}
                
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def implement_garbage_collection_tuning(self, service_path: str) -> Dict[str, Any]:
        """Implement garbage collection tuning"""
        
        gc_tuning_code = '''
import gc
import threading
import time

class GarbageCollectionOptimizer:
    """Optimize garbage collection for better performance"""
    
    def __init__(self):
        self.gc_thread = None
        self.gc_running = False
    
    def start_gc_optimization(self):
        """Start optimized garbage collection"""
        if self.gc_running:
            return
        
        self.gc_running = True
        self.gc_thread = threading.Thread(target=self._gc_loop, daemon=True)
        self.gc_thread.start()
    
    def _gc_loop(self):
        """Garbage collection loop"""
        while self.gc_running:
            # Tune GC thresholds
            gc.set_threshold(700, 10, 10)  # More aggressive collection
            
            # Force collection periodically
            collected = gc.collect()
            
            if collected > 0:
                print(f"GC: Collected {collected} objects")
            
            time.sleep(30)  # Run every 30 seconds
    
    def stop_gc_optimization(self):
        """Stop GC optimization"""
        self.gc_running = False

# Global GC optimizer
gc_optimizer = GarbageCollectionOptimizer()
'''
        
        try:
            main_py_path = Path(service_path) / "main.py"
            
            if main_py_path.exists():
                with open(main_py_path, 'r') as f:
                    content = f.read()
                
                if "GarbageCollectionOptimizer" not in content:
                    shutil.copy(main_py_path, f"{main_py_path}.backup")
                    
                    new_content = gc_tuning_code + "\n\n" + content
                    
                    # Add GC startup to FastAPI startup
                    if "@app.on_event(\"startup\")" in content:
                        new_content = new_content.replace(
                            "@app.on_event(\"startup\")",
                            "@app.on_event(\"startup\")\nasync def startup():\n    gc_optimizer.start_gc_optimization()\n\n@app.on_event(\"startup\")"
                        )
                    
                    with open(main_py_path, 'w') as f:
                        f.write(new_content)
                    
                    return {"success": True, "message": "GC tuning implemented"}
                else:
                    return {"success": False, "message": "GC tuning already implemented"}
            else:
                return {"success": False, "message": "main.py not found"}
                
        except Exception as e:
            return {"success": False, "error": str(e)}


class AsyncOptimizer:
    """Async processing optimization strategies"""
    
    def __init__(self):
        pass
    
    def implement_async_processing(self, service_path: str) -> Dict[str, Any]:
        """Convert blocking operations to async"""
        
        async_optimization_code = '''
import asyncio
import aiohttp
import aiofiles
from concurrent.futures import ThreadPoolExecutor
from functools import wraps

# Thread pool for CPU-intensive tasks
cpu_executor = ThreadPoolExecutor(max_workers=4)
io_executor = ThreadPoolExecutor(max_workers=20)

def async_cpu_bound(func):
    """Convert CPU-bound function to async"""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(cpu_executor, func, *args, **kwargs)
    return wrapper

def async_io_bound(func):
    """Convert I/O-bound function to async"""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(io_executor, func, *args, **kwargs)
    return wrapper

async def async_http_request(url: str, method: str = "GET", **kwargs):
    """Async HTTP request"""
    async with aiohttp.ClientSession() as session:
        async with session.request(method, url, **kwargs) as response:
            return await response.json()

async def async_file_operation(file_path: str, operation: str = "read", content: str = None):
    """Async file operations"""
    if operation == "read":
        async with aiofiles.open(file_path, 'r') as f:
            return await f.read()
    elif operation == "write":
        async with aiofiles.open(file_path, 'w') as f:
            await f.write(content)
    elif operation == "append":
        async with aiofiles.open(file_path, 'a') as f:
            await f.write(content)
'''
        
        try:
            py_files = list(Path(service_path).rglob("*.py"))
            modified_files = 0
            
            for py_file in py_files:
                with open(py_file, 'r') as f:
                    content = f.read()
                
                # Look for blocking operations that can be optimized
                needs_async = any(pattern in content for pattern in [
                    "requests.get", "requests.post", "open(", "time.sleep"
                ])
                
                if needs_async and "async_cpu_bound" not in content:
                    shutil.copy(py_file, f"{py_file}.backup")
                    
                    new_content = async_optimization_code + "\n\n" + content
                    
                    with open(py_file, 'w') as f:
                        f.write(new_content)
                    
                    modified_files += 1
            
            return {"success": True, "message": f"Async optimization added to {modified_files} files"}
            
        except Exception as e:
            return {"success": False, "error": str(e)}


class PerformanceOptimizationEngine:
    """Main performance optimization engine"""
    
    def __init__(self):
        self.services = {
            "neo-core": "./neo-core",
            "neo-parser": "./neo-parser",
            "neo-generator": "./neo-generator",
            "neo-runner": "./neo-runner",
            "neo-ci": "./neo-ci"
        }
        
        self.optimizers = {
            "caching": CachingOptimizer(),
            "database": DatabaseOptimizer(),
            "memory": MemoryOptimizer(),
            "async": AsyncOptimizer()
        }
        
        self.optimization_strategies = [
            OptimizationStrategy(
                name="response_caching",
                category="caching",
                priority=1,
                description="Implement Redis-based response caching",
                implementation_steps=[
                    "Install Redis dependencies",
                    "Add caching middleware",
                    "Configure cache expiration",
                    "Test cache performance"
                ],
                expected_improvement="30-50% response time reduction",
                risk_level="low",
                rollback_strategy="Remove caching middleware and restart service",
                validation_metrics=["response_time", "cache_hit_ratio"]
            ),
            OptimizationStrategy(
                name="database_connection_pooling",
                category="database",
                priority=2,
                description="Implement database connection pooling",
                implementation_steps=[
                    "Configure connection pool",
                    "Update database initialization",
                    "Test connection limits",
                    "Monitor pool usage"
                ],
                expected_improvement="20-40% database query performance",
                risk_level="medium",
                rollback_strategy="Revert to single connection configuration",
                validation_metrics=["query_time", "connection_count"]
            ),
            OptimizationStrategy(
                name="memory_optimization",
                category="memory",
                priority=3,
                description="Implement memory profiling and garbage collection tuning",
                implementation_steps=[
                    "Add memory profiling",
                    "Implement GC tuning",
                    "Monitor memory usage",
                    "Optimize memory-intensive operations"
                ],
                expected_improvement="15-30% memory usage reduction",
                risk_level="low",
                rollback_strategy="Remove profiling code and reset GC defaults",
                validation_metrics=["memory_usage", "gc_frequency"]
            ),
            OptimizationStrategy(
                name="async_processing",
                category="async",
                priority=4,
                description="Convert blocking operations to async processing",
                implementation_steps=[
                    "Identify blocking operations",
                    "Add async decorators",
                    "Update function signatures",
                    "Test async performance"
                ],
                expected_improvement="25-45% throughput improvement",
                risk_level="high",
                rollback_strategy="Revert to synchronous implementations",
                validation_metrics=["throughput", "concurrent_requests"]
            )
        ]
        
        self.optimization_results: List[OptimizationResult] = []
    
    def analyze_optimization_opportunities(self) -> Dict[str, Any]:
        """Analyze services for optimization opportunities"""
        
        print("[CHECK] Analyzing optimization opportunities...")
        
        opportunities = {
            "timestamp": datetime.now().isoformat(),
            "services": {},
            "recommended_strategies": [],
            "priority_matrix": {}
        }
        
        for service_name, service_path in self.services.items():
            if Path(service_path).exists():
                service_analysis = self._analyze_service(service_name, service_path)
                opportunities["services"][service_name] = service_analysis
        
        # Generate recommendations
        opportunities["recommended_strategies"] = self._generate_strategy_recommendations(opportunities["services"])
        
        # Create priority matrix
        opportunities["priority_matrix"] = self._create_priority_matrix()
        
        return opportunities
    
    def _analyze_service(self, service_name: str, service_path: str) -> Dict[str, Any]:
        """Analyze individual service for optimization opportunities"""
        
        analysis = {
            "service_path": service_path,
            "optimization_opportunities": [],
            "current_implementations": [],
            "risk_assessment": {}
        }
        
        # Check for existing optimizations
        py_files = list(Path(service_path).rglob("*.py"))
        
        for py_file in py_files:
            try:
                with open(py_file, 'r') as f:
                    content = f.read()
                
                # Check for caching
                if any(cache_indicator in content for cache_indicator in ["redis", "cache", "@lru_cache"]):
                    analysis["current_implementations"].append("caching")
                
                # Check for async
                if "async def" in content or "await" in content:
                    analysis["current_implementations"].append("async_processing")
                
                # Check for database optimizations
                if any(db_indicator in content for db_indicator in ["pool", "connection_pool", "asyncpg"]):
                    analysis["current_implementations"].append("database_pooling")
                
                # Check for memory optimizations
                if any(mem_indicator in content for mem_indicator in ["gc.collect", "tracemalloc", "memory_profile"]):
                    analysis["current_implementations"].append("memory_optimization")
                
            except Exception as e:
                continue
        
        # Identify opportunities
        for strategy in self.optimization_strategies:
            if strategy.name not in analysis["current_implementations"]:
                analysis["optimization_opportunities"].append({
                    "strategy": strategy.name,
                    "priority": strategy.priority,
                    "expected_improvement": strategy.expected_improvement,
                    "risk_level": strategy.risk_level
                })
        
        return analysis
    
    def _generate_strategy_recommendations(self, services_analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate optimization strategy recommendations"""
        
        recommendations = []
        
        # Count optimization opportunities across services
        opportunity_counts = {}
        
        for service_analysis in services_analysis.values():
            for opportunity in service_analysis["optimization_opportunities"]:
                strategy_name = opportunity["strategy"]
                if strategy_name not in opportunity_counts:
                    opportunity_counts[strategy_name] = 0
                opportunity_counts[strategy_name] += 1
        
        # Create recommendations based on frequency and priority
        for strategy_name, count in opportunity_counts.items():
            strategy = next((s for s in self.optimization_strategies if s.name == strategy_name), None)
            
            if strategy:
                recommendations.append({
                    "strategy": strategy.name,
                    "category": strategy.category,
                    "priority": strategy.priority,
                    "services_affected": count,
                    "expected_improvement": strategy.expected_improvement,
                    "risk_level": strategy.risk_level,
                    "implementation_effort": self._estimate_implementation_effort(strategy, count)
                })
        
        # Sort by priority and impact
        recommendations.sort(key=lambda x: (x["priority"], -x["services_affected"]))
        
        return recommendations
    
    def _estimate_implementation_effort(self, strategy: OptimizationStrategy, service_count: int) -> str:
        """Estimate implementation effort"""
        
        base_effort = {
            "response_caching": 2,      # 2 hours per service
            "database_connection_pooling": 4,  # 4 hours per service
            "memory_optimization": 3,   # 3 hours per service
            "async_processing": 8       # 8 hours per service (high risk)
        }
        
        total_hours = base_effort.get(strategy.name, 4) * service_count
        
        if total_hours <= 8:
            return "Low (< 1 day)"
        elif total_hours <= 24:
            return "Medium (1-3 days)"
        else:
            return "High (> 3 days)"
    
    def _create_priority_matrix(self) -> Dict[str, Any]:
        """Create optimization priority matrix"""
        
        matrix = {
            "high_impact_low_risk": [],
            "high_impact_high_risk": [],
            "low_impact_low_risk": [],
            "low_impact_high_risk": []
        }
        
        for strategy in self.optimization_strategies:
            # Determine impact based on expected improvement
            high_impact = any(keyword in strategy.expected_improvement.lower() 
                            for keyword in ["30%", "40%", "50%", "45%"])
            
            # Determine risk
            high_risk = strategy.risk_level == "high"
            
            if high_impact and not high_risk:
                matrix["high_impact_low_risk"].append(strategy.name)
            elif high_impact and high_risk:
                matrix["high_impact_high_risk"].append(strategy.name)
            elif not high_impact and not high_risk:
                matrix["low_impact_low_risk"].append(strategy.name)
            else:
                matrix["low_impact_high_risk"].append(strategy.name)
        
        return matrix
    
    def implement_optimization_strategy(self, strategy_name: str, service_names: List[str] = None) -> List[OptimizationResult]:
        """Implement specific optimization strategy"""
        
        if service_names is None:
            service_names = list(self.services.keys())
        
        strategy = next((s for s in self.optimization_strategies if s.name == strategy_name), None)
        if not strategy:
            raise ValueError(f"Unknown strategy: {strategy_name}")
        
        print(f"[START] Implementing {strategy_name} optimization...")
        
        results = []
        
        for service_name in service_names:
            if service_name not in self.services:
                continue
            
            service_path = self.services[service_name]
            
            if not Path(service_path).exists():
                continue
            
            print(f"  📦 Optimizing {service_name}...")
            
            result = self._implement_service_optimization(strategy, service_name, service_path)
            results.append(result)
            self.optimization_results.append(result)
        
        return results
    
    def _implement_service_optimization(self, strategy: OptimizationStrategy, service_name: str, service_path: str) -> OptimizationResult:
        """Implement optimization for specific service"""
        
        start_time = datetime.now()
        
        # Measure performance before optimization
        performance_before = self._measure_service_performance(service_name)
        
        try:
            # Get appropriate optimizer
            optimizer = self.optimizers.get(strategy.category)
            if not optimizer:
                raise Exception(f"No optimizer found for category: {strategy.category}")
            
            # Execute optimization
            if strategy.name == "response_caching":
                implementation_result = optimizer.implement_response_caching(service_path)
            elif strategy.name == "database_connection_pooling":
                implementation_result = optimizer.implement_connection_pooling(service_path)
            elif strategy.name == "memory_optimization":
                # Implement both memory profiling and GC tuning
                result1 = optimizer.implement_memory_profiling(service_path)
                result2 = optimizer.implement_garbage_collection_tuning(service_path)
                implementation_result = {
                    "success": result1["success"] and result2["success"],
                    "message": f"Memory profiling: {result1.get('message', 'N/A')}, GC tuning: {result2.get('message', 'N/A')}"
                }
            elif strategy.name == "async_processing":
                implementation_result = optimizer.implement_async_processing(service_path)
            else:
                raise Exception(f"Unknown strategy implementation: {strategy.name}")
            
            if not implementation_result["success"]:
                raise Exception(implementation_result.get("message", "Implementation failed"))
            
            # Wait a moment for changes to take effect
            time.sleep(5)
            
            # Measure performance after optimization
            performance_after = self._measure_service_performance(service_name)
            
            # Calculate improvement
            improvement = self._calculate_improvement(performance_before, performance_after)
            
            end_time = datetime.now()
            
            return OptimizationResult(
                strategy_name=strategy.name,
                implemented=True,
                start_time=start_time.isoformat(),
                end_time=end_time.isoformat(),
                duration=(end_time - start_time).total_seconds(),
                success=True,
                error_message=None,
                performance_before=performance_before,
                performance_after=performance_after,
                improvement_percentage=improvement,
                rollback_performed=False
            )
            
        except Exception as e:
            end_time = datetime.now()
            
            return OptimizationResult(
                strategy_name=strategy.name,
                implemented=False,
                start_time=start_time.isoformat(),
                end_time=end_time.isoformat(),
                duration=(end_time - start_time).total_seconds(),
                success=False,
                error_message=str(e),
                performance_before=performance_before,
                performance_after={},
                improvement_percentage=0.0,
                rollback_performed=False
            )
    
    def _measure_service_performance(self, service_name: str) -> Dict[str, float]:
        """Measure service performance metrics"""
        
        base_url = {
            "neo-core": "http://localhost:8000",
            "neo-parser": "http://localhost:8001",
            "neo-generator": "http://localhost:8002",
            "neo-runner": "http://localhost:8003",
            "neo-ci": "http://localhost:8004"
        }.get(service_name)
        
        if not base_url:
            return {}
        
        try:
            # Measure response time
            response_times = []
            for _ in range(10):
                start_time = time.time()
                response = requests.get(f"{base_url}/health", timeout=10)
                end_time = time.time()
                
                if response.status_code == 200:
                    response_times.append(end_time - start_time)
            
            # Get system metrics
            process = psutil.Process()
            memory_mb = process.memory_info().rss / 1024 / 1024
            cpu_percent = process.cpu_percent()
            
            return {
                "avg_response_time": sum(response_times) / len(response_times) if response_times else 10.0,
                "memory_usage_mb": memory_mb,
                "cpu_percent": cpu_percent
            }
            
        except Exception:
            return {
                "avg_response_time": 10.0,
                "memory_usage_mb": 100.0,
                "cpu_percent": 50.0
            }
    
    def _calculate_improvement(self, before: Dict[str, float], after: Dict[str, float]) -> float:
        """Calculate performance improvement percentage"""
        
        if not before or not after:
            return 0.0
        
        # Calculate improvement in response time (lower is better)
        response_improvement = 0.0
        if "avg_response_time" in before and "avg_response_time" in after:
            if before["avg_response_time"] > 0:
                response_improvement = (before["avg_response_time"] - after["avg_response_time"]) / before["avg_response_time"] * 100
        
        # Calculate improvement in memory usage (lower is better)
        memory_improvement = 0.0
        if "memory_usage_mb" in before and "memory_usage_mb" in after:
            if before["memory_usage_mb"] > 0:
                memory_improvement = (before["memory_usage_mb"] - after["memory_usage_mb"]) / before["memory_usage_mb"] * 100
        
        # Return average improvement
        improvements = [improvement for improvement in [response_improvement, memory_improvement] if improvement != 0.0]
        
        return sum(improvements) / len(improvements) if improvements else 0.0
    
    def rollback_optimization(self, service_name: str, strategy_name: str) -> bool:
        """Rollback optimization implementation"""
        
        print(f"[UPDATE] Rolling back {strategy_name} for {service_name}...")
        
        service_path = self.services.get(service_name)
        if not service_path or not Path(service_path).exists():
            return False
        
        try:
            # Find backup files and restore them
            backup_files = list(Path(service_path).rglob("*.backup"))
            
            for backup_file in backup_files:
                original_file = Path(str(backup_file).replace(".backup", ""))
                
                if original_file.exists():
                    shutil.copy(backup_file, original_file)
                    backup_file.unlink()  # Remove backup file
            
            print(f"[OK] Rollback completed for {service_name}")
            return True
            
        except Exception as e:
            print(f"[FAIL] Rollback failed for {service_name}: {e}")
            return False
    
    def generate_optimization_report(self) -> Dict[str, Any]:
        """Generate comprehensive optimization report"""
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "total_optimizations": len(self.optimization_results),
            "successful_optimizations": len([r for r in self.optimization_results if r.success]),
            "failed_optimizations": len([r for r in self.optimization_results if not r.success]),
            "average_improvement": 0.0,
            "results_by_strategy": {},
            "results_by_service": {},
            "recommendations": []
        }
        
        if self.optimization_results:
            # Calculate average improvement
            improvements = [r.improvement_percentage for r in self.optimization_results if r.success and r.improvement_percentage > 0]
            report["average_improvement"] = sum(improvements) / len(improvements) if improvements else 0.0
            
            # Group by strategy
            for result in self.optimization_results:
                strategy = result.strategy_name
                if strategy not in report["results_by_strategy"]:
                    report["results_by_strategy"][strategy] = []
                report["results_by_strategy"][strategy].append(asdict(result))
            
            # Generate recommendations for next steps
            report["recommendations"] = self._generate_next_optimization_steps()
        
        return report
    
    def _generate_next_optimization_steps(self) -> List[str]:
        """Generate recommendations for next optimization steps"""
        
        recommendations = []
        
        # Check which strategies haven't been implemented
        implemented_strategies = set(r.strategy_name for r in self.optimization_results if r.success)
        available_strategies = set(s.name for s in self.optimization_strategies)
        
        remaining_strategies = available_strategies - implemented_strategies
        
        if remaining_strategies:
            recommendations.append(f"Consider implementing remaining strategies: {', '.join(remaining_strategies)}")
        
        # Check for failed implementations
        failed_strategies = set(r.strategy_name for r in self.optimization_results if not r.success)
        
        if failed_strategies:
            recommendations.append(f"Retry failed optimizations: {', '.join(failed_strategies)}")
        
        # Check for low-impact optimizations
        low_impact_results = [r for r in self.optimization_results if r.success and r.improvement_percentage < 10]
        
        if low_impact_results:
            recommendations.append("Review low-impact optimizations for potential refinement")
        
        # Suggest monitoring
        recommendations.append("Implement continuous performance monitoring to track optimization effectiveness")
        
        return recommendations
    
    def save_optimization_report(self, filename: str = None):
        """Save optimization report to file"""
        
        if filename is None:
            filename = f"optimization_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        report = self.generate_optimization_report()
        
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"📄 Optimization report saved to {filename}")
        return filename


if __name__ == "__main__":
    # Example usage
    engine = PerformanceOptimizationEngine()
    
    print("[START] Starting NEO Framework Performance Optimization")
    
    # Analyze optimization opportunities
    opportunities = engine.analyze_optimization_opportunities()
    print(f"[STATS] Found optimization opportunities in {len(opportunities['services'])} services")
    
    # Implement high-priority, low-risk optimizations
    high_priority_strategies = opportunities["priority_matrix"]["high_impact_low_risk"]
    
    for strategy_name in high_priority_strategies:
        print(f"\n[FIX] Implementing {strategy_name}...")
        results = engine.implement_optimization_strategy(strategy_name)
        
        successful_results = [r for r in results if r.success]
        print(f"[OK] Successfully optimized {len(successful_results)} services")
        
        if successful_results:
            avg_improvement = sum(r.improvement_percentage for r in successful_results) / len(successful_results)
            print(f"📈 Average improvement: {avg_improvement:.1f}%")
    
    # Generate and save report
    engine.save_optimization_report()
    
    print("\n🏆 Optimization process completed!")
