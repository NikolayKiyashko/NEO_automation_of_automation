#!/usr/bin/env python3
"""
Script to disable security middleware in problematic services
"""

import os
import re


def disable_security_middleware(service_path):
    """Disable security middleware in a service"""

    main_file = os.path.join(service_path, "main.py")
    if not os.path.exists(main_file):
        print(f"Main file not found: {main_file}")
        return False

    with open(main_file, "r", encoding="utf-8") as f:
        content = f.read()

    # Comment out security middleware
    security_pattern = r'(# Security middleware.*?@app\.middleware\("http"\).*?async def security_middleware_handler.*?except Exception as e:.*?return JSONResponse\(\s*status_code=500,\s*content=\{"detail": "Internal server error"\},\s*headers=security_middleware\.create_security_headers\(\)\s*\)\s*\))'

    def comment_out(match):
        lines = match.group(1).split("\n")
        commented_lines = []
        for line in lines:
            if line.strip() and not line.strip().startswith("#"):
                commented_lines.append("#" + line)
            else:
                commented_lines.append(line)
        return "\n".join(commented_lines)

    content = re.sub(security_pattern, comment_out, content, flags=re.DOTALL)

    # Write back
    with open(main_file, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Security middleware disabled in {service_path}")
    return True


def main():
    """Main function"""
    services = ["neo-generator", "neo-runner", "neo-ci"]

    for service in services:
        if os.path.exists(service):
            disable_security_middleware(service)
        else:
            print(f"Service directory not found: {service}")


if __name__ == "__main__":
    main()
