/**
 * Screenshot Manager for Playwright Enterprise Framework
 * Advanced screenshot capture and management system
 */
export class ScreenshotManager {
    constructor(page, options = {}) {
        this.page = page;
        this.options = {
            basePath: './screenshots',
            format: 'png',
            quality: 90,
            fullPage: false,
            animations: 'disabled',
            clip: null,
            mask: [],
            ...options
        };
        this.screenshots = [];
        this.setupScreenshotHandling();
    }

    /**
     * Setup screenshot handling
     */
    setupScreenshotHandling() {
        // Create screenshots directory if it doesn't exist
        this.ensureDirectoryExists();

        // Setup automatic screenshot on test failure
        this.page.on('pageerror', async (error) => {
            await this.captureScreenshot('error', {
                description: `Page error: ${error.message}`,
                fullPage: true
            });
        });
    }

    /**
     * Capture screenshot
     * @param {string} name - Screenshot name
     * @param {Object} options - Screenshot options
     * @returns {Promise<string>} Screenshot path
     */
    async captureScreenshot(name, options = {}) {
        const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
        const filename = `${name}-${timestamp}.${this.options.format}`;
        const filepath = `${this.options.basePath}/${filename}`;

        const screenshotOptions = {
            path: filepath,
            format: this.options.format,
            quality: this.options.quality,
            fullPage: options.fullPage || this.options.fullPage,
            animations: this.options.animations,
            clip: options.clip || this.options.clip,
            mask: options.mask || this.options.mask,
            ...options
        };

        try {
            await this.page.screenshot(screenshotOptions);

            const screenshotInfo = {
                name,
                filename,
                filepath,
                timestamp: new Date().toISOString(),
                options: screenshotOptions,
                description: options.description || '',
                metadata: options.metadata || {}
            };

            this.screenshots.push(screenshotInfo);

            console.log(`Screenshot captured: ${filename}`);
            return filepath;
        } catch (error) {
            console.error(`Failed to capture screenshot ${name}:`, error);
            throw error;
        }
    }

    /**
     * Capture screenshot of specific element
     * @param {string} selector - Element selector
     * @param {string} name - Screenshot name
     * @param {Object} options - Screenshot options
     * @returns {Promise<string>} Screenshot path
     */
    async captureElementScreenshot(selector, name, options = {}) {
        try {
            const element = await this.page.locator(selector).first();
            await element.waitFor({ timeout: 5000 });

            const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
            const filename = `${name}-element-${timestamp}.${this.options.format}`;
            const filepath = `${this.options.basePath}/${filename}`;

            const screenshotOptions = {
                path: filepath,
                format: this.options.format,
                quality: this.options.quality,
                animations: this.options.animations,
                ...options
            };

            await element.screenshot(screenshotOptions);

            const screenshotInfo = {
                name,
                filename,
                filepath,
                selector,
                type: 'element',
                timestamp: new Date().toISOString(),
                options: screenshotOptions,
                description: options.description || `Element screenshot: ${selector}`,
                metadata: options.metadata || {}
            };

            this.screenshots.push(screenshotInfo);

            console.log(`Element screenshot captured: ${filename}`);
            return filepath;
        } catch (error) {
            console.error(`Failed to capture element screenshot for ${selector}:`, error);
            throw error;
        }
    }

    /**
     * Capture screenshot before action
     * @param {string} action - Action description
     * @param {Object} options - Screenshot options
     * @returns {Promise<string>} Screenshot path
     */
    async captureBeforeAction(action, options = {}) {
        return this.captureScreenshot(`before-${action}`, {
            description: `Before: ${action}`,
            ...options
        });
    }

    /**
     * Capture screenshot after action
     * @param {string} action - Action description
     * @param {Object} options - Screenshot options
     * @returns {Promise<string>} Screenshot path
     */
    async captureAfterAction(action, options = {}) {
        return this.captureScreenshot(`after-${action}`, {
            description: `After: ${action}`,
            ...options
        });
    }

