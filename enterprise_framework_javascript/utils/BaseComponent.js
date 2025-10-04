/**
 * Base Component Object Pattern class for Playwright
 * Provides common functionality for reusable UI components
 */

const { expect } = require('@playwright/test');

class BaseComponent {
    /**
     * Initialize base component
     * @param {import('@playwright/test').Page} page - Playwright page instance
     * @param {string} containerSelector - Selector for component container
     * @param {string} componentName - Name of the component for logging
     */
    constructor(page, containerSelector, componentName = null) {
        this.page = page;
        this.containerSelector = containerSelector;
        this.componentName = componentName || this.constructor.name;
        this.config = this._loadConfig();
        this.logger = this._createLogger();

        // Ensure container is present
        this._ensureContainerPresent();
    }

    /**
     * Load configuration from environment variables
     * @returns {Object} Configuration object
     */
    _loadConfig() {
        return {
            explicitWait: parseInt(process.env.EXPLICIT_WAIT) || 20000,
            implicitWait: parseInt(process.env.IMPLICIT_WAIT) || 10000
        };
    }

    /**
     * Create logger instance
     * @returns {Object} Logger object
     */
    _createLogger() {
        return {
            info: (message, data = {}) => console.log(`[${this.componentName}] INFO: ${message}`, data),
            debug: (message, data = {}) => console.log(`[${this.componentName}] DEBUG: ${message}`, data),
            warn: (message, data = {}) => console.warn(`[${this.componentName}] WARN: ${message}`, data),
            error: (message, data = {}) => console.error(`[${this.componentName}] ERROR: ${message}`, data),
            step: (message, data = {}) => console.log(`[${this.componentName}] STEP: ${message}`, data),
            action: (message, data = {}) => console.log(`[${this.componentName}] ACTION: ${message}`, data),
            verification: (message, data = {}) => console.log(`[${this.componentName}] VERIFY: ${message}`, data)
        };
    }

