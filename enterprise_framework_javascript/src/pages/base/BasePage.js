import { expect } from '@playwright/test';
import { LocatorFactory } from '../../locators/LocatorFactory.js';
import { ScreenshotManager } from '../../utils/ScreenshotManager.js';
import { PerformanceMonitor } from '../../utils/PerformanceMonitor.js';

/**
 * Ultimate Base Page Class for Playwright Enterprise Framework
 * Provides comprehensive page interaction capabilities with advanced monitoring
 */
export class BasePage {
    constructor(page, pageName) {
        this.page = page;
        this.pageName = pageName;
        this.locatorFactory = new LocatorFactory(page);
        this.screenshotManager = new ScreenshotManager(page);
        this.performanceMonitor = new PerformanceMonitor(page);
        this.timeout = 30000;
        this.setupPageInterceptors();
    }

    /**
     * Setup page interceptors for monitoring and debugging
     */
    async setupPageInterceptors() {
        // Network request monitoring
        this.page.on('request', request => {
            console.log(`[${this.pageName}] Request: ${request.method()} ${request.url()}`);
        });

        // Network response monitoring
        this.page.on('response', response => {
            if (!response.ok()) {
                console.warn(`[${this.pageName}] Failed Response: ${response.status()} ${response.url()}`);
            }
        });

        // Console error monitoring
        this.page.on('console', msg => {
            if (msg.type() === 'error') {
                console.error(`[${this.pageName}] Console Error: ${msg.text()}`);
            }
        });

        // Page error monitoring
        this.page.on('pageerror', error => {
            console.error(`[${this.pageName}] Page Error: ${error.message}`);
        });
    }

    /**
     * Navigate to URL with performance monitoring
     * @param {string} url - URL to navigate to
     * @param {Object} options - Navigation options
     */
    async navigateTo(url, options = {}) {
        await this.performanceMonitor.startTiming('navigation');
        await this.page.goto(url, {
            waitUntil: 'networkidle',
            timeout: this.timeout,
            ...options
        });
        await this.performanceMonitor.endTiming('navigation');
    }

    /**
     * Click element with enhanced error handling
     * @param {string|Object} selector - Element selector
     * @param {Object} options - Click options
     */
    async clickElement(selector, options = {}) {
        try {
            const element = this.locatorFactory.getLocator(selector);
            await element.waitFor({ timeout: this.timeout });
            await element.click(options);
            await this.takeScreenshot(`clicked-${selector}`);
        } catch (error) {
            await this.takeScreenshot(`error-click-${selector}`);
            throw new Error(`Failed to click element ${selector}: ${error.message}`);
        }
    }

    /**
     * Fill input field with validation
     * @param {string|Object} selector - Element selector
     * @param {string} value - Value to fill
     * @param {Object} options - Fill options
     */
    async fillField(selector, value, options = {}) {
        try {
            const element = this.locatorFactory.getLocator(selector);
            await element.waitFor({ timeout: this.timeout });
            await element.fill(value, options);
            await this.takeScreenshot(`filled-${selector}`);
        } catch (error) {
            await this.takeScreenshot(`error-fill-${selector}`);
            throw new Error(`Failed to fill field ${selector}: ${error.message}`);
        }
    }

    /**
     * Wait for element with custom timeout
     * @param {string|Object} selector - Element selector
     * @param {Object} options - Wait options
     */
    async waitForElement(selector, options = {}) {
        const element = this.locatorFactory.getLocator(selector);
        await element.waitFor({
            timeout: this.timeout,
            ...options
        });
    }

    /**
     * Take screenshot with automatic naming
     * @param {string} name - Screenshot name
     */
    async takeScreenshot(name) {
        await this.screenshotManager.captureScreenshot(name);
    }

    /**
     * Get element text content
     * @param {string|Object} selector - Element selector
     * @returns {Promise<string>} Element text
     */
    async getElementText(selector) {
        const element = this.locatorFactory.getLocator(selector);
        await element.waitFor({ timeout: this.timeout });
        return await element.textContent();
    }

    /**
     * Check if element is visible
     * @param {string|Object} selector - Element selector
     * @returns {Promise<boolean>} Element visibility
     */
    async isElementVisible(selector) {
        const element = this.locatorFactory.getLocator(selector);
        return await element.isVisible();
    }

    /**
     * Wait for network to be idle
     */
    async waitForNetworkIdle() {
        await this.page.waitForLoadState('networkidle');
    }

    /**
     * Execute JavaScript code on page
     * @param {string|Function} code - JavaScript code to execute
     * @returns {Promise<any>} Execution result
     */
    async executeJavaScript(code) {
        return await this.page.evaluate(code);
    }

    /**
     * Hover over element
     * @param {string|Object} selector - Element selector
     * @param {Object} options - Hover options
     */
    async hoverElement(selector, options = {}) {
        const element = this.locatorFactory.getLocator(selector);
        await element.hover(options);
    }

    /**
     * Double click element
     * @param {string|Object} selector - Element selector
     * @param {Object} options - Double click options
     */
    async doubleClickElement(selector, options = {}) {
        const element = this.locatorFactory.getLocator(selector);
        await element.dblclick(options);
    }

    /**
     * Right click element
     * @param {string|Object} selector - Element selector
     * @param {Object} options - Right click options
     */
    async rightClickElement(selector, options = {}) {
        const element = this.locatorFactory.getLocator(selector);
        await element.click({ button: 'right', ...options });
    }

