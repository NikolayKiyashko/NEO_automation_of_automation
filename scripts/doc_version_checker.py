#!/usr/bin/env python3
"""
Documentation Version Control Checker
Validates documentation versions and tracks changes
"""

import os
import re
import yaml
import git
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Any

class DocVersionChecker:
    def __init__(self, repo_path: str = "."):
        """Initialize the documentation version checker"""
        self.repo_path = Path(repo_path)
        self.docs_path = self.repo_path / "docs"
        
        try:
            self.repo = git.Repo(repo_path)
        except git.InvalidGitRepositoryError:
            print(f"Error: {repo_path} is not a valid Git repository")
            sys.exit(1)
    
    def check_version_headers(self) -> List[str]:
        """Check if all docs have version headers"""
        missing_headers = []
        
        if not self.docs_path.exists():
            print(f"Warning: {self.docs_path} does not exist")
            return missing_headers
        
        for doc_file in self.docs_path.rglob("*.md"):
            try:
                content = doc_file.read_text(encoding='utf-8')
                
                # Check if file has YAML front matter
                if not content.startswith("---"):
                    missing_headers.append(str(doc_file.relative_to(self.repo_path)))
                    continue
                
                # Extract YAML header
                yaml_end = content.find("---", 3)
                if yaml_end == -1:
                    missing_headers.append(str(doc_file.relative_to(self.repo_path)))
                    continue
                
                yaml_content = content[3:yaml_end].strip()
                
                # Try to parse YAML
                try:
                    metadata = yaml.safe_load(yaml_content)
                    if not metadata or 'version' not in metadata:
                        missing_headers.append(str(doc_file.relative_to(self.repo_path)))
                except yaml.YAMLError:
                    missing_headers.append(str(doc_file.relative_to(self.repo_path)))
                    
            except Exception as e:
                print(f"Error reading {doc_file}: {e}")
                missing_headers.append(str(doc_file.relative_to(self.repo_path)))
                
        return missing_headers
    
    def validate_version_format(self, version: str) -> bool:
        """Validate semantic versioning format"""
        pattern = r'^\d+\.\d+\.\d+$'
        return bool(re.match(pattern, version))
    
    def get_commit_info(self, commit_hash: str) -> Optional[Dict[str, Any]]:
        """Get commit information"""
        try:
            commit = self.repo.commit(commit_hash)
            return {
                "hash": commit.hexsha[:8],
                "message": commit.message.strip().split('\n')[0],
                "date": commit.committed_datetime.strftime("%Y-%m-%d"),
                "author": commit.author.name,
                "email": commit.author.email
            }
        except Exception:
            return None
    
    def check_outdated_docs(self, days_threshold: int = 30) -> List[Dict[str, Any]]:
        """Find documentation that may be outdated"""
        outdated = []
        cutoff_date = datetime.now() - timedelta(days=days_threshold)
        
        if not self.docs_path.exists():
            return outdated
        
        for doc_file in self.docs_path.rglob("*.md"):
            try:
                content = doc_file.read_text(encoding='utf-8')
                
                if not content.startswith("---"):
                    continue
                
                # Extract YAML header
                yaml_end = content.find("---", 3)
                if yaml_end == -1:
                    continue
                
                yaml_content = content[3:yaml_end].strip()
                
                try:
                    metadata = yaml.safe_load(yaml_content)
                    if not metadata:
                        continue
                    
                    # Check last_updated or commit date
                    last_updated = None
                    commit_hash = metadata.get('commit_hash')
                    
                    if 'last_updated' in metadata:
                        try:
                            last_updated = datetime.strptime(metadata['last_updated'], "%Y-%m-%d")
                        except ValueError:
                            pass
                    
                    if not last_updated and commit_hash:
                        commit_info = self.get_commit_info(commit_hash)
                        if commit_info:
                            last_updated = datetime.strptime(commit_info['date'], "%Y-%m-%d")
                    
                    if last_updated and last_updated < cutoff_date:
                        outdated.append({
                            "file": str(doc_file.relative_to(self.repo_path)),
                            "days_old": (datetime.now() - last_updated).days,
                            "last_updated": last_updated.strftime("%Y-%m-%d"),
                            "version": metadata.get('version', 'unknown'),
                            "commit_hash": commit_hash
                        })
                        
                except yaml.YAMLError:
                    continue
                    
            except Exception as e:
                print(f"Error processing {doc_file}: {e}")
                continue
                
        return outdated
    
    def validate_commit_references(self) -> List[Dict[str, Any]]:
        """Validate that all commit references in docs are valid"""
        invalid_refs = []
        
        if not self.docs_path.exists():
            return invalid_refs
        
        for doc_file in self.docs_path.rglob("*.md"):
            try:
                content = doc_file.read_text(encoding='utf-8')
                
                if not content.startswith("---"):
                    continue
                
                # Extract YAML header
                yaml_end = content.find("---", 3)
                if yaml_end == -1:
                    continue
                
                yaml_content = content[3:yaml_end].strip()
                
                try:
                    metadata = yaml.safe_load(yaml_content)
                    if not metadata:
                        continue
                    
                    commit_hash = metadata.get('commit_hash')
                    if commit_hash:
                        commit_info = self.get_commit_info(commit_hash)
                        if not commit_info:
                            invalid_refs.append({
                                "file": str(doc_file.relative_to(self.repo_path)),
                                "commit_hash": commit_hash,
                                "error": "Invalid commit hash"
                            })
                            
                except yaml.YAMLError:
                    continue
                    
            except Exception as e:
                print(f"Error processing {doc_file}: {e}")
                continue
                
        return invalid_refs
    
    def generate_report(self) -> Dict[str, Any]:
        """Generate comprehensive documentation status report"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "repo_path": str(self.repo_path),
            "missing_headers": self.check_version_headers(),
            "outdated_docs": self.check_outdated_docs(),
            "invalid_commits": self.validate_commit_references(),
            "total_docs": len(list(self.docs_path.rglob("*.md"))) if self.docs_path.exists() else 0
        }
        
        return report
    
    def print_report(self, report: Dict[str, Any]):
        """Print formatted report"""
        print("=" * 60)
        print("DOCUMENTATION VERSION CONTROL REPORT")
        print("=" * 60)
        print(f"Generated: {report['timestamp']}")
        print(f"Repository: {report['repo_path']}")
        print(f"Total documentation files: {report['total_docs']}")
        print()
        
        # Missing headers
        if report['missing_headers']:
            print(f"[ERROR] Missing version headers: {len(report['missing_headers'])}")
            for file in report['missing_headers']:
                print(f"   - {file}")
            print()
        else:
            print("[OK] All documentation files have version headers")
            print()
        
        # Invalid commit references
        if report['invalid_commits']:
            print(f"[ERROR] Invalid commit references: {len(report['invalid_commits'])}")
            for item in report['invalid_commits']:
                print(f"   - {item['file']}: {item['commit_hash']} ({item['error']})")
            print()
        else:
            print("[OK] All commit references are valid")
            print()
        
        # Outdated documentation
        if report['outdated_docs']:
            print(f"[WARNING] Potentially outdated documentation: {len(report['outdated_docs'])}")
            for doc in report['outdated_docs']:
                print(f"   - {doc['file']} (v{doc['version']}, {doc['days_old']} days old)")
            print()
        else:
            print("[OK] All documentation appears current")
            print()
        
        # Summary
        total_issues = (len(report['missing_headers']) + 
                       len(report['invalid_commits']) + 
                       len(report['outdated_docs']))
        
        if total_issues == 0:
            print("[SUCCESS] Documentation is in excellent condition!")
        else:
            print(f"[INFO] Total issues found: {total_issues}")
            print("   Consider updating documentation to maintain quality standards.")


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Check documentation version control")
    parser.add_argument("--repo-path", default=".", help="Path to Git repository")
    parser.add_argument("--days-threshold", type=int, default=30, 
                       help="Days threshold for outdated docs")
    parser.add_argument("--output", help="Output report to file")
    parser.add_argument("--quiet", action="store_true", help="Quiet mode (no console output)")
    
    args = parser.parse_args()
    
    checker = DocVersionChecker(args.repo_path)
    report = checker.generate_report()
    
    if not args.quiet:
        checker.print_report(report)
    
    if args.output:
        import json
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        print(f"Report saved to {args.output}")
    
    # Exit with error code if issues found
    total_issues = (len(report['missing_headers']) + 
                   len(report['invalid_commits']) + 
                   len(report['outdated_docs']))
    
    if total_issues > 0:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()
