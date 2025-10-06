/**
 * Ultimate Locator Factory for Playwright Enterprise Framework
 * Provides centralized, type-safe locator creation with advanced patterns
 */
export class LocatorFactory {
    constructor(page) {
        this.page = page;
        this.locatorCache = new Map();
        this.dynamicLocators = new Map();
        this.locatorPatterns = new Map();
        this.setupDefaultPatterns();
    }

    /**
     * Setup default locator patterns
     */
    setupDefaultPatterns() {
        // Common data-testid patterns
        this.locatorPatterns.set('testId', (value) => `[data-testid="${value}"]`);
        this.locatorPatterns.set('testIdContains', (value) => `[data-testid*="${value}"]`);

        // Common role patterns
        this.locatorPatterns.set('button', (value) => `role=button[name="${value}"]`);
        this.locatorPatterns.set('link', (value) => `role=link[name="${value}"]`);
        this.locatorPatterns.set('textbox', (value) => `role=textbox[name="${value}"]`);

        // Common text patterns
        this.locatorPatterns.set('exactText', (value) => `text=${value}`);
        this.locatorPatterns.set('partialText', (value) => `text=${value}`);

        // Common form patterns
        this.locatorPatterns.set('input', (value) => `input[name="${value}"]`);
        this.locatorPatterns.set('select', (value) => `select[name="${value}"]`);
        this.locatorPatterns.set('textarea', (value) => `textarea[name="${value}"]`);
    }

