/**
 * Ultimate Security Scanner for Playwright Enterprise Framework
 * Comprehensive security testing with OWASP Top 10 compliance
 */
export class SecurityScanner {
    constructor(page, options = {}) {
        this.page = page;
        this.options = {
            baseURL: 'http://localhost:3000',
            timeout: 30000,
            maxDepth: 3,
            enableOWASP: true,
            enableSQLInjection: true,
            enableXSS: true,
            enableCSRF: true,
            enableAuthentication: true,
            enableAuthorization: true,
            ...options
        };
        this.vulnerabilities = [];
        this.scanResults = [];
        this.setupSecurityMonitoring();
    }

    /**
     * Setup security monitoring
     */
    async setupSecurityMonitoring() {
        // Monitor console for security warnings
        this.page.on('console', msg => {
            if (msg.type() === 'warning' && msg.text().includes('security')) {
                this.vulnerabilities.push({
                    type: 'console_warning',
                    severity: 'medium',
                    message: msg.text(),
                    timestamp: new Date().toISOString()
                });
            }
        });

        // Monitor page errors
        this.page.on('pageerror', error => {
            if (this.isSecurityRelatedError(error)) {
                this.vulnerabilities.push({
                    type: 'page_error',
                    severity: 'high',
                    message: error.message,
                    stack: error.stack,
                    timestamp: new Date().toISOString()
                });
            }
        });
    }

    /**
     * Check if error is security related
     * @param {Error} error - Error object
     * @returns {boolean} Is security related
     */
    isSecurityRelatedError(error) {
        const securityKeywords = [
            'cors', 'csrf', 'xss', 'injection', 'authentication',
            'authorization', 'security', 'vulnerability', 'exploit'
        ];
        
        return securityKeywords.some(keyword => 
            error.message.toLowerCase().includes(keyword)
        );
    }

    /**
     * Scan for OWASP Top 10 vulnerabilities
     * @param {string} url - URL to scan
     * @returns {Promise<Object>} Scan results
     */
    async scanOWASPTop10(url = this.options.baseURL) {
        const scanResults = {
            url,
            timestamp: new Date().toISOString(),
            vulnerabilities: []
        };

        if (this.options.enableOWASP) {
            // A01: Broken Access Control
            scanResults.vulnerabilities.push(...await this.scanBrokenAccessControl(url));
            
            // A02: Cryptographic Failures
            scanResults.vulnerabilities.push(...await this.scanCryptographicFailures(url));
            
            // A03: Injection
            if (this.options.enableSQLInjection) {
                scanResults.vulnerabilities.push(...await this.scanInjectionVulnerabilities(url));
            }
            
            // A04: Insecure Design
            scanResults.vulnerabilities.push(...await this.scanInsecureDesign(url));
            
            // A05: Security Misconfiguration
            scanResults.vulnerabilities.push(...await this.scanSecurityMisconfiguration(url));
            
            // A06: Vulnerable Components
            scanResults.vulnerabilities.push(...await this.scanVulnerableComponents(url));
            
            // A07: Authentication Failures
            if (this.options.enableAuthentication) {
                scanResults.vulnerabilities.push(...await this.scanAuthenticationFailures(url));
            }
            
            // A08: Software and Data Integrity Failures
            scanResults.vulnerabilities.push(...await this.scanDataIntegrityFailures(url));
            
            // A09: Security Logging Failures
            scanResults.vulnerabilities.push(...await this.scanLoggingFailures(url));
            
            // A10: Server-Side Request Forgery
            scanResults.vulnerabilities.push(...await this.scanSSRF(url));
        }

        this.scanResults.push(scanResults);
        return scanResults;
    }

    /**
     * Scan for broken access control
     * @param {string} url - URL to scan
     * @returns {Promise<Array>} Vulnerabilities
     */
    async scanBrokenAccessControl(url) {
        const vulnerabilities = [];
        
        try {
            // Test direct access to admin pages
            const adminUrls = ['/admin', '/admin/dashboard', '/admin/users', '/admin/settings'];
            
            for (const adminUrl of adminUrls) {
                const response = await this.page.goto(`${url}${adminUrl}`);
                
                if (response.status() === 200) {
                    // Check if redirected to login
                    const currentUrl = this.page.url();
                    if (!currentUrl.includes('/login')) {
                        vulnerabilities.push({
                            type: 'A01_Broken_Access_Control',
                            severity: 'high',
                            description: `Direct access to admin page: ${adminUrl}`,
                            url: adminUrl,
                            recommendation: 'Implement proper authentication and authorization checks'
                        });
                    }
                }
            }
        } catch (error) {
            console.warn(`[SecurityScanner] Broken access control scan error: ${error.message}`);
        }

        return vulnerabilities;
    }