    /**
     * Capture screenshot on failure
     * @param {string} testName - Test name
     * @param {Error} error - Error object
     * @param {Object} options - Screenshot options
     * @returns {Promise<string>} Screenshot path
     */
    async captureOnFailure(testName, error, options = {}) {
        const errorName = error.name || 'Error';
        const errorMessage = error.message || 'Unknown error';

        return this.captureScreenshot(`failure-${testName}`, {
            description: `Test failure: ${errorName} - ${errorMessage}`,
            fullPage: true,
            metadata: {
                testName,
                errorName,
                errorMessage,
                stack: error.stack
            },
            ...options
        });
    }

    /**
     * Capture screenshot with comparison
     * @param {string} name - Screenshot name
     * @param {string} baselineName - Baseline screenshot name
     * @param {Object} options - Screenshot options
     * @returns {Promise<Object>} Comparison result
     */
    async captureWithComparison(name, baselineName, options = {}) {
        const currentPath = await this.captureScreenshot(name, options);

        try {
            const comparison = await this.compareScreenshots(currentPath, baselineName, options);

            const comparisonInfo = {
                name,
                baselineName,
                currentPath,
                comparison,
                timestamp: new Date().toISOString(),
                passed: comparison.difference < (options.threshold || 0.1)
            };

            return comparisonInfo;
        } catch (error) {
            console.error(`Failed to compare screenshots for ${name}:`, error);
            return {
                name,
                baselineName,
                currentPath,
                comparison: null,
                error: error.message,
                timestamp: new Date().toISOString(),
                passed: false
            };
        }
    }

    /**
     * Capture screenshot sequence
     * @param {string} sequenceName - Sequence name
     * @param {Array} actions - Array of actions to capture
     * @param {Object} options - Screenshot options
     * @returns {Promise<Array>} Array of screenshot paths
     */
    async captureSequence(sequenceName, actions, options = {}) {
        const screenshots = [];

        for (let i = 0; i < actions.length; i++) {
            const action = actions[i];
            const stepName = `${sequenceName}-step-${i + 1}`;

            try {
                // Capture before action
                const beforePath = await this.captureBeforeAction(stepName, {
                    description: `Before: ${action.description}`,
                    ...options
                });

                // Execute action
                if (action.execute) {
                    await action.execute();
                    await this.page.waitForTimeout(options.waitTime || 1000);
                }

                // Capture after action
                const afterPath = await this.captureAfterAction(stepName, {
                    description: `After: ${action.description}`,
                    ...options
                });

                screenshots.push({
                    step: i + 1,
                    action: action.description,
                    beforePath,
                    afterPath,
                    timestamp: new Date().toISOString()
                });

            } catch (error) {
                // Capture failure screenshot
                const failurePath = await this.captureOnFailure(stepName, error, options);
                screenshots.push({
                    step: i + 1,
                    action: action.description,
                    failurePath,
                    error: error.message,
                    timestamp: new Date().toISOString()
                });

                if (options.stopOnError) {
                    break;
                }
            }
        }

        return screenshots;
    }

    /**
     * Capture responsive screenshots
     * @param {string} name - Screenshot name
     * @param {Array} viewports - Array of viewport configurations
     * @param {Object} options - Screenshot options
     * @returns {Promise<Array>} Array of screenshot paths
     */
    async captureResponsiveScreenshots(name, viewports, options = {}) {
        const screenshots = [];
        const originalViewport = this.page.viewportSize();

        for (const viewport of viewports) {
            try {
                await this.page.setViewportSize(viewport);
                await this.page.waitForTimeout(500); // Wait for layout to adjust

                const viewportName = `${name}-${viewport.width}x${viewport.height}`;
                const screenshotPath = await this.captureScreenshot(viewportName, {
                    description: `Responsive screenshot: ${viewport.width}x${viewport.height}`,
                    metadata: { viewport },
                    ...options
                });

                screenshots.push({
                    viewport,
                    path: screenshotPath,
                    timestamp: new Date().toISOString()
                });

            } catch (error) {
                console.error(`Failed to capture responsive screenshot for ${viewport.width}x${viewport.height}:`, error);
            }
        }

        // Restore original viewport
        if (originalViewport) {
            await this.page.setViewportSize(originalViewport);
        }

        return screenshots;
    }

