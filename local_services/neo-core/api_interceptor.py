"""
NEO Core - API Interceptor
Intercepts and analyzes API requests and responses
"""

import asyncio
import json
import logging
from typing import Dict, List, Any, Optional, Tuple
from playwright.async_api import Page, Request, Response
from datetime import datetime

logger = logging.getLogger(__name__)


class APIInterceptor:
    """
    Intercepts and analyzes API requests and responses
    Captures API endpoints, request/response data, and performance metrics
    """

    def __init__(self):
        self.captured_requests = []
        self.captured_responses = []
        self.api_endpoints = []
        self.request_patterns = {}
        self.performance_metrics = {}

    async def setup_interception(self, page: Page):
        """Set up request/response interception on the page"""
        logger.info("Setting up API interception")

        # Intercept requests
        page.on("request", self._handle_request)

        # Intercept responses
        page.on("response", self._handle_response)

        # Intercept request failures
        page.on("requestfailed", self._handle_request_failed)

        logger.info("API interception setup complete")

    async def _handle_request(self, request: Request):
        """Handle intercepted requests"""
        try:
            request_data = {
                "timestamp": datetime.now().isoformat(),
                "url": request.url,
                "method": request.method,
                "headers": dict(request.headers),
                "post_data": request.post_data,
                "resource_type": request.resource_type,
                "is_navigation_request": request.is_navigation_request(),
                "frame": request.frame.name if request.frame else None
            }

            self.captured_requests.append(request_data)

            # Analyze request patterns
            await self._analyze_request_pattern(request_data)

            # Extract API endpoints
            if self._is_api_request(request):
                await self._extract_api_endpoint(request_data)

            logger.debug(f"Request captured: {request.method} {request.url}")

        except Exception as e:
            logger.error(f"Error handling request: {e}")

    async def _handle_response(self, response: Response):
        """Handle intercepted responses"""
        try:
            response_data = {
                "timestamp": datetime.now().isoformat(),
                "url": response.url,
                "status": response.status,
                "status_text": response.status_text,
                "headers": dict(response.headers),
                "request": {
                    "method": response.request.method,
                    "url": response.request.url,
                    "headers": dict(response.request.headers)
                }
            }

            # Try to get response body (for API responses)
            if self._is_api_response(response):
                try:
                    body = await response.text()
                    response_data["body"] = body

                    # Try to parse JSON
                    try:
                        response_data["json"] = json.loads(body)
                    except:
                        pass

                except Exception as e:
                    logger.debug(f"Could not get response body: {e}")
                    response_data["body"] = None

            self.captured_responses.append(response_data)

            # Analyze response patterns
            await self._analyze_response_pattern(response_data)

            logger.debug(f"Response captured: {response.status} {response.url}")

        except Exception as e:
            logger.error(f"Error handling response: {e}")

    async def _handle_request_failed(self, request: Request):
        """Handle failed requests"""
        try:
            failure_data = {
                "timestamp": datetime.now().isoformat(),
                "url": request.url,
                "method": request.method,
                "failure": request.failure,
                "resource_type": request.resource_type
            }

            logger.warning(f"Request failed: {request.method} {request.url} - {request.failure}")

        except Exception as e:
            logger.error(f"Error handling request failure: {e}")

    def _is_api_request(self, request: Request) -> bool:
        """Determine if request is an API call"""
        url = request.url.lower()
        resource_type = request.resource_type

        # Check for API indicators
        api_indicators = [
            "/api/", "/v1/", "/v2/", "/graphql", "/rest/",
            "application/json", "application/xml", "text/xml"
        ]

        # Check URL patterns
        for indicator in api_indicators:
            if indicator in url:
                return True

        # Check content type
        content_type = request.headers.get("content-type", "").lower()
        if any(ct in content_type for ct in ["application/json", "application/xml", "text/xml"]):
            return True

        # Check accept header
        accept = request.headers.get("accept", "").lower()
        if any(ct in accept for ct in ["application/json", "application/xml", "text/xml"]):
            return True

        return False

    def _is_api_response(self, response: Response) -> bool:
        """Determine if response is an API response"""
        content_type = response.headers.get("content-type", "").lower()

        # Check content type
        api_content_types = [
            "application/json", "application/xml", "text/xml",
            "application/vnd.api+json", "application/hal+json"
        ]

        for ct in api_content_types:
            if ct in content_type:
                return True

        return False

    async def _analyze_request_pattern(self, request_data: Dict[str, Any]):
        """Analyze request patterns for insights"""
        url = request_data["url"]
        method = request_data["method"]

        # Extract domain and path
        from urllib.parse import urlparse
        parsed = urlparse(url)
        domain = parsed.netloc
        path = parsed.path

        # Track request patterns
        pattern_key = f"{domain}{path}"
        if pattern_key not in self.request_patterns:
            self.request_patterns[pattern_key] = {
                "url": url,
                "method": method,
                "count": 0,
                "first_seen": request_data["timestamp"],
                "last_seen": request_data["timestamp"]
            }

        self.request_patterns[pattern_key]["count"] += 1
        self.request_patterns[pattern_key]["last_seen"] = request_data["timestamp"]

    async def _analyze_response_pattern(self, response_data: Dict[str, Any]):
        """Analyze response patterns for insights"""
        status = response_data["status"]
        url = response_data["url"]

        # Track performance metrics
        if "performance" not in self.performance_metrics:
            self.performance_metrics["performance"] = {
                "total_requests": 0,
                "successful_requests": 0,
                "failed_requests": 0,
                "status_codes": {},
                "response_times": []
            }

        metrics = self.performance_metrics["performance"]
        metrics["total_requests"] += 1

        if 200 <= status < 300:
            metrics["successful_requests"] += 1
        else:
            metrics["failed_requests"] += 1

        # Track status codes
        if status not in metrics["status_codes"]:
            metrics["status_codes"][status] = 0
        metrics["status_codes"][status] += 1

    async def _extract_api_endpoint(self, request_data: Dict[str, Any]):
        """Extract API endpoint information"""
        url = request_data["url"]
        method = request_data["method"]

        # Parse URL to extract endpoint details
        from urllib.parse import urlparse, parse_qs
        parsed = urlparse(url)

        endpoint_data = {
            "url": url,
            "method": method,
            "path": parsed.path,
            "query_params": parse_qs(parsed.query),
            "headers": request_data["headers"],
            "post_data": request_data["post_data"],
            "timestamp": request_data["timestamp"]
        }

        # Check if this is a new endpoint
        existing_endpoint = None
        for endpoint in self.api_endpoints:
            if endpoint["path"] == parsed.path and endpoint["method"] == method:
                existing_endpoint = endpoint
                break

        if existing_endpoint:
            # Update existing endpoint
            existing_endpoint["last_seen"] = request_data["timestamp"]
            existing_endpoint["call_count"] = existing_endpoint.get("call_count", 0) + 1
        else:
            # Add new endpoint
            endpoint_data["call_count"] = 1
            endpoint_data["first_seen"] = request_data["timestamp"]
            endpoint_data["last_seen"] = request_data["timestamp"]
            self.api_endpoints.append(endpoint_data)

    def get_captured_endpoints(self) -> List[Dict[str, Any]]:
        """Get all captured API endpoints"""
        return self.api_endpoints.copy()

    def get_captured_requests(self) -> List[Dict[str, Any]]:
        """Get all captured requests"""
        return self.captured_requests.copy()

    def get_captured_responses(self) -> List[Dict[str, Any]]:
        """Get all captured responses"""
        return self.captured_responses.copy()

    def get_request_patterns(self) -> Dict[str, Any]:
        """Get analyzed request patterns"""
        return self.request_patterns.copy()

    def get_performance_metrics(self) -> Dict[str, Any]:
        """Get performance metrics"""
        return self.performance_metrics.copy()

    def get_api_summary(self) -> Dict[str, Any]:
        """Get summary of captured API data"""
        return {
            "total_endpoints": len(self.api_endpoints),
            "total_requests": len(self.captured_requests),
            "total_responses": len(self.captured_responses),
            "unique_patterns": len(self.request_patterns),
            "performance_metrics": self.performance_metrics,
            "endpoints_by_method": self._group_endpoints_by_method(),
            "endpoints_by_domain": self._group_endpoints_by_domain()
        }

    def _group_endpoints_by_method(self) -> Dict[str, int]:
        """Group endpoints by HTTP method"""
        method_counts = {}
        for endpoint in self.api_endpoints:
            method = endpoint["method"]
            method_counts[method] = method_counts.get(method, 0) + 1
        return method_counts

    def _group_endpoints_by_domain(self) -> Dict[str, int]:
        """Group endpoints by domain"""
        domain_counts = {}
        for endpoint in self.api_endpoints:
            from urllib.parse import urlparse
            domain = urlparse(endpoint["url"]).netloc
            domain_counts[domain] = domain_counts.get(domain, 0) + 1
        return domain_counts

    def export_api_data(self, format: str = "json") -> str:
        """Export captured API data"""
        data = {
            "endpoints": self.api_endpoints,
            "requests": self.captured_requests,
            "responses": self.captured_responses,
            "patterns": self.request_patterns,
            "performance": self.performance_metrics
        }

        if format == "json":
            return json.dumps(data, indent=2)
        elif format == "yaml":
            import yaml
            return yaml.dump(data, default_flow_style=False)
        else:
            raise ValueError(f"Unsupported format: {format}")

    def clear_captured_data(self):
        """Clear all captured data"""
        self.captured_requests.clear()
        self.captured_responses.clear()
        self.api_endpoints.clear()
        self.request_patterns.clear()
        self.performance_metrics.clear()
        logger.info("All captured API data cleared")

    def filter_endpoints_by_method(self, method: str) -> List[Dict[str, Any]]:
        """Filter endpoints by HTTP method"""
        return [endpoint for endpoint in self.api_endpoints if endpoint["method"].upper() == method.upper()]

    def filter_endpoints_by_domain(self, domain: str) -> List[Dict[str, Any]]:
        """Filter endpoints by domain"""
        return [endpoint for endpoint in self.api_endpoints if domain in endpoint["url"]]

    def get_endpoint_by_path(self, path: str) -> Optional[Dict[str, Any]]:
        """Get endpoint by path"""
        for endpoint in self.api_endpoints:
            if endpoint["path"] == path:
                return endpoint
        return None

    def generate_api_tests(self) -> List[Dict[str, Any]]:
        """Generate API test scenarios based on captured data"""
        test_scenarios = []

        for endpoint in self.api_endpoints:
            test_scenario = {
                "name": f"test_{endpoint['method'].lower()}_{endpoint['path'].replace('/', '_').strip('_')}",
                "description": f"Test {endpoint['method']} {endpoint['path']} endpoint",
                "method": endpoint["method"],
                "url": endpoint["url"],
                "path": endpoint["path"],
                "expected_status": 200,
                "test_type": "api",
                "priority": "medium"
            }

            # Add request data if available
            if endpoint.get("post_data"):
                test_scenario["request_data"] = endpoint["post_data"]

            # Add headers if available
            if endpoint.get("headers"):
                test_scenario["headers"] = endpoint["headers"]

            test_scenarios.append(test_scenario)

        return test_scenarios

    def analyze_api_security(self) -> Dict[str, Any]:
        """Analyze API security based on captured data"""
        security_analysis = {
            "insecure_endpoints": [],
            "missing_authentication": [],
            "sensitive_data_exposure": [],
            "recommendations": []
        }

        for endpoint in self.api_endpoints:
            url = endpoint["url"]
            method = endpoint["method"]

            # Check for HTTPS
            if not url.startswith("https://"):
                security_analysis["insecure_endpoints"].append({
                    "url": url,
                    "issue": "HTTP instead of HTTPS",
                    "severity": "high"
                })

            # Check for authentication headers
            headers = endpoint.get("headers", {})
            auth_headers = ["authorization", "x-api-key", "x-auth-token"]
            has_auth = any(header.lower() in headers for header in auth_headers)

            if not has_auth and method in ["POST", "PUT", "DELETE", "PATCH"]:
                security_analysis["missing_authentication"].append({
                    "url": url,
                    "method": method,
                    "severity": "high"
                })

            # Check for sensitive data in URL
            sensitive_params = ["password", "token", "key", "secret", "ssn", "credit"]
            if any(param in url.lower() for param in sensitive_params):
                security_analysis["sensitive_data_exposure"].append({
                    "url": url,
                    "issue": "Sensitive data in URL",
                    "severity": "medium"
                })

        # Generate recommendations
        if security_analysis["insecure_endpoints"]:
            security_analysis["recommendations"].append("Use HTTPS for all API endpoints")

        if security_analysis["missing_authentication"]:
            security_analysis["recommendations"].append("Implement authentication for sensitive endpoints")

        if security_analysis["sensitive_data_exposure"]:
            security_analysis["recommendations"].append("Remove sensitive data from URLs")

        return security_analysis
