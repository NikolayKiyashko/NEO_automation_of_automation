"""
NEO Core - Data Collector
Collects comprehensive data about web applications
"""

import asyncio
import json
import logging
from typing import Dict, List, Any, Optional
from playwright.async_api import Page
from datetime import datetime

logger = logging.getLogger(__name__)


class DataCollector:
    """
    Collects comprehensive data about web applications
    Including performance, security, accessibility, and business logic
    """

    def __init__(self):
        self.collected_data = {}
        self.performance_metrics = {}
        self.security_analysis = {}
        self.accessibility_analysis = {}
        self.console_errors = []
        self.network_errors = []

    async def collect_page_data(self, page: Page) -> Dict[str, Any]:
        """Collect comprehensive data from a single page"""
        logger.info("Collecting page data...")

        try:
            # Basic page information
            page_info = await self._collect_basic_page_info(page)

            # Performance data
            performance_data = await self.collect_performance_data(page)

            # Security data
            security_data = await self.collect_security_data(page)

            # Accessibility data
            accessibility_data = await self.collect_accessibility_data(page)

            # Console errors
            console_data = await self._collect_console_data(page)

            # Network data
            network_data = await self._collect_network_data(page)

            # Business logic data
            business_data = await self._collect_business_logic_data(page)

            page_data = {
                "basic_info": page_info,
                "performance": performance_data,
                "security": security_data,
                "accessibility": accessibility_data,
                "console": console_data,
                "network": network_data,
                "business_logic": business_data,
                "timestamp": datetime.now().isoformat()
            }

            logger.info("Page data collection completed")
            return page_data

        except Exception as e:
            logger.error(f"Error collecting page data: {e}")
            return {"error": str(e), "timestamp": datetime.now().isoformat()}

    async def _collect_basic_page_info(self, page: Page) -> Dict[str, Any]:
        """Collect basic page information"""
        try:
            page_info = await page.evaluate("""
                () => {
                    return {
                        title: document.title,
                        url: window.location.href,
                        domain: window.location.hostname,
                        path: window.location.pathname,
                        query: window.location.search,
                        hash: window.location.hash,
                        language: document.documentElement.lang || 'en',
                        charset: document.characterSet,
                        viewport: {
                            width: window.innerWidth,
                            height: window.innerHeight
                        },
                        user_agent: navigator.userAgent,
                        platform: navigator.platform,
                        cookie_enabled: navigator.cookieEnabled,
                        online: navigator.onLine,
                        referrer: document.referrer,
                        last_modified: document.lastModified,
                        ready_state: document.readyState
                    };
                }
            """)

            # Get meta tags
            meta_tags = await page.evaluate("""
                () => {
                    const metas = Array.from(document.querySelectorAll('meta'));
                    const meta_data = {};
                    metas.forEach(meta => {
                        const name = meta.getAttribute('name') || meta.getAttribute('property');
                        const content = meta.getAttribute('content');
                        if (name && content) {
                            meta_data[name] = content;
                        }
                    });
                    return meta_data;
                }
            """)

            page_info["meta_tags"] = meta_tags

            return page_info

        except Exception as e:
            logger.error(f"Error collecting basic page info: {e}")
            return {}

    async def collect_performance_data(self, page: Page) -> Dict[str, Any]:
        """Collect performance metrics"""
        try:
            performance_data = await page.evaluate("""
                () => {
                    const navigation = performance.getEntriesByType('navigation')[0];
                    const paint = performance.getEntriesByType('paint');
                    const resources = performance.getEntriesByType('resource');

                    return {
                        navigation_timing: {
                            dom_content_loaded: navigation ? navigation.domContentLoadedEventEnd - navigation.domContentLoadedEventStart : 0,
                            load_complete: navigation ? navigation.loadEventEnd - navigation.loadEventStart : 0,
                            dom_interactive: navigation ? navigation.domInteractive - navigation.navigationStart : 0,
                            first_byte: navigation ? navigation.responseStart - navigation.navigationStart : 0
                        },
                        paint_timing: {
                            first_paint: paint.find(p => p.name === 'first-paint')?.startTime || 0,
                            first_contentful_paint: paint.find(p => p.name === 'first-contentful-paint')?.startTime || 0
                        },
                        resource_timing: {
                            total_resources: resources.length,
                            total_size: resources.reduce((sum, r) => sum + (r.transferSize || 0), 0),
                            average_load_time: resources.length > 0 ? resources.reduce((sum, r) => sum + r.duration, 0) / resources.length : 0
                        },
                        memory_usage: performance.memory ? {
                            used_js_heap_size: performance.memory.usedJSHeapSize,
                            total_js_heap_size: performance.memory.totalJSHeapSize,
                            js_heap_size_limit: performance.memory.jsHeapSizeLimit
                        } : null,
                        timing: {
                            navigation_start: navigation ? navigation.navigationStart : 0,
                            unload_event_start: navigation ? navigation.unloadEventStart : 0,
                            unload_event_end: navigation ? navigation.unloadEventEnd : 0,
                            redirect_start: navigation ? navigation.redirectStart : 0,
                            redirect_end: navigation ? navigation.redirectEnd : 0,
                            fetch_start: navigation ? navigation.fetchStart : 0,
                            domain_lookup_start: navigation ? navigation.domainLookupStart : 0,
                            domain_lookup_end: navigation ? navigation.domainLookupEnd : 0,
                            connect_start: navigation ? navigation.connectStart : 0,
                            connect_end: navigation ? navigation.connectEnd : 0,
                            secure_connection_start: navigation ? navigation.secureConnectionStart : 0,
                            request_start: navigation ? navigation.requestStart : 0,
                            response_start: navigation ? navigation.responseStart : 0,
                            response_end: navigation ? navigation.responseEnd : 0,
                            dom_loading: navigation ? navigation.domLoading : 0,
                            dom_interactive: navigation ? navigation.domInteractive : 0,
                            dom_content_loaded_event_start: navigation ? navigation.domContentLoadedEventStart : 0,
                            dom_content_loaded_event_end: navigation ? navigation.domContentLoadedEventEnd : 0,
                            dom_complete: navigation ? navigation.domComplete : 0,
                            load_event_start: navigation ? navigation.loadEventStart : 0,
                            load_event_end: navigation ? navigation.loadEventEnd : 0
                        }
                    };
                }
            """)

            self.performance_metrics = performance_data
            return performance_data

        except Exception as e:
            logger.error(f"Error collecting performance data: {e}")
            return {}

    async def collect_security_data(self, page: Page) -> Dict[str, Any]:
        """Collect security-related data"""
        try:
            security_data = await page.evaluate("""
                () => {
                    const security_data = {
                        https: window.location.protocol === 'https:',
                        mixed_content: false,
                        insecure_forms: [],
                        insecure_scripts: [],
                        security_headers: {},
                        cookies: document.cookie.split(';').map(c => c.trim()),
                        local_storage: {},
                        session_storage: {}
                    };

                    // Check for mixed content
                    const images = document.querySelectorAll('img[src^="http:"]');
                    const scripts = document.querySelectorAll('script[src^="http:"]');
                    const links = document.querySelectorAll('link[href^="http:"]');

                    security_data.mixed_content = images.length > 0 || scripts.length > 0 || links.length > 0;

                    // Check for insecure forms
                    const forms = document.querySelectorAll('form');
                    forms.forEach(form => {
                        if (!form.action.startsWith('https://') && form.action !== '') {
                            security_data.insecure_forms.push({
                                action: form.action,
                                method: form.method
                            });
                        }
                    });

                    // Check for insecure scripts
                    const scriptTags = document.querySelectorAll('script[src]');
                    scriptTags.forEach(script => {
                        if (script.src.startsWith('http://')) {
                            security_data.insecure_scripts.push(script.src);
                        }
                    });

                    // Collect local storage
                    for (let i = 0; i < localStorage.length; i++) {
                        const key = localStorage.key(i);
                        security_data.local_storage[key] = localStorage.getItem(key);
                    }

                    // Collect session storage
                    for (let i = 0; i < sessionStorage.length; i++) {
                        const key = sessionStorage.key(i);
                        security_data.session_storage[key] = sessionStorage.getItem(key);
                    }

                    return security_data;
                }
            """)

            # Check for security headers (this would need to be done via response headers)
            # For now, we'll add a placeholder
            security_data["security_headers"] = {
                "content_security_policy": "Not available in browser context",
                "x_frame_options": "Not available in browser context",
                "x_content_type_options": "Not available in browser context",
                "strict_transport_security": "Not available in browser context"
            }

            self.security_analysis = security_data
            return security_data

        except Exception as e:
            logger.error(f"Error collecting security data: {e}")
            return {}

    async def collect_accessibility_data(self, page: Page) -> Dict[str, Any]:
        """Collect accessibility-related data"""
        try:
            accessibility_data = await page.evaluate("""
                () => {
                    const accessibility_data = {
                        images_without_alt: [],
                        links_without_text: [],
                        form_labels_missing: [],
                        heading_structure: [],
                        color_contrast_issues: [],
                        keyboard_navigation: {
                            tabbable_elements: 0,
                            focus_traps: 0
                        },
                        aria_attributes: {
                            total_elements: 0,
                            elements_with_aria: 0
                        }
                    };

                    // Check images without alt text
                    const images = document.querySelectorAll('img');
                    images.forEach(img => {
                        if (!img.alt || img.alt.trim() === '') {
                            accessibility_data.images_without_alt.push({
                                src: img.src,
                                alt: img.alt
                            });
                        }
                    });

                    // Check links without text
                    const links = document.querySelectorAll('a[href]');
                    links.forEach(link => {
                        const text = link.textContent.trim();
                        if (!text || text === '') {
                            accessibility_data.links_without_text.push({
                                href: link.href,
                                text: text
                            });
                        }
                    });

                    // Check form labels
                    const inputs = document.querySelectorAll('input, select, textarea');
                    inputs.forEach(input => {
                        const id = input.id;
                        const name = input.name;
                        const label = document.querySelector(`label[for="${id}"]`);

                        if (!label && !input.getAttribute('aria-label') && !input.getAttribute('aria-labelledby')) {
                            accessibility_data.form_labels_missing.push({
                                id: id,
                                name: name,
                                type: input.type || input.tagName.toLowerCase()
                            });
                        }
                    });

                    // Check heading structure
                    const headings = document.querySelectorAll('h1, h2, h3, h4, h5, h6');
                    headings.forEach(heading => {
                        accessibility_data.heading_structure.push({
                            level: parseInt(heading.tagName[1]),
                            text: heading.textContent.trim(),
                            id: heading.id
                        });
                    });

                    // Check tabbable elements
                    const tabbable = document.querySelectorAll('a[href], button, input, select, textarea, [tabindex]:not([tabindex="-1"])');
                    accessibility_data.keyboard_navigation.tabbable_elements = tabbable.length;

                    // Check ARIA attributes
                    const all_elements = document.querySelectorAll('*');
                    accessibility_data.aria_attributes.total_elements = all_elements.length;

                    let elements_with_aria = 0;
                    all_elements.forEach(el => {
                        const aria_attrs = Array.from(el.attributes).filter(attr => attr.name.startsWith('aria-'));
                        if (aria_attrs.length > 0) {
                            elements_with_aria++;
                        }
                    });
                    accessibility_data.aria_attributes.elements_with_aria = elements_with_aria;

                    return accessibility_data;
                }
            """)

            self.accessibility_analysis = accessibility_data
            return accessibility_data

        except Exception as e:
            logger.error(f"Error collecting accessibility data: {e}")
            return {}

    async def _collect_console_data(self, page: Page) -> Dict[str, Any]:
        """Collect console messages and errors"""
        try:
            console_messages = []

            # Set up console message handler
            def handle_console(msg):
                console_messages.append({
                    "type": msg.type,
                    "text": msg.text,
                    "timestamp": datetime.now().isoformat()
                })

            page.on("console", handle_console)

            # Wait a bit to collect messages
            await asyncio.sleep(2)

            console_data = {
                "messages": console_messages,
                "error_count": len([m for m in console_messages if m["type"] == "error"]),
                "warning_count": len([m for m in console_messages if m["type"] == "warning"]),
                "info_count": len([m for m in console_messages if m["type"] == "info"])
            }

            self.console_errors.extend([m for m in console_messages if m["type"] == "error"])

            return console_data

        except Exception as e:
            logger.error(f"Error collecting console data: {e}")
            return {}

    async def _collect_network_data(self, page: Page) -> Dict[str, Any]:
        """Collect network-related data"""
        try:
            network_data = await page.evaluate("""
                () => {
                    const resources = performance.getEntriesByType('resource');
                    const network_data = {
                        total_requests: resources.length,
                        total_size: 0,
                        average_response_time: 0,
                        failed_requests: 0,
                        resource_types: {},
                        domains: {},
                        slowest_resources: []
                    };

                    let total_size = 0;
                    let total_time = 0;
                    let failed_count = 0;

                    resources.forEach(resource => {
                        // Calculate total size
                        total_size += resource.transferSize || 0;
                        total_time += resource.duration || 0;

                        // Count failed requests
                        if (resource.responseStatus && resource.responseStatus >= 400) {
                            failed_count++;
                        }

                        // Count resource types
                        const type = resource.initiatorType || 'unknown';
                        network_data.resource_types[type] = (network_data.resource_types[type] || 0) + 1;

                        // Count domains
                        try {
                            const url = new URL(resource.name);
                            const domain = url.hostname;
                            network_data.domains[domain] = (network_data.domains[domain] || 0) + 1;
                        } catch (e) {
                            // Invalid URL
                        }

                        // Track slowest resources
                        if (resource.duration > 1000) { // Slower than 1 second
                            network_data.slowest_resources.push({
                                name: resource.name,
                                duration: resource.duration,
                                size: resource.transferSize || 0
                            });
                        }
                    });

                    network_data.total_size = total_size;
                    network_data.average_response_time = resources.length > 0 ? total_time / resources.length : 0;
                    network_data.failed_requests = failed_count;

                    // Sort slowest resources
                    network_data.slowest_resources.sort((a, b) => b.duration - a.duration);
                    network_data.slowest_resources = network_data.slowest_resources.slice(0, 10); // Top 10

                    return network_data;
                }
            """)

            return network_data

        except Exception as e:
            logger.error(f"Error collecting network data: {e}")
            return {}

    async def _collect_business_logic_data(self, page: Page) -> Dict[str, Any]:
        """Collect business logic related data"""
        try:
            business_data = await page.evaluate("""
                () => {
                    const business_data = {
                        forms: [],
                        buttons: [],
                        modals: [],
                        dropdowns: [],
                        tabs: [],
                        carousels: [],
                        user_interactions: [],
                        data_attributes: {},
                        custom_events: []
                    };

                    // Collect forms
                    const forms = document.querySelectorAll('form');
                    forms.forEach(form => {
                        business_data.forms.push({
                            action: form.action,
                            method: form.method,
                            id: form.id,
                            className: form.className,
                            input_count: form.querySelectorAll('input, select, textarea').length
                        });
                    });

                    // Collect buttons
                    const buttons = document.querySelectorAll('button, input[type="button"], input[type="submit"]');
                    buttons.forEach(button => {
                        business_data.buttons.push({
                            text: button.textContent?.trim() || button.value || '',
                            type: button.type || 'button',
                            id: button.id,
                            className: button.className,
                            onclick: button.onclick ? button.onclick.toString() : null
                        });
                    });

                    // Collect modals
                    const modals = document.querySelectorAll('[role="dialog"], .modal, .popup');
                    modals.forEach(modal => {
                        business_data.modals.push({
                            id: modal.id,
                            className: modal.className,
                            visible: modal.style.display !== 'none' && modal.style.visibility !== 'hidden'
                        });
                    });

                    // Collect dropdowns
                    const dropdowns = document.querySelectorAll('select, .dropdown, [role="listbox"]');
                    dropdowns.forEach(dropdown => {
                        business_data.dropdowns.push({
                            id: dropdown.id,
                            className: dropdown.className,
                            options_count: dropdown.querySelectorAll('option').length
                        });
                    });

                    // Collect tabs
                    const tabs = document.querySelectorAll('[role="tab"], .tab');
                    tabs.forEach(tab => {
                        business_data.tabs.push({
                            id: tab.id,
                            className: tab.className,
                            text: tab.textContent?.trim() || ''
                        });
                    });

                    // Collect data attributes
                    const elements_with_data = document.querySelectorAll('[data-*]');
                    elements_with_data.forEach(el => {
                        const data_attrs = {};
                        Array.from(el.attributes).forEach(attr => {
                            if (attr.name.startsWith('data-')) {
                                data_attrs[attr.name] = attr.value;
                            }
                        });
                        if (Object.keys(data_attrs).length > 0) {
                            business_data.data_attributes[el.id || el.className || 'unknown'] = data_attrs;
                        }
                    });

                    return business_data;
                }
            """)

            return business_data

        except Exception as e:
            logger.error(f"Error collecting business logic data: {e}")
            return {}

    def get_performance_metrics(self) -> Dict[str, Any]:
        """Get collected performance metrics"""
        return self.performance_metrics.copy()

    def get_security_analysis(self) -> Dict[str, Any]:
        """Get collected security analysis"""
        return self.security_analysis.copy()

    def get_accessibility_analysis(self) -> Dict[str, Any]:
        """Get collected accessibility analysis"""
        return self.accessibility_analysis.copy()

    def get_console_errors(self) -> List[Dict[str, Any]]:
        """Get collected console errors"""
        return self.console_errors.copy()

    def get_network_errors(self) -> List[Dict[str, Any]]:
        """Get collected network errors"""
        return self.network_errors.copy()

    def generate_performance_report(self) -> Dict[str, Any]:
        """Generate performance report"""
        if not self.performance_metrics:
            return {"error": "No performance data available"}

        metrics = self.performance_metrics

        report = {
            "summary": {
                "page_load_time": metrics.get("navigation_timing", {}).get("load_complete", 0),
                "dom_ready_time": metrics.get("navigation_timing", {}).get("dom_content_loaded", 0),
                "first_paint": metrics.get("paint_timing", {}).get("first_paint", 0),
                "first_contentful_paint": metrics.get("paint_timing", {}).get("first_contentful_paint", 0)
            },
            "recommendations": []
        }

        # Add performance recommendations
        if report["summary"]["page_load_time"] > 3000:
            report["recommendations"].append("Page load time is slow (>3s). Consider optimizing resources.")

        if report["summary"]["first_contentful_paint"] > 1500:
            report["recommendations"].append("First contentful paint is slow (>1.5s). Consider optimizing critical rendering path.")

        return report

    def generate_security_report(self) -> Dict[str, Any]:
        """Generate security report"""
        if not self.security_analysis:
            return {"error": "No security data available"}

        security = self.security_analysis

        report = {
            "summary": {
                "https_enabled": security.get("https", False),
                "mixed_content_issues": security.get("mixed_content", False),
                "insecure_forms": len(security.get("insecure_forms", [])),
                "insecure_scripts": len(security.get("insecure_scripts", [])),
                "cookies_count": len(security.get("cookies", []))
            },
            "issues": [],
            "recommendations": []
        }

        # Check for security issues
        if not security.get("https", False):
            report["issues"].append("Site is not using HTTPS")
            report["recommendations"].append("Enable HTTPS for all pages")

        if security.get("mixed_content", False):
            report["issues"].append("Mixed content detected (HTTP resources on HTTPS page)")
            report["recommendations"].append("Use HTTPS for all resources")

        if security.get("insecure_forms"):
            report["issues"].append(f"{len(security['insecure_forms'])} forms submitting to HTTP")
            report["recommendations"].append("Use HTTPS for all form submissions")

        return report

    def generate_accessibility_report(self) -> Dict[str, Any]:
        """Generate accessibility report"""
        if not self.accessibility_analysis:
            return {"error": "No accessibility data available"}

        accessibility = self.accessibility_analysis

        report = {
            "summary": {
                "images_without_alt": len(accessibility.get("images_without_alt", [])),
                "links_without_text": len(accessibility.get("links_without_text", [])),
                "missing_form_labels": len(accessibility.get("form_labels_missing", [])),
                "heading_structure_issues": self._analyze_heading_structure(accessibility.get("heading_structure", [])),
                "aria_coverage": self._calculate_aria_coverage(accessibility.get("aria_attributes", {}))
            },
            "issues": [],
            "recommendations": []
        }

        # Check for accessibility issues
        if accessibility.get("images_without_alt"):
            report["issues"].append(f"{len(accessibility['images_without_alt'])} images missing alt text")
            report["recommendations"].append("Add descriptive alt text to all images")

        if accessibility.get("links_without_text"):
            report["issues"].append(f"{len(accessibility['links_without_text'])} links without descriptive text")
            report["recommendations"].append("Add descriptive text to all links")

        if accessibility.get("form_labels_missing"):
            report["issues"].append(f"{len(accessibility['form_labels_missing'])} form inputs missing labels")
            report["recommendations"].append("Add labels or aria-label attributes to all form inputs")

        return report

    def _analyze_heading_structure(self, headings: List[Dict[str, Any]]) -> int:
        """Analyze heading structure for issues"""
        if not headings:
            return 0

        issues = 0
        expected_level = 1

        for heading in headings:
            level = heading.get("level", 1)
            if level > expected_level + 1:
                issues += 1
            expected_level = level

        return issues

    def _calculate_aria_coverage(self, aria_attrs: Dict[str, Any]) -> float:
        """Calculate ARIA attribute coverage"""
        total = aria_attrs.get("total_elements", 0)
        with_aria = aria_attrs.get("elements_with_aria", 0)

        if total == 0:
            return 0.0

        return (with_aria / total) * 100
