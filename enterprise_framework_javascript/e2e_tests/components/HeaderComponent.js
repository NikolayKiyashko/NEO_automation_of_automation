/**
 * Header Component Object Model
 * Implements Component Object Pattern for header functionality
 */

const BaseComponent = require('../../utils/BaseComponent');
const Locators = require('../../../locators/Locators');

class HeaderComponent extends BaseComponent {
    /**
     * Initialize header component
     * @param {import('@playwright/test').Page} page - Playwright page instance
     */
    constructor(page) {
        super(page, 'HeaderComponent');

        // Component locators
        this.header = Locators.Common.HEADER;
        this.logo = Locators.Common.LOGO;
        this.navigation = Locators.Common.NAVIGATION;
        this.userMenu = Locators.Common.USER_MENU;
        this.logoutButton = Locators.Common.LOGOUT_BUTTON;
        this.searchBox = Locators.Common.SEARCH_BOX;
        this.searchButton = Locators.Common.SEARCH_BUTTON;
        this.notificationBell = Locators.Common.NOTIFICATION_BELL;
        this.notificationCount = Locators.Common.NOTIFICATION_COUNT;
        this.settingsButton = Locators.Common.SETTINGS_BUTTON;
        this.helpButton = Locators.Common.HELP_BUTTON;
        this.menuToggle = Locators.Common.MENU_TOGGLE;
        this.mobileMenu = Locators.Common.MOBILE_MENU;
        this.breadcrumbs = Locators.Common.BREADCRUMBS;
        this.pageTitle = Locators.Common.PAGE_TITLE;
        this.actionButtons = Locators.Common.ACTION_BUTTONS;
    }

    // =============================================================================
    // NAVIGATION METHODS
    // =============================================================================

    /**
     * Navigate to a specific page using header navigation
     * @param {string} pageName - Name of the page to navigate to
     */
    async navigateToPage(pageName) {
        try {
            const navItem = this.getNavigationLocator(pageName);
            await this.clickElement(navItem);
            this.logger.action(`Navigated to ${pageName} page`);

            // Wait for page to load
            await this.waitForPageLoad();

        } catch (error) {
            this.logger.error(`Failed to navigate to ${pageName}: ${error.message}`);
            throw error;
        }
    }

    /**
     * Get navigation locator for a specific page
     * @param {string} pageName - Name of the page
     * @returns {string} Locator for the navigation item
     */
    getNavigationLocator(pageName) {
        const navMap = {
            'home': Locators.Common.NAV_HOME,
            'dashboard': Locators.Common.NAV_DASHBOARD,
            'products': Locators.Common.NAV_PRODUCTS,
            'orders': Locators.Common.NAV_ORDERS,
            'customers': Locators.Common.NAV_CUSTOMERS,
            'reports': Locators.Common.NAV_REPORTS,
            'settings': Locators.Common.NAV_SETTINGS,
            'profile': Locators.Common.NAV_PROFILE,
            'help': Locators.Common.NAV_HELP,
            'about': Locators.Common.NAV_ABOUT
        };

        return navMap[pageName.toLowerCase()] || `[data-testid="nav-${pageName.toLowerCase()}"]`;
    }

    /**
     * Check if navigation item is visible
     * @param {string} pageName - Name of the page
     * @returns {Promise<boolean>} True if navigation item is visible
     */
    async isNavigationItemVisible(pageName) {
        const navItem = this.getNavigationLocator(pageName);
        return await this.isElementVisible(navItem);
    }

    /**
     * Check if navigation item is active
     * @param {string} pageName - Name of the page
     * @returns {Promise<boolean>} True if navigation item is active
     */
    async isNavigationItemActive(pageName) {
        try {
            const navItem = this.getNavigationLocator(pageName);
            const element = await this.findElement(navItem);
            const classes = await element.getAttribute('class');
            return classes && classes.includes('active');
        } catch (error) {
            this.logger.error(`Failed to check if navigation item is active: ${error.message}`);
            return false;
        }
    }

    // =============================================================================
    // LOGO METHODS
    // =============================================================================

    /**
     * Click on logo
     */
    async clickLogo() {
        await this.clickElement(this.logo);
        this.logger.action('Clicked on logo');
    }

