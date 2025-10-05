/**
 * API Helper for Playwright Enterprise Framework
 * Comprehensive API testing utilities and HTTP client
 */
export class APIHelper {
    constructor(context, options = {}) {
        this.context = context;
        this.options = {
            baseURL: 'http://localhost:3000',
            timeout: 30000,
            retries: 3,
            retryDelay: 1000,
            defaultHeaders: {
                'Content-Type': 'application/json',
                'Accept': 'application/json'
            },
            ...options
        };
        this.authToken = null;
        this.requestInterceptor = null;
        this.responseInterceptor = null;
        this.setupInterceptors();
    }

    /**
     * Setup request and response interceptors
     */
    setupInterceptors() {
        // Setup request interceptor
        this.context.route('**/*', async (route) => {
            const request = route.request();

            // Add default headers
            const headers = { ...this.options.defaultHeaders };

            // Add auth token if available
            if (this.authToken) {
                headers['Authorization'] = `Bearer ${this.authToken}`;
            }

            // Apply custom request interceptor
            if (this.requestInterceptor) {
                const modifiedRequest = await this.requestInterceptor(request);
                if (modifiedRequest) {
                    Object.assign(headers, modifiedRequest.headers);
                }
            }

            // Continue with modified headers
            route.continue({ headers });
        });

        // Setup response interceptor
        this.context.on('response', async (response) => {
            if (this.responseInterceptor) {
                await this.responseInterceptor(response);
            }
        });
    }

    /**
     * Set authentication token
     * @param {string} token - Authentication token
     */
    setAuthToken(token) {
        this.authToken = token;
    }

    /**
     * Clear authentication token
     */
    clearAuth() {
        this.authToken = null;
    }

    /**
     * Set request interceptor
     * @param {Function} interceptor - Request interceptor function
     */
    setRequestInterceptor(interceptor) {
        this.requestInterceptor = interceptor;
    }

    /**
     * Set response interceptor
     * @param {Function} interceptor - Response interceptor function
     */
    setResponseInterceptor(interceptor) {
        this.responseInterceptor = interceptor;
    }

    /**
     * Make HTTP request
     * @param {string} method - HTTP method
     * @param {string} url - Request URL
     * @param {Object} options - Request options
     * @returns {Promise<Object>} Response object
     */
    async request(method, url, options = {}) {
        const fullUrl = this.buildUrl(url);
        const requestOptions = this.buildRequestOptions(method, options);

        let lastError;

        // Retry logic
        for (let attempt = 0; attempt <= this.options.retries; attempt++) {
            try {
                const response = await this.context.request[method.toLowerCase()](fullUrl, requestOptions);

                return {
                    status: response.status(),
                    statusText: response.statusText(),
                    headers: response.headers(),
                    data: await this.parseResponseData(response),
                    responseTime: Date.now() - (requestOptions.startTime || Date.now()),
                    url: fullUrl,
                    method: method.toUpperCase()
                };
            } catch (error) {
                lastError = error;

                if (attempt < this.options.retries) {
                    await this.delay(this.options.retryDelay * Math.pow(2, attempt));
                    console.log(`Request failed, retrying... (attempt ${attempt + 1}/${this.options.retries})`);
                }
            }
        }

        throw lastError;
    }

    /**
     * GET request
     * @param {string} url - Request URL
     * @param {Object} options - Request options
     * @returns {Promise<Object>} Response object
     */
    async get(url, options = {}) {
        return this.request('GET', url, options);
    }

    /**
     * POST request
     * @param {string} url - Request URL
     * @param {Object} data - Request data
     * @param {Object} options - Request options
     * @returns {Promise<Object>} Response object
     */
    async post(url, data = null, options = {}) {
        return this.request('POST', url, { ...options, data });
    }

    /**
     * PUT request
     * @param {string} url - Request URL
     * @param {Object} data - Request data
     * @param {Object} options - Request options
     * @returns {Promise<Object>} Response object
     */
    async put(url, data = null, options = {}) {
        return this.request('PUT', url, { ...options, data });
    }

    /**
     * PATCH request
     * @param {string} url - Request URL
     * @param {Object} data - Request data
     * @param {Object} options - Request options
     * @returns {Promise<Object>} Response object
     */
    async patch(url, data = null, options = {}) {
        return this.request('PATCH', url, { ...options, data });
    }

    /**
     * DELETE request
     * @param {string} url - Request URL
     * @param {Object} options - Request options
     * @returns {Promise<Object>} Response object
     */
    async delete(url, options = {}) {
        return this.request('DELETE', url, options);
    }

    /**
     * Upload file
     * @param {string} url - Upload URL
     * @param {string|Buffer} file - File path or buffer
     * @param {Object} options - Upload options
     * @returns {Promise<Object>} Response object
     */
    async upload(url, file, options = {}) {
        const formData = new FormData();
        formData.append('file', file);

        return this.post(url, formData, {
            ...options,
            headers: {
                'Content-Type': 'multipart/form-data',
                ...options.headers
            }
        });
    }