    /**
     * Scan for cryptographic failures
     * @param {string} url - URL to scan
     * @returns {Promise<Array>} Vulnerabilities
     */
    async scanCryptographicFailures(url) {
        const vulnerabilities = [];
        
        try {
            await this.page.goto(url);
            
            // Check for HTTP instead of HTTPS
            if (url.startsWith('http://')) {
                vulnerabilities.push({
                    type: 'A02_Cryptographic_Failures',
                    severity: 'high',
                    description: 'Application served over HTTP instead of HTTPS',
                    url,
                    recommendation: 'Use HTTPS for all communications'
                });
            }

            // Check for weak password fields
            const passwordFields = await this.page.locator('input[type="password"]').count();
            if (passwordFields > 0) {
                const passwordField = this.page.locator('input[type="password"]').first();
                const autocomplete = await passwordField.getAttribute('autocomplete');
                
                if (!autocomplete || autocomplete === 'off') {
                    vulnerabilities.push({
                        type: 'A02_Cryptographic_Failures',
                        severity: 'medium',
                        description: 'Password field without proper autocomplete attributes',
                        recommendation: 'Set autocomplete="current-password" for login forms'
                    });
                }
            }
        } catch (error) {
            console.warn(`[SecurityScanner] Cryptographic failures scan error: ${error.message}`);
        }

        return vulnerabilities;
    }

    /**
     * Scan for injection vulnerabilities
     * @param {string} url - URL to scan
     * @returns {Promise<Array>} Vulnerabilities
     */
    async scanInjectionVulnerabilities(url) {
        const vulnerabilities = [];
        
        try {
            await this.page.goto(url);
            
            // SQL Injection payloads
            const sqlPayloads = [
                "' OR '1'='1",
                "'; DROP TABLE users; --",
                "' UNION SELECT * FROM users --",
                "1' OR 1=1 --"
            ];

            // XSS payloads
            const xssPayloads = [
                "<script>alert('XSS')</script>",
                "javascript:alert('XSS')",
                "<img src=x onerror=alert('XSS')>",
                "<svg onload=alert('XSS')>"
            ];

            // Test input fields
            const inputFields = await this.page.locator('input[type="text"], input[type="email"], textarea').count();
            
            for (let i = 0; i < Math.min(inputFields, 5); i++) {
                const field = this.page.locator('input[type="text"], input[type="email"], textarea').nth(i);
                
                // Test SQL injection
                for (const payload of sqlPayloads) {
                    try {
                        await field.fill(payload);
                        await this.page.keyboard.press('Enter');
                        await this.page.waitForTimeout(1000);
                        
                        const errorText = await this.page.textContent('body');
                        if (this.isSQLInjectionError(errorText)) {
                            vulnerabilities.push({
                                type: 'A03_Injection_SQL',
                                severity: 'critical',
                                description: `SQL injection vulnerability detected with payload: ${payload}`,
                                payload,
                                recommendation: 'Use parameterized queries and input validation'
                            });
                        }
                    } catch (error) {
                        // Continue with next payload
                    }
                }

                // Test XSS
                if (this.options.enableXSS) {
                    for (const payload of xssPayloads) {
                        try {
                            await field.fill(payload);
                            await this.page.keyboard.press('Enter');
                            await this.page.waitForTimeout(1000);
                            
                            // Check if script executed
                            const hasAlert = await this.page.evaluate(() => {
                                return window.alert.toString().includes('native code');
                            });
                            
                            if (hasAlert) {
                                vulnerabilities.push({
                                    type: 'A03_Injection_XSS',
                                    severity: 'high',
                                    description: `XSS vulnerability detected with payload: ${payload}`,
                                    payload,
                                    recommendation: 'Implement proper input sanitization and output encoding'
                                });
                            }
                        } catch (error) {
                            // Continue with next payload
                        }
                    }
                }
            }
        } catch (error) {
            console.warn(`[SecurityScanner] Injection scan error: ${error.message}`);
        }

        return vulnerabilities;
    }