    /**
     * Check if logo is visible
     * @returns {Promise<boolean>} True if logo is visible
     */
    async isLogoVisible() {
        return await this.isElementVisible(this.logo);
    }

    /**
     * Get logo source URL
     * @returns {Promise<string>} Logo source URL
     */
    async getLogoSrc() {
        return await this.getAttribute(this.logo, 'src');
    }

    /**
     * Get logo alt text
     * @returns {Promise<string>} Logo alt text
     */
    async getLogoAlt() {
        return await this.getAttribute(this.logo, 'alt');
    }

    // =============================================================================
    // SEARCH METHODS
    // =============================================================================

    /**
     * Perform search using header search box
     * @param {string} searchTerm - Term to search for
     */
    async search(searchTerm) {
        try {
            await this.sendKeys(this.searchBox, searchTerm);
            this.logger.action(`Entered search term: ${searchTerm}`);

            await this.clickElement(this.searchButton);
            this.logger.action('Clicked search button');

            // Wait for search results
            await this.waitForPageLoad();

        } catch (error) {
            this.logger.error(`Search failed: ${error.message}`);
            throw error;
        }
    }

    /**
     * Search using Enter key
     * @param {string} searchTerm - Term to search for
     */
    async searchWithEnterKey(searchTerm) {
        await this.sendKeys(this.searchBox, searchTerm);

        const searchElement = await this.findElement(this.searchBox);
        await searchElement.press('Enter');

        this.logger.action(`Searched for: ${searchTerm} using Enter key`);
    }

    /**
     * Clear search box
     */
    async clearSearch() {
        await this.sendKeys(this.searchBox, '', true);
        this.logger.action('Cleared search box');
    }

    /**
     * Check if search box is visible
     * @returns {Promise<boolean>} True if search box is visible
     */
    async isSearchBoxVisible() {
        return await this.isElementVisible(this.searchBox);
    }

    /**
     * Get search box value
     * @returns {Promise<string>} Search box value
     */
    async getSearchBoxValue() {
        return await this.getAttribute(this.searchBox, 'value');
    }

    /**
     * Check if search button is visible
     * @returns {Promise<boolean>} True if search button is visible
     */
    async isSearchButtonVisible() {
        return await this.isElementVisible(this.searchButton);
    }

    /**
     * Check if search button is enabled
     * @returns {Promise<boolean>} True if search button is enabled
     */
    async isSearchButtonEnabled() {
        try {
            const searchElement = await this.findElement(this.searchButton);
            return await searchElement.isEnabled();
        } catch (error) {
            this.logger.error(`Failed to check if search button is enabled: ${error.message}`);
            return false;
        }
    }

    // =============================================================================
    // USER MENU METHODS
    // =============================================================================

    /**
     * Open user menu
     */
    async openUserMenu() {
        await this.clickElement(this.userMenu);
        this.logger.action('Opened user menu');
    }

    /**
     * Close user menu
     */
    async closeUserMenu() {
        // Click outside the menu or press Escape
        await this.page.keyboard.press('Escape');
        this.logger.action('Closed user menu');
    }

    /**
     * Check if user menu is visible
     * @returns {Promise<boolean>} True if user menu is visible
     */
    async isUserMenuVisible() {
        return await this.isElementVisible(this.userMenu);
    }

    /**
     * Check if user menu is open
     * @returns {Promise<boolean>} True if user menu is open
     */
    async isUserMenuOpen() {
        try {
            const userMenuElement = await this.findElement(this.userMenu);
            const classes = await userMenuElement.getAttribute('class');
            return classes && classes.includes('open');
        } catch (error) {
            this.logger.error(`Failed to check if user menu is open: ${error.message}`);
            return false;
        }
    }

    /**
     * Logout using header logout button
     */
    async logout() {
        try {
            // Open user menu first
            await this.openUserMenu();

            // Wait for logout button to be visible
            await this.waitForElementVisible(this.logoutButton, 5000);

            // Click logout button
            await this.clickElement(this.logoutButton);
            this.logger.action('Clicked logout button');

            // Wait for logout to complete
            await this.waitForPageLoad();

        } catch (error) {
            this.logger.error(`Logout failed: ${error.message}`);
            throw error;
        }
    }

    /**
     * Check if logout button is visible
     * @returns {Promise<boolean>} True if logout button is visible
     */
    async isLogoutButtonVisible() {
        return await this.isElementVisible(this.logoutButton);
    }

