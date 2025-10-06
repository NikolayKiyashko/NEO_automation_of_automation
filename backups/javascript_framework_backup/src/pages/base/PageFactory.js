import { BasePage } from './BasePage.js';
import { BaseComponent } from './BaseComponent.js';

/**
 * Ultimate Page Factory for Playwright Enterprise Framework
 * Provides centralized page and component creation with dependency injection
 */
export class PageFactory {
    constructor() {
        this.pages = new Map();
        this.components = new Map();
        this.registeredPages = new Map();
        this.registeredComponents = new Map();
    }

    /**
     * Register page class for factory creation
     * @param {string} pageName - Page name identifier
     * @param {Class} pageClass - Page class constructor
     */
    registerPage(pageName, pageClass) {
        this.registeredPages.set(pageName, pageClass);
    }

    /**
     * Register component class for factory creation
     * @param {string} componentName - Component name identifier
     * @param {Class} componentClass - Component class constructor
     */
    registerComponent(componentName, componentClass) {
        this.registeredComponents.set(componentName, componentClass);
    }

    /**
     * Create page instance
     * @param {string} pageName - Page name identifier
     * @param {Page} page - Playwright page object
     * @param {Object} options - Page creation options
     * @returns {BasePage} Page instance
     */
    createPage(pageName, page, options = {}) {
        const cacheKey = `${pageName}-${page.url()}`;

        // Return cached instance if exists
        if (this.pages.has(cacheKey)) {
            return this.pages.get(cacheKey);
        }

        // Get registered page class
        const PageClass = this.registeredPages.get(pageName);
        if (!PageClass) {
            throw new Error(`Page class not registered: ${pageName}`);
        }

        // Create new page instance
        const pageInstance = new PageClass(page, options);
        this.pages.set(cacheKey, pageInstance);

        return pageInstance;
    }

    /**
     * Create component instance
     * @param {string} componentName - Component name identifier
     * @param {Page} page - Playwright page object
     * @param {string|Object} rootSelector - Component root selector
     * @param {Object} options - Component creation options
     * @returns {BaseComponent} Component instance
     */
    createComponent(componentName, page, rootSelector, options = {}) {
        const cacheKey = `${componentName}-${JSON.stringify(rootSelector)}`;

        // Return cached instance if exists
        if (this.components.has(cacheKey)) {
            return this.components.get(cacheKey);
        }

        // Get registered component class
        const ComponentClass = this.registeredComponents.get(componentName);
        if (!ComponentClass) {
            throw new Error(`Component class not registered: ${componentName}`);
        }

        // Create new component instance
        const componentInstance = new ComponentClass(page, rootSelector, options);
        this.components.set(cacheKey, componentInstance);

        return componentInstance;
    }

    /**
     * Create generic page instance
     * @param {Page} page - Playwright page object
     * @param {string} pageName - Page name
     * @param {Object} options - Page creation options
     * @returns {BasePage} Generic page instance
     */
    createGenericPage(page, pageName, options = {}) {
        return new BasePage(page, pageName, options);
    }

    /**
     * Create generic component instance
     * @param {Page} page - Playwright page object
     * @param {string|Object} rootSelector - Component root selector
     * @param {string} componentName - Component name
     * @param {Object} options - Component creation options
     * @returns {BaseComponent} Generic component instance
     */
    createGenericComponent(page, rootSelector, componentName, options = {}) {
        return new BaseComponent(page, rootSelector, componentName, options);
    }

    /**
     * Get page instance from cache
     * @param {string} pageName - Page name identifier
     * @param {string} url - Page URL
     * @returns {BasePage|null} Cached page instance
     */
    getPage(pageName, url) {
        const cacheKey = `${pageName}-${url}`;
        return this.pages.get(cacheKey) || null;
    }

    /**
     * Get component instance from cache
     * @param {string} componentName - Component name identifier
     * @param {string|Object} rootSelector - Component root selector
     * @returns {BaseComponent|null} Cached component instance
     */
    getComponent(componentName, rootSelector) {
        const cacheKey = `${componentName}-${JSON.stringify(rootSelector)}`;
        return this.components.get(cacheKey) || null;
    }

    /**
     * Clear page cache
     * @param {string} pageName - Page name identifier (optional)
     */
    clearPageCache(pageName = null) {
        if (pageName) {
            // Clear specific page cache
            for (const [key, value] of this.pages.entries()) {
                if (key.startsWith(`${pageName}-`)) {
                    this.pages.delete(key);
                }
            }
        } else {
            // Clear all page cache
            this.pages.clear();
        }
    }