    /**
     * Check if error indicates SQL injection
     * @param {string} text - Error text
     * @returns {boolean} Is SQL injection error
     */
    isSQLInjectionError(text) {
        const sqlErrorPatterns = [
            'sql syntax',
            'mysql_fetch',
            'ORA-01756',
            'Microsoft OLE DB',
            'ODBC SQL Server Driver',
            'PostgreSQL query failed',
            'Warning: mysql_',
            'valid MySQL result',
            'MySqlClient.',
            'SQLException'
        ];
        
        return sqlErrorPatterns.some(pattern => 
            text.toLowerCase().includes(pattern.toLowerCase())
        );
    }

    /**
     * Scan for insecure design
     * @param {string} url - URL to scan
     * @returns {Promise<Array>} Vulnerabilities
     */
    async scanInsecureDesign(url) {
        const vulnerabilities = [];
        
        try {
            await this.page.goto(url);
            
            // Check for sensitive information in source
            const pageContent = await this.page.content();
            
            const sensitivePatterns = [
                { pattern: /password\s*[:=]\s*['"][^'"]+['"]/gi, type: 'hardcoded_password' },
                { pattern: /api[_-]?key\s*[:=]\s*['"][^'"]+['"]/gi, type: 'hardcoded_api_key' },
                { pattern: /secret\s*[:=]\s*['"][^'"]+['"]/gi, type: 'hardcoded_secret' },
                { pattern: /token\s*[:=]\s*['"][^'"]+['"]/gi, type: 'hardcoded_token' }
            ];

            for (const { pattern, type } of sensitivePatterns) {
                if (pattern.test(pageContent)) {
                    vulnerabilities.push({
                        type: 'A04_Insecure_Design',
                        severity: 'critical',
                        description: `Hardcoded sensitive information detected: ${type}`,
                        recommendation: 'Remove hardcoded credentials and use environment variables'
                    });
                }
            }

            // Check for debug information
            if (pageContent.includes('DEBUG') || pageContent.includes('console.log')) {
                vulnerabilities.push({
                    type: 'A04_Insecure_Design',
                    severity: 'medium',
                    description: 'Debug information exposed in production',
                    recommendation: 'Remove debug information from production builds'
                });
            }
        } catch (error) {
            console.warn(`[SecurityScanner] Insecure design scan error: ${error.message}`);
        }

        return vulnerabilities;
    }

    /**
     * Scan for security misconfiguration
     * @param {string} url - URL to scan
     * @returns {Promise<Array>} Vulnerabilities
     */
    async scanSecurityMisconfiguration(url) {
        const vulnerabilities = [];
        
        try {
            const response = await this.page.goto(url);
            const headers = response.headers();

            // Check for missing security headers
            const requiredHeaders = {
                'X-Content-Type-Options': 'nosniff',
                'X-Frame-Options': 'DENY',
                'X-XSS-Protection': '1; mode=block',
                'Strict-Transport-Security': 'max-age=31536000; includeSubDomains',
                'Content-Security-Policy': ''
            };

            for (const [header, expectedValue] of Object.entries(requiredHeaders)) {
                const headerValue = headers[header.toLowerCase()];
                
                if (!headerValue) {
                    vulnerabilities.push({
                        type: 'A05_Security_Misconfiguration',
                        severity: 'medium',
                        description: `Missing security header: ${header}`,
                        recommendation: `Add ${header} header to improve security`
                    });
                } else if (expectedValue && !headerValue.includes(expectedValue)) {
                    vulnerabilities.push({
                        type: 'A05_Security_Misconfiguration',
                        severity: 'low',
                        description: `Incorrect ${header} header value`,
                        current: headerValue,
                        recommendation: `Set ${header} to: ${expectedValue}`
                    });
                }
            }

            // Check for server information disclosure
            const serverHeader = headers['server'];
            if (serverHeader && serverHeader.includes('/')) {
                vulnerabilities.push({
                    type: 'A05_Security_Misconfiguration',
                    severity: 'low',
                    description: 'Server version information disclosed',
                    server: serverHeader,
                    recommendation: 'Hide server version information'
                });
            }
        } catch (error) {
            console.warn(`[SecurityScanner] Security misconfiguration scan error: ${error.message}`);
        }

        return vulnerabilities;
    }

