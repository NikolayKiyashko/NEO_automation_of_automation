/**
 * Base Page Object Model class for Playwright
 * Provides common functionality for all page objects
 */

const { expect } = require('@playwright/test');
const path = require('path');
const fs = require('fs');

class BasePage {
    /**
     * Initialize base page
     * @param {import('@playwright/test').Page} page - Playwright page instance
     * @param {string} pageName - Name of the page for logging
     */
    constructor(page, pageName = null) {
        this.page = page;
        this.pageName = pageName || this.constructor.name;
        this.config = this._loadConfig();
        this.logger = this._createLogger();

        // Set default timeouts
        this.page.setDefaultTimeout(this.config.explicitWait || 20000);
        this.page.setDefaultNavigationTimeout(this.config.pageLoadTimeout || 30000);
    }

    /**
     * Load configuration from environment variables
     * @returns {Object} Configuration object
     */
    _loadConfig() {
        return {
            baseUrl: process.env.BASE_URL || 'https://example.com',
            explicitWait: parseInt(process.env.EXPLICIT_WAIT) || 20000,
            pageLoadTimeout: parseInt(process.env.PAGE_LOAD_TIMEOUT) || 30000,
            implicitWait: parseInt(process.env.IMPLICIT_WAIT) || 10000,
            screenshotPath: process.env.SCREENSHOTS_PATH || 'reports/screenshots/',
            logsPath: process.env.LOGS_PATH || 'reports/logs/',
            headless: process.env.HEADLESS === 'true',
            browser: process.env.BROWSER || 'chrome',
            windowWidth: parseInt(process.env.WINDOW_WIDTH) || 1920,
            windowHeight: parseInt(process.env.WINDOW_HEIGHT) || 1080
        };
    }

    /**
     * Create logger instance
     * @returns {Object} Logger object
     */
    _createLogger() {
        return {
            info: (message, data = {}) => console.log(`[${this.pageName}] INFO: ${message}`, data),
            debug: (message, data = {}) => console.log(`[${this.pageName}] DEBUG: ${message}`, data),
            warn: (message, data = {}) => console.warn(`[${this.pageName}] WARN: ${message}`, data),
            error: (message, data = {}) => console.error(`[${this.pageName}] ERROR: ${message}`, data),
            step: (message, data = {}) => console.log(`[${this.pageName}] STEP: ${message}`, data),
            action: (message, data = {}) => console.log(`[${this.pageName}] ACTION: ${message}`, data),
            verification: (message, data = {}) => console.log(`[${this.pageName}] VERIFY: ${message}`, data),
            assertion: (message, data = {}) => console.log(`[${this.pageName}] ASSERT: ${message}`, data)
        };
    }

    // =============================================================================
    // ELEMENT LOCATION METHODS
    // =============================================================================

