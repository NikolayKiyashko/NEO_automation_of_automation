#!/usr/bin/env python3
"""
Script to add security middleware to all NEO services
"""

import os
import re

def add_security_middleware_to_service(service_path):
    """Add security middleware to a service"""
    
    main_file = os.path.join(service_path, "main.py")
    if not os.path.exists(main_file):
        print(f"Main file not found: {main_file}")
        return False
    
    with open(main_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if security middleware already exists
    if "security_middleware" in content:
        print(f"Security middleware already exists in {service_path}")
        return True
    
    # Add import
    import_pattern = r"(from fastapi import FastAPI, HTTPException.*?)\n"
    import_replacement = r"\1, Request\nfrom fastapi.responses import JSONResponse\n"
    content = re.sub(import_pattern, import_replacement, content)
    
    # Add security middleware import
    if "from security_middleware import security_middleware" not in content:
        # Find the last import line
        lines = content.split('\n')
        last_import_idx = -1
        for i, line in enumerate(lines):
            if line.strip().startswith('import ') or line.strip().startswith('from '):
                last_import_idx = i
        
        if last_import_idx >= 0:
            lines.insert(last_import_idx + 1, "from security_middleware import security_middleware")
            content = '\n'.join(lines)
    
    # Add security middleware after CORS middleware
    cors_pattern = r"(# CORS middleware.*?allow_headers=\[\"\*\"\],\s*\)\s*)"
    security_middleware_code = """
# Security middleware
@app.middleware("http")
async def security_middleware_handler(request: Request, call_next):
    \"\"\"Security middleware handler\"\"\"
    try:
        # Rate limiting check
        client_ip = security_middleware.get_client_ip(request)
        if not security_middleware.check_rate_limit(client_ip):
            return JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded"},
                headers=security_middleware.create_security_headers()
            )
        
        # Process request
        response = await call_next(request)
        
        # Add security headers
        for header, value in security_middleware.create_security_headers().items():
            response.headers[header] = value
        
        return response
        
    except HTTPException as e:
        return JSONResponse(
            status_code=e.status_code,
            content={"detail": e.detail},
            headers=security_middleware.create_security_headers()
        )
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
            headers=security_middleware.create_security_headers()
        )

"""
    
    content = re.sub(cors_pattern, r"\1" + security_middleware_code, content, flags=re.DOTALL)
    
    # Write back
    with open(main_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"Security middleware added to {service_path}")
    return True

def main():
    """Main function"""
    services = ["neo-generator", "neo-runner", "neo-ci"]
    
    for service in services:
        if os.path.exists(service):
            add_security_middleware_to_service(service)
        else:
            print(f"Service directory not found: {service}")

if __name__ == "__main__":
    main()
