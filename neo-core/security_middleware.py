"""
Security Middleware for NEO Framework
Advanced security protection including XSS, input validation, and rate limiting
"""

import re
import time
import hashlib
from typing import Dict, Any, Optional
from collections import defaultdict, deque
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
import html
import json

class SecurityMiddleware:
    """Advanced security middleware for NEO Framework"""
    
    def __init__(self):
        # Rate limiting storage
        self.rate_limits = defaultdict(lambda: deque())
        self.rate_limit_window = 60  # seconds
        self.max_requests_per_window = 1000  # More reasonable limit
        
        # XSS patterns
        self.xss_patterns = [
            r'<script[^>]*>.*?</script>',
            r'javascript:',
            r'<img[^>]*onerror[^>]*>',
            r'<svg[^>]*onload[^>]*>',
            r'on\w+\s*=',
            r'<iframe[^>]*>',
            r'<object[^>]*>',
            r'<embed[^>]*>',
            r'<link[^>]*>',
            r'<meta[^>]*>',
            r'<style[^>]*>.*?</style>',
            r'expression\s*\(',
            r'url\s*\(',
            r'@import',
            r'<link[^>]*href[^>]*javascript:',
            r'<a[^>]*href[^>]*javascript:',
            r'<form[^>]*action[^>]*javascript:',
            r'<input[^>]*on\w+[^>]*>',
            r'<select[^>]*on\w+[^>]*>',
            r'<textarea[^>]*on\w+[^>]*>',
            r'<button[^>]*on\w+[^>]*>',
            r'<div[^>]*on\w+[^>]*>',
            r'<span[^>]*on\w+[^>]*>',
            r'<p[^>]*on\w+[^>]*>',
            r'<h[1-6][^>]*on\w+[^>]*>',
            r'<body[^>]*on\w+[^>]*>',
            r'<html[^>]*on\w+[^>]*>',
            r'<head[^>]*on\w+[^>]*>',
            r'<title[^>]*on\w+[^>]*>',
            r'<base[^>]*on\w+[^>]*>',
            r'<area[^>]*on\w+[^>]*>',
            r'<map[^>]*on\w+[^>]*>',
            r'<param[^>]*on\w+[^>]*>',
            r'<applet[^>]*on\w+[^>]*>',
            r'<embed[^>]*on\w+[^>]*>',
            r'<object[^>]*on\w+[^>]*>',
            r'<iframe[^>]*on\w+[^>]*>',
            r'<frame[^>]*on\w+[^>]*>',
            r'<frameset[^>]*on\w+[^>]*>',
            r'<noframes[^>]*on\w+[^>]*>',
            r'<noscript[^>]*on\w+[^>]*>',
            r'<script[^>]*on\w+[^>]*>',
            r'<style[^>]*on\w+[^>]*>',
            r'<link[^>]*on\w+[^>]*>',
            r'<meta[^>]*on\w+[^>]*>',
            r'<title[^>]*on\w+[^>]*>',
            r'<base[^>]*on\w+[^>]*>',
            r'<area[^>]*on\w+[^>]*>',
            r'<map[^>]*on\w+[^>]*>',
            r'<param[^>]*on\w+[^>]*>',
            r'<applet[^>]*on\w+[^>]*>',
            r'<embed[^>]*on\w+[^>]*>',
            r'<object[^>]*on\w+[^>]*>',
            r'<iframe[^>]*on\w+[^>]*>',
            r'<frame[^>]*on\w+[^>]*>',
            r'<frameset[^>]*on\w+[^>]*>',
            r'<noframes[^>]*on\w+[^>]*>',
            r'<noscript[^>]*on\w+[^>]*>',
        ]
        
        # Compiled regex patterns for performance
        self.compiled_xss_patterns = [re.compile(pattern, re.IGNORECASE | re.DOTALL) for pattern in self.xss_patterns]
        
        # Dangerous file paths
        self.dangerous_paths = [
            '../', '..\\', '/etc/passwd', '/etc/shadow', '/etc/hosts',
            'C:\\Windows\\System32\\drivers\\etc\\hosts',
            'C:\\Windows\\System32\\config\\SAM',
            'file://', 'ftp://', 'gopher://', 'ldap://', 'jar:',
            'php://', 'data:', 'javascript:', 'vbscript:',
            'onload=', 'onerror=', 'onclick=', 'onmouseover=',
            'onfocus=', 'onblur=', 'onchange=', 'onsubmit=',
            'onreset=', 'onselect=', 'onkeydown=', 'onkeyup=',
            'onkeypress=', 'onmousedown=', 'onmouseup=',
            'onmousemove=', 'onmouseout=', 'onmouseover=',
            'onmouseenter=', 'onmouseleave=', 'oncontextmenu=',
            'ondblclick=', 'onwheel=', 'ontouchstart=', 'ontouchend=',
            'ontouchmove=', 'ontouchcancel=', 'ongesturestart=',
            'ongesturechange=', 'ongestureend=', 'onorientationchange=',
            'onresize=', 'onscroll=', 'onunload=', 'onbeforeunload=',
            'onpagehide=', 'onpageshow=', 'onpopstate=', 'onhashchange=',
            'onstorage=', 'onmessage=', 'onerror=', 'onabort=',
            'onloadstart=', 'onloadend=', 'onprogress=', 'onreadystatechange=',
            'ontimeout=', 'onabort=', 'onerror=', 'onload=', 'onloadend=',
            'onloadstart=', 'onprogress=', 'onreadystatechange=', 'ontimeout=',
        ]
        
        # SQL injection patterns
        self.sql_patterns = [
            r"('|(\\')|(;)|(\\;)|(--)|(\\--)|(/\*)|(\\/\*)|(\*/)|(\\\*/))",
            r"(union|select|insert|update|delete|drop|create|alter|exec|execute)",
            r"(or|and)\s+\d+\s*=\s*\d+",
            r"(or|and)\s+'.*'\s*=\s*'.*'",
            r"(or|and)\s+.*\s*like\s+.*",
            r"(or|and)\s+.*\s*in\s*\(",
            r"(or|and)\s+.*\s*between\s+.*\s+and\s+.*",
            r"(or|and)\s+.*\s*exists\s*\(",
            r"(or|and)\s+.*\s*not\s+exists\s*\(",
            r"(or|and)\s+.*\s*is\s+null",
            r"(or|and)\s+.*\s*is\s+not\s+null",
            r"(or|and)\s+.*\s*>\s*\d+",
            r"(or|and)\s+.*\s*<\s*\d+",
            r"(or|and)\s+.*\s*>=\s*\d+",
            r"(or|and)\s+.*\s*<=\s*\d+",
            r"(or|and)\s+.*\s*!=\s*\d+",
            r"(or|and)\s+.*\s*<>\s*\d+",
            r"(or|and)\s+.*\s*=\s*\d+",
            r"(or|and)\s+.*\s*like\s+'.*'",
            r"(or|and)\s+.*\s*in\s*\('.*'\)",
            r"(or|and)\s+.*\s*between\s+'.*'\s+and\s+'.*'",
            r"(or|and)\s+.*\s*exists\s*\('.*'\)",
            r"(or|and)\s+.*\s*not\s+exists\s*\('.*'\)",
            r"(or|and)\s+.*\s*is\s+null",
            r"(or|and)\s+.*\s*is\s+not\s+null",
            r"(or|and)\s+.*\s*>\s*'.*'",
            r"(or|and)\s+.*\s*<\s*'.*'",
            r"(or|and)\s+.*\s*>=\s*'.*'",
            r"(or|and)\s+.*\s*<=\s*'.*'",
            r"(or|and)\s+.*\s*!=\s*'.*'",
            r"(or|and)\s+.*\s*<>\s*'.*'",
            r"(or|and)\s+.*\s*=\s*'.*'",
        ]
        
        self.compiled_sql_patterns = [re.compile(pattern, re.IGNORECASE) for pattern in self.sql_patterns]

    def check_rate_limit(self, client_ip: str) -> bool:
        """Check if client has exceeded rate limit"""
        current_time = time.time()
        
        # Clean old requests outside the window
        while self.rate_limits[client_ip] and self.rate_limits[client_ip][0] < current_time - self.rate_limit_window:
            self.rate_limits[client_ip].popleft()
        
        # Check if limit exceeded
        if len(self.rate_limits[client_ip]) >= self.max_requests_per_window:
            return False
        
        # Add current request
        self.rate_limits[client_ip].append(current_time)
        return True

    def sanitize_input(self, input_data: Any) -> Any:
        """Sanitize input data to prevent XSS and injection attacks"""
        if isinstance(input_data, str):
            # HTML escape
            sanitized = html.escape(input_data)
            
            # Check for XSS patterns
            for pattern in self.compiled_xss_patterns:
                if pattern.search(sanitized):
                    raise HTTPException(status_code=400, detail="Potentially malicious input detected")
            
            # Check for dangerous file paths
            for dangerous_path in self.dangerous_paths:
                if dangerous_path.lower() in sanitized.lower():
                    raise HTTPException(status_code=400, detail="Dangerous file path detected")
            
            # Check for SQL injection patterns
            for pattern in self.compiled_sql_patterns:
                if pattern.search(sanitized):
                    raise HTTPException(status_code=400, detail="Potential SQL injection detected")
            
            return sanitized
            
        elif isinstance(input_data, dict):
            return {key: self.sanitize_input(value) for key, value in input_data.items()}
        elif isinstance(input_data, list):
            return [self.sanitize_input(item) for item in input_data]
        else:
            return input_data

    def validate_input_length(self, input_data: Any, max_length: int = 10000) -> bool:
        """Validate input length to prevent DoS attacks"""
        if isinstance(input_data, str):
            if len(input_data) > max_length:
                raise HTTPException(status_code=400, detail=f"Input too long. Maximum length: {max_length}")
        elif isinstance(input_data, dict):
            for key, value in input_data.items():
                self.validate_input_length(key, max_length)
                self.validate_input_length(value, max_length)
        elif isinstance(input_data, list):
            for item in input_data:
                self.validate_input_length(item, max_length)
        
        return True

    def validate_json_structure(self, data: Dict[str, Any]) -> bool:
        """Validate JSON structure to prevent malformed requests"""
        if not isinstance(data, dict):
            raise HTTPException(status_code=400, detail="Invalid JSON structure")
        
        # Check for required fields based on endpoint
        # This would be customized per endpoint
        return True

    def get_client_ip(self, request: Request) -> str:
        """Get client IP address"""
        # Check for forwarded headers first
        forwarded_for = request.headers.get("X-Forwarded-For")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        
        real_ip = request.headers.get("X-Real-IP")
        if real_ip:
            return real_ip
        
        # Fallback to direct connection
        return request.client.host if request.client else "unknown"

    async def security_check(self, request: Request, body: Dict[str, Any] = None) -> bool:
        """Perform comprehensive security check"""
        client_ip = self.get_client_ip(request)
        
        # Rate limiting check
        if not self.check_rate_limit(client_ip):
            raise HTTPException(status_code=429, detail="Rate limit exceeded")
        
        # Input validation
        if body:
            # Validate JSON structure
            self.validate_json_structure(body)
            
            # Validate input length
            self.validate_input_length(body)
            
            # Sanitize input
            sanitized_body = self.sanitize_input(body)
            
            # Check if sanitization changed the data (indicates malicious input)
            if json.dumps(sanitized_body, sort_keys=True) != json.dumps(body, sort_keys=True):
                raise HTTPException(status_code=400, detail="Malicious input detected and sanitized")
        
        return True

    def create_security_headers(self) -> Dict[str, str]:
        """Create security headers for response"""
        return {
            "X-Content-Type-Options": "nosniff",
            "X-Frame-Options": "DENY",
            "X-XSS-Protection": "1; mode=block",
            "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
            "Content-Security-Policy": "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; font-src 'self' data:; connect-src 'self'; frame-ancestors 'none';",
            "Referrer-Policy": "strict-origin-when-cross-origin",
            "Permissions-Policy": "geolocation=(), microphone=(), camera=()",
            "Cache-Control": "no-cache, no-store, must-revalidate",
            "Pragma": "no-cache",
            "Expires": "0"
        }

# Global security middleware instance
security_middleware = SecurityMiddleware()