    // =============================================================================
    // NOTIFICATION METHODS
    // =============================================================================

    /**
     * Click notification bell
     */
    async clickNotificationBell() {
        await this.clickElement(this.notificationBell);
        this.logger.action('Clicked notification bell');
    }

    /**
     * Check if notification bell is visible
     * @returns {Promise<boolean>} True if notification bell is visible
     */
    async isNotificationBellVisible() {
        return await this.isElementVisible(this.notificationBell);
    }

    /**
     * Get notification count
     * @returns {Promise<number>} Number of notifications
     */
    async getNotificationCount() {
        try {
            if (await this.isElementVisible(this.notificationCount)) {
                const countText = await this.getText(this.notificationCount);
                return parseInt(countText) || 0;
            }
            return 0;
        } catch (error) {
            this.logger.error(`Failed to get notification count: ${error.message}`);
            return 0;
        }
    }

    /**
     * Check if there are unread notifications
     * @returns {Promise<boolean>} True if there are unread notifications
     */
    async hasUnreadNotifications() {
        const count = await this.getNotificationCount();
        return count > 0;
    }

    // =============================================================================
    // SETTINGS METHODS
    // =============================================================================

    /**
     * Click settings button
     */
    async clickSettingsButton() {
        await this.clickElement(this.settingsButton);
        this.logger.action('Clicked settings button');
    }

    /**
     * Check if settings button is visible
     * @returns {Promise<boolean>} True if settings button is visible
     */
    async isSettingsButtonVisible() {
        return await this.isElementVisible(this.settingsButton);
    }

    /**
     * Click help button
     */
    async clickHelpButton() {
        await this.clickElement(this.helpButton);
        this.logger.action('Clicked help button');
    }

    /**
     * Check if help button is visible
     * @returns {Promise<boolean>} True if help button is visible
     */
    async isHelpButtonVisible() {
        return await this.isElementVisible(this.helpButton);
    }

    // =============================================================================
    // MOBILE MENU METHODS
    // =============================================================================

    /**
     * Toggle mobile menu
     */
    async toggleMobileMenu() {
        await this.clickElement(this.menuToggle);
        this.logger.action('Toggled mobile menu');
    }

    /**
     * Check if mobile menu is visible
     * @returns {Promise<boolean>} True if mobile menu is visible
     */
    async isMobileMenuVisible() {
        return await this.isElementVisible(this.mobileMenu);
    }

    /**
     * Check if mobile menu is open
     * @returns {Promise<boolean>} True if mobile menu is open
     */
    async isMobileMenuOpen() {
        try {
            const mobileMenuElement = await this.findElement(this.mobileMenu);
            const classes = await mobileMenuElement.getAttribute('class');
            return classes && classes.includes('open');
        } catch (error) {
            this.logger.error(`Failed to check if mobile menu is open: ${error.message}`);
            return false;
        }
    }

    /**
     * Close mobile menu
     */
    async closeMobileMenu() {
        if (await this.isMobileMenuOpen()) {
            await this.toggleMobileMenu();
            this.logger.action('Closed mobile menu');
        }
    }

    // =============================================================================
    // BREADCRUMBS METHODS
    // =============================================================================

    /**
     * Get breadcrumbs text
     * @returns {Promise<string>} Breadcrumbs text
     */
    async getBreadcrumbsText() {
        return await this.getText(this.breadcrumbs);
    }

    /**
     * Click on breadcrumb item
     * @param {string} itemText - Text of the breadcrumb item to click
     */
    async clickBreadcrumbItem(itemText) {
        const breadcrumbItem = `${this.breadcrumbs} [data-testid="breadcrumb-${itemText.toLowerCase()}"]`;
        await this.clickElement(breadcrumbItem);
        this.logger.action(`Clicked breadcrumb item: ${itemText}`);
    }

    /**
     * Check if breadcrumbs are visible
     * @returns {Promise<boolean>} True if breadcrumbs are visible
     */
    async areBreadcrumbsVisible() {
        return await this.isElementVisible(this.breadcrumbs);
    }

    // =============================================================================
    // PAGE TITLE METHODS
    // =============================================================================

    /**
     * Get page title from header
     * @returns {Promise<string>} Page title
     */
    async getPageTitle() {
        return await this.getText(this.pageTitle);
    }

