#!/usr/bin/env python3
"""
NEO Framework - Test Results Manager
Manages test results and reports organization
"""

import os
import shutil
import json
import glob
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional
import argparse


class TestResultsManager:
    """Manages test results and reports organization"""

    def __init__(self, results_dir: str = "testing_scripts/results"):
        self.results_dir = Path(results_dir)
        self.results_dir.mkdir(parents=True, exist_ok=True)
        
        # Create subdirectories
        self.subdirs = {
            "comprehensive": self.results_dir / "comprehensive",
            "advanced": self.results_dir / "advanced", 
            "quick": self.results_dir / "quick",
            "load": self.results_dir / "load",
            "security": self.results_dir / "security",
            "chaos": self.results_dir / "chaos",
            "performance": self.results_dir / "performance",
            "e2e": self.results_dir / "e2e",
            "monitoring": self.results_dir / "monitoring",
            "enterprise": self.results_dir / "enterprise",
            "reports": self.results_dir / "reports",
            "logs": self.results_dir / "logs"
        }
        
        for subdir in self.subdirs.values():
            subdir.mkdir(exist_ok=True)

    def organize_results(self, source_dir: str = ".") -> Dict[str, int]:
        """Organize test results from source directory"""
        source_path = Path(source_dir)
        organized = {}
        
        # Find all test result files
        patterns = [
            "*test*report*.json",
            "*test*result*.json", 
            "*test*log*.txt",
            "*test*output*.txt",
            "*test*summary*.html",
            "*test*report*.html",
            "*test*coverage*.xml",
            "*test*results*.xml"
        ]
        
        for pattern in patterns:
            files = list(source_path.glob(pattern))
            for file_path in files:
                if file_path.is_file():
                    # Determine category based on filename
                    category = self._categorize_file(file_path.name)
                    
                    # Move file to appropriate subdirectory
                    dest_dir = self.subdirs[category]
                    dest_path = dest_dir / file_path.name
                    
                    # Handle duplicate names
                    counter = 1
                    while dest_path.exists():
                        name_parts = file_path.stem, counter, file_path.suffix
                        dest_path = dest_dir / f"{name_parts[0]}_{name_parts[1]}{name_parts[2]}"
                        counter += 1
                    
                    shutil.move(str(file_path), str(dest_path))
                    
                    if category not in organized:
                        organized[category] = 0
                    organized[category] += 1
        
        return organized

    def _categorize_file(self, filename: str) -> str:
        """Categorize file based on filename"""
        filename_lower = filename.lower()
        
        if "comprehensive" in filename_lower:
            return "comprehensive"
        elif "advanced" in filename_lower:
            return "advanced"
        elif "quick" in filename_lower:
            return "quick"
        elif "load" in filename_lower:
            return "load"
        elif "security" in filename_lower:
            return "security"
        elif "chaos" in filename_lower:
            return "chaos"
        elif "performance" in filename_lower:
            return "performance"
        elif "e2e" in filename_lower or "end_to_end" in filename_lower:
            return "e2e"
        elif "monitoring" in filename_lower:
            return "monitoring"
        elif "enterprise" in filename_lower:
            return "enterprise"
        elif filename_lower.endswith(('.html', '.xml')):
            return "reports"
        elif filename_lower.endswith('.txt'):
            return "logs"
        else:
            return "reports"

    def generate_summary(self) -> Dict[str, Any]:
        """Generate summary of all test results"""
        summary = {
            "total_files": 0,
            "categories": {},
            "latest_results": {},
            "statistics": {}
        }
        
        for category, subdir in self.subdirs.items():
            files = list(subdir.glob("*"))
            file_count = len(files)
            
            if file_count > 0:
                summary["categories"][category] = {
                    "file_count": file_count,
                    "files": [f.name for f in files]
                }
                
                # Find latest file
                latest_file = max(files, key=lambda x: x.stat().st_mtime)
                summary["latest_results"][category] = {
                    "file": latest_file.name,
                    "modified": datetime.fromtimestamp(latest_file.stat().st_mtime).isoformat()
                }
                
                summary["total_files"] += file_count
        
        return summary

    def cleanup_old_results(self, days: int = 30) -> int:
        """Clean up test results older than specified days"""
        cutoff_time = datetime.now().timestamp() - (days * 24 * 60 * 60)
        cleaned_count = 0
        
        for subdir in self.subdirs.values():
            for file_path in subdir.glob("*"):
                if file_path.is_file() and file_path.stat().st_mtime < cutoff_time:
                    file_path.unlink()
                    cleaned_count += 1
        
        return cleaned_count

    def archive_results(self, archive_name: str = None) -> str:
        """Create archive of all test results"""
        if archive_name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            archive_name = f"test_results_archive_{timestamp}"
        
        archive_path = self.results_dir.parent / f"{archive_name}.zip"
        
        import zipfile
        with zipfile.ZipFile(archive_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for subdir in self.subdirs.values():
                for file_path in subdir.rglob("*"):
                    if file_path.is_file():
                        arcname = file_path.relative_to(self.results_dir)
                        zipf.write(file_path, arcname)
        
        return str(archive_path)

    def get_latest_results(self, category: str = None) -> Dict[str, Any]:
        """Get latest test results for category or all categories"""
        if category and category in self.subdirs:
            subdir = self.subdirs[category]
            files = list(subdir.glob("*"))
            if files:
                latest_file = max(files, key=lambda x: x.stat().st_mtime)
                return {
                    "category": category,
                    "file": latest_file.name,
                    "path": str(latest_file),
                    "modified": datetime.fromtimestamp(latest_file.stat().st_mtime).isoformat(),
                    "size": latest_file.stat().st_size
                }
        else:
            results = {}
            for cat, subdir in self.subdirs.items():
                files = list(subdir.glob("*"))
                if files:
                    latest_file = max(files, key=lambda x: x.stat().st_mtime)
                    results[cat] = {
                        "file": latest_file.name,
                        "path": str(latest_file),
                        "modified": datetime.fromtimestamp(latest_file.stat().st_mtime).isoformat(),
                        "size": latest_file.stat().st_size
                    }
            return results
        
        return {}

    def analyze_results(self, category: str = None) -> Dict[str, Any]:
        """Analyze test results and generate insights"""
        analysis = {
            "total_tests": 0,
            "passed_tests": 0,
            "failed_tests": 0,
            "success_rate": 0.0,
            "categories": {}
        }
        
        categories_to_analyze = [category] if category and category in self.subdirs else list(self.subdirs.keys())
        
        for cat in categories_to_analyze:
            subdir = self.subdirs[cat]
            json_files = list(subdir.glob("*.json"))
            
            if json_files:
                cat_analysis = {
                    "files_analyzed": len(json_files),
                    "total_tests": 0,
                    "passed_tests": 0,
                    "failed_tests": 0,
                    "success_rate": 0.0
                }
                
                for json_file in json_files:
                    try:
                        with open(json_file, 'r') as f:
                            data = json.load(f)
                            
                        # Extract test statistics (adjust based on actual format)
                        if isinstance(data, dict):
                            total = data.get('total_tests', 0)
                            passed = data.get('passed_tests', 0)
                            failed = data.get('failed_tests', 0)
                            
                            cat_analysis["total_tests"] += total
                            cat_analysis["passed_tests"] += passed
                            cat_analysis["failed_tests"] += failed
                            
                    except (json.JSONDecodeError, KeyError) as e:
                        print(f"Warning: Could not analyze {json_file}: {e}")
                
                if cat_analysis["total_tests"] > 0:
                    cat_analysis["success_rate"] = (cat_analysis["passed_tests"] / cat_analysis["total_tests"]) * 100
                
                analysis["categories"][cat] = cat_analysis
                analysis["total_tests"] += cat_analysis["total_tests"]
                analysis["passed_tests"] += cat_analysis["passed_tests"]
                analysis["failed_tests"] += cat_analysis["failed_tests"]
        
        if analysis["total_tests"] > 0:
            analysis["success_rate"] = (analysis["passed_tests"] / analysis["total_tests"]) * 100
        
        return analysis

    def generate_report(self, output_file: str = None) -> str:
        """Generate comprehensive test results report"""
        if output_file is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"testing_scripts/results/test_results_summary_{timestamp}.json"
        
        summary = self.generate_summary()
        analysis = self.analyze_results()
        
        report = {
            "generated_at": datetime.now().isoformat(),
            "summary": summary,
            "analysis": analysis,
            "recommendations": self._generate_recommendations(analysis)
        }
        
        with open(output_file, 'w') as f:
            json.dump(report, f, indent=2)
        
        return output_file

    def _generate_recommendations(self, analysis: Dict[str, Any]) -> List[str]:
        """Generate recommendations based on test analysis"""
        recommendations = []
        
        if analysis["success_rate"] < 80:
            recommendations.append("Test success rate is below 80%. Review failed tests and improve test stability.")
        
        if analysis["total_tests"] == 0:
            recommendations.append("No test results found. Run tests to generate results.")
        
        for category, cat_data in analysis["categories"].items():
            if cat_data["success_rate"] < 70:
                recommendations.append(f"Category '{category}' has low success rate ({cat_data['success_rate']:.1f}%). Focus on improving these tests.")
        
        if not recommendations:
            recommendations.append("Test results look good! Continue monitoring and maintaining test quality.")
        
        return recommendations


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="NEO Framework - Test Results Manager",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python test_results_manager.py organize
  python test_results_manager.py summary
  python test_results_manager.py analyze --category comprehensive
  python test_results_manager.py cleanup --days 7
  python test_results_manager.py archive
  python test_results_manager.py report
        """,
    )

    parser.add_argument("command", choices=[
        "organize", "summary", "analyze", "cleanup", "archive", "report"
    ], help="Command to execute")
    
    parser.add_argument("--category", help="Specific category to analyze")
    parser.add_argument("--days", type=int, default=30, help="Days for cleanup (default: 30)")
    parser.add_argument("--output", help="Output file for report")
    parser.add_argument("--source", default=".", help="Source directory for organize (default: current)")

    args = parser.parse_args()

    manager = TestResultsManager()

    try:
        if args.command == "organize":
            print("Organizing test results...")
            organized = manager.organize_results(args.source)
            print(f"Organized {sum(organized.values())} files:")
            for category, count in organized.items():
                print(f"  {category}: {count} files")
        
        elif args.command == "summary":
            print("Generating summary...")
            summary = manager.generate_summary()
            print(f"Total files: {summary['total_files']}")
            print("Categories:")
            for category, data in summary["categories"].items():
                print(f"  {category}: {data['file_count']} files")
        
        elif args.command == "analyze":
            print("Analyzing test results...")
            analysis = manager.analyze_results(args.category)
            print(f"Total tests: {analysis['total_tests']}")
            print(f"Passed: {analysis['passed_tests']}")
            print(f"Failed: {analysis['failed_tests']}")
            print(f"Success rate: {analysis['success_rate']:.1f}%")
            
            if args.category:
                cat_data = analysis["categories"].get(args.category, {})
                print(f"\n{args.category.upper()} Analysis:")
                print(f"  Files analyzed: {cat_data.get('files_analyzed', 0)}")
                print(f"  Success rate: {cat_data.get('success_rate', 0):.1f}%")
        
        elif args.command == "cleanup":
            print(f"Cleaning up results older than {args.days} days...")
            cleaned = manager.cleanup_old_results(args.days)
            print(f"Cleaned up {cleaned} files")
        
        elif args.command == "archive":
            print("Creating archive...")
            archive_path = manager.archive_results()
            print(f"Archive created: {archive_path}")
        
        elif args.command == "report":
            print("Generating comprehensive report...")
            report_path = manager.generate_report(args.output)
            print(f"Report generated: {report_path}")

    except Exception as e:
        print(f"Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