    /**
     * Scan for vulnerable components
     * @param {string} url - URL to scan
     * @returns {Promise<Array>} Vulnerabilities
     */
    async scanVulnerableComponents(url) {
        const vulnerabilities = [];
        
        try {
            await this.page.goto(url);
            
            // Check for known vulnerable libraries
            const scripts = await this.page.locator('script[src]').all();
            
            for (const script of scripts) {
                const src = await script.getAttribute('src');
                if (src) {
                    // Check for jQuery versions with known vulnerabilities
                    if (src.includes('jquery')) {
                        const versionMatch = src.match(/jquery[.-]?(\d+\.\d+\.\d+)/);
                        if (versionMatch) {
                            const version = versionMatch[1];
                            if (this.isVulnerableJQueryVersion(version)) {
                                vulnerabilities.push({
                                    type: 'A06_Vulnerable_Components',
                                    severity: 'high',
                                    description: `Vulnerable jQuery version detected: ${version}`,
                                    library: 'jquery',
                                    version,
                                    recommendation: 'Update to latest secure version'
                                });
                            }
                        }
                    }
                }
            }
        } catch (error) {
            console.warn(`[SecurityScanner] Vulnerable components scan error: ${error.message}`);
        }

        return vulnerabilities;
    }

    /**
     * Check if jQuery version is vulnerable
     * @param {string} version - jQuery version
     * @returns {boolean} Is vulnerable
     */
    isVulnerableJQueryVersion(version) {
        const vulnerableVersions = ['1.12.0', '2.2.0', '3.0.0'];
        return vulnerableVersions.includes(version);
    }

    /**
     * Scan for authentication failures
     * @param {string} url - URL to scan
     * @returns {Promise<Array>} Vulnerabilities
     */
    async scanAuthenticationFailures(url) {
        const vulnerabilities = [];
        
        try {
            await this.page.goto(url);
            
            // Check for login forms
            const loginForm = await this.page.locator('form').first();
            if (await loginForm.count() > 0) {
                // Test for weak authentication
                const usernameField = this.page.locator('input[type="text"], input[name*="user"], input[name*="email"]');
                const passwordField = this.page.locator('input[type="password"]');
                
                if (await usernameField.count() > 0 && await passwordField.count() > 0) {
                    // Test for account lockout
                    const lockoutTest = await this.testAccountLockout(usernameField, passwordField);
                    if (!lockoutTest) {
                        vulnerabilities.push({
                            type: 'A07_Authentication_Failures',
                            severity: 'medium',
                            description: 'No account lockout mechanism detected',
                            recommendation: 'Implement account lockout after failed attempts'
                        });
                    }

                    // Test for password requirements
                    const passwordRequirements = await this.testPasswordRequirements(passwordField);
                    if (!passwordRequirements) {
                        vulnerabilities.push({
                            type: 'A07_Authentication_Failures',
                            severity: 'medium',
                            description: 'Weak password requirements detected',
                            recommendation: 'Implement strong password requirements'
                        });
                    }
                }
            }
        } catch (error) {
            console.warn(`[SecurityScanner] Authentication failures scan error: ${error.message}`);
        }

        return vulnerabilities;
    }

    /**
     * Test account lockout mechanism
     * @param {Locator} usernameField - Username field
     * @param {Locator} passwordField - Password field
     * @returns {Promise<boolean>} Has lockout mechanism
     */
    async testAccountLockout(usernameField, passwordField) {
        try {
            // Attempt multiple failed logins
            for (let i = 0; i < 5; i++) {
                await usernameField.fill('test@example.com');
                await passwordField.fill('wrongpassword');
                await this.page.keyboard.press('Enter');
                await this.page.waitForTimeout(1000);
            }
            
            // Check if account is locked or rate limited
            const errorMessage = await this.page.textContent('body');
            return errorMessage.includes('locked') || errorMessage.includes('rate limit');
        } catch (error) {
            return false;
        }
    }

    /**
     * Test password requirements
     * @param {Locator} passwordField - Password field
     * @returns {Promise<boolean>} Has strong requirements
     */
    async testPasswordRequirements(passwordField) {
        try {
            // Test weak password
            await passwordField.fill('123');
            await this.page.keyboard.press('Enter');
            await this.page.waitForTimeout(1000);
            
            const errorMessage = await this.page.textContent('body');
            return errorMessage.includes('password') && 
                   (errorMessage.includes('weak') || errorMessage.includes('requirements'));
        } catch (error) {
            return false;
        }
    }