    /**
     * Clear component cache
     * @param {string} componentName - Component name identifier (optional)
     */
    clearComponentCache(componentName = null) {
        if (componentName) {
            // Clear specific component cache
            for (const [key, value] of this.components.entries()) {
                if (key.startsWith(`${componentName}-`)) {
                    this.components.delete(key);
                }
            }
        } else {
            // Clear all component cache
            this.components.clear();
        }
    }

    /**
     * Clear all caches
     */
    clearAllCaches() {
        this.clearPageCache();
        this.clearComponentCache();
    }

    /**
     * Get all registered page names
     * @returns {Array<string>} Array of registered page names
     */
    getRegisteredPageNames() {
        return Array.from(this.registeredPages.keys());
    }

    /**
     * Get all registered component names
     * @returns {Array<string>} Array of registered component names
     */
    getRegisteredComponentNames() {
        return Array.from(this.registeredComponents.keys());
    }

    /**
     * Check if page is registered
     * @param {string} pageName - Page name identifier
     * @returns {boolean} Registration status
     */
    isPageRegistered(pageName) {
        return this.registeredPages.has(pageName);
    }

    /**
     * Check if component is registered
     * @param {string} componentName - Component name identifier
     * @returns {boolean} Registration status
     */
    isComponentRegistered(componentName) {
        return this.registeredComponents.has(componentName);
    }

    /**
     * Get cache statistics
     * @returns {Object} Cache statistics
     */
    getCacheStats() {
        return {
            pages: {
                cached: this.pages.size,
                registered: this.registeredPages.size
            },
            components: {
                cached: this.components.size,
                registered: this.registeredComponents.size
            }
        };
    }

    /**
     * Create page with automatic registration
     * @param {string} pageName - Page name identifier
     * @param {Page} page - Playwright page object
     * @param {Object} options - Page creation options
     * @returns {BasePage} Page instance
     */
    async createPageWithSetup(pageName, page, options = {}) {
        const pageInstance = this.createPage(pageName, page, options);

        // Setup page interceptors if not already done
        if (!pageInstance.setupComplete) {
            await pageInstance.setupPageInterceptors();
            pageInstance.setupComplete = true;
        }

        return pageInstance;
    }

    /**
     * Create component with validation
     * @param {string} componentName - Component name identifier
     * @param {Page} page - Playwright page object
     * @param {string|Object} rootSelector - Component root selector
     * @param {Object} options - Component creation options
     * @returns {BaseComponent} Component instance
     */
    async createComponentWithValidation(componentName, page, rootSelector, options = {}) {
        const componentInstance = this.createComponent(componentName, page, rootSelector, options);

        // Validate component exists if required
        if (options.validateExists !== false) {
            await componentInstance.waitForComponent();
        }

        return componentInstance;
    }

    /**
     * Bulk register pages
     * @param {Object} pageClasses - Object with page names as keys and classes as values
     */
    bulkRegisterPages(pageClasses) {
        for (const [pageName, pageClass] of Object.entries(pageClasses)) {
            this.registerPage(pageName, pageClass);
        }
    }

    /**
     * Bulk register components
     * @param {Object} componentClasses - Object with component names as keys and classes as values
     */
    bulkRegisterComponents(componentClasses) {
        for (const [componentName, componentClass] of Object.entries(componentClasses)) {
            this.registerComponent(componentName, componentClass);
        }
    }

    /**
     * Create page from URL pattern matching
     * @param {Page} page - Playwright page object
     * @param {string} url - Current page URL
     * @param {Object} options - Page creation options
     * @returns {BasePage} Matching page instance
     */
    createPageFromURL(page, url, options = {}) {
        // Find matching registered page by URL pattern
        for (const [pageName, pageClass] of this.registeredPages.entries()) {
            if (pageClass.urlPattern && url.match(pageClass.urlPattern)) {
                return this.createPage(pageName, page, options);
            }
        }

        // Fallback to generic page
        return this.createGenericPage(page, 'GenericPage', options);
    }

    /**
     * Initialize factory with default registrations
     */
    initializeDefaultRegistrations() {
        // Register default pages
        this.registerPage('BasePage', BasePage);

        // Register default components
        this.registerComponent('BaseComponent', BaseComponent);
    }
}