    /**
     * Get locator with caching and advanced pattern support
     * @param {string|Object} selector - Element selector or selector configuration
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    getLocator(selector, options = {}) {
        const cacheKey = this.generateCacheKey(selector, options);

        if (this.locatorCache.has(cacheKey)) {
            return this.locatorCache.get(cacheKey);
        }

        let locator;

        if (typeof selector === 'string') {
            locator = this.createStringLocator(selector, options);
        } else if (selector && typeof selector === 'object') {
            locator = this.createObjectLocator(selector, options);
        } else {
            throw new Error(`Invalid selector type: ${typeof selector}`);
        }

        this.locatorCache.set(cacheKey, locator);
        return locator;
    }

    /**
     * Create locator from string selector
     * @param {string} selector - String selector
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    createStringLocator(selector, options = {}) {
        // Check for dynamic locator patterns
        if (this.dynamicLocators.has(selector)) {
            const dynamicConfig = this.dynamicLocators.get(selector);
            return this.createDynamicLocator(dynamicConfig, options);
        }

        // Check for predefined patterns
        if (this.locatorPatterns.has(selector)) {
            const pattern = this.locatorPatterns.get(selector);
            return this.page.locator(pattern, options);
        }

        // Direct locator creation
        return this.page.locator(selector, options);
    }

    /**
     * Create locator from object configuration
     * @param {Object} selectorConfig - Selector configuration object
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    createObjectLocator(selectorConfig, options = {}) {
        const { type, value, attributes = {}, modifiers = {} } = selectorConfig;

        switch (type) {
            case 'id':
                return this.page.locator(`#${value}`, options);
            case 'class':
                return this.page.locator(`.${value}`, options);
            case 'data-testid':
                return this.page.locator(`[data-testid="${value}"]`, options);
            case 'data-testid-contains':
                return this.page.locator(`[data-testid*="${value}"]`, options);
            case 'xpath':
                return this.page.locator(`xpath=${value}`, options);
            case 'css':
                return this.page.locator(value, options);
            case 'text':
                return this.page.locator(`text=${value}`, options);
            case 'partial-text':
                return this.page.locator(`text=${value}`, { hasText: true, ...options });
            case 'role':
                return this.page.locator(`role=${value}`, options);
            case 'attribute':
                return this.page.locator(`[${attributes.name}="${value}"]`, options);
            case 'multiple-attributes':
                return this.createMultipleAttributeLocator(attributes, options);
            case 'nth':
                return this.createNthLocator(selectorConfig, options);
            case 'parent':
                return this.createParentLocator(selectorConfig, options);
            case 'child':
                return this.createChildLocator(selectorConfig, options);
            case 'sibling':
                return this.createSiblingLocator(selectorConfig, options);
            case 'combined':
                return this.createCombinedLocator(selectorConfig, options);
            case 'dynamic':
                return this.createDynamicLocator(selectorConfig, options);
            default:
                throw new Error(`Unsupported locator type: ${type}`);
        }
    }

    /**
     * Create locator with multiple attributes
     * @param {Object} attributes - Attributes object
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    createMultipleAttributeLocator(attributes, options = {}) {
        const attributeSelectors = Object.entries(attributes)
            .map(([name, value]) => `[${name}="${value}"]`)
            .join('');
        return this.page.locator(attributeSelectors, options);
    }

    /**
     * Create nth element locator
     * @param {Object} selectorConfig - Selector configuration
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    createNthLocator(selectorConfig, options = {}) {
        const { value, index } = selectorConfig;
        const baseLocator = this.getLocator(value);
        return baseLocator.nth(index);
    }

    /**
     * Create parent locator
     * @param {Object} selectorConfig - Selector configuration
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    createParentLocator(selectorConfig, options = {}) {
        const { value, parentSelector } = selectorConfig;
        const childLocator = this.getLocator(value);
        const parentLocator = this.getLocator(parentSelector);
        return childLocator.locator('xpath=..').and(parentLocator);
    }

    /**
     * Create child locator
     * @param {Object} selectorConfig - Selector configuration
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    createChildLocator(selectorConfig, options = {}) {
        const { parentSelector, childSelector } = selectorConfig;
        const parentLocator = this.getLocator(parentSelector);
        return parentLocator.locator(childSelector);
    }

    /**
     * Create sibling locator
     * @param {Object} selectorConfig - Selector configuration
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    createSiblingLocator(selectorConfig, options = {}) {
        const { referenceSelector, siblingSelector, position = 'following' } = selectorConfig;
        const referenceLocator = this.getLocator(referenceSelector);
        const siblingLocator = this.getLocator(siblingSelector);

        if (position === 'following') {
            return referenceLocator.locator('xpath=following-sibling::*').and(siblingLocator);
        } else if (position === 'preceding') {
            return referenceLocator.locator('xpath=preceding-sibling::*').and(siblingLocator);
        }

        return siblingLocator;
    }

    /**
     * Create combined locator with AND/OR logic
     * @param {Object} selectorConfig - Selector configuration
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    createCombinedLocator(selectorConfig, options = {}) {
        const { selectors, operator = 'and' } = selectorConfig;

        if (!Array.isArray(selectors) || selectors.length === 0) {
            throw new Error('Combined locator requires non-empty selectors array');
        }

        let locator = this.getLocator(selectors[0]);

        for (let i = 1; i < selectors.length; i++) {
            const nextLocator = this.getLocator(selectors[i]);

            if (operator === 'and') {
                locator = locator.and(nextLocator);
            } else if (operator === 'or') {
                locator = locator.or(nextLocator);
            } else {
                throw new Error(`Unsupported operator: ${operator}`);
            }
        }

        return locator;
    }

    /**
     * Create dynamic locator with variable substitution
     * @param {Object} selectorConfig - Selector configuration
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    createDynamicLocator(selectorConfig, options = {}) {
        const { template, variables = {} } = selectorConfig;

        let resolvedSelector = template;

        // Replace variables in template
        for (const [key, value] of Object.entries(variables)) {
            const placeholder = `{${key}}`;
            resolvedSelector = resolvedSelector.replace(new RegExp(placeholder, 'g'), value);
        }

        return this.page.locator(resolvedSelector, options);
    }

    /**
     * Register dynamic locator pattern
     * @param {string} name - Pattern name
     * @param {Object} config - Pattern configuration
     */
    registerDynamicLocator(name, config) {
        this.dynamicLocators.set(name, config);
    }

    /**
     * Register custom locator pattern
     * @param {string} name - Pattern name
     * @param {Function} patternFunction - Pattern function
     */
    registerLocatorPattern(name, patternFunction) {
        this.locatorPatterns.set(name, patternFunction);
    }

