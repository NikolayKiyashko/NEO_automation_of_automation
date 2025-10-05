#!/usr/bin/env python3
"""
Add version headers to documentation files
"""

import os
import sys
from pathlib import Path
from datetime import datetime
import argparse

def get_current_commit_hash():
    """Get current commit hash"""
    try:
        import git
        repo = git.Repo(".")
        return repo.head.commit.hexsha[:8]
    except:
        return "unknown"

def create_version_header(version="1.0.0", commit_hash=None):
    """Create version header template"""
    if commit_hash is None:
        commit_hash = get_current_commit_hash()
    
    today = datetime.now().strftime("%Y-%m-%d")
    
    header = f"""---
version: "{version}"
last_updated: "{today}"
commit_hash: "{commit_hash}"
last_reviewed: "{today}"
reviewer: "developer"
status: "current"
changelog:
  - version: "{version}"
    date: "{today}"
    commit: "{commit_hash}"
    changes: ["Initial documentation version"]
---

"""
    return header

def add_header_to_file(file_path, version="1.0.0", force=False):
    """Add version header to a documentation file"""
    file_path = Path(file_path)
    
    if not file_path.exists():
        print(f"Error: File {file_path} does not exist")
        return False
    
    try:
        content = file_path.read_text(encoding='utf-8')
        
        # Check if file already has a header
        if content.startswith("---") and not force:
            print(f"Skipping {file_path} - already has version header")
            return True
        
        # Create new header
        header = create_version_header(version)
        
        # If file already has header, replace it
        if content.startswith("---"):
            # Find end of YAML block
            yaml_end = content.find("---", 3)
            if yaml_end != -1:
                # Replace existing header
                new_content = header + content[yaml_end + 3:].lstrip()
            else:
                # Malformed header, replace from start
                new_content = header + content
        else:
            # Add new header
            new_content = header + content
        
        # Write back to file
        file_path.write_text(new_content, encoding='utf-8')
        print(f"Added version header to {file_path}")
        return True
        
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return False

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Add version headers to documentation files")
    parser.add_argument("--version", default="1.0.0", help="Version number to use")
    parser.add_argument("--commit", help="Commit hash (default: current HEAD)")
    parser.add_argument("--file", help="Specific file to process")
    parser.add_argument("--directory", default="docs", help="Directory to process (default: docs)")
    parser.add_argument("--force", action="store_true", help="Force update existing headers")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be done without making changes")
    
    args = parser.parse_args()
    
    if args.file:
        # Process single file
        if args.dry_run:
            print(f"Would add header to {args.file}")
        else:
            add_header_to_file(args.file, args.version, args.force)
    else:
        # Process directory
        docs_path = Path(args.directory)
        if not docs_path.exists():
            print(f"Error: Directory {docs_path} does not exist")
            sys.exit(1)
        
        processed = 0
        skipped = 0
        errors = 0
        
        for md_file in docs_path.rglob("*.md"):
            try:
                content = md_file.read_text(encoding='utf-8')
                
                # Skip if already has header and not forcing
                if content.startswith("---") and not args.force:
                    if not args.dry_run:
                        print(f"Skipping {md_file} - already has version header")
                    skipped += 1
                    continue
                
                if args.dry_run:
                    print(f"Would add header to {md_file}")
                    processed += 1
                else:
                    if add_header_to_file(md_file, args.version, args.force):
                        processed += 1
                    else:
                        errors += 1
                        
            except Exception as e:
                print(f"Error processing {md_file}: {e}")
                errors += 1
        
        print(f"\nSummary:")
        print(f"  Processed: {processed}")
        print(f"  Skipped: {skipped}")
        print(f"  Errors: {errors}")

if __name__ == "__main__":
    main()