    /**
     * Find element with explicit wait
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<import('@playwright/test').Locator>} Found element
     */
    async findElement(selector, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const element = this.page.locator(selector);
            await element.waitFor({ timeout: waitTime });
            this.logger.debug(`Element found: ${selector}`);
            return element;
        } catch (error) {
            this.logger.error(`Element not found: ${selector}`, { error: error.message });
            await this.takeScreenshot(`element_not_found_${selector.replace(/[^a-zA-Z0-9]/g, '_')}`);
            throw error;
        }
    }

    /**
     * Find multiple elements
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<import('@playwright/test').Locator>} Elements locator
     */
    async findElements(selector, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const elements = this.page.locator(selector);
            await elements.first().waitFor({ timeout: waitTime });
            const count = await elements.count();
            this.logger.debug(`Found ${count} elements: ${selector}`);
            return elements;
        } catch (error) {
            this.logger.warn(`No elements found: ${selector}`, { error: error.message });
            return this.page.locator(selector);
        }
    }

    /**
     * Find element that is visible
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<import('@playwright/test').Locator>} Visible element
     */
    async findVisibleElement(selector, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const element = this.page.locator(selector);
            await element.waitFor({ state: 'visible', timeout: waitTime });
            this.logger.debug(`Visible element found: ${selector}`);
            return element;
        } catch (error) {
            this.logger.error(`Element not visible: ${selector}`, { error: error.message });
            await this.takeScreenshot(`element_not_visible_${selector.replace(/[^a-zA-Z0-9]/g, '_')}`);
            throw error;
        }
    }

    /**
     * Find element that is clickable
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<import('@playwright/test').Locator>} Clickable element
     */
    async findClickableElement(selector, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const element = this.page.locator(selector);
            await element.waitFor({ state: 'visible', timeout: waitTime });
            await expect(element).toBeEnabled();
            this.logger.debug(`Clickable element found: ${selector}`);
            return element;
        } catch (error) {
            this.logger.error(`Element not clickable: ${selector}`, { error: error.message });
            await this.takeScreenshot(`element_not_clickable_${selector.replace(/[^a-zA-Z0-9]/g, '_')}`);
            throw error;
        }
    }

    // =============================================================================
    // ELEMENT INTERACTION METHODS
    // =============================================================================

    /**
     * Click element with retry logic
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @param {Object} options - Click options
     */
    async clickElement(selector, timeout = null, options = {}) {
        const maxRetries = 3;
        for (let attempt = 0; attempt < maxRetries; attempt++) {
            try {
                const element = await this.findClickableElement(selector, timeout);
                await element.click(options);
                this.logger.info(`Element clicked: ${selector}`);
                return;
            } catch (error) {
                if (attempt === maxRetries - 1) {
                    this.logger.error(`Failed to click element after ${maxRetries} attempts: ${selector}`, { error: error.message });
                    await this.takeScreenshot(`click_failed_${selector.replace(/[^a-zA-Z0-9]/g, '_')}`);
                    throw error;
                }
                this.logger.warn(`Click attempt ${attempt + 1} failed, retrying: ${error.message}`);
                await this.wait(1000);
            }
        }
    }

    /**
     * Send keys to element
     * @param {string} selector - Element selector
     * @param {string} text - Text to send
     * @param {boolean} clear - Whether to clear field before sending keys
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async sendKeys(selector, text, clear = true, timeout = null) {
        try {
            const element = await this.findVisibleElement(selector, timeout);
            if (clear) {
                await element.clear();
            }
            await element.fill(text);
            this.logger.info(`Keys sent to element: ${selector}`);
        } catch (error) {
            this.logger.error(`Failed to send keys to element: ${selector}`, { error: error.message });
            await this.takeScreenshot(`send_keys_failed_${selector.replace(/[^a-zA-Z0-9]/g, '_')}`);
            throw error;
        }
    }

    /**
     * Get text from element
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<string>} Element text
     */
    async getText(selector, timeout = null) {
        try {
            const element = await this.findVisibleElement(selector, timeout);
            const text = await element.textContent();
            this.logger.debug(`Text retrieved from element: ${selector} = '${text}'`);
            return text;
        } catch (error) {
            this.logger.error(`Failed to get text from element: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Get attribute value from element
     * @param {string} selector - Element selector
     * @param {string} attribute - Attribute name
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<string>} Attribute value
     */
    async getAttribute(selector, attribute, timeout = null) {
        try {
            const element = await this.findElement(selector, timeout);
            const value = await element.getAttribute(attribute);
            this.logger.debug(`Attribute '${attribute}' retrieved from element: ${selector} = '${value}'`);
            return value;
        } catch (error) {
            this.logger.error(`Failed to get attribute from element: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Check if element is present
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<boolean>} True if element is present
     */
    async isElementPresent(selector, timeout = null) {
        try {
            await this.findElement(selector, timeout);
            return true;
        } catch (error) {
            return false;
        }
    }

    /**
     * Check if element is visible
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<boolean>} True if element is visible
     */
    async isElementVisible(selector, timeout = null) {
        try {
            await this.findVisibleElement(selector, timeout);
            return true;
        } catch (error) {
            return false;
        }
    }

    /**
     * Check if element is clickable
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<boolean>} True if element is clickable
     */
    async isElementClickable(selector, timeout = null) {
        try {
            await this.findClickableElement(selector, timeout);
            return true;
        } catch (error) {
            return false;
        }
    }

    // =============================================================================
    // ADVANCED INTERACTION METHODS
    // =============================================================================

    /**
     * Hover over element
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async hoverElement(selector, timeout = null) {
        try {
            const element = await this.findVisibleElement(selector, timeout);
            await element.hover();
            this.logger.info(`Element hovered: ${selector}`);
        } catch (error) {
            this.logger.error(`Failed to hover element: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Double click element
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async doubleClickElement(selector, timeout = null) {
        try {
            const element = await this.findClickableElement(selector, timeout);
            await element.dblclick();
            this.logger.info(`Element double clicked: ${selector}`);
        } catch (error) {
            this.logger.error(`Failed to double click element: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Right click element
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async rightClickElement(selector, timeout = null) {
        try {
            const element = await this.findClickableElement(selector, timeout);
            await element.click({ button: 'right' });
            this.logger.info(`Element right clicked: ${selector}`);
        } catch (error) {
            this.logger.error(`Failed to right click element: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Drag and drop element
     * @param {string} sourceSelector - Source element selector
     * @param {string} targetSelector - Target element selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async dragAndDrop(sourceSelector, targetSelector, timeout = null) {
        try {
            const sourceElement = await this.findVisibleElement(sourceSelector, timeout);
            const targetElement = await this.findVisibleElement(targetSelector, timeout);
            await sourceElement.dragTo(targetElement);
            this.logger.info(`Drag and drop completed: ${sourceSelector} -> ${targetSelector}`);
        } catch (error) {
            this.logger.error(`Failed to drag and drop: ${sourceSelector} -> ${targetSelector}`, { error: error.message });
            throw error;
        }
    }

    // =============================================================================
    // FORM INTERACTION METHODS
    // =============================================================================

    /**
     * Select option from dropdown
     * @param {string} selector - Dropdown selector
     * @param {string} optionText - Option text to select
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async selectDropdownOption(selector, optionText, timeout = null) {
        try {
            const element = await this.findVisibleElement(selector, timeout);
            await element.selectOption({ label: optionText });
            this.logger.info(`Dropdown option selected: ${selector} = '${optionText}'`);
        } catch (error) {
            this.logger.error(`Failed to select dropdown option: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Select dropdown option by value
     * @param {string} selector - Dropdown selector
     * @param {string} value - Option value to select
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async selectDropdownByValue(selector, value, timeout = null) {
        try {
            const element = await this.findVisibleElement(selector, timeout);
            await element.selectOption({ value: value });
            this.logger.info(`Dropdown option selected by value: ${selector} = '${value}'`);
        } catch (error) {
            this.logger.error(`Failed to select dropdown by value: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Check checkbox if not already checked
     * @param {string} selector - Checkbox selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async checkCheckbox(selector, timeout = null) {
        try {
            const element = await this.findClickableElement(selector, timeout);
            const isChecked = await element.isChecked();
            if (!isChecked) {
                await element.check();
                this.logger.info(`Checkbox checked: ${selector}`);
            } else {
                this.logger.info(`Checkbox already checked: ${selector}`);
            }
        } catch (error) {
            this.logger.error(`Failed to check checkbox: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Uncheck checkbox if checked
     * @param {string} selector - Checkbox selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async uncheckCheckbox(selector, timeout = null) {
        try {
            const element = await this.findClickableElement(selector, timeout);
            const isChecked = await element.isChecked();
            if (isChecked) {
                await element.uncheck();
                this.logger.info(`Checkbox unchecked: ${selector}`);
            } else {
                this.logger.info(`Checkbox already unchecked: ${selector}`);
            }
        } catch (error) {
            this.logger.error(`Failed to uncheck checkbox: ${selector}`, { error: error.message });
            throw error;
        }
    }

    // =============================================================================
    // NAVIGATION METHODS
    // =============================================================================

    /**
     * Navigate to URL
     * @param {string} url - URL to navigate to
     */
    async navigateTo(url) {
        try {
            await this.page.goto(url);
            this.logger.info(`Navigated to: ${url}`);
        } catch (error) {
            this.logger.error(`Failed to navigate to: ${url}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Navigate to relative URL
     * @param {string} path - Relative path
     */
    async navigateToPath(path) {
        const fullUrl = `${this.config.baseUrl}${path}`;
        await this.navigateTo(fullUrl);
    }

    /**
     * Refresh current page
     */
    async refreshPage() {
        try {
            await this.page.reload();
            this.logger.info('Page refreshed');
        } catch (error) {
            this.logger.error(`Failed to refresh page: ${error.message}`);
            throw error;
        }
    }

    /**
     * Go back in browser history
     */
    async goBack() {
        try {
            await this.page.goBack();
            this.logger.info('Navigated back');
        } catch (error) {
            this.logger.error(`Failed to go back: ${error.message}`);
            throw error;
        }
    }

    /**
     * Go forward in browser history
     */
    async goForward() {
        try {
            await this.page.goForward();
            this.logger.info('Navigated forward');
        } catch (error) {
            this.logger.error(`Failed to go forward: ${error.message}`);
            throw error;
        }
    }

    // =============================================================================
    // WINDOW AND TAB METHODS
    // =============================================================================

    /**
     * Switch to specific window
     * @param {string} windowHandle - Window handle to switch to
     */
    async switchToWindow(windowHandle) {
        try {
            await this.page.context().addPages([windowHandle]);
            this.logger.info(`Switched to window: ${windowHandle}`);
        } catch (error) {
            this.logger.error(`Failed to switch to window: ${windowHandle}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Switch to new window (last opened)
     * @returns {Promise<import('@playwright/test').Page>} New page instance
     */
    async switchToNewWindow() {
        try {
            const newPage = await this.page.context().waitForEvent('page');
            this.logger.info('Switched to new window');
            return newPage;
        } catch (error) {
            this.logger.error(`Failed to switch to new window: ${error.message}`);
            throw error;
        }
    }

    /**
     * Close current window and switch to remaining window
     */
    async closeCurrentWindow() {
        try {
            const pages = this.page.context().pages();
            if (pages.length > 1) {
                await this.page.close();
                this.page = pages[0];
                this.logger.info('Current window closed, switched to remaining window');
            } else {
                this.logger.warn('Cannot close last remaining window');
            }
        } catch (error) {
            this.logger.error(`Failed to close current window: ${error.message}`);
            throw error;
        }
    }

    // =============================================================================
    // ALERT METHODS
    // =============================================================================

    /**
     * Accept alert and return alert text
     * @returns {Promise<string>} Alert text
     */
    async acceptAlert() {
        try {
            this.page.on('dialog', async dialog => {
                const alertText = dialog.message();
                await dialog.accept();
                this.logger.info(`Alert accepted: '${alertText}'`);
                return alertText;
            });
        } catch (error) {
            this.logger.error(`Failed to accept alert: ${error.message}`);
            throw error;
        }
    }

    /**
     * Dismiss alert and return alert text
     * @returns {Promise<string>} Alert text
     */
    async dismissAlert() {
        try {
            this.page.on('dialog', async dialog => {
                const alertText = dialog.message();
                await dialog.dismiss();
                this.logger.info(`Alert dismissed: '${alertText}'`);
                return alertText;
            });
        } catch (error) {
            this.logger.error(`Failed to dismiss alert: ${error.message}`);
            throw error;
        }
    }

    /**
     * Send keys to alert and accept
     * @param {string} text - Text to send to alert
     * @returns {Promise<string>} Alert text
     */
    async sendKeysToAlert(text) {
        try {
            this.page.on('dialog', async dialog => {
                const alertText = dialog.message();
                await dialog.accept(text);
                this.logger.info(`Keys sent to alert: '${text}', Alert: '${alertText}'`);
                return alertText;
            });
        } catch (error) {
            this.logger.error(`Failed to send keys to alert: ${error.message}`);
            throw error;
        }
    }

    // =============================================================================
    // UTILITY METHODS
    // =============================================================================

    /**
     * Wait for page to load completely
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async waitForPageLoad(timeout = null) {
        try {
            const waitTime = timeout || this.config.pageLoadTimeout;
            await this.page.waitForLoadState('networkidle', { timeout: waitTime });
            this.logger.info('Page loaded completely');
        } catch (error) {
            this.logger.warn('Page load timeout exceeded');
        }
    }

    /**
     * Scroll to element
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async scrollToElement(selector, timeout = null) {
        try {
            const element = await this.findElement(selector, timeout);
            await element.scrollIntoViewIfNeeded();
            this.logger.info(`Scrolled to element: ${selector}`);
        } catch (error) {
            this.logger.error(`Failed to scroll to element: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Scroll to top of page
     */
    async scrollToTop() {
        try {
            await this.page.evaluate(() => window.scrollTo(0, 0));
            this.logger.info('Scrolled to top of page');
        } catch (error) {
            this.logger.error(`Failed to scroll to top: ${error.message}`);
            throw error;
        }
    }

    /**
     * Scroll to bottom of page
     */
    async scrollToBottom() {
        try {
            await this.page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
            this.logger.info('Scrolled to bottom of page');
        } catch (error) {
            this.logger.error(`Failed to scroll to bottom: ${error.message}`);
            throw error;
        }
    }

    /**
     * Execute JavaScript
     * @param {string} script - JavaScript code to execute
     * @param {...any} args - Arguments to pass to script
     * @returns {Promise<any>} Script execution result
     */
    async executeJavaScript(script, ...args) {
        try {
            const result = await this.page.evaluate(script, ...args);
            this.logger.debug(`JavaScript executed: ${script}`);
            return result;
        } catch (error) {
            this.logger.error(`Failed to execute JavaScript: ${script}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Get page title
     * @returns {Promise<string>} Page title
     */
    async getPageTitle() {
        try {
            const title = await this.page.title();
            this.logger.debug(`Page title: '${title}'`);
            return title;
        } catch (error) {
            this.logger.error(`Failed to get page title: ${error.message}`);
            throw error;
        }
    }

    /**
     * Get current URL
     * @returns {Promise<string>} Current URL
     */
    async getCurrentUrl() {
        try {
            const url = this.page.url();
            this.logger.debug(`Current URL: '${url}'`);
            return url;
        } catch (error) {
            this.logger.error(`Failed to get current URL: ${error.message}`);
            throw error;
        }
    }

    /**
     * Wait for URL to change from current URL
     * @param {string} currentUrl - Current URL to wait for change from
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<boolean>} True if URL changed within timeout
     */
    async waitForUrlChange(currentUrl, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            await this.page.waitForFunction(
                (url) => window.location.href !== url,
                currentUrl,
                { timeout: waitTime }
            );
            this.logger.info(`URL changed from: ${currentUrl}`);
            return true;
        } catch (error) {
            this.logger.warn(`URL did not change from: ${currentUrl}`);
            return false;
        }
    }

    /**
     * Take screenshot
     * @param {string} filename - Custom filename for screenshot
     * @returns {Promise<string>} Screenshot file path
     */
    async takeScreenshot(filename = null) {
        try {
            const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
            const screenshotName = filename || `screenshot_${timestamp}.png`;
            const screenshotPath = path.join(this.config.screenshotPath, screenshotName);

            // Ensure directory exists
            await fs.promises.mkdir(path.dirname(screenshotPath), { recursive: true });

            await this.page.screenshot({ path: screenshotPath, fullPage: true });
            this.logger.info(`Screenshot taken: ${screenshotPath}`);
            return screenshotPath;
        } catch (error) {
            this.logger.error(`Failed to take screenshot: ${error.message}`);
            throw error;
        }
    }

    /**
     * Wait for specified milliseconds
     * @param {number} milliseconds - Number of milliseconds to wait
     */
    async wait(milliseconds) {
        await this.page.waitForTimeout(milliseconds);
        this.logger.debug(`Waited for ${milliseconds} milliseconds`);
    }

    /**
     * Wait for element to be visible
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async waitForElementVisible(selector, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const element = this.page.locator(selector);
            await element.waitFor({ state: 'visible', timeout: waitTime });
            this.logger.info(`Element became visible: ${selector}`);
        } catch (error) {
            this.logger.error(`Element did not become visible: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Wait for element to disappear
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async waitForElementToDisappear(selector, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const element = this.page.locator(selector);
            await element.waitFor({ state: 'hidden', timeout: waitTime });
            this.logger.info(`Element disappeared: ${selector}`);
        } catch (error) {
            this.logger.error(`Element did not disappear: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Wait for text to be present in element
     * @param {string} selector - Element selector
     * @param {string} text - Text to wait for
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async waitForTextInElement(selector, text, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const element = this.page.locator(selector);
            await expect(element).toContainText(text, { timeout: waitTime });
            this.logger.info(`Text '${text}' found in element: ${selector}`);
        } catch (error) {
            this.logger.error(`Text '${text}' not found in element: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Wait for element to have specific attribute value
     * @param {string} selector - Element selector
     * @param {string} attribute - Attribute name
     * @param {string} value - Expected attribute value
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async waitForAttributeValue(selector, attribute, value, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const element = this.page.locator(selector);
            await expect(element).toHaveAttribute(attribute, value, { timeout: waitTime });
            this.logger.info(`Attribute '${attribute}' has value '${value}' in element: ${selector}`);
        } catch (error) {
            this.logger.error(`Attribute '${attribute}' does not have value '${value}' in element: ${selector}`, { error: error.message });
            throw error;
        }
    }
}

module.exports = BasePage;