    /**
     * Check if page title is visible
     * @returns {Promise<boolean>} True if page title is visible
     */
    async isPageTitleVisible() {
        return await this.isElementVisible(this.pageTitle);
    }

    // =============================================================================
    // ACTION BUTTONS METHODS
    // =============================================================================

    /**
     * Click action button by text
     * @param {string} buttonText - Text of the button to click
     */
    async clickActionButton(buttonText) {
        const actionButton = `${this.actionButtons} [data-testid="action-${buttonText.toLowerCase().replace(/\s+/g, '-')}"]`;
        await this.clickElement(actionButton);
        this.logger.action(`Clicked action button: ${buttonText}`);
    }

    /**
     * Check if action button is visible
     * @param {string} buttonText - Text of the button to check
     * @returns {Promise<boolean>} True if action button is visible
     */
    async isActionButtonVisible(buttonText) {
        const actionButton = `${this.actionButtons} [data-testid="action-${buttonText.toLowerCase().replace(/\s+/g, '-')}"]`;
        return await this.isElementVisible(actionButton);
    }

    /**
     * Check if action button is enabled
     * @param {string} buttonText - Text of the button to check
     * @returns {Promise<boolean>} True if action button is enabled
     */
    async isActionButtonEnabled(buttonText) {
        try {
            const actionButton = `${this.actionButtons} [data-testid="action-${buttonText.toLowerCase().replace(/\s+/g, '-')}"]`;
            const element = await this.findElement(actionButton);
            return await element.isEnabled();
        } catch (error) {
            this.logger.error(`Failed to check if action button is enabled: ${error.message}`);
            return false;
        }
    }

    // =============================================================================
    // VALIDATION METHODS
    // =============================================================================

    /**
     * Check if header is visible
     * @returns {Promise<boolean>} True if header is visible
     */
    async isHeaderVisible() {
        return await this.isElementVisible(this.header);
    }

    /**
     * Check if header is fully loaded
     * @returns {Promise<boolean>} True if header is fully loaded
     */
    async isHeaderFullyLoaded() {
        try {
            const requiredElements = [
                this.header,
                this.logo,
                this.navigation
            ];

            for (const element of requiredElements) {
                if (!(await this.isElementVisible(element))) {
                    this.logger.debug(`Header not fully loaded - missing element: ${element}`);
                    return false;
                }
            }

            this.logger.verification('Header is fully loaded');
            return true;

        } catch (error) {
            this.logger.error(`Failed to check if header is fully loaded: ${error.message}`);
            return false;
        }
    }

    /**
     * Get header validation errors
     * @returns {Promise<Array<string>>} List of validation errors
     */
    async getHeaderValidationErrors() {
        const errors = [];

        try {
            if (!(await this.isHeaderVisible())) {
                errors.push('Header is not visible');
            }

            if (!(await this.isLogoVisible())) {
                errors.push('Logo is not visible');
            }

            if (!(await this.isNavigationVisible())) {
                errors.push('Navigation is not visible');
            }

        } catch (error) {
            this.logger.error(`Failed to get header validation errors: ${error.message}`);
            errors.push(`Validation error: ${error.message}`);
        }

        return errors;
    }

    /**
     * Check if navigation is visible
     * @returns {Promise<boolean>} True if navigation is visible
     */
    async isNavigationVisible() {
        return await this.isElementVisible(this.navigation);
    }

    // =============================================================================
    // WAIT METHODS
    // =============================================================================

    /**
     * Wait for header to be visible
     * @param {number} timeout - Timeout in milliseconds
     */
    async waitForHeaderVisible(timeout = 10000) {
        await this.waitForElementVisible(this.header, timeout);
        this.logger.step('Header is visible');
    }

    /**
     * Wait for header to be fully loaded
     * @param {number} timeout - Timeout in milliseconds
     * @returns {Promise<boolean>} True if header is fully loaded
     */
    async waitForHeaderFullyLoaded(timeout = 10000) {
        try {
            await this.waitForElementVisible(this.header, timeout);
            await this.waitForElementVisible(this.logo, timeout);
            await this.waitForElementVisible(this.navigation, timeout);

            this.logger.step('Header is fully loaded');
            return true;

        } catch (error) {
            this.logger.error(`Failed to wait for header to be fully loaded: ${error.message}`);
            return false;
        }
    }

