#!/usr/bin/env python3
"""
NEO Framework - Chaos Engineering CLI
Command-line interface for chaos experiments
"""

import argparse
import json
import sys
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime

from chaos_manager import ChaosManager, ChaosType, ExperimentStatus


class ChaosCLI:
    """Command-line interface for chaos engineering"""
    
    def __init__(self):
        self.chaos_manager = ChaosManager()
    
    def list_experiments(self, args):
        """List available experiments"""
        experiments = self.chaos_manager.list_experiments()
        
        if not experiments:
            print("No experiments available")
            return
        
        print(f"\n{'='*60}")
        print("AVAILABLE CHAOS EXPERIMENTS")
        print(f"{'='*60}")
        
        for exp in experiments:
            status_icon = "[PASS]" if exp['status'] == ExperimentStatus.COMPLETED.value else "[RUN]" if exp['status'] == ExperimentStatus.RUNNING.value else "[PEND]"
            print(f"\n{status_icon} {exp['name']}")
            print(f"   ID: {exp['id']}")
            print(f"   Type: {exp['chaos_type']}")
            print(f"   Duration: {exp['duration']}s")
            print(f"   Intensity: {exp['intensity']:.1f}")
            print(f"   Target Services: {', '.join(exp['target_services'])}")
            print(f"   Description: {exp['description']}")
    
    def run_experiment(self, args):
        """Run a chaos experiment"""
        experiment_id = args.experiment_id
        dry_run = args.dry_run
        
        try:
            print(f"\n{'='*60}")
            print(f"RUNNING CHAOS EXPERIMENT: {experiment_id}")
            print(f"{'='*60}")
            
            if dry_run:
                print("[DRY] DRY RUN MODE - No actual chaos will be applied")
            
            result = self.chaos_manager.run_experiment(experiment_id, dry_run=dry_run)
            
            print(f"\n[STATS] EXPERIMENT RESULTS:")
            print(f"   Status: {result.status.value}")
            print(f"   Success: {'[PASS]' if result.success else '[FAIL]'}")
            print(f"   Duration: {result.duration:.1f}s")
            print(f"   Recovery Time: {result.recovery_time:.1f}s")
            
            if result.errors:
                print(f"\n[ERROR] ERRORS:")
                for error in result.errors:
                    print(f"   - {error}")
            
            if result.impact_assessment:
                print(f"\n[IMPACT] IMPACT ASSESSMENT:")
                for key, value in result.impact_assessment.items():
                    print(f"   {key}: {value}")
            
            if result.recommendations:
                print(f"\n[TIP] RECOMMENDATIONS:")
                for rec in result.recommendations:
                    print(f"   - {rec}")
            
            # Save result to file
            if args.save:
                filename = f"chaos_result_{experiment_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                with open(filename, 'w') as f:
                    json.dump(result.__dict__, f, indent=2, default=str)
                print(f"\n[SAVE] Result saved to: {filename}")
        
        except Exception as e:
            print(f"[ERROR] Error running experiment: {e}")
            sys.exit(1)
    
    def show_results(self, args):
        """Show experiment results"""
        experiment_id = args.experiment_id
        results = self.chaos_manager.get_experiment_results(experiment_id)
        
        if not results:
            print("No results found")
            return
        
        print(f"\n{'='*60}")
        print("CHAOS EXPERIMENT RESULTS")
        print(f"{'='*60}")
        
        for result in results:
            print(f"\n[EXP] Experiment: {result['experiment_id']}")
            print(f"   Start Time: {result['start_time']}")
            print(f"   End Time: {result['end_time']}")
            print(f"   Duration: {result['duration']:.1f}s")
            print(f"   Status: {result['status']}")
            print(f"   Success: {'[PASS]' if result['success'] else '[FAIL]'}")
            print(f"   Recovery Time: {result['recovery_time']:.1f}s")
            
            if result['errors']:
                print(f"   Errors: {', '.join(result['errors'])}")
    
    def generate_report(self, args):
        """Generate chaos engineering report"""
        report = self.chaos_manager.generate_chaos_report()
        
        print(f"\n{'='*60}")
        print("CHAOS ENGINEERING REPORT")
        print(f"{'='*60}")
        
        print(f"\n[STATS] SUMMARY:")
        print(f"   Total Experiments: {report['total_experiments']}")
        print(f"   Successful: {report['successful_experiments']}")
        print(f"   Success Rate: {report['success_rate']:.1%}")
        
        if report['experiments_by_type']:
            print(f"\n📈 BY EXPERIMENT TYPE:")
            for exp_type, stats in report['experiments_by_type'].items():
                success_rate = stats['successful'] / stats['total'] if stats['total'] > 0 else 0
                print(f"   {exp_type}: {stats['successful']}/{stats['total']} ({success_rate:.1%})")
        
        if report['recommendations']:
            print(f"\n[TIP] RECOMMENDATIONS:")
            for rec in report['recommendations']:
                print(f"   - {rec}")
        
        # Save report
        if args.save:
            filename = f"chaos_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(filename, 'w') as f:
                json.dump(report, f, indent=2)
            print(f"\n[SAVE] Report saved to: {filename}")
    
    def run_suite(self, args):
        """Run a suite of experiments"""
        suite_name = args.suite_name
        
        # Define experiment suites
        suites = {
            "basic": [
                "service_restart_neo_core",
                "memory_pressure_high"
            ],
            "comprehensive": [
                "service_restart_all",
                "memory_pressure_high",
                "cpu_pressure_spike",
                "network_latency_high"
            ],
            "extreme": [
                "service_restart_all",
                "memory_pressure_high",
                "cpu_pressure_spike",
                "network_latency_high",
                "container_kill_random",
                "cascade_failure_core_down"
            ]
        }
        
        if suite_name not in suites:
            print(f"Unknown suite: {suite_name}")
            print(f"Available suites: {', '.join(suites.keys())}")
            return
        
        experiments = suites[suite_name]
        dry_run = args.dry_run
        
        print(f"\n{'='*60}")
        print(f"RUNNING CHAOS SUITE: {suite_name.upper()}")
        print(f"Experiments: {len(experiments)}")
        print(f"{'='*60}")
        
        if dry_run:
            print("🔍 DRY RUN MODE - No actual chaos will be applied")
        
        results = []
        for i, exp_id in enumerate(experiments, 1):
            print(f"\n[{i}/{len(experiments)}] Running: {exp_id}")
            try:
                result = self.chaos_manager.run_experiment(exp_id, dry_run=dry_run)
                results.append(result)
                print(f"   Result: {'✅' if result.success else '❌'}")
            except Exception as e:
                print(f"   Error: {e}")
        
        # Summary
        successful = len([r for r in results if r.success])
        print(f"\n[STATS] SUITE SUMMARY:")
        print(f"   Total: {len(results)}")
        print(f"   Successful: {successful}")
        print(f"   Success Rate: {successful/len(results):.1%}" if results else "   Success Rate: N/A")
    
    def monitor_system(self, args):
        """Monitor system health"""
        duration = args.duration
        interval = args.interval
        
        print(f"\n{'='*60}")
        print("SYSTEM HEALTH MONITORING")
        print(f"Duration: {duration}s, Interval: {interval}s")
        print(f"{'='*60}")
        
        import time
        start_time = time.time()
        
        try:
            while time.time() - start_time < duration:
                health = self.chaos_manager.system_monitor.get_system_health()
                
                timestamp = datetime.now().strftime("%H:%M:%S")
                healthy = health.get('healthy_services', 0)
                total = health.get('total_services', 0)
                
                print(f"[{timestamp}] Services: {healthy}/{total} healthy")
                
                if 'system_metrics' in health:
                    metrics = health['system_metrics']
                    print(f"           CPU: {metrics.get('cpu_percent', 0):.1f}%, "
                          f"Memory: {metrics.get('memory_percent', 0):.1f}%, "
                          f"Disk: {metrics.get('disk_percent', 0):.1f}%")
                
                time.sleep(interval)
        
        except KeyboardInterrupt:
            print("\n\n[STOP] Monitoring stopped by user")


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="NEO Framework Chaos Engineering CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python chaos_cli.py list
  python chaos_cli.py run service_restart_neo_core --dry-run
  python chaos_cli.py run service_restart_neo_core --save
  python chaos_cli.py results
  python chaos_cli.py report --save
  python chaos_cli.py suite basic --dry-run
  python chaos_cli.py monitor --duration 60 --interval 5
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # List experiments
    list_parser = subparsers.add_parser('list', help='List available experiments')
    
    # Run experiment
    run_parser = subparsers.add_parser('run', help='Run a chaos experiment')
    run_parser.add_argument('experiment_id', help='Experiment ID to run')
    run_parser.add_argument('--dry-run', action='store_true', help='Simulate without actual chaos')
    run_parser.add_argument('--save', action='store_true', help='Save results to file')
    
    # Show results
    results_parser = subparsers.add_parser('results', help='Show experiment results')
    results_parser.add_argument('--experiment-id', help='Filter by experiment ID')
    
    # Generate report
    report_parser = subparsers.add_parser('report', help='Generate chaos engineering report')
    report_parser.add_argument('--save', action='store_true', help='Save report to file')
    
    # Run suite
    suite_parser = subparsers.add_parser('suite', help='Run a suite of experiments')
    suite_parser.add_argument('suite_name', choices=['basic', 'comprehensive', 'extreme'], 
                             help='Suite name to run')
    suite_parser.add_argument('--dry-run', action='store_true', help='Simulate without actual chaos')
    
    # Monitor system
    monitor_parser = subparsers.add_parser('monitor', help='Monitor system health')
    monitor_parser.add_argument('--duration', type=int, default=60, help='Monitoring duration in seconds')
    monitor_parser.add_argument('--interval', type=int, default=5, help='Check interval in seconds')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    cli = ChaosCLI()
    
    try:
        if args.command == 'list':
            cli.list_experiments(args)
        elif args.command == 'run':
            cli.run_experiment(args)
        elif args.command == 'results':
            cli.show_results(args)
        elif args.command == 'report':
            cli.generate_report(args)
        elif args.command == 'suite':
            cli.run_suite(args)
        elif args.command == 'monitor':
            cli.monitor_system(args)
    
    except KeyboardInterrupt:
        print("\n\n[STOP] Operation cancelled by user")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
