#!/usr/bin/env python3
"""
NEO Framework - Chaos Engineering Integration
Integration with main framework orchestrator
"""

import asyncio
import time
import json
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from pathlib import Path

from chaos_manager import ChaosManager, ChaosType, ExperimentStatus
from chaos_cli import ChaosCLI


class ChaosIntegration:
    """Integration of chaos engineering with NEO Framework"""
    
    def __init__(self, orchestrator=None):
        self.chaos_manager = ChaosManager()
        self.chaos_cli = ChaosCLI()
        self.orchestrator = orchestrator
        self.scheduled_experiments = []
        self.auto_chaos_enabled = False
        self.chaos_schedule = {
            "daily": [],  # Experiments to run daily
            "weekly": [],  # Experiments to run weekly
            "on_demand": []  # Manual experiments
        }
    
    def enable_auto_chaos(self, schedule_config: Dict[str, Any] = None):
        """Enable automatic chaos experiments"""
        if schedule_config is None:
            schedule_config = {
                "daily": ["service_restart_neo_core", "memory_pressure_high"],
                "weekly": ["service_restart_all", "cascade_failure_core_down"],
                "interval_hours": 24
            }
        
        self.chaos_schedule.update(schedule_config)
        self.auto_chaos_enabled = True
        
        print("[CHAOS] Auto-chaos enabled!")
        print(f"   Daily experiments: {self.chaos_schedule['daily']}")
        print(f"   Weekly experiments: {self.chaos_schedule['weekly']}")
    
    def disable_auto_chaos(self):
        """Disable automatic chaos experiments"""
        self.auto_chaos_enabled = False
        print("[STOP] Auto-chaos disabled")
    
    def schedule_experiment(self, experiment_id: str, when: str, dry_run: bool = False):
        """Schedule a chaos experiment"""
        schedule_entry = {
            "experiment_id": experiment_id,
            "scheduled_time": when,
            "dry_run": dry_run,
            "status": "scheduled"
        }
        
        self.scheduled_experiments.append(schedule_entry)
        print(f"📅 Scheduled experiment {experiment_id} for {when}")
    
    def run_scheduled_experiments(self):
        """Run scheduled experiments"""
        if not self.scheduled_experiments:
            return
        
        current_time = datetime.now()
        to_run = []
        
        for entry in self.scheduled_experiments:
            if entry["status"] == "scheduled":
                # Simple time comparison (in production, use proper scheduling)
                to_run.append(entry)
        
        for entry in to_run:
            try:
                print(f"🕐 Running scheduled experiment: {entry['experiment_id']}")
                result = self.chaos_manager.run_experiment(
                    entry["experiment_id"], 
                    dry_run=entry["dry_run"]
                )
                entry["status"] = "completed"
                entry["result"] = result.__dict__
                print(f"   Result: {'[OK]' if result.success else '[FAIL]'}")
            except Exception as e:
                print(f"   Error: {e}")
                entry["status"] = "failed"
                entry["error"] = str(e)
    
    def run_health_check_chaos(self, health_threshold: float = 0.8):
        """Run chaos experiments based on system health"""
        if not self.orchestrator:
            print("[WARN] No orchestrator available for health-based chaos")
            return
        
        # Get current system health
        health = self.orchestrator.check_framework_health()
        health_score = health.performance_score / 100
        
        if health_score < health_threshold:
            print(f"[WARN] System health below threshold ({health_score:.1%} < {health_threshold:.1%})")
            print("🔥 Running recovery-focused chaos experiments...")
            
            # Run gentle experiments to test recovery
            gentle_experiments = [
                "service_restart_neo_core",
                "memory_pressure_high"
            ]
            
            for exp_id in gentle_experiments:
                try:
                    print(f"   Running: {exp_id}")
                    result = self.chaos_manager.run_experiment(exp_id, dry_run=True)
                    print(f"   Result: {'[OK]' if result.success else '[FAIL]'}")
                except Exception as e:
                    print(f"   Error: {e}")
        else:
            print(f"[OK] System health good ({health_score:.1%}) - no chaos needed")
    
    def run_load_based_chaos(self, load_threshold: float = 0.7):
        """Run chaos experiments based on system load"""
        import psutil
        
        cpu_percent = psutil.cpu_percent()
        memory_percent = psutil.virtual_memory().percent
        
        if cpu_percent > load_threshold * 100 or memory_percent > load_threshold * 100:
            print(f"🔥 High system load detected (CPU: {cpu_percent:.1f}%, Memory: {memory_percent:.1f}%)")
            print("   Running stress-testing chaos experiments...")
            
            # Run stress-testing experiments
            stress_experiments = [
                "cpu_pressure_spike",
                "memory_pressure_high"
            ]
            
            for exp_id in stress_experiments:
                try:
                    print(f"   Running: {exp_id}")
                    result = self.chaos_manager.run_experiment(exp_id, dry_run=True)
                    print(f"   Result: {'[OK]' if result.success else '[FAIL]'}")
                except Exception as e:
                    print(f"   Error: {e}")
        else:
            print(f"[OK] System load normal (CPU: {cpu_percent:.1f}%, Memory: {memory_percent:.1f}%)")
    
    def run_continuous_chaos(self, interval_minutes: int = 30):
        """Run continuous chaos experiments"""
        print(f"[UPDATE] Starting continuous chaos mode (interval: {interval_minutes} minutes)")
        
        while True:
            try:
                # Run a random experiment
                experiments = self.chaos_manager.list_experiments()
                if experiments:
                    import random
                    exp = random.choice(experiments)
                    exp_id = exp['id']
                    
                    print(f"\n🎲 Running random experiment: {exp['name']}")
                    result = self.chaos_manager.run_experiment(exp_id, dry_run=True)
                    print(f"   Result: {'[OK]' if result.success else '[FAIL]'}")
                
                # Wait for next interval
                time.sleep(interval_minutes * 60)
                
            except KeyboardInterrupt:
                print("\n⏹️ Continuous chaos stopped by user")
                break
            except Exception as e:
                print(f"[FAIL] Error in continuous chaos: {e}")
                time.sleep(60)  # Wait before retrying
    
    def generate_chaos_dashboard_data(self) -> Dict[str, Any]:
        """Generate data for chaos engineering dashboard"""
        report = self.chaos_manager.generate_chaos_report()
        
        # Add additional dashboard data
        dashboard_data = {
            "timestamp": datetime.now().isoformat(),
            "auto_chaos_enabled": self.auto_chaos_enabled,
            "scheduled_experiments": len(self.scheduled_experiments),
            "running_experiments": len(self.chaos_manager.running_experiments),
            "chaos_report": report,
            "system_health": self.chaos_manager.system_monitor.get_system_health(),
            "experiment_trends": self._calculate_experiment_trends(),
            "recommendations": self._generate_chaos_recommendations()
        }
        
        return dashboard_data
    
    def _calculate_experiment_trends(self) -> Dict[str, Any]:
        """Calculate trends from experiment results"""
        results = self.chaos_manager.get_experiment_results()
        
        if not results:
            return {"trend": "no_data", "confidence": 0}
        
        # Calculate success rate trend over time
        recent_results = results[-10:]  # Last 10 experiments
        success_rate = len([r for r in recent_results if r['success']]) / len(recent_results)
        
        # Determine trend
        if success_rate > 0.8:
            trend = "improving"
        elif success_rate > 0.6:
            trend = "stable"
        else:
            trend = "declining"
        
        return {
            "trend": trend,
            "success_rate": success_rate,
            "confidence": min(1.0, len(recent_results) / 10),
            "total_experiments": len(results)
        }
    
    def _generate_chaos_recommendations(self) -> List[str]:
        """Generate chaos engineering recommendations"""
        recommendations = []
        
        # Analyze recent results
        results = self.chaos_manager.get_experiment_results()
        if not results:
            recommendations.append("Run initial chaos experiments to establish baseline")
            return recommendations
        
        recent_results = results[-5:]
        success_rate = len([r for r in recent_results if r['success']]) / len(recent_results)
        
        if success_rate < 0.6:
            recommendations.append("System resilience needs improvement - focus on fault tolerance")
        elif success_rate < 0.8:
            recommendations.append("System resilience is good but can be improved")
        else:
            recommendations.append("System demonstrates excellent resilience")
        
        # Check for specific issues
        failed_experiments = [r for r in recent_results if not r['success']]
        if failed_experiments:
            recommendations.append(f"Address {len(failed_experiments)} failed experiments")
        
        # Check experiment coverage
        experiment_types = set()
        for result in results:
            exp = self.chaos_manager.experiments.get(result['experiment_id'])
            if exp:
                experiment_types.add(exp.chaos_type.value)
        
        if len(experiment_types) < 3:
            recommendations.append("Increase experiment diversity - test more failure scenarios")
        
        return recommendations
    
    def export_chaos_data(self, filename: str = None) -> str:
        """Export chaos engineering data to file"""
        if filename is None:
            filename = f"chaos_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        data = {
            "export_timestamp": datetime.now().isoformat(),
            "experiments": self.chaos_manager.list_experiments(),
            "results": self.chaos_manager.get_experiment_results(),
            "report": self.chaos_manager.generate_chaos_report(),
            "dashboard_data": self.generate_chaos_dashboard_data(),
            "scheduled_experiments": self.scheduled_experiments,
            "auto_chaos_enabled": self.auto_chaos_enabled
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2, default=str)
        
        print(f"💾 Chaos data exported to: {filename}")
        return filename
    
    def import_chaos_data(self, filename: str):
        """Import chaos engineering data from file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            
            # Import experiments (if any)
            if 'experiments' in data:
                for exp_data in data['experiments']:
                    # Recreate experiment objects
                    pass  # Implementation would go here
            
            print(f"📥 Chaos data imported from: {filename}")
            
        except Exception as e:
            print(f"[FAIL] Error importing chaos data: {e}")


def main():
    """Main function for chaos integration"""
    print("🔥 NEO Framework Chaos Engineering Integration")
    print("=" * 50)
    
    # Initialize chaos integration
    chaos_integration = ChaosIntegration()
    
    # Enable auto-chaos with default schedule
    chaos_integration.enable_auto_chaos()
    
    # Run a sample experiment
    print("\n🧪 Running sample chaos experiment...")
    try:
        result = chaos_integration.chaos_manager.run_experiment(
            "service_restart_neo_core", 
            dry_run=True
        )
        print(f"   Result: {'[OK]' if result.success else '[FAIL]'}")
        print(f"   Duration: {result.duration:.1f}s")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Generate dashboard data
    print("\n[STATS] Generating chaos dashboard data...")
    dashboard_data = chaos_integration.generate_chaos_dashboard_data()
    print(f"   Auto-chaos enabled: {dashboard_data['auto_chaos_enabled']}")
    print(f"   Scheduled experiments: {dashboard_data['scheduled_experiments']}")
    print(f"   Running experiments: {dashboard_data['running_experiments']}")
    
    # Export data
    print("\n💾 Exporting chaos data...")
    filename = chaos_integration.export_chaos_data()
    print(f"   Exported to: {filename}")


if __name__ == "__main__":
    main()