    /**
     * Ensure component container is present
     */
    async _ensureContainerPresent() {
        try {
            const container = this.page.locator(this.containerSelector);
            await container.waitFor({ timeout: this.config.explicitWait });
            this.logger.debug(`Component container present: ${this.containerSelector}`);
        } catch (error) {
            this.logger.error(`Component container not found: ${this.containerSelector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Get component container element
     * @returns {Promise<import('@playwright/test').Locator>} Container element
     */
    async getContainer() {
        try {
            return this.page.locator(this.containerSelector);
        } catch (error) {
            this.logger.error(`Container not found: ${this.containerSelector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Find element within component container
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<import('@playwright/test').Locator>} Found element
     */
    async findElementInContainer(selector, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const container = await this.getContainer();
            const element = container.locator(selector);
            await element.waitFor({ timeout: waitTime });
            this.logger.debug(`Element found in container: ${selector}`);
            return element;
        } catch (error) {
            this.logger.error(`Element not found in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Find multiple elements within component container
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<import('@playwright/test').Locator>} Elements locator
     */
    async findElementsInContainer(selector, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const container = await this.getContainer();
            const elements = container.locator(selector);
            await elements.first().waitFor({ timeout: waitTime });
            const count = await elements.count();
            this.logger.debug(`Found ${count} elements in container: ${selector}`);
            return elements;
        } catch (error) {
            this.logger.warn(`No elements found in container: ${selector}`, { error: error.message });
            const container = await this.getContainer();
            return container.locator(selector);
        }
    }

    /**
     * Click element within component container
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @param {Object} options - Click options
     */
    async clickElementInContainer(selector, timeout = null, options = {}) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            await element.click(options);
            this.logger.info(`Element clicked in container: ${selector}`);
        } catch (error) {
            this.logger.error(`Failed to click element in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Send keys to element within component container
     * @param {string} selector - Element selector
     * @param {string} text - Text to send
     * @param {boolean} clear - Whether to clear field before sending keys
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async sendKeysToElementInContainer(selector, text, clear = true, timeout = null) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            if (clear) {
                await element.clear();
            }
            await element.fill(text);
            this.logger.info(`Keys sent to element in container: ${selector}`);
        } catch (error) {
            this.logger.error(`Failed to send keys to element in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Get text from element within component container
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<string>} Element text
     */
    async getTextFromElementInContainer(selector, timeout = null) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            const text = await element.textContent();
            this.logger.debug(`Text retrieved from element in container: ${selector} = '${text}'`);
            return text;
        } catch (error) {
            this.logger.error(`Failed to get text from element in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Get attribute value from element within component container
     * @param {string} selector - Element selector
     * @param {string} attribute - Attribute name
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<string>} Attribute value
     */
    async getAttributeFromElementInContainer(selector, attribute, timeout = null) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            const value = await element.getAttribute(attribute);
            this.logger.debug(`Attribute '${attribute}' retrieved from element in container: ${selector} = '${value}'`);
            return value;
        } catch (error) {
            this.logger.error(`Failed to get attribute from element in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Check if element is present within component container
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<boolean>} True if element is present
     */
    async isElementPresentInContainer(selector, timeout = null) {
        try {
            await this.findElementInContainer(selector, timeout);
            return true;
        } catch (error) {
            return false;
        }
    }

    /**
     * Check if element is visible within component container
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<boolean>} True if element is visible
     */
    async isElementVisibleInContainer(selector, timeout = null) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            return await element.isVisible();
        } catch (error) {
            return false;
        }
    }

    /**
     * Check if element is clickable within component container
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<boolean>} True if element is clickable
     */
    async isElementClickableInContainer(selector, timeout = null) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            return await element.isVisible() && await element.isEnabled();
        } catch (error) {
            return false;
        }
    }

    /**
     * Hover over element within component container
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async hoverElementInContainer(selector, timeout = null) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            await element.hover();
            this.logger.info(`Element hovered in container: ${selector}`);
        } catch (error) {
            this.logger.error(`Failed to hover element in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Double click element within component container
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async doubleClickElementInContainer(selector, timeout = null) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            await element.dblclick();
            this.logger.info(`Element double clicked in container: ${selector}`);
        } catch (error) {
            this.logger.error(`Failed to double click element in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Right click element within component container
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async rightClickElementInContainer(selector, timeout = null) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            await element.click({ button: 'right' });
            this.logger.info(`Element right clicked in container: ${selector}`);
        } catch (error) {
            this.logger.error(`Failed to right click element in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Select option from dropdown within component container
     * @param {string} selector - Dropdown selector
     * @param {string} optionText - Option text to select
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async selectDropdownOptionInContainer(selector, optionText, timeout = null) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            await element.selectOption({ label: optionText });
            this.logger.info(`Dropdown option selected in container: ${selector} = '${optionText}'`);
        } catch (error) {
            this.logger.error(`Failed to select dropdown option in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Select dropdown option by value within component container
     * @param {string} selector - Dropdown selector
     * @param {string} value - Option value to select
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async selectDropdownByValueInContainer(selector, value, timeout = null) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            await element.selectOption({ value: value });
            this.logger.info(`Dropdown option selected by value in container: ${selector} = '${value}'`);
        } catch (error) {
            this.logger.error(`Failed to select dropdown by value in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Check checkbox within component container if not already checked
     * @param {string} selector - Checkbox selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async checkCheckboxInContainer(selector, timeout = null) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            const isChecked = await element.isChecked();
            if (!isChecked) {
                await element.check();
                this.logger.info(`Checkbox checked in container: ${selector}`);
            } else {
                this.logger.info(`Checkbox already checked in container: ${selector}`);
            }
        } catch (error) {
            this.logger.error(`Failed to check checkbox in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Uncheck checkbox within component container if checked
     * @param {string} selector - Checkbox selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async uncheckCheckboxInContainer(selector, timeout = null) {
        try {
            const element = await this.findElementInContainer(selector, timeout);
            const isChecked = await element.isChecked();
            if (isChecked) {
                await element.uncheck();
                this.logger.info(`Checkbox unchecked in container: ${selector}`);
            } else {
                this.logger.info(`Checkbox already unchecked in container: ${selector}`);
            }
        } catch (error) {
            this.logger.error(`Failed to uncheck checkbox in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Check if component container is visible
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<boolean>} True if component is visible
     */
    async isComponentVisible(timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const container = this.page.locator(this.containerSelector);
            await container.waitFor({ state: 'visible', timeout: waitTime });
            return true;
        } catch (error) {
            return false;
        }
    }

    /**
     * Check if component container is present
     * @param {number} timeout - Custom timeout in milliseconds
     * @returns {Promise<boolean>} True if component is present
     */
    async isComponentPresent(timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const container = this.page.locator(this.containerSelector);
            await container.waitFor({ timeout: waitTime });
            return true;
        } catch (error) {
            return false;
        }
    }

    /**
     * Wait for component to be visible
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async waitForComponentToBeVisible(timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const container = this.page.locator(this.containerSelector);
            await container.waitFor({ state: 'visible', timeout: waitTime });
            this.logger.info(`Component became visible: ${this.containerSelector}`);
        } catch (error) {
            this.logger.error(`Component did not become visible: ${this.containerSelector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Wait for component to disappear
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async waitForComponentToDisappear(timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const container = this.page.locator(this.containerSelector);
            await container.waitFor({ state: 'hidden', timeout: waitTime });
            this.logger.info(`Component disappeared: ${this.containerSelector}`);
        } catch (error) {
            this.logger.error(`Component did not disappear: ${this.containerSelector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Get text content of component container
     * @returns {Promise<string>} Component text content
     */
    async getComponentText() {
        try {
            const container = await this.getContainer();
            const text = await container.textContent();
            this.logger.debug(`Component text: '${text}'`);
            return text;
        } catch (error) {
            this.logger.error(`Failed to get component text: ${error.message}`);
            throw error;
        }
    }

    /**
     * Get attribute value of component container
     * @param {string} attribute - Attribute name
     * @returns {Promise<string>} Attribute value
     */
    async getComponentAttribute(attribute) {
        try {
            const container = await this.getContainer();
            const value = await container.getAttribute(attribute);
            this.logger.debug(`Component attribute '${attribute}': '${value}'`);
            return value;
        } catch (error) {
            this.logger.error(`Failed to get component attribute '${attribute}': ${error.message}`);
            throw error;
        }
    }

    /**
     * Scroll to component container
     */
    async scrollToComponent() {
        try {
            const container = await this.getContainer();
            await container.scrollIntoViewIfNeeded();
            this.logger.info(`Scrolled to component: ${this.containerSelector}`);
        } catch (error) {
            this.logger.error(`Failed to scroll to component: ${error.message}`);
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
     * Wait for element to be visible within component
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async waitForElementVisibleInContainer(selector, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const element = await this.findElementInContainer(selector, timeout);
            await element.waitFor({ state: 'visible', timeout: waitTime });
            this.logger.info(`Element became visible in container: ${selector}`);
        } catch (error) {
            this.logger.error(`Element did not become visible in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Wait for element to disappear within component
     * @param {string} selector - Element selector
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async waitForElementToDisappearInContainer(selector, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const element = await this.findElementInContainer(selector, timeout);
            await element.waitFor({ state: 'hidden', timeout: waitTime });
            this.logger.info(`Element disappeared in container: ${selector}`);
        } catch (error) {
            this.logger.error(`Element did not disappear in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Wait for text to be present in element within component
     * @param {string} selector - Element selector
     * @param {string} text - Text to wait for
     * @param {number} timeout - Custom timeout in milliseconds
     */
    async waitForTextInElementInContainer(selector, text, timeout = null) {
        try {
            const waitTime = timeout || this.config.explicitWait;
            const element = await this.findElementInContainer(selector, timeout);
            await expect(element).toContainText(text, { timeout: waitTime });
            this.logger.info(`Text '${text}' found in element in container: ${selector}`);
        } catch (error) {
            this.logger.error(`Text '${text}' not found in element in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Get all text content from elements within component
     * @param {string} selector - Element selector
     * @returns {Promise<Array<string>>} Array of text content
     */
    async getAllTextFromElementsInContainer(selector) {
        try {
            const elements = await this.findElementsInContainer(selector);
            const count = await elements.count();
            const texts = [];

            for (let i = 0; i < count; i++) {
                const text = await elements.nth(i).textContent();
                texts.push(text);
            }

            this.logger.debug(`Retrieved ${texts.length} text contents from elements: ${selector}`);
            return texts;
        } catch (error) {
            this.logger.error(`Failed to get all text from elements in container: ${selector}`, { error: error.message });
            throw error;
        }
    }

    /**
     * Get all attribute values from elements within component
     * @param {string} selector - Element selector
     * @param {string} attribute - Attribute name
     * @returns {Promise<Array<string>>} Array of attribute values
     */
    async getAllAttributeValuesFromElementsInContainer(selector, attribute) {
        try {
            const elements = await this.findElementsInContainer(selector);
            const count = await elements.count();
            const values = [];

            for (let i = 0; i < count; i++) {
                const value = await elements.nth(i).getAttribute(attribute);
                values.push(value);
            }

            this.logger.debug(`Retrieved ${values.length} attribute values from elements: ${selector}`);
            return values;
        } catch (error) {
            this.logger.error(`Failed to get all attribute values from elements in container: ${selector}`, { error: error.message });
            throw error;
        }
    }
}

module.exports = BaseComponent;




