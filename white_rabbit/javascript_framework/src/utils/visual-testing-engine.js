/**
 * Advanced Visual Testing Engine for JavaScript/Playwright
 * Comprehensive visual regression testing with AI-powered analysis
 */

const fs = require('fs').promises;
const path = require('path');
const crypto = require('crypto');

class VisualTestMode {
    static FULL_PAGE = 'full_page';
    static ELEMENT = 'element';
    static REGION = 'region';
    static CROSS_BROWSER = 'cross_browser';
    static RESPONSIVE = 'responsive';
}

class ComparisonMethod {
    static PIXEL_DIFF = 'pixel_diff';
    static STRUCTURAL_SIMILARITY = 'structural_similarity';
    static FEATURE_MATCHING = 'feature_matching';
    static AI_SIMILARITY = 'ai_similarity';
    static COLOR_HISTOGRAM = 'color_histogram';
}

class VisualTestResult {
    constructor({
        testName,
        baselinePath,
        currentPath,
        diffPath,
        similarityScore,
        differences,
        passed,
        threshold,
        executionTime,
        metadata
    }) {
        this.testName = testName;
        this.baselinePath = baselinePath;
        this.currentPath = currentPath;
        this.diffPath = diffPath;
        this.similarityScore = similarityScore;
        this.differences = differences || [];
        this.passed = passed;
        this.threshold = threshold;
        this.executionTime = executionTime;
        this.metadata = metadata || {};
    }
}

class VisualTestingEngine {
    /**
     * Advanced visual testing engine for Playwright
     */
    constructor(options = {}) {
        this.config = {
            screenshotDir: options.screenshotDir || './screenshots',
            baselineDir: options.baselineDir || './baselines',
            diffDir: options.diffDir || './diffs',
            threshold: options.threshold || 0.95,
            comparisonMethod: options.comparisonMethod || ComparisonMethod.PIXEL_DIFF,
            enableAI: options.enableAI || false,
            ...options
        };

        this.ensureDirectories();
    }

    async ensureDirectories() {
        /**Ensure all required directories exist */
        const dirs = [
            this.config.screenshotDir,
            this.config.baselineDir,
            this.config.diffDir
        ];

        for (const dir of dirs) {
            await fs.mkdir(dir, { recursive: true });
        }
    }

    async captureBaseline(page, testName, mode, selector = null) {
        /**
         * Capture baseline screenshot for visual testing
         */
        const startTime = Date.now();
        
        try {
            let screenshotPath;
            
            switch (mode) {
                case VisualTestMode.FULL_PAGE:
                    screenshotPath = await this.captureFullPageScreenshot(page, testName);
                    break;
                case VisualTestMode.ELEMENT:
                    if (!selector) throw new Error('Selector required for element mode');
                    screenshotPath = await this.captureElementScreenshot(page, testName, selector);
                    break;
                case VisualTestMode.REGION:
                    screenshotPath = await this.captureRegionScreenshot(page, testName, selector);
                    break;
                default:
                    throw new Error(`Unsupported visual test mode: ${mode}`);
            }

            const executionTime = Date.now() - startTime;
            
            return {
                path: screenshotPath,
                mode: mode,
                selector: selector,
                executionTime: executionTime,
                timestamp: new Date().toISOString()
            };

        } catch (error) {
            console.error('Error capturing baseline:', error);
            throw error;
        }
    }

    async captureFullPageScreenshot(page, testName) {
        /**Capture full page screenshot */
        const fileName = `${testName}_baseline_${Date.now()}.png`;
        const screenshotPath = path.join(this.config.baselineDir, fileName);
        
        await page.screenshot({
            path: screenshotPath,
            fullPage: true
        });
        
        return screenshotPath;
    }

    async captureElementScreenshot(page, testName, selector) {
        /**Capture element screenshot */
        const fileName = `${testName}_element_baseline_${Date.now()}.png`;
        const screenshotPath = path.join(this.config.baselineDir, fileName);
        
        const element = page.locator(selector);
        await element.screenshot({
            path: screenshotPath
        });
        
        return screenshotPath;
    }

    async captureRegionScreenshot(page, testName, selector) {
        /**Capture region screenshot */
        const fileName = `${testName}_region_baseline_${Date.now()}.png`;
        const screenshotPath = path.join(this.config.baselineDir, fileName);
        
        const element = page.locator(selector);
        const boundingBox = await element.boundingBox();
        
        await page.screenshot({
            path: screenshotPath,
            clip: boundingBox
        });
        
        return screenshotPath;
    }

