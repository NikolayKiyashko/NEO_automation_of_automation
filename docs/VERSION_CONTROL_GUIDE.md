---
version: "1.0.0"
last_updated: "2024-01-15"
commit_hash: "8b7667c"
last_reviewed: "2024-01-15"
reviewer: "developer"
status: "current"
changelog:
  - version: "1.0.0"
    date: "2024-01-15"
    commit: "8b7667c"
    changes: ["Initial documentation version control guide"]
---

# Documentation Version Control Guide

## Overview

This guide establishes version control practices for project documentation to ensure accuracy and traceability.

## Version Control System

### Document Header Template
Each documentation file should include a version control header:

```yaml
---
version: "1.0.0"
last_updated: "2024-01-15"
commit_hash: "8b7667c"
last_reviewed: "2024-01-15"
reviewer: "developer"
status: "current"
changelog:
  - version: "1.0.0"
    date: "2024-01-15"
    commit: "8b7667c"
    changes: ["Initial documentation version", "Added linter integration guide"]
---
```

### Version Numbering
- **Major.Minor.Patch** (Semantic Versioning)
- **Major**: Breaking changes, architecture updates
- **Minor**: New features, significant additions
- **Patch**: Bug fixes, minor updates

## Change Tracking

### Required Information
1. **Commit Hash**: Exact commit reference
2. **Date**: Last update timestamp
3. **Author**: Who made the changes
4. **Reviewer**: Who reviewed the changes
5. **Status**: current | deprecated | archived

### Changelog Format
```yaml
changelog:
  - version: "1.1.0"
    date: "2024-01-20"
    commit: "abc1234"
    author: "developer"
    changes:
      - "Added new API endpoints"
      - "Updated security guidelines"
      - "Fixed configuration examples"
    impact: "minor"
  - version: "1.0.1"
    date: "2024-01-16"
    commit: "def5678"
    author: "developer"
    changes:
      - "Fixed typos in installation guide"
      - "Updated dependency versions"
    impact: "patch"
```

## Automation Tools

### Documentation Checker Script
```python
#!/usr/bin/env python3
"""
Documentation Version Control Checker
Validates documentation versions and tracks changes
"""

import os
import re
import yaml
import git
from datetime import datetime
from pathlib import Path

class DocVersionChecker:
    def __init__(self, repo_path="."):
        self.repo = git.Repo(repo_path)
        self.docs_path = Path("docs")
        
    def check_version_headers(self):
        """Check if all docs have version headers"""
        missing_headers = []
        
        for doc_file in self.docs_path.rglob("*.md"):
            content = doc_file.read_text()
            
            if not content.startswith("---"):
                missing_headers.append(str(doc_file))
                
        return missing_headers
    
    def validate_version_format(self, version):
        """Validate semantic versioning format"""
        pattern = r'^\d+\.\d+\.\d+$'
        return bool(re.match(pattern, version))
    
    def get_commit_info(self, commit_hash):
        """Get commit information"""
        try:
            commit = self.repo.commit(commit_hash)
            return {
                "hash": commit.hexsha[:8],
                "message": commit.message.strip(),
                "date": commit.committed_datetime.strftime("%Y-%m-%d"),
                "author": commit.author.name
            }
        except:
            return None
    
    def check_outdated_docs(self):
        """Find documentation that may be outdated"""
        outdated = []
        
        for doc_file in self.docs_path.rglob("*.md"):
            content = doc_file.read_text()
            
            if "---" in content:
                try:
                    header = content.split("---")[1]
                    metadata = yaml.safe_load(header)
                    
                    if "commit_hash" in metadata:
                        commit_info = self.get_commit_info(metadata["commit_hash"])
                        
                        # Check if commit is more than 30 days old
                        if commit_info:
                            commit_date = datetime.strptime(commit_info["date"], "%Y-%m-%d")
                            days_old = (datetime.now() - commit_date).days
                            
                            if days_old > 30:
                                outdated.append({
                                    "file": str(doc_file),
                                    "days_old": days_old,
                                    "last_commit": metadata["commit_hash"]
                                })
                except:
                    continue
                    
        return outdated
    
    def generate_report(self):
        """Generate comprehensive documentation status report"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "missing_headers": self.check_version_headers(),
            "outdated_docs": self.check_outdated_docs(),
            "total_docs": len(list(self.docs_path.rglob("*.md")))
        }
        
        return report

if __name__ == "__main__":
    checker = DocVersionChecker()
    report = checker.generate_report()
    
    print("=== Documentation Version Control Report ===")
    print(f"Total documentation files: {report['total_docs']}")
    print(f"Missing version headers: {len(report['missing_headers'])}")
    print(f"Potentially outdated docs: {len(report['outdated_docs'])}")
    
    if report['missing_headers']:
        print("\nFiles missing version headers:")
        for file in report['missing_headers']:
            print(f"  - {file}")
    
    if report['outdated_docs']:
        print("\nPotentially outdated documentation:")
        for doc in report['outdated_docs']:
            print(f"  - {doc['file']} ({doc['days_old']} days old)")
```