    /**
     * Drag and drop element
     * @param {string|Object} sourceSelector - Source element selector
     * @param {string|Object} targetSelector - Target element selector
     * @param {Object} options - Drag and drop options
     */
    async dragAndDrop(sourceSelector, targetSelector, options = {}) {
        const source = this.locatorFactory.getLocator(sourceSelector);
        const target = this.locatorFactory.getLocator(targetSelector);
        await source.dragTo(target, options);
    }

    /**
     * Select option from dropdown
     * @param {string|Object} selector - Dropdown selector
     * @param {string|Array} values - Option values to select
     * @param {Object} options - Select options
     */
    async selectOption(selector, values, options = {}) {
        const element = this.locatorFactory.getLocator(selector);
        await element.selectOption(values, options);
    }

    /**
     * Upload file
     * @param {string|Object} selector - File input selector
     * @param {string|Array} files - File paths to upload
     * @param {Object} options - Upload options
     */
    async uploadFile(selector, files, options = {}) {
        const element = this.locatorFactory.getLocator(selector);
        await element.setInputFiles(files, options);
    }

    /**
     * Check checkbox or radio button
     * @param {string|Object} selector - Element selector
     * @param {Object} options - Check options
     */
    async checkElement(selector, options = {}) {
        const element = this.locatorFactory.getLocator(selector);
        await element.check(options);
    }

    /**
     * Uncheck checkbox
     * @param {string|Object} selector - Element selector
     * @param {Object} options - Uncheck options
     */
    async uncheckElement(selector, options = {}) {
        const element = this.locatorFactory.getLocator(selector);
        await element.uncheck(options);
    }

    /**
     * Get element attribute
     * @param {string|Object} selector - Element selector
     * @param {string} attribute - Attribute name
     * @returns {Promise<string>} Attribute value
     */
    async getElementAttribute(selector, attribute) {
        const element = this.locatorFactory.getLocator(selector);
        return await element.getAttribute(attribute);
    }

    /**
     * Wait for URL to contain specific text
     * @param {string} url - URL text to wait for
     * @param {Object} options - Wait options
     */
    async waitForURL(url, options = {}) {
        await this.page.waitForURL(url, { timeout: this.timeout, ...options });
    }

    /**
     * Get current URL
     * @returns {string} Current URL
     */
    getCurrentURL() {
        return this.page.url();
    }

    /**
     * Get page title
     * @returns {Promise<string>} Page title
     */
    async getPageTitle() {
        return await this.page.title();
    }

    /**
     * Reload page
     * @param {Object} options - Reload options
     */
    async reloadPage(options = {}) {
        await this.page.reload(options);
    }

    /**
     * Go back in browser history
     * @param {Object} options - Go back options
     */
    async goBack(options = {}) {
        await this.page.goBack(options);
    }

    /**
     * Go forward in browser history
     * @param {Object} options - Go forward options
     */
    async goForward(options = {}) {
        await this.page.goForward(options);
    }

    /**
     * Switch to frame
     * @param {string|Object} selector - Frame selector
     * @returns {Promise<Frame>} Frame object
     */
    async switchToFrame(selector) {
        const frame = this.locatorFactory.getLocator(selector);
        return await frame.contentFrame();
    }

    /**
     * Switch to popup window
     * @returns {Promise<Page>} Popup page object
     */
    async switchToPopup() {
        const [popup] = await Promise.all([
            this.page.waitForEvent('popup'),
        ]);
        return popup;
    }

    /**
     * Get performance metrics
     * @returns {Promise<Object>} Performance metrics
     */
    async getPerformanceMetrics() {
        return await this.performanceMonitor.generatePerformanceReport();
    }

    /**
     * Wait for specific condition
     * @param {Function} condition - Condition function
     * @param {Object} options - Wait options
     */
    async waitForCondition(condition, options = {}) {
        await this.page.waitForFunction(condition, { timeout: this.timeout, ...options });
    }

    /**
     * Scroll element into view
     * @param {string|Object} selector - Element selector
     * @param {Object} options - Scroll options
     */
    async scrollToElement(selector, options = {}) {
        const element = this.locatorFactory.getLocator(selector);
        await element.scrollIntoViewIfNeeded(options);
    }

    /**
     * Wait for element to be hidden
     * @param {string|Object} selector - Element selector
     * @param {Object} options - Wait options
     */
    async waitForElementToBeHidden(selector, options = {}) {
        const element = this.locatorFactory.getLocator(selector);
        await element.waitFor({ state: 'hidden', timeout: this.timeout, ...options });
    }

    /**
     * Wait for element to be detached from DOM
     * @param {string|Object} selector - Element selector
     * @param {Object} options - Wait options
     */
    async waitForElementToBeDetached(selector, options = {}) {
        const element = this.locatorFactory.getLocator(selector);
        await element.waitFor({ state: 'detached', timeout: this.timeout, ...options });
    }

    /**
     * Get all text content from multiple elements
     * @param {string|Object} selector - Elements selector
     * @returns {Promise<Array<string>>} Array of text contents
     */
    async getAllTextContents(selector) {
        const elements = this.locatorFactory.getLocator(selector);
        return await elements.allTextContents();
    }

    /**
     * Count elements matching selector
     * @param {string|Object} selector - Element selector
     * @returns {Promise<number>} Element count
     */
    async countElements(selector) {
        const elements = this.locatorFactory.getLocator(selector);
        return await elements.count();
    }
}