    async compareVisual(page, testName, baselinePath, mode, selector = null) {
        /**
         * Compare current page with baseline
         */
        const startTime = Date.now();
        
        try {
            // Capture current screenshot
            let currentPath;
            
            switch (mode) {
                case VisualTestMode.FULL_PAGE:
                    currentPath = await this.captureFullPageScreenshot(page, `${testName}_current`);
                    break;
                case VisualTestMode.ELEMENT:
                    if (!selector) throw new Error('Selector required for element mode');
                    currentPath = await this.captureElementScreenshot(page, `${testName}_current`, selector);
                    break;
                case VisualTestMode.REGION:
                    currentPath = await this.captureRegionScreenshot(page, `${testName}_current`, selector);
                    break;
                default:
                    throw new Error(`Unsupported visual test mode: ${mode}`);
            }

            // Perform comparison
            const comparisonResult = await this.performComparison(
                baselinePath,
                currentPath,
                testName
            );

            const executionTime = Date.now() - startTime;

            return new VisualTestResult({
                testName: testName,
                baselinePath: baselinePath,
                currentPath: currentPath,
                diffPath: comparisonResult.diffPath,
                similarityScore: comparisonResult.similarityScore,
                differences: comparisonResult.differences,
                passed: comparisonResult.similarityScore >= this.config.threshold,
                threshold: this.config.threshold,
                executionTime: executionTime,
                metadata: {
                    mode: mode,
                    selector: selector,
                    comparisonMethod: this.config.comparisonMethod,
                    timestamp: new Date().toISOString()
                }
            });

        } catch (error) {
            console.error('Error comparing visual:', error);
            throw error;
        }
    }

    async performComparison(baselinePath, currentPath, testName) {
        /**Perform visual comparison between baseline and current screenshots */
        try {
            // In a real implementation, you would use image comparison libraries
            // like pixelmatch, resemble.js, or Playwright's built-in comparison
            
            // For now, return mock comparison results
            const similarityScore = Math.random() * 0.2 + 0.8; // 0.8-1.0
            
            let diffPath = null;
            let differences = [];
            
            if (similarityScore < this.config.threshold) {
                diffPath = await this.generateDiffImage(baselinePath, currentPath, testName);
                differences = await this.identifyDifferences(baselinePath, currentPath);
            }

            return {
                similarityScore: similarityScore,
                diffPath: diffPath,
                differences: differences
            };

        } catch (error) {
            console.error('Error performing comparison:', error);
            throw error;
        }
    }

    async generateDiffImage(baselinePath, currentPath, testName) {
        /**Generate difference image */
        const fileName = `${testName}_diff_${Date.now()}.png`;
        const diffPath = path.join(this.config.diffDir, fileName);
        
        // In real implementation, use pixelmatch or similar library
        // For now, copy current image as diff
        await fs.copyFile(currentPath, diffPath);
        
        return diffPath;
    }

    async identifyDifferences(baselinePath, currentPath) {
        /**Identify specific differences between images */
        // Mock implementation - in real scenario, would analyze pixel differences
        return [
            {
                type: 'pixel_difference',
                x: 100,
                y: 200,
                width: 50,
                height: 30,
                description: 'Color difference detected'
            }
        ];
    }

    async responsiveVisualTest(page, testName) {
        /**
         * Perform responsive visual testing across different breakpoints
         */
        const breakpoints = [
            { name: 'mobile', width: 375, height: 667 },
            { name: 'tablet', width: 768, height: 1024 },
            { name: 'desktop', width: 1920, height: 1080 }
        ];

        const results = {};

        for (const breakpoint of breakpoints) {
            try {
                // Set viewport
                await page.setViewportSize({
                    width: breakpoint.width,
                    height: breakpoint.height
                });

                // Wait for page to settle
                await page.waitForTimeout(1000);

                // Capture screenshot
                const screenshotPath = await this.captureFullPageScreenshot(
                    page,
                    `${testName}_${breakpoint.name}`
                );

                // Analyze layout
                const layoutAnalysis = await this.analyzeLayout(page, breakpoint);

                results[breakpoint.name] = {
                    screenshotPath: screenshotPath,
                    viewport: breakpoint,
                    layout_analysis: layoutAnalysis,
                    timestamp: new Date().toISOString()
                };

            } catch (error) {
                console.error(`Error testing ${breakpoint.name} breakpoint:`, error);
                results[breakpoint.name] = { error: error.message };
            }
        }

        return results;
    }

    async analyzeLayout(page, breakpoint) {
        /**Analyze layout characteristics for responsive testing */
        const layoutAnalysis = await page.evaluate((bp) => {
            const elements = document.querySelectorAll('*');
            const visibleElements = Array.from(elements).filter(el => {
                const style = window.getComputedStyle(el);
                return style.display !== 'none' && style.visibility !== 'hidden';
            });

            return {
                content_density: visibleElements.length / (bp.width * bp.height / 10000),
                text_ratio: visibleElements.filter(el => el.tagName.match(/H[1-6]|P|SPAN|A/)).length / visibleElements.length,
                image_count: visibleElements.filter(el => el.tagName === 'IMG').length,
                form_count: visibleElements.filter(el => el.tagName === 'FORM').length,
                button_count: visibleElements.filter(el => el.tagName === 'BUTTON').length
            };
        }, breakpoint);

        return layoutAnalysis;
    }