    /**
     * Get dynamic locator with variables
     * @param {string} name - Dynamic locator name
     * @param {Object} variables - Variables to substitute
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    getDynamicLocator(name, variables = {}, options = {}) {
        if (!this.dynamicLocators.has(name)) {
            throw new Error(`Dynamic locator not registered: ${name}`);
        }

        const config = { ...this.dynamicLocators.get(name), variables };
        return this.createDynamicLocator(config, options);
    }

    /**
     * Create locator by text content
     * @param {string} text - Text content
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    getByText(text, options = {}) {
        return this.page.getByText(text, options);
    }

    /**
     * Create locator by role
     * @param {string} role - ARIA role
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    getByRole(role, options = {}) {
        return this.page.getByRole(role, options);
    }

    /**
     * Create locator by placeholder text
     * @param {string} placeholder - Placeholder text
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    getByPlaceholder(placeholder, options = {}) {
        return this.page.getByPlaceholder(placeholder, options);
    }

    /**
     * Create locator by label text
     * @param {string} label - Label text
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    getByLabel(label, options = {}) {
        return this.page.getByLabel(label, options);
    }

    /**
     * Create locator by test ID
     * @param {string} testId - Test ID
     * @returns {Locator} Playwright locator
     */
    getByTestId(testId) {
        return this.page.getByTestId(testId);
    }

    /**
     * Create locator by title
     * @param {string} title - Title text
     * @param {Object} options - Locator options
     * @returns {Locator} Playwright locator
     */
    getByTitle(title, options = {}) {
        return this.page.getByTitle(title, options);
    }

    /**
     * Convert CSS selector to XPath
     * @param {string} cssSelector - CSS selector
     * @returns {string} XPath selector
     */
    cssToXPath(cssSelector) {
        // Basic CSS to XPath conversion
        // This is a simplified implementation
        let xpath = cssSelector;

        // Convert ID selector
        xpath = xpath.replace(/#([a-zA-Z][a-zA-Z0-9_-]*)/g, "[@id='$1']");

        // Convert class selector
        xpath = xpath.replace(/\.([a-zA-Z][a-zA-Z0-9_-]*)/g, "[contains(@class, '$1')]");

        // Convert attribute selector
        xpath = xpath.replace(/\[([^=]+)=['"]([^'"]+)['"]\]/g, "[@$1='$2']");

        return `xpath=//*${xpath}`;
    }

    /**
     * Validate locator format
     * @param {string|Object} selector - Selector to validate
     * @returns {boolean} Validation result
     */
    validateLocator(selector) {
        try {
            if (typeof selector === 'string') {
                // Basic string validation
                return selector.length > 0;
            } else if (selector && typeof selector === 'object') {
                // Object validation
                return selector.type && selector.value;
            }
            return false;
        } catch (error) {
            return false;
        }
    }

    /**
     * Generate cache key for locator
     * @param {string|Object} selector - Selector
     * @param {Object} options - Options
     * @returns {string} Cache key
     */
    generateCacheKey(selector, options) {
        const selectorStr = typeof selector === 'string' ? selector : JSON.stringify(selector);
        const optionsStr = JSON.stringify(options);
        return `${selectorStr}-${optionsStr}`;
    }

    /**
     * Clear locator cache
     * @param {string} pattern - Cache key pattern (optional)
     */
    clearCache(pattern = null) {
        if (pattern) {
            for (const [key, value] of this.locatorCache.entries()) {
                if (key.includes(pattern)) {
                    this.locatorCache.delete(key);
                }
            }
        } else {
            this.locatorCache.clear();
        }
    }

    /**
     * Get cache statistics
     * @returns {Object} Cache statistics
     */
    getCacheStats() {
        return {
            cached: this.locatorCache.size,
            dynamic: this.dynamicLocators.size,
            patterns: this.locatorPatterns.size
        };
    }

    /**
     * Get all registered dynamic locators
     * @returns {Array<string>} Dynamic locator names
     */
    getDynamicLocatorNames() {
        return Array.from(this.dynamicLocators.keys());
    }

    /**
     * Get all registered patterns
     * @returns {Array<string>} Pattern names
     */
    getPatternNames() {
        return Array.from(this.locatorPatterns.keys());
    }
}