    // =============================================================================
    // ADVANCED METHODS
    // =============================================================================

    /**
     * Get header information
     * @returns {Promise<Object>} Header information object
     */
    async getHeaderInfo() {
        try {
            const info = {
                isVisible: await this.isHeaderVisible(),
                isFullyLoaded: await this.isHeaderFullyLoaded(),
                logo: {
                    isVisible: await this.isLogoVisible(),
                    src: await this.getLogoSrc(),
                    alt: await this.getLogoAlt()
                },
                navigation: {
                    isVisible: await this.isNavigationVisible(),
                    items: await this.getNavigationItems()
                },
                search: {
                    isVisible: await this.isSearchBoxVisible(),
                    value: await this.getSearchBoxValue()
                },
                userMenu: {
                    isVisible: await this.isUserMenuVisible(),
                    isOpen: await this.isUserMenuOpen()
                },
                notifications: {
                    isVisible: await this.isNotificationBellVisible(),
                    count: await this.getNotificationCount(),
                    hasUnread: await this.hasUnreadNotifications()
                },
                mobileMenu: {
                    isVisible: await this.isMobileMenuVisible(),
                    isOpen: await this.isMobileMenuOpen()
                },
                breadcrumbs: {
                    isVisible: await this.areBreadcrumbsVisible(),
                    text: await this.getBreadcrumbsText()
                },
                pageTitle: {
                    isVisible: await this.isPageTitleVisible(),
                    text: await this.getPageTitle()
                }
            };

            this.logger.debug('Header information retrieved');
            return info;

        } catch (error) {
            this.logger.error(`Failed to get header information: ${error.message}`);
            return null;
        }
    }

    /**
     * Get navigation items
     * @returns {Promise<Array<string>>} List of navigation items
     */
    async getNavigationItems() {
        try {
            const navItems = [];
            const commonPages = ['home', 'dashboard', 'products', 'orders', 'customers', 'reports', 'settings', 'profile', 'help', 'about'];

            for (const page of commonPages) {
                if (await this.isNavigationItemVisible(page)) {
                    navItems.push(page);
                }
            }

            return navItems;

        } catch (error) {
            this.logger.error(`Failed to get navigation items: ${error.message}`);
            return [];
        }
    }

    /**
     * Test header functionality
     * @returns {Promise<Object>} Test results
     */
    async testHeaderFunctionality() {
        const results = {
            timestamp: new Date().toISOString(),
            tests: []
        };

        try {
            // Test header visibility
            const headerVisible = await this.isHeaderVisible();
            results.tests.push({
                test: 'Header visibility',
                result: headerVisible ? 'PASS' : 'FAIL',
                details: headerVisible ? 'Header is visible' : 'Header is not visible'
            });

            // Test logo visibility
            const logoVisible = await this.isLogoVisible();
            results.tests.push({
                test: 'Logo visibility',
                result: logoVisible ? 'PASS' : 'FAIL',
                details: logoVisible ? 'Logo is visible' : 'Logo is not visible'
            });

            // Test navigation visibility
            const navVisible = await this.isNavigationVisible();
            results.tests.push({
                test: 'Navigation visibility',
                result: navVisible ? 'PASS' : 'FAIL',
                details: navVisible ? 'Navigation is visible' : 'Navigation is not visible'
            });

            // Test search functionality
            const searchVisible = await this.isSearchBoxVisible();
            results.tests.push({
                test: 'Search box visibility',
                result: searchVisible ? 'PASS' : 'FAIL',
                details: searchVisible ? 'Search box is visible' : 'Search box is not visible'
            });

            // Test user menu visibility
            const userMenuVisible = await this.isUserMenuVisible();
            results.tests.push({
                test: 'User menu visibility',
                result: userMenuVisible ? 'PASS' : 'FAIL',
                details: userMenuVisible ? 'User menu is visible' : 'User menu is not visible'
            });

            this.logger.verification('Header functionality test completed');

        } catch (error) {
            this.logger.error(`Header functionality test failed: ${error.message}`);
            results.tests.push({
                test: 'Header functionality test',
                result: 'FAIL',
                details: `Test failed: ${error.message}`
            });
        }

        return results;
    }
}

module.exports = HeaderComponent;