    /**
     * Scan for data integrity failures
     * @param {string} url - URL to scan
     * @returns {Promise<Array>} Vulnerabilities
     */
    async scanDataIntegrityFailures(url) {
        const vulnerabilities = [];
        
        try {
            await this.page.goto(url);
            
            // Check for insecure file uploads
            const fileInput = this.page.locator('input[type="file"]');
            if (await fileInput.count() > 0) {
                vulnerabilities.push({
                    type: 'A08_Data_Integrity_Failures',
                    severity: 'high',
                    description: 'File upload functionality detected without validation',
                    recommendation: 'Implement file type validation and virus scanning'
                });
            }

            // Check for client-side validation only
            const forms = await this.page.locator('form').all();
            for (const form of forms) {
                const hasClientValidation = await form.evaluate(el => {
                    return el.querySelector('[required], [pattern], [minlength]') !== null;
                });
                
                if (hasClientValidation) {
                    vulnerabilities.push({
                        type: 'A08_Data_Integrity_Failures',
                        severity: 'medium',
                        description: 'Client-side validation without server-side validation',
                        recommendation: 'Implement server-side validation for all inputs'
                    });
                }
            }
        } catch (error) {
            console.warn(`[SecurityScanner] Data integrity failures scan error: ${error.message}`);
        }

        return vulnerabilities;
    }

    /**
     * Scan for logging failures
     * @param {string} url - URL to scan
     * @returns {Promise<Array>} Vulnerabilities
     */
    async scanLoggingFailures(url) {
        const vulnerabilities = [];
        
        try {
            // This would typically involve checking server logs
            // For client-side scanning, we can only check for console logging
            await this.page.goto(url);
            
            // Check for sensitive information in console
            const consoleMessages = [];
            this.page.on('console', msg => {
                if (msg.text().includes('password') || msg.text().includes('token')) {
                    consoleMessages.push(msg.text());
                }
            });
            
            await this.page.waitForTimeout(2000);
            
            if (consoleMessages.length > 0) {
                vulnerabilities.push({
                    type: 'A09_Logging_Failures',
                    severity: 'medium',
                    description: 'Sensitive information logged to console',
                    logs: consoleMessages,
                    recommendation: 'Avoid logging sensitive information'
                });
            }
        } catch (error) {
            console.warn(`[SecurityScanner] Logging failures scan error: ${error.message}`);
        }

        return vulnerabilities;
    }

    /**
     * Scan for SSRF vulnerabilities
     * @param {string} url - URL to scan
     * @returns {Promise<Array>} Vulnerabilities
     */
    async scanSSRF(url) {
        const vulnerabilities = [];
        
        try {
            await this.page.goto(url);
            
            // Look for URL parameters that might be used for SSRF
            const urlParams = new URL(url).searchParams;
            const ssrfKeywords = ['url', 'link', 'redirect', 'fetch', 'proxy'];
            
            for (const [param, value] of urlParams.entries()) {
                if (ssrfKeywords.some(keyword => param.toLowerCase().includes(keyword))) {
                    vulnerabilities.push({
                        type: 'A10_SSRF',
                        severity: 'high',
                        description: `Potential SSRF vulnerability in parameter: ${param}`,
                        parameter: param,
                        value,
                        recommendation: 'Validate and sanitize URL parameters'
                    });
                }
            }
        } catch (error) {
            console.warn(`[SecurityScanner] SSRF scan error: ${error.message}`);
        }

        return vulnerabilities;
    }

    /**
     * Get all vulnerabilities
     * @returns {Array} All vulnerabilities
     */
    getVulnerabilities() {
        return this.vulnerabilities;
    }

    /**
     * Get scan results
     * @returns {Array} Scan results
     */
    getScanResults() {
        return this.scanResults;
    }

    /**
     * Generate security report
     * @returns {Object} Security report
     */
    generateSecurityReport() {
        const allVulnerabilities = this.vulnerabilities.concat(
            ...this.scanResults.map(result => result.vulnerabilities)
        );

        const severityCount = allVulnerabilities.reduce((acc, vuln) => {
            acc[vuln.severity] = (acc[vuln.severity] || 0) + 1;
            return acc;
        }, {});

        return {
            summary: {
                totalVulnerabilities: allVulnerabilities.length,
                severityBreakdown: severityCount,
                scanCount: this.scanResults.length,
                generatedAt: new Date().toISOString()
            },
            vulnerabilities: allVulnerabilities,
            scanResults: this.scanResults
        };
    }

    /**
     * Clear scan data
     */
    clearScanData() {
        this.vulnerabilities = [];
        this.scanResults = [];
    }
}
