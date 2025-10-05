import { expect } from '@playwright/test';
import { LocatorFactory } from '../../locators/LocatorFactory.js';

/**
 * Ultimate Base Component Class for Playwright Enterprise Framework
 * Provides reusable component functionality with advanced interactions
 */
export class BaseComponent {
    constructor(page, rootSelector, componentName) {
        this.page = page;
        this.rootSelector = rootSelector;
        this.componentName = componentName;
        this.locatorFactory = new LocatorFactory(page);
        this.timeout = 30000;
    }

    /**
     * Get root element of the component
     * @returns {Locator} Root element locator
     */
    get rootElement() {
        return this.locatorFactory.getLocator(this.rootSelector);
    }

    /**
     * Get child element within component
     * @param {string|Object} childSelector - Child element selector
     * @returns {Locator} Child element locator
     */
    getChildElement(childSelector) {
        if (typeof childSelector === 'string') {
            return this.rootElement.locator(childSelector);
        }
        return this.locatorFactory.getLocator(childSelector);
    }

    /**
     * Wait for component to be visible
     * @param {Object} options - Wait options
     */
    async waitForComponent(options = {}) {
        await this.rootElement.waitFor({
            state: 'visible',
            timeout: this.timeout,
            ...options
        });
    }

    /**
     * Check if component is visible
     * @returns {Promise<boolean>} Component visibility
     */
    async isVisible() {
        return await this.rootElement.isVisible();
    }

    /**
     * Check if component is hidden
     * @returns {Promise<boolean>} Component hidden state
     */
    async isHidden() {
        return await this.rootElement.isHidden();
    }

    /**
     * Wait for component to be hidden
     * @param {Object} options - Wait options
     */
    async waitForHidden(options = {}) {
        await this.rootElement.waitFor({
            state: 'hidden',
            timeout: this.timeout,
            ...options
        });
    }

    /**
     * Click component root element
     * @param {Object} options - Click options
     */
    async click(options = {}) {
        await this.waitForComponent();
        await this.rootElement.click(options);
    }

    /**
     * Click child element within component
     * @param {string|Object} childSelector - Child element selector
     * @param {Object} options - Click options
     */
    async clickChild(childSelector, options = {}) {
        const childElement = this.getChildElement(childSelector);
        await childElement.waitFor({ timeout: this.timeout });
        await childElement.click(options);
    }

    /**
     * Hover over component
     * @param {Object} options - Hover options
     */
    async hover(options = {}) {
        await this.waitForComponent();
        await this.rootElement.hover(options);
    }

    /**
     * Hover over child element
     * @param {string|Object} childSelector - Child element selector
     * @param {Object} options - Hover options
     */
    async hoverChild(childSelector, options = {}) {
        const childElement = this.getChildElement(childSelector);
        await childElement.hover(options);
    }

    /**
     * Get component text content
     * @returns {Promise<string>} Component text
     */
    async getText() {
        await this.waitForComponent();
        return await this.rootElement.textContent();
    }

    /**
     * Get child element text content
     * @param {string|Object} childSelector - Child element selector
     * @returns {Promise<string>} Child element text
     */
    async getChildText(childSelector) {
        const childElement = this.getChildElement(childSelector);
        return await childElement.textContent();
    }

    /**
     * Get all text contents from multiple child elements
     * @param {string|Object} childSelector - Child elements selector
     * @returns {Promise<Array<string>>} Array of text contents
     */
    async getAllChildTexts(childSelector) {
        const childElements = this.getChildElement(childSelector);
        return await childElements.allTextContents();
    }

    /**
     * Fill input field within component
     * @param {string|Object} inputSelector - Input field selector
     * @param {string} value - Value to fill
     * @param {Object} options - Fill options
     */
    async fillInput(inputSelector, value, options = {}) {
        const inputElement = this.getChildElement(inputSelector);
        await inputElement.waitFor({ timeout: this.timeout });
        await inputElement.fill(value, options);
    }

    /**
     * Select option from dropdown within component
     * @param {string|Object} selectSelector - Select element selector
     * @param {string|Array} values - Option values to select
     * @param {Object} options - Select options
     */
    async selectOption(selectSelector, values, options = {}) {
        const selectElement = this.getChildElement(selectSelector);
        await selectElement.selectOption(values, options);
    }

    /**
     * Check checkbox within component
     * @param {string|Object} checkboxSelector - Checkbox selector
     * @param {Object} options - Check options
     */
    async checkCheckbox(checkboxSelector, options = {}) {
        const checkboxElement = this.getChildElement(checkboxSelector);
        await checkboxElement.check(options);
    }

    /**
     * Uncheck checkbox within component
     * @param {string|Object} checkboxSelector - Checkbox selector
     * @param {Object} options - Uncheck options
     */
    async uncheckCheckbox(checkboxSelector, options = {}) {
        const checkboxElement = this.getChildElement(checkboxSelector);
        await checkboxElement.uncheck(options);
    }