    /**
     * Download file
     * @param {string} url - Download URL
     * @param {Object} options - Download options
     * @returns {Promise<Buffer>} File buffer
     */
    async download(url, options = {}) {
        const response = await this.get(url, {
            ...options,
            responseType: 'buffer'
        });

        return response.data;
    }

    /**
     * Test API endpoint
     * @param {string} endpoint - API endpoint
     * @param {Object} testData - Test data
     * @returns {Promise<Object>} Test results
     */
    async testEndpoint(endpoint, testData = {}) {
        const results = {
            endpoint,
            tests: [],
            summary: {
                total: 0,
                passed: 0,
                failed: 0
            }
        };

        // Test different HTTP methods
        const methods = ['GET', 'POST', 'PUT', 'PATCH', 'DELETE'];

        for (const method of methods) {
            try {
                const startTime = Date.now();
                let response;

                switch (method) {
                    case 'GET':
                        response = await this.get(endpoint, testData.options);
                        break;
                    case 'POST':
                        response = await this.post(endpoint, testData.body, testData.options);
                        break;
                    case 'PUT':
                        response = await this.put(endpoint, testData.body, testData.options);
                        break;
                    case 'PATCH':
                        response = await this.patch(endpoint, testData.body, testData.options);
                        break;
                    case 'DELETE':
                        response = await this.delete(endpoint, testData.options);
                        break;
                }

                const endTime = Date.now();

                const testResult = {
                    method,
                    status: response.status,
                    responseTime: endTime - startTime,
                    success: response.status < 400,
                    error: null,
                    data: response.data
                };

                results.tests.push(testResult);
                results.summary.total++;

                if (testResult.success) {
                    results.summary.passed++;
                } else {
                    results.summary.failed++;
                }

            } catch (error) {
                const testResult = {
                    method,
                    status: 0,
                    responseTime: 0,
                    success: false,
                    error: error.message,
                    data: null
                };

                results.tests.push(testResult);
                results.summary.total++;
                results.summary.failed++;
            }
        }

        return results;
    }

    /**
     * Test API performance
     * @param {string} endpoint - API endpoint
     * @param {number} requests - Number of requests
     * @param {Object} options - Test options
     * @returns {Promise<Object>} Performance results
     */
    async testPerformance(endpoint, requests = 100, options = {}) {
        const results = {
            endpoint,
            requests,
            results: [],
            summary: {
                totalRequests: 0,
                successfulRequests: 0,
                failedRequests: 0,
                averageResponseTime: 0,
                minResponseTime: Infinity,
                maxResponseTime: 0,
                totalTime: 0
            }
        };

        const startTime = Date.now();
        const promises = [];

        // Create concurrent requests
        for (let i = 0; i < requests; i++) {
            const promise = this.makeRequestWithTiming(endpoint, options)
                .then(result => ({ success: true, ...result, requestId: i }))
                .catch(error => ({ success: false, error: error.message, requestId: i }));

            promises.push(promise);
        }

        // Execute all requests
        const responses = await Promise.allSettled(promises);
        const endTime = Date.now();

        // Process results
        responses.forEach(result => {
            if (result.status === 'fulfilled') {
                const response = result.value;
                results.results.push(response);
                results.summary.totalRequests++;

                if (response.success) {
                    results.summary.successfulRequests++;
                    results.summary.minResponseTime = Math.min(results.summary.minResponseTime, response.responseTime);
                    results.summary.maxResponseTime = Math.max(results.summary.maxResponseTime, response.responseTime);
                } else {
                    results.summary.failedRequests++;
                }
            }
        });

        // Calculate summary statistics
        results.summary.totalTime = endTime - startTime;
        const successfulResults = results.results.filter(r => r.success);
        if (successfulResults.length > 0) {
            results.summary.averageResponseTime = successfulResults.reduce((sum, r) => sum + r.responseTime, 0) / successfulResults.length;
        }

        return results;
    }

    /**
     * Validate API response
     * @param {Object} response - API response
     * @param {Object} schema - Expected schema
     * @returns {Object} Validation results
     */
    validateResponse(response, schema) {
        const validation = {
            valid: true,
            errors: [],
            warnings: []
        };

        // Status code validation
        if (schema.status && response.status !== schema.status) {
            validation.valid = false;
            validation.errors.push(`Expected status ${schema.status}, got ${response.status}`);
        }

        // Header validation
        if (schema.headers) {
            for (const [header, expectedValue] of Object.entries(schema.headers)) {
                const actualValue = response.headers[header.toLowerCase()];
                if (actualValue !== expectedValue) {
                    validation.warnings.push(`Header ${header}: expected "${expectedValue}", got "${actualValue}"`);
                }
            }
        }

        // Response time validation
        if (schema.maxResponseTime && response.responseTime > schema.maxResponseTime) {
            validation.warnings.push(`Response time ${response.responseTime}ms exceeds maximum ${schema.maxResponseTime}ms`);
        }

        // Data structure validation (basic)
        if (schema.dataStructure && response.data) {
            const dataValidation = this.validateDataStructure(response.data, schema.dataStructure);
            validation.errors.push(...dataValidation.errors);
            validation.warnings.push(...dataValidation.warnings);
        }

        return validation;
    }

