/**
 * Performance Monitor for Playwright Enterprise Framework
 * Comprehensive performance monitoring and analysis
 */
export class PerformanceMonitor {
    constructor(page, options = {}) {
        this.page = page;
        this.options = {
            enableMetrics: true,
            enableNetworkMonitoring: true,
            enableMemoryMonitoring: true,
            enableTimingMonitoring: true,
            sampleInterval: 1000,
            maxSamples: 1000,
            ...options
        };
        this.metrics = new Map();
        this.networkMetrics = [];
        this.memoryMetrics = [];
        this.timingMetrics = [];
        this.isMonitoring = false;
        this.monitoringInterval = null;
        this.setupPerformanceMonitoring();
    }

    /**
     * Setup performance monitoring
     */
    setupPerformanceMonitoring() {
        if (this.options.enableNetworkMonitoring) {
            this.setupNetworkMonitoring();
        }

        if (this.options.enableMemoryMonitoring) {
            this.setupMemoryMonitoring();
        }

        if (this.options.enableTimingMonitoring) {
            this.setupTimingMonitoring();
        }
    }

    /**
     * Start performance monitoring
     */
    async startMonitoring() {
        if (this.isMonitoring) {
            return;
        }

        this.isMonitoring = true;
        this.startTime = Date.now();

        // Start continuous monitoring
        this.monitoringInterval = setInterval(() => {
            this.collectMetrics();
        }, this.options.sampleInterval);

        console.log('Performance monitoring started');
    }

    /**
     * Stop performance monitoring
     */
    stopMonitoring() {
        if (!this.isMonitoring) {
            return;
        }

        this.isMonitoring = false;
        this.endTime = Date.now();

        if (this.monitoringInterval) {
            clearInterval(this.monitoringInterval);
            this.monitoringInterval = null;
        }

        console.log('Performance monitoring stopped');
    }

    /**
     * Start timing measurement
     * @param {string} name - Timing name
     * @returns {Promise<void>}
     */
    async startTiming(name) {
        this.metrics.set(`${name}_start`, Date.now());
    }

    /**
     * End timing measurement
     * @param {string} name - Timing name
     * @returns {Promise<number>} Duration in milliseconds
     */
    async endTiming(name) {
        const startTime = this.metrics.get(`${name}_start`);
        if (!startTime) {
            console.warn(`No start time found for timing: ${name}`);
            return 0;
        }

        const endTime = Date.now();
        const duration = endTime - startTime;

        this.metrics.set(`${name}_duration`, duration);
        this.metrics.set(`${name}_end`, endTime);

        // Add to timing metrics array
        this.timingMetrics.push({
            name,
            startTime,
            endTime,
            duration,
            timestamp: new Date().toISOString()
        });

        return duration;
    }

    /**
     * Measure page load performance
     * @param {string} url - URL to measure
     * @returns {Promise<Object>} Performance metrics
     */
    async measurePageLoad(url) {
        await this.startTiming('page-load');

        const navigationStart = Date.now();

        // Navigate to page
        await this.page.goto(url, { waitUntil: 'networkidle' });

        const navigationEnd = Date.now();

        // Get performance metrics from browser
        const performanceMetrics = await this.page.evaluate(() => {
            const navigation = performance.getEntriesByType('navigation')[0];
            const paint = performance.getEntriesByType('paint');
            const resources = performance.getEntriesByType('resource');

            return {
                navigation: {
                    domContentLoaded: navigation.domContentLoadedEventEnd - navigation.domContentLoadedEventStart,
                    loadComplete: navigation.loadEventEnd - navigation.loadEventStart,
                    totalLoadTime: navigation.loadEventEnd - navigation.navigationStart,
                    domInteractive: navigation.domInteractive - navigation.navigationStart,
                    firstByte: navigation.responseStart - navigation.navigationStart
                },
                paint: {
                    firstPaint: paint.find(p => p.name === 'first-paint')?.startTime || 0,
                    firstContentfulPaint: paint.find(p => p.name === 'first-contentful-paint')?.startTime || 0
                },
                resources: {
                    count: resources.length,
                    totalSize: resources.reduce((sum, r) => sum + (r.transferSize || 0), 0),
                    averageSize: resources.length > 0 ? resources.reduce((sum, r) => sum + (r.transferSize || 0), 0) / resources.length : 0
                }
            };
        });

        const loadDuration = await this.endTiming('page-load');

        return {
            url,
            loadDuration,
            navigationMetrics: performanceMetrics.navigation,
            paintMetrics: performanceMetrics.paint,
            resourceMetrics: performanceMetrics.resources,
            timestamp: new Date().toISOString()
        };
    }