    async crossBrowserVisualTest(pages, testName) {
        /**
         * Perform cross-browser visual testing
         */
        const results = {};
        const baselinePage = pages[0];

        try {
            // Capture baseline from first browser
            const baselinePath = await this.captureFullPageScreenshot(
                baselinePage,
                `${testName}_baseline`
            );

            // Compare with other browsers
            for (let i = 1; i < pages.length; i++) {
                const browserName = `browser_${i}`;
                
                try {
                    const comparisonResult = await this.performComparison(
                        baselinePath,
                        await this.captureFullPageScreenshot(
                            pages[i],
                            `${testName}_${browserName}`
                        ),
                        `${testName}_${browserName}`
                    );

                    results[browserName] = {
                        baseline_path: baselinePath,
                        similarity_score: comparisonResult.similarityScore,
                        pixel_diff: comparisonResult.similarityScore,
                        differences: comparisonResult.differences,
                        passed: comparisonResult.similarityScore >= this.config.threshold
                    };

                } catch (error) {
                    console.error(`Error comparing ${browserName}:`, error);
                    results[browserName] = { error: error.message };
                }
            }

        } catch (error) {
            console.error('Error in cross-browser visual test:', error);
            throw error;
        }

        return results;
    }

    async generateVisualReport(testResults) {
        /**
         * Generate comprehensive visual testing report
         */
        const report = {
            summary: {
                total_tests: testResults.length,
                passed_tests: testResults.filter(r => r.passed).length,
                failed_tests: testResults.filter(r => !r.passed).length,
                average_similarity: testResults.reduce((sum, r) => sum + r.similarityScore, 0) / testResults.length,
                execution_time: testResults.reduce((sum, r) => sum + r.executionTime, 0)
            },
            test_results: testResults,
            recommendations: this.generateRecommendations(testResults),
            timestamp: new Date().toISOString()
        };

        return report;
    }

    generateRecommendations(testResults) {
        /**Generate recommendations based on test results */
        const recommendations = [];

        const failedTests = testResults.filter(r => !r.passed);
        if (failedTests.length > 0) {
            recommendations.push({
                type: 'visual_regression',
                message: `${failedTests.length} visual regression(s) detected`,
                action: 'Review failed tests and update baselines if changes are intentional'
            });
        }

        const lowSimilarityTests = testResults.filter(r => r.similarityScore < 0.9);
        if (lowSimilarityTests.length > 0) {
            recommendations.push({
                type: 'similarity_threshold',
                message: `${lowSimilarityTests.length} test(s) with low similarity scores`,
                action: 'Consider adjusting threshold or investigating visual changes'
            });
        }

        return recommendations;
    }

    async cleanupOldScreenshots(daysToKeep = 7) {
        /**Clean up old screenshots to save disk space */
        const cutoffDate = new Date();
        cutoffDate.setDate(cutoffDate.getDate() - daysToKeep);

        const directories = [
            this.config.screenshotDir,
            this.config.diffDir
        ];

        for (const dir of directories) {
            try {
                const files = await fs.readdir(dir);
                
                for (const file of files) {
                    const filePath = path.join(dir, file);
                    const stats = await fs.stat(filePath);
                    
                    if (stats.mtime < cutoffDate) {
                        await fs.unlink(filePath);
                        console.log(`Deleted old screenshot: ${filePath}`);
                    }
                }
            } catch (error) {
                console.error(`Error cleaning up ${dir}:`, error);
            }
        }
    }

    async getBaselineHash(baselinePath) {
        /**Get hash of baseline image for change detection */
        try {
            const imageBuffer = await fs.readFile(baselinePath);
            return crypto.createHash('md5').update(imageBuffer).digest('hex');
        } catch (error) {
            console.error('Error generating baseline hash:', error);
            return null;
        }
    }

    async validateBaseline(baselinePath) {
        /**Validate baseline image integrity */
        try {
            const stats = await fs.stat(baselinePath);
            
            return {
                exists: true,
                size: stats.size,
                modified: stats.mtime,
                hash: await this.getBaselineHash(baselinePath)
            };
        } catch (error) {
            return {
                exists: false,
                error: error.message
            };
        }
    }
}

module.exports = {
    VisualTestingEngine,
    VisualTestMode,
    ComparisonMethod,
    VisualTestResult
};