    /**
     * Check if checkbox is checked
     * @param {string|Object} checkboxSelector - Checkbox selector
     * @returns {Promise<boolean>} Checkbox checked state
     */
    async isCheckboxChecked(checkboxSelector) {
        const checkboxElement = this.getChildElement(checkboxSelector);
        return await checkboxElement.isChecked();
    }

    /**
     * Get component attribute
     * @param {string} attribute - Attribute name
     * @returns {Promise<string>} Attribute value
     */
    async getAttribute(attribute) {
        return await this.rootElement.getAttribute(attribute);
    }

    /**
     * Get child element attribute
     * @param {string|Object} childSelector - Child element selector
     * @param {string} attribute - Attribute name
     * @returns {Promise<string>} Attribute value
     */
    async getChildAttribute(childSelector, attribute) {
        const childElement = this.getChildElement(childSelector);
        return await childElement.getAttribute(attribute);
    }

    /**
     * Get component inner HTML
     * @returns {Promise<string>} Inner HTML
     */
    async getInnerHTML() {
        return await this.rootElement.innerHTML();
    }

    /**
     * Get component outer HTML
     * @returns {Promise<string>} Outer HTML
     */
    async getOuterHTML() {
        return await this.rootElement.outerHTML();
    }

    /**
     * Count child elements
     * @param {string|Object} childSelector - Child elements selector
     * @returns {Promise<number>} Child elements count
     */
    async countChildren(childSelector) {
        const childElements = this.getChildElement(childSelector);
        return await childElements.count();
    }

    /**
     * Get nth child element
     * @param {string|Object} childSelector - Child elements selector
     * @param {number} index - Child element index
     * @returns {Locator} Nth child element locator
     */
    getNthChild(childSelector, index) {
        const childElements = this.getChildElement(childSelector);
        return childElements.nth(index);
    }

    /**
     * Scroll component into view
     * @param {Object} options - Scroll options
     */
    async scrollIntoView(options = {}) {
        await this.rootElement.scrollIntoViewIfNeeded(options);
    }

    /**
     * Take screenshot of component
     * @param {string} name - Screenshot name
     * @param {Object} options - Screenshot options
     */
    async screenshot(name, options = {}) {
        await this.rootElement.screenshot({
            path: `reports/screenshots/${name}.png`,
            ...options
        });
    }

    /**
     * Wait for component to have specific text
     * @param {string} text - Text to wait for
     * @param {Object} options - Wait options
     */
    async waitForText(text, options = {}) {
        await this.rootElement.waitFor({
            state: 'visible',
            timeout: this.timeout,
            ...options
        });
        await expect(this.rootElement).toContainText(text);
    }

    /**
     * Wait for child element to have specific text
     * @param {string|Object} childSelector - Child element selector
     * @param {string} text - Text to wait for
     * @param {Object} options - Wait options
     */
    async waitForChildText(childSelector, text, options = {}) {
        const childElement = this.getChildElement(childSelector);
        await childElement.waitFor({
            state: 'visible',
            timeout: this.timeout,
            ...options
        });
        await expect(childElement).toContainText(text);
    }

    /**
     * Wait for component to have specific attribute
     * @param {string} attribute - Attribute name
     * @param {string} value - Attribute value
     * @param {Object} options - Wait options
     */
    async waitForAttribute(attribute, value, options = {}) {
        await this.rootElement.waitFor({
            state: 'visible',
            timeout: this.timeout,
            ...options
        });
        await expect(this.rootElement).toHaveAttribute(attribute, value);
    }

    /**
     * Wait for component to have specific class
     * @param {string} className - CSS class name
     * @param {Object} options - Wait options
     */
    async waitForClass(className, options = {}) {
        await this.waitForAttribute('class', new RegExp(className), options);
    }

    /**
     * Validate component state
     * @param {Object} expectedState - Expected component state
     */
    async validateState(expectedState) {
        if (expectedState.visible !== undefined) {
            const isVisible = await this.isVisible();
            expect(isVisible).toBe(expectedState.visible);
        }

        if (expectedState.text) {
            const text = await this.getText();
            expect(text).toContain(expectedState.text);
        }

        if (expectedState.attribute) {
            const { name, value } = expectedState.attribute;
            const attributeValue = await this.getAttribute(name);
            expect(attributeValue).toBe(value);
        }
    }

    /**
     * Get component bounding box
     * @returns {Promise<Object>} Component bounding box
     */
    async getBoundingBox() {
        return await this.rootElement.boundingBox();
    }

    /**
     * Check if component is in viewport
     * @returns {Promise<boolean>} Component in viewport state
     */
    async isInViewport() {
        return await this.rootElement.isInViewport();
    }

    /**
     * Wait for component to be in viewport
     * @param {Object} options - Wait options
     */
    async waitForInViewport(options = {}) {
        await this.rootElement.waitFor({
            state: 'visible',
            timeout: this.timeout,
            ...options
        });

        // Additional check for viewport
        const isInViewport = await this.isInViewport();
        expect(isInViewport).toBe(true);
    }
}