    /**
     * Batch API requests
     * @param {Array} requests - Array of request configurations
     * @returns {Promise<Array>} Array of responses
     */
    async batchRequests(requests) {
        const promises = requests.map(async (request) => {
            try {
                const response = await this.request(
                    request.method,
                    request.url,
                    request.options
                );
                return { success: true, ...response, requestId: request.id };
            } catch (error) {
                return { success: false, error: error.message, requestId: request.id };
            }
        });

        return Promise.allSettled(promises);
    }

    /**
     * Monitor API health
     * @param {Array} endpoints - Endpoints to monitor
     * @param {Object} options - Monitoring options
     * @returns {Promise<Object>} Health status
     */
    async monitorHealth(endpoints, options = {}) {
        const health = {
            timestamp: new Date().toISOString(),
            endpoints: [],
            summary: {
                total: endpoints.length,
                healthy: 0,
                unhealthy: 0
            }
        };

        const promises = endpoints.map(async (endpoint) => {
            try {
                const response = await this.get(endpoint, { timeout: 5000 });
                const isHealthy = response.status >= 200 && response.status < 400;

                return {
                    endpoint,
                    healthy: isHealthy,
                    status: response.status,
                    responseTime: response.responseTime,
                    error: null
                };
            } catch (error) {
                return {
                    endpoint,
                    healthy: false,
                    status: 0,
                    responseTime: 0,
                    error: error.message
                };
            }
        });

        const results = await Promise.allSettled(promises);

        results.forEach(result => {
            if (result.status === 'fulfilled') {
                health.endpoints.push(result.value);
                if (result.value.healthy) {
                    health.summary.healthy++;
                } else {
                    health.summary.unhealthy++;
                }
            }
        });

        return health;
    }

    // Private helper methods

    buildUrl(url) {
        if (url.startsWith('http')) {
            return url;
        }

        const baseURL = this.options.baseURL.endsWith('/')
            ? this.options.baseURL.slice(0, -1)
            : this.options.baseURL;

        const path = url.startsWith('/') ? url : `/${url}`;
        return `${baseURL}${path}`;
    }

    buildRequestOptions(method, options) {
        const requestOptions = {
            timeout: this.options.timeout,
            startTime: Date.now(),
            ...options
        };

        // Add headers
        if (options.headers) {
            requestOptions.headers = { ...this.options.defaultHeaders, ...options.headers };
        } else {
            requestOptions.headers = { ...this.options.defaultHeaders };
        }

        // Add auth token
        if (this.authToken && !requestOptions.headers.Authorization) {
            requestOptions.headers.Authorization = `Bearer ${this.authToken}`;
        }

        // Handle data for different content types
        if (options.data) {
            if (requestOptions.headers['Content-Type'] === 'application/json') {
                requestOptions.data = JSON.stringify(options.data);
            } else if (requestOptions.headers['Content-Type'] === 'application/x-www-form-urlencoded') {
                requestOptions.data = new URLSearchParams(options.data).toString();
            } else {
                requestOptions.data = options.data;
            }
        }

        return requestOptions;
    }

    async parseResponseData(response) {
        const contentType = response.headers()['content-type'] || '';

        try {
            if (contentType.includes('application/json')) {
                return await response.json();
            } else if (contentType.includes('text/')) {
                return await response.text();
            } else {
                return await response.buffer();
            }
        } catch (error) {
            console.warn('Failed to parse response data:', error.message);
            return null;
        }
    }

    async makeRequestWithTiming(endpoint, options) {
        const startTime = Date.now();
        const response = await this.get(endpoint, options);
        const endTime = Date.now();

        return {
            ...response,
            responseTime: endTime - startTime
        };
    }

    validateDataStructure(data, structure) {
        const validation = {
            errors: [],
            warnings: []
        };

        // Basic structure validation
        for (const [key, expectedType] of Object.entries(structure)) {
            if (!(key in data)) {
                validation.errors.push(`Missing required field: ${key}`);
            } else if (typeof data[key] !== expectedType) {
                validation.errors.push(`Field ${key}: expected ${expectedType}, got ${typeof data[key]}`);
            }
        }

        return validation;
    }

    delay(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }
}