    /**
     * Measure API call performance
     * @param {string} url - API URL
     * @param {Object} options - Request options
     * @returns {Promise<Object>} API performance metrics
     */
    async measureApiCall(url, options = {}) {
        await this.startTiming('api-call');

        const startTime = Date.now();

        try {
            const response = await this.page.request.get(url, options);
            const endTime = Date.now();
            const duration = await this.endTiming('api-call');

            return {
                url,
                method: options.method || 'GET',
                status: response.status(),
                duration,
                responseSize: response.headers()['content-length'] || 0,
                timestamp: new Date().toISOString(),
                success: response.status() < 400
            };
        } catch (error) {
            const duration = await this.endTiming('api-call');

            return {
                url,
                method: options.method || 'GET',
                status: 0,
                duration,
                error: error.message,
                timestamp: new Date().toISOString(),
                success: false
            };
        }
    }

    /**
     * Measure element interaction performance
     * @param {string} selector - Element selector
     * @param {string} action - Action type
     * @returns {Promise<Object>} Interaction performance metrics
     */
    async measureElementInteraction(selector, action = 'click') {
        await this.startTiming(`element-${action}`);

        try {
            const element = this.page.locator(selector).first();
            await element.waitFor({ timeout: 5000 });

            const startTime = Date.now();

            switch (action) {
                case 'click':
                    await element.click();
                    break;
                case 'hover':
                    await element.hover();
                    break;
                case 'fill':
                    await element.fill('test');
                    break;
                case 'select':
                    await element.selectOption('option1');
                    break;
                default:
                    await element.click();
            }

            await this.page.waitForTimeout(100); // Small delay to capture any effects

            const duration = await this.endTiming(`element-${action}`);

            return {
                selector,
                action,
                duration,
                timestamp: new Date().toISOString(),
                success: true
            };
        } catch (error) {
            const duration = await this.endTiming(`element-${action}`);

            return {
                selector,
                action,
                duration,
                error: error.message,
                timestamp: new Date().toISOString(),
                success: false
            };
        }
    }

    /**
     * Measure scroll performance
     * @param {Object} options - Scroll options
     * @returns {Promise<Object>} Scroll performance metrics
     */
    async measureScroll(options = {}) {
        await this.startTiming('scroll');

        const scrollDistance = options.distance || 1000;
        const scrollSteps = options.steps || 10;
        const stepDelay = options.stepDelay || 50;

        try {
            const startTime = Date.now();

            for (let i = 0; i < scrollSteps; i++) {
                await this.page.evaluate((distance, steps, currentStep) => {
                    window.scrollBy(0, distance / steps);
                }, scrollDistance, scrollSteps, i);

                await this.page.waitForTimeout(stepDelay);
            }

            const duration = await this.endTiming('scroll');

            return {
                scrollDistance,
                scrollSteps,
                duration,
                averageStepTime: duration / scrollSteps,
                timestamp: new Date().toISOString(),
                success: true
            };
        } catch (error) {
            const duration = await this.endTiming('scroll');

            return {
                scrollDistance,
                scrollSteps,
                duration,
                error: error.message,
                timestamp: new Date().toISOString(),
                success: false
            };
        }
    }

    /**
     * Setup network monitoring
     */
    setupNetworkMonitoring() {
        this.page.on('request', (request) => {
            const networkData = {
                type: 'request',
                url: request.url(),
                method: request.method(),
                headers: request.headers(),
                timestamp: Date.now()
            };

            this.networkMetrics.push(networkData);
            this.limitMetricsArray(this.networkMetrics);
        });

        this.page.on('response', (response) => {
            const networkData = {
                type: 'response',
                url: response.url(),
                status: response.status(),
                statusText: response.statusText(),
                headers: response.headers(),
                timestamp: Date.now()
            };

            this.networkMetrics.push(networkData);
            this.limitMetricsArray(this.networkMetrics);
        });

        this.page.on('requestfailed', (request) => {
            const networkData = {
                type: 'failed',
                url: request.url(),
                method: request.method(),
                failure: request.failure(),
                timestamp: Date.now()
            };

            this.networkMetrics.push(networkData);
            this.limitMetricsArray(this.networkMetrics);
        });
    }

    /**
     * Setup memory monitoring
     */
    setupMemoryMonitoring() {
        // Memory monitoring is limited in Playwright
        // We can only monitor what's available through page.evaluate
        console.log('Memory monitoring setup (limited in Playwright)');
    }