    /**
     * Capture screenshot with masking
     * @param {string} name - Screenshot name
     * @param {Array} selectors - Selectors to mask
     * @param {Object} options - Screenshot options
     * @returns {Promise<string>} Screenshot path
     */
    async captureWithMasking(name, selectors, options = {}) {
        const maskElements = [];

        // Create masks for specified selectors
        for (const selector of selectors) {
            try {
                const elements = await this.page.locator(selector).all();
                for (const element of elements) {
                    const boundingBox = await element.boundingBox();
                    if (boundingBox) {
                        maskElements.push(boundingBox);
                    }
                }
            } catch (error) {
                console.warn(`Failed to create mask for selector ${selector}:`, error);
            }
        }

        return this.captureScreenshot(name, {
            mask: maskElements,
            description: `Screenshot with masked elements: ${selectors.join(', ')}`,
            ...options
        });
    }

    /**
     * Compare screenshots
     * @param {string} currentPath - Current screenshot path
     * @param {string} baselinePath - Baseline screenshot path
     * @param {Object} options - Comparison options
     * @returns {Promise<Object>} Comparison result
     */
    async compareScreenshots(currentPath, baselinePath, options = {}) {
        // In a real implementation, this would use image comparison libraries
        // like pixelmatch, looks-same, or similar

        try {
            // Mock comparison result
            const comparison = {
                difference: Math.random() * 0.5, // Mock difference percentage
                match: Math.random() > 0.3, // Mock match result
                diffPath: currentPath.replace('.png', '-diff.png'),
                threshold: options.threshold || 0.1,
                timestamp: new Date().toISOString()
            };

            return comparison;
        } catch (error) {
            throw new Error(`Screenshot comparison failed: ${error.message}`);
        }
    }

    /**
     * Generate screenshot report
     * @returns {Object} Screenshot report
     */
    generateReport() {
        const report = {
            summary: {
                totalScreenshots: this.screenshots.length,
                byType: this.groupScreenshotsByType(),
                byTest: this.groupScreenshotsByTest(),
                totalSize: this.calculateTotalSize()
            },
            screenshots: this.screenshots,
            generatedAt: new Date().toISOString()
        };

        return report;
    }

    /**
     * Clean up old screenshots
     * @param {number} maxAge - Maximum age in days
     * @returns {Promise<number>} Number of files cleaned
     */
    async cleanupOldScreenshots(maxAge = 30) {
        // In a real implementation, this would clean up old screenshot files
        const cutoffDate = new Date();
        cutoffDate.setDate(cutoffDate.getDate() - maxAge);

        const oldScreenshots = this.screenshots.filter(screenshot =>
            new Date(screenshot.timestamp) < cutoffDate
        );

        // Remove from tracking
        this.screenshots = this.screenshots.filter(screenshot =>
            new Date(screenshot.timestamp) >= cutoffDate
        );

        console.log(`Cleaned up ${oldScreenshots.length} old screenshots`);
        return oldScreenshots.length;
    }

    /**
     * Get all screenshots
     * @returns {Array} Array of screenshot info
     */
    getAllScreenshots() {
        return [...this.screenshots];
    }

    /**
     * Get screenshots by name
     * @param {string} name - Screenshot name pattern
     * @returns {Array} Array of matching screenshots
     */
    getScreenshotsByName(name) {
        return this.screenshots.filter(screenshot =>
            screenshot.name.includes(name)
        );
    }

    /**
     * Get screenshots by test
     * @param {string} testName - Test name
     * @returns {Array} Array of test screenshots
     */
    getScreenshotsByTest(testName) {
        return this.screenshots.filter(screenshot =>
            screenshot.metadata.testName === testName
        );
    }

    // Private helper methods

    ensureDirectoryExists() {
        // In a real implementation, this would create the directory
        console.log(`Ensuring screenshot directory exists: ${this.options.basePath}`);
    }

    groupScreenshotsByType() {
        const groups = {};
        this.screenshots.forEach(screenshot => {
            const type = screenshot.type || 'general';
            groups[type] = (groups[type] || 0) + 1;
        });
        return groups;
    }

    groupScreenshotsByTest() {
        const groups = {};
        this.screenshots.forEach(screenshot => {
            const testName = screenshot.metadata.testName || 'unknown';
            groups[testName] = (groups[testName] || 0) + 1;
        });
        return groups;
    }

    calculateTotalSize() {
        // In a real implementation, this would calculate actual file sizes
        return this.screenshots.length * 1024 * 1024; // Mock: 1MB per screenshot
    }
}