### Pre-commit Hook
```yaml
# .pre-commit-config.yaml addition
- repo: local
  hooks:
    - id: doc-version-check
      name: Documentation Version Check
      entry: python scripts/doc_version_checker.py
      language: system
      files: ^docs/.*\.md$
      pass_filenames: false
```

## Documentation Standards

### Required Updates
Documentation must be updated when:
1. **New features** are added
2. **API changes** are made
3. **Configuration changes** occur
4. **Dependencies** are updated
5. **Architecture changes** happen

### Update Process
1. **Identify** affected documentation
2. **Update** content with new information
3. **Increment** version number appropriately
4. **Add** changelog entry
5. **Update** commit hash reference
6. **Review** changes before commit

### Quality Gates
- All docs must have version headers
- Commit hashes must be valid
- Changelog must be maintained
- No documentation older than 30 days without review

## Integration with CI/CD

### Automated Checks
```yaml
# .github/workflows/docs-check.yml
name: Documentation Version Control

on:
  push:
    paths:
      - 'docs/**'
      - '*.md'

jobs:
  doc-check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
        with:
          fetch-depth: 0  # Full history for commit validation
      
      - name: Check Documentation Versions
        run: |
          python scripts/doc_version_checker.py
          
      - name: Validate Commit References
        run: |
          python scripts/validate_commit_refs.py
          
      - name: Check for Outdated Docs
        run: |
          python scripts/check_outdated_docs.py
```

## Best Practices

### Version Management
1. **Always** update version when making changes
2. **Use semantic versioning** consistently
3. **Maintain changelog** for all changes
4. **Reference commits** for traceability

### Content Standards
1. **Keep documentation current** with code
2. **Review changes** before committing
3. **Test examples** in documentation
4. **Validate links** and references

### Team Collaboration
1. **Assign reviewers** for documentation changes
2. **Use pull requests** for doc updates
3. **Comment on changes** in reviews
4. **Track documentation debt** in issues

## Tools and Automation

### Recommended Tools
- **Git hooks** for pre-commit validation
- **CI/CD integration** for automated checks
- **Documentation generators** where applicable
- **Link checkers** for external references

### Monitoring
- **Regular audits** of documentation freshness
- **Automated alerts** for outdated content
- **Metrics tracking** for documentation health
- **Team reviews** of documentation standards

## Implementation Timeline

### Phase 1: Foundation (Week 1)
- [ ] Create version control templates
- [ ] Implement basic checker script
- [ ] Add version headers to existing docs

### Phase 2: Automation (Week 2)
- [ ] Set up pre-commit hooks
- [ ] Integrate with CI/CD pipeline
- [ ] Create automated reporting

### Phase 3: Monitoring (Week 3)
- [ ] Implement monitoring dashboards
- [ ] Set up alerting system
- [ ] Train team on new processes

### Phase 4: Optimization (Week 4)
- [ ] Refine automation tools
- [ ] Optimize checking performance
- [ ] Gather feedback and improve