    /**
     * Setup timing monitoring
     */
    setupTimingMonitoring() {
        // Timing monitoring is handled by the timing methods
        console.log('Timing monitoring setup');
    }

    /**
     * Collect current metrics
     */
    async collectMetrics() {
        if (!this.isMonitoring) {
            return;
        }

        try {
            // Collect browser performance metrics
            const browserMetrics = await this.page.evaluate(() => {
                const memory = performance.memory || {};
                const timing = performance.timing || {};

                return {
                    memory: {
                        usedJSHeapSize: memory.usedJSHeapSize || 0,
                        totalJSHeapSize: memory.totalJSHeapSize || 0,
                        jsHeapSizeLimit: memory.jsHeapSizeLimit || 0
                    },
                    timing: {
                        navigationStart: timing.navigationStart || 0,
                        loadEventEnd: timing.loadEventEnd || 0,
                        domContentLoadedEventEnd: timing.domContentLoadedEventEnd || 0
                    }
                };
            });

            const metricsData = {
                timestamp: Date.now(),
                browserMetrics,
                networkRequests: this.getNetworkRequestsCount(),
                activeConnections: this.getActiveConnectionsCount()
            };

            this.memoryMetrics.push(metricsData);
            this.limitMetricsArray(this.memoryMetrics);

        } catch (error) {
            console.warn('Failed to collect metrics:', error.message);
        }
    }

    /**
     * Get performance report
     * @returns {Object} Performance report
     */
    generateReport() {
        const report = {
            summary: {
                monitoringDuration: this.isMonitoring ? Date.now() - this.startTime : this.endTime - this.startTime,
                totalTimings: this.timingMetrics.length,
                totalNetworkRequests: this.networkMetrics.length,
                totalMemorySamples: this.memoryMetrics.length
            },
            timings: this.analyzeTimings(),
            network: this.analyzeNetwork(),
            memory: this.analyzeMemory(),
            recommendations: this.generateRecommendations(),
            generatedAt: new Date().toISOString()
        };

        return report;
    }

    /**
     * Analyze timing metrics
     * @returns {Object} Timing analysis
     */
    analyzeTimings() {
        if (this.timingMetrics.length === 0) {
            return { message: 'No timing data available' };
        }

        const durations = this.timingMetrics.map(t => t.duration);
        const names = [...new Set(this.timingMetrics.map(t => t.name))];

        const analysis = {
            totalTimings: this.timingMetrics.length,
            uniqueTimingNames: names,
            overallStats: {
                average: durations.reduce((a, b) => a + b, 0) / durations.length,
                min: Math.min(...durations),
                max: Math.max(...durations),
                median: this.calculateMedian(durations)
            },
            byTiming: {}
        };

        // Analyze each timing type
        names.forEach(name => {
            const timings = this.timingMetrics.filter(t => t.name === name);
            const timingDurations = timings.map(t => t.duration);

            analysis.byTiming[name] = {
                count: timings.length,
                average: timingDurations.reduce((a, b) => a + b, 0) / timingDurations.length,
                min: Math.min(...timingDurations),
                max: Math.max(...timingDurations),
                median: this.calculateMedian(timingDurations)
            };
        });

        return analysis;
    }

    /**
     * Analyze network metrics
     * @returns {Object} Network analysis
     */
    analyzeNetwork() {
        if (this.networkMetrics.length === 0) {
            return { message: 'No network data available' };
        }

        const requests = this.networkMetrics.filter(m => m.type === 'request');
        const responses = this.networkMetrics.filter(m => m.type === 'response');
        const failures = this.networkMetrics.filter(m => m.type === 'failed');

        const analysis = {
            totalRequests: requests.length,
            totalResponses: responses.length,
            totalFailures: failures.length,
            successRate: requests.length > 0 ? (responses.length / requests.length) * 100 : 0,
            failureRate: requests.length > 0 ? (failures.length / requests.length) * 100 : 0,
            statusCodes: this.analyzeStatusCodes(responses),
            requestMethods: this.analyzeRequestMethods(requests),
            domains: this.analyzeDomains(requests)
        };

        return analysis;
    }

    /**
     * Analyze memory metrics
     * @returns {Object} Memory analysis
     */
    analyzeMemory() {
        if (this.memoryMetrics.length === 0) {
            return { message: 'No memory data available' };
        }

        const memorySamples = this.memoryMetrics.map(m => m.browserMetrics?.memory || {});
        const usedHeapSizes = memorySamples.map(m => m.usedJSHeapSize || 0).filter(size => size > 0);

        if (usedHeapSizes.length === 0) {
            return { message: 'No memory usage data available' };
        }

        return {
            totalSamples: memorySamples.length,
            heapStats: {
                average: usedHeapSizes.reduce((a, b) => a + b, 0) / usedHeapSizes.length,
                min: Math.min(...usedHeapSizes),
                max: Math.max(...usedHeapSizes),
                median: this.calculateMedian(usedHeapSizes)
            },
            memoryTrend: this.calculateMemoryTrend(usedHeapSizes)
        };
    }

    /**
     * Generate performance recommendations
     * @returns {Array} Array of recommendations
     */
    generateRecommendations() {
        const recommendations = [];
        const timingAnalysis = this.analyzeTimings();
        const networkAnalysis = this.analyzeNetwork();
        const memoryAnalysis = this.analyzeMemory();

        // Timing recommendations
        if (timingAnalysis.overallStats?.average > 3000) {
            recommendations.push({
                category: 'Performance',
                severity: 'High',
                message: 'Average timing is above 3 seconds. Consider optimizing slow operations.',
                metric: `Average: ${timingAnalysis.overallStats.average.toFixed(2)}ms`
            });
        }

        // Network recommendations
        if (networkAnalysis.failureRate > 5) {
            recommendations.push({
                category: 'Network',
                severity: 'Medium',
                message: 'High network failure rate detected.',
                metric: `Failure rate: ${networkAnalysis.failureRate.toFixed(2)}%`
            });
        }

        // Memory recommendations
        if (memoryAnalysis.heapStats?.average > 50 * 1024 * 1024) {
            recommendations.push({
                category: 'Memory',
                severity: 'Medium',
                message: 'High memory usage detected.',
                metric: `Average: ${(memoryAnalysis.heapStats.average / 1024 / 1024).toFixed(2)}MB`
            });
        }

        return recommendations;
    }

    // Helper methods

    getNetworkRequestsCount() {
        return this.networkMetrics.filter(m => m.type === 'request').length;
    }

    getActiveConnectionsCount() {
        // This is a simplified calculation
        const requests = this.networkMetrics.filter(m => m.type === 'request');
        const responses = this.networkMetrics.filter(m => m.type === 'response');
        return requests.length - responses.length;
    }

    analyzeStatusCodes(responses) {
        const statusCounts = {};
        responses.forEach(response => {
            const status = Math.floor(response.status / 100) * 100; // Group by hundreds
            statusCounts[status] = (statusCounts[status] || 0) + 1;
        });
        return statusCounts;
    }

    analyzeRequestMethods(requests) {
        const methodCounts = {};
        requests.forEach(request => {
            methodCounts[request.method] = (methodCounts[request.method] || 0) + 1;
        });
        return methodCounts;
    }

    analyzeDomains(requests) {
        const domainCounts = {};
        requests.forEach(request => {
            try {
                const url = new URL(request.url);
                domainCounts[url.hostname] = (domainCounts[url.hostname] || 0) + 1;
            } catch (error) {
                // Invalid URL
            }
        });
        return domainCounts;
    }

    calculateMedian(values) {
        const sorted = [...values].sort((a, b) => a - b);
        const mid = Math.floor(sorted.length / 2);
        return sorted.length % 2 === 0 ? (sorted[mid - 1] + sorted[mid]) / 2 : sorted[mid];
    }

    calculateMemoryTrend(heapSizes) {
        if (heapSizes.length < 2) {
            return 'insufficient_data';
        }

        const first = heapSizes[0];
        const last = heapSizes[heapSizes.length - 1];
        const change = last - first;
        const percentChange = (change / first) * 100;

        if (percentChange > 10) {
            return 'increasing';
        } else if (percentChange < -10) {
            return 'decreasing';
        } else {
            return 'stable';
        }
    }

    limitMetricsArray(array) {
        if (array.length > this.options.maxSamples) {
            array.splice(0, array.length - this.options.maxSamples);
        }
    }

    /**
     * Clear all metrics
     */
    clearMetrics() {
        this.metrics.clear();
        this.networkMetrics = [];
        this.memoryMetrics = [];
        this.timingMetrics = [];
    }

    /**
     * Get current metrics
     * @returns {Object} Current metrics
     */
    getCurrentMetrics() {
        return {
            metrics: Object.fromEntries(this.metrics),
            networkCount: this.networkMetrics.length,
            memoryCount: this.memoryMetrics.length,
            timingCount: this.timingMetrics.length,
            isMonitoring: this.isMonitoring
        };
    }
}