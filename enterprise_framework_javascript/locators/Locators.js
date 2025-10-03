/**
 * Centralized locator management system for Playwright
 * Organizes all element locators by page and component
 */

class Locators {
    /**
     * Common elements used across multiple pages
     */
    static get Common() {
        return {
            LOADING_SPINNER: '.loading, .spinner, [data-testid="loading"]',
            ERROR_MESSAGE: '.error, .alert-danger, [data-testid="error"]',
            SUCCESS_MESSAGE: '.success, .alert-success, [data-testid="success"]',
            NOTIFICATION: '.notification, .toast, [data-testid="notification"]',
            MODAL: '.modal, .popup, [data-testid="modal"]',
            CLOSE_BUTTON: '.close, .btn-close, [data-testid="close"]',
            CANCEL_BUTTON: '.cancel, .btn-cancel, [data-testid="cancel"]',
            SAVE_BUTTON: '.save, .btn-save, [data-testid="save"]',
            SUBMIT_BUTTON: '.submit, .btn-submit, [data-testid="submit"]',
            DELETE_BUTTON: '.delete, .btn-delete, [data-testid="delete"]',
            EDIT_BUTTON: '.edit, .btn-edit, [data-testid="edit"]',
            ADD_BUTTON: '.add, .btn-add, [data-testid="add"]',
            SEARCH_INPUT: 'input[type="search"], input[placeholder*="search"], [data-testid="search"]',
            SEARCH_BUTTON: '.search-btn, [data-testid="search-button"]',
            FILTER_DROPDOWN: '.filter, select[data-testid="filter"]',
            SORT_DROPDOWN: '.sort, select[data-testid="sort"]',
            PAGINATION: '.pagination, [data-testid="pagination"]',
            BREADCRUMB: '.breadcrumb, [data-testid="breadcrumb"]'
        };
    }

    /**
     * Login page element locators
     */
    static get LoginPage() {
        return {
            USERNAME_FIELD: '#username',
            PASSWORD_FIELD: '#password',
            LOGIN_BUTTON: '#login-button',
            REMEMBER_ME_CHECKBOX: '#remember-me',
            FORGOT_PASSWORD_LINK: 'text=Forgot Password?',
            REGISTER_LINK: 'text=Register',
            ERROR_MESSAGE: '.error-message',
            SUCCESS_MESSAGE: '.success-message',
            LOGIN_FORM: '#login-form',
            LOGO: '.logo, [data-testid="logo"]',
            TITLE: 'h1, .page-title',
            SUBTITLE: 'h2, .page-subtitle'
        };
    }

    /**
     * Dashboard page element locators
     */
    static get DashboardPage() {
        return {
            WELCOME_MESSAGE: '.welcome-message',
            USER_MENU: '.user-menu, [data-testid="user-menu"]',
            LOGOUT_BUTTON: '.logout, [data-testid="logout"]',
            PROFILE_BUTTON: '.profile, [data-testid="profile"]',
            SETTINGS_BUTTON: '.settings, [data-testid="settings"]',
            NOTIFICATIONS_BELL: '.notifications, [data-testid="notifications"]',
            SEARCH_BAR: '.search-bar, [data-testid="search-bar"]',
            QUICK_ACTIONS: '.quick-actions, [data-testid="quick-actions"]',
            STATS_CARDS: '.stats-card, [data-testid="stats-card"]',
            RECENT_ACTIVITY: '.recent-activity, [data-testid="recent-activity"]',
            CHARTS_CONTAINER: '.charts, [data-testid="charts"]',
            DATA_TABLE: '.data-table, [data-testid="data-table"]'
        };
    }

    /**
     * Header component element locators
     */
    static get Header() {
        return {
            CONTAINER: '.header, [data-testid="header"]',
            LOGO: '.logo, [data-testid="logo"]',
            NAVIGATION_MENU: '.nav-menu, [data-testid="nav-menu"]',
            NAVIGATION_ITEM: '.nav-item, [data-testid="nav-item"]',
            USER_PROFILE: '.user-profile, [data-testid="user-profile"]',
            LOGOUT_BUTTON: '.logout, [data-testid="logout"]',
            SEARCH_BOX: '.search-box, [data-testid="search-box"]',
            SEARCH_BUTTON: '.search-btn, [data-testid="search-button"]',
            NOTIFICATION_ICON: '.notification-icon, [data-testid="notification-icon"]',
            CART_ICON: '.cart-icon, [data-testid="cart-icon"]',
            MENU_TOGGLE: '.menu-toggle, [data-testid="menu-toggle"]'
        };
    }

    /**
     * Footer component element locators
     */
    static get Footer() {
        return {
            CONTAINER: '.footer, [data-testid="footer"]',
            COPYRIGHT: '.copyright, [data-testid="copyright"]',
            LINKS_SECTION: '.footer-links, [data-testid="footer-links"]',
            SOCIAL_LINKS: '.social-links, [data-testid="social-links"]',
            CONTACT_INFO: '.contact-info, [data-testid="contact-info"]',
            NEWSLETTER_SIGNUP: '.newsletter, [data-testid="newsletter"]'
        };
    }

    /**
     * Form component element locators
     */
    static get Form() {
        return {
            CONTAINER: '.form, [data-testid="form"]',
            INPUT_FIELD: 'input[type="text"], input[type="email"], input[type="password"]',
            EMAIL_FIELD: 'input[type="email"], [data-testid="email"]',
            PASSWORD_FIELD: 'input[type="password"], [data-testid="password"]',
            TEXTAREA: 'textarea, [data-testid="textarea"]',
            SELECT_DROPDOWN: 'select, [data-testid="select"]',
            CHECKBOX: 'input[type="checkbox"], [data-testid="checkbox"]',
            RADIO_BUTTON: 'input[type="radio"], [data-testid="radio"]',
            SUBMIT_BUTTON: 'button[type="submit"], .submit-btn',
            RESET_BUTTON: 'button[type="reset"], .reset-btn',
            CANCEL_BUTTON: '.cancel-btn, [data-testid="cancel"]',
            ERROR_MESSAGE: '.error, .field-error, [data-testid="error"]',
            SUCCESS_MESSAGE: '.success, .field-success, [data-testid="success"]',
            REQUIRED_INDICATOR: '.required, .asterisk, [data-testid="required"]'
        };
    }

    /**
     * Modal component element locators
     */
    static get Modal() {
        return {
            CONTAINER: '.modal, .popup, [data-testid="modal"]',
            BACKDROP: '.modal-backdrop, .popup-backdrop',
            HEADER: '.modal-header, .popup-header',
            TITLE: '.modal-title, .popup-title',
            BODY: '.modal-body, .popup-body',
            FOOTER: '.modal-footer, .popup-footer',
            CLOSE_BUTTON: '.close, .btn-close, [data-testid="close"]',
            CONFIRM_BUTTON: '.confirm, .btn-confirm, [data-testid="confirm"]',
            CANCEL_BUTTON: '.cancel, .btn-cancel, [data-testid="cancel"]'
        };
    }

    /**
     * Table component element locators
     */
    static get Table() {
        return {
            CONTAINER: '.table, [data-testid="table"]',
            HEADER: '.table-header, thead',
            BODY: '.table-body, tbody',
            ROW: '.table-row, tr',
            CELL: '.table-cell, td',
            HEADER_CELL: '.table-header-cell, th',
            SORT_BUTTON: '.sort-btn, [data-testid="sort"]',
            FILTER_INPUT: '.filter-input, [data-testid="filter"]',
            PAGINATION: '.pagination, [data-testid="pagination"]',
            PAGE_SIZE_SELECTOR: '.page-size, [data-testid="page-size"]',
            SEARCH_INPUT: '.table-search, [data-testid="table-search"]',
            EXPORT_BUTTON: '.export-btn, [data-testid="export"]',
            IMPORT_BUTTON: '.import-btn, [data-testid="import"]'
        };
    }

    /**
     * Card component element locators
     */
    static get Card() {
        return {
            CONTAINER: '.card, [data-testid="card"]',
            HEADER: '.card-header, [data-testid="card-header"]',
            TITLE: '.card-title, [data-testid="card-title"]',
            BODY: '.card-body, [data-testid="card-body"]',
            FOOTER: '.card-footer, [data-testid="card-footer"]',
            IMAGE: '.card-image, [data-testid="card-image"]',
            ACTIONS: '.card-actions, [data-testid="card-actions"]',
            BADGE: '.card-badge, [data-testid="card-badge"]',
            LINK: '.card-link, [data-testid="card-link"]'
        };
    }

    /**
     * Button component element locators
     */
    static get Button() {
        return {
            PRIMARY: '.btn-primary, [data-testid="btn-primary"]',
            SECONDARY: '.btn-secondary, [data-testid="btn-secondary"]',
            SUCCESS: '.btn-success, [data-testid="btn-success"]',
            DANGER: '.btn-danger, [data-testid="btn-danger"]',
            WARNING: '.btn-warning, [data-testid="btn-warning"]',
            INFO: '.btn-info, [data-testid="btn-info"]',
            LIGHT: '.btn-light, [data-testid="btn-light"]',
            DARK: '.btn-dark, [data-testid="btn-dark"]',
            LINK: '.btn-link, [data-testid="btn-link"]',
            OUTLINE: '.btn-outline, [data-testid="btn-outline"]',
            SMALL: '.btn-sm, [data-testid="btn-sm"]',
            LARGE: '.btn-lg, [data-testid="btn-lg"]',
            DISABLED: '.btn:disabled, [disabled]'
        };
    }

    /**
     * Input component element locators
     */
    static get Input() {
        return {
            TEXT: 'input[type="text"], [data-testid="input-text"]',
            EMAIL: 'input[type="email"], [data-testid="input-email"]',
            PASSWORD: 'input[type="password"], [data-testid="input-password"]',
            NUMBER: 'input[type="number"], [data-testid="input-number"]',
            TEL: 'input[type="tel"], [data-testid="input-tel"]',
            URL: 'input[type="url"], [data-testid="input-url"]',
            SEARCH: 'input[type="search"], [data-testid="input-search"]',
            DATE: 'input[type="date"], [data-testid="input-date"]',
            TIME: 'input[type="time"], [data-testid="input-time"]',
            DATETIME: 'input[type="datetime-local"], [data-testid="input-datetime"]',
            FILE: 'input[type="file"], [data-testid="input-file"]',
            HIDDEN: 'input[type="hidden"], [data-testid="input-hidden"]',
            DISABLED: 'input:disabled, [disabled]',
            READONLY: 'input[readonly], [readonly]',
            REQUIRED: 'input[required], [required]',
            PLACEHOLDER: 'input[placeholder], [placeholder]'
        };
    }

    /**
     * Dropdown component element locators
     */
    static get Dropdown() {
        return {
            CONTAINER: '.dropdown, [data-testid="dropdown"]',
            TOGGLE: '.dropdown-toggle, [data-testid="dropdown-toggle"]',
            MENU: '.dropdown-menu, [data-testid="dropdown-menu"]',
            ITEM: '.dropdown-item, [data-testid="dropdown-item"]',
            DIVIDER: '.dropdown-divider, [data-testid="dropdown-divider"]',
            HEADER: '.dropdown-header, [data-testid="dropdown-header"]',
            DISABLED: '.dropdown-item.disabled, [disabled]'
        };
    }

    /**
     * Navigation component element locators
     */
    static get Navigation() {
        return {
            CONTAINER: '.nav, .navigation, [data-testid="nav"]',
            ITEM: '.nav-item, [data-testid="nav-item"]',
            LINK: '.nav-link, [data-testid="nav-link"]',
            ACTIVE: '.nav-item.active, .active',
            DISABLED: '.nav-item.disabled, .disabled',
            DROPDOWN: '.nav-dropdown, [data-testid="nav-dropdown"]',
            BRAND: '.navbar-brand, [data-testid="nav-brand"]',
            TOGGLE: '.navbar-toggler, [data-testid="nav-toggle"]',
            COLLAPSE: '.navbar-collapse, [data-testid="nav-collapse"]'
        };
    }

    /**
     * Alert component element locators
     */
    static get Alert() {
        return {
            CONTAINER: '.alert, [data-testid="alert"]',
            SUCCESS: '.alert-success, [data-testid="alert-success"]',
            INFO: '.alert-info, [data-testid="alert-info"]',
            WARNING: '.alert-warning, [data-testid="alert-warning"]',
            DANGER: '.alert-danger, [data-testid="alert-danger"]',
            DISMISSIBLE: '.alert-dismissible, [data-testid="alert-dismissible"]',
            CLOSE_BUTTON: '.alert-close, .close, [data-testid="alert-close"]',
            TITLE: '.alert-title, [data-testid="alert-title"]',
            MESSAGE: '.alert-message, [data-testid="alert-message"]'
        };
    }

    /**
     * Badge component element locators
     */
    static get Badge() {
        return {
            CONTAINER: '.badge, [data-testid="badge"]',
            PRIMARY: '.badge-primary, [data-testid="badge-primary"]',
            SECONDARY: '.badge-secondary, [data-testid="badge-secondary"]',
            SUCCESS: '.badge-success, [data-testid="badge-success"]',
            DANGER: '.badge-danger, [data-testid="badge-danger"]',
            WARNING: '.badge-warning, [data-testid="badge-warning"]',
            INFO: '.badge-info, [data-testid="badge-info"]',
            LIGHT: '.badge-light, [data-testid="badge-light"]',
            DARK: '.badge-dark, [data-testid="badge-dark"]',
            PILL: '.badge-pill, [data-testid="badge-pill"]'
        };
    }

    /**
     * Progress component element locators
     */
    static get Progress() {
        return {
            CONTAINER: '.progress, [data-testid="progress"]',
            BAR: '.progress-bar, [data-testid="progress-bar"]',
            STRIPED: '.progress-bar-striped, [data-testid="progress-striped"]',
            ANIMATED: '.progress-bar-animated, [data-testid="progress-animated"]',
            LABEL: '.progress-label, [data-testid="progress-label"]',
            VALUE: '.progress-value, [data-testid="progress-value"]'
        };
    }

    /**
     * Spinner component element locators
     */
    static get Spinner() {
        return {
            CONTAINER: '.spinner, .loading, [data-testid="spinner"]',
            BORDER: '.spinner-border, [data-testid="spinner-border"]',
            GROW: '.spinner-grow, [data-testid="spinner-grow"]',
            SMALL: '.spinner-sm, [data-testid="spinner-sm"]',
            TEXT: '.spinner-text, [data-testid="spinner-text"]'
        };
    }

    /**
     * Tooltip component element locators
     */
    static get Tooltip() {
        return {
            CONTAINER: '.tooltip, [data-testid="tooltip"]',
            INNER: '.tooltip-inner, [data-testid="tooltip-inner"]',
            ARROW: '.tooltip-arrow, [data-testid="tooltip-arrow"]',
            TRIGGER: '[data-bs-toggle="tooltip"], [data-testid="tooltip-trigger"]'
        };
    }

    /**
     * Popover component element locators
     */
    static get Popover() {
        return {
            CONTAINER: '.popover, [data-testid="popover"]',
            HEADER: '.popover-header, [data-testid="popover-header"]',
            BODY: '.popover-body, [data-testid="popover-body"]',
            ARROW: '.popover-arrow, [data-testid="popover-arrow"]',
            TRIGGER: '[data-bs-toggle="popover"], [data-testid="popover-trigger"]'
        };
    }

    /**
     * Carousel component element locators
     */
    static get Carousel() {
        return {
            CONTAINER: '.carousel, [data-testid="carousel"]',
            INNER: '.carousel-inner, [data-testid="carousel-inner"]',
            ITEM: '.carousel-item, [data-testid="carousel-item"]',
            ACTIVE: '.carousel-item.active, .active',
            PREV_BUTTON: '.carousel-control-prev, [data-testid="carousel-prev"]',
            NEXT_BUTTON: '.carousel-control-next, [data-testid="carousel-next"]',
            INDICATORS: '.carousel-indicators, [data-testid="carousel-indicators"]',
            INDICATOR: '.carousel-indicator, [data-testid="carousel-indicator"]',
            CAPTION: '.carousel-caption, [data-testid="carousel-caption"]'
        };
    }

    /**
     * Accordion component element locators
     */
    static get Accordion() {
        return {
            CONTAINER: '.accordion, [data-testid="accordion"]',
            ITEM: '.accordion-item, [data-testid="accordion-item"]',
            HEADER: '.accordion-header, [data-testid="accordion-header"]',
            BUTTON: '.accordion-button, [data-testid="accordion-button"]',
            COLLAPSE: '.accordion-collapse, [data-testid="accordion-collapse"]',
            BODY: '.accordion-body, [data-testid="accordion-body"]',
            ACTIVE: '.accordion-item.active, .active'
        };
    }

    /**
     * Tabs component element locators
     */
    static get Tabs() {
        return {
            CONTAINER: '.tabs, .nav-tabs, [data-testid="tabs"]',
            NAV: '.nav, [data-testid="tabs-nav"]',
            ITEM: '.nav-item, [data-testid="tab-item"]',
            LINK: '.nav-link, [data-testid="tab-link"]',
            ACTIVE: '.nav-link.active, .active',
            DISABLED: '.nav-link.disabled, .disabled',
            CONTENT: '.tab-content, [data-testid="tab-content"]',
            PANEL: '.tab-pane, [data-testid="tab-panel"]',
            ACTIVE_PANEL: '.tab-pane.active, .active'
        };
    }

    /**
     * Pagination component element locators
     */
    static get Pagination() {
        return {
            CONTAINER: '.pagination, [data-testid="pagination"]',
            ITEM: '.page-item, [data-testid="page-item"]',
            LINK: '.page-link, [data-testid="page-link"]',
            ACTIVE: '.page-item.active, .active',
            DISABLED: '.page-item.disabled, .disabled',
            PREV: '.page-item:first-child, [data-testid="page-prev"]',
            NEXT: '.page-item:last-child, [data-testid="page-next"]',
            FIRST: '[data-testid="page-first"]',
            LAST: '[data-testid="page-last"]',
            ELLIPSIS: '.page-item.disabled .page-link, [data-testid="page-ellipsis"]'
        };
    }

    /**
     * Breadcrumb component element locators
     */
    static get Breadcrumb() {
        return {
            CONTAINER: '.breadcrumb, [data-testid="breadcrumb"]',
            ITEM: '.breadcrumb-item, [data-testid="breadcrumb-item"]',
            LINK: '.breadcrumb-item a, [data-testid="breadcrumb-link"]',
            ACTIVE: '.breadcrumb-item.active, .active',
            SEPARATOR: '.breadcrumb-item + .breadcrumb-item::before, [data-testid="breadcrumb-separator"]'
        };
    }

    /**
     * List component element locators
     */
    static get List() {
        return {
            CONTAINER: '.list, [data-testid="list"]',
            ITEM: '.list-item, li, [data-testid="list-item"]',
            LINK: '.list-item a, li a, [data-testid="list-link"]',
            ACTIVE: '.list-item.active, .active',
            DISABLED: '.list-item.disabled, .disabled',
            DIVIDER: '.list-divider, .divider, [data-testid="list-divider"]',
            HEADER: '.list-header, [data-testid="list-header"]',
            FOOTER: '.list-footer, [data-testid="list-footer"]'
        };
    }

    /**
     * Grid component element locators
     */
    static get Grid() {
        return {
            CONTAINER: '.grid, .row, [data-testid="grid"]',
            ITEM: '.grid-item, .col, [data-testid="grid-item"]',
            ROW: '.row, [data-testid="grid-row"]',
            COLUMN: '.col, [data-testid="grid-col"]',
            GUTTER: '.gutter, [data-testid="grid-gutter"]',
            SPACING: '.spacing, [data-testid="grid-spacing"]'
        };
    }

    // =============================================================================
    // UTILITY METHODS
    // =============================================================================

    /**
     * Create locator by ID
     * @param {string} elementId - Element ID
     * @returns {string} CSS selector
     */
    static byId(elementId) {
        return `#${elementId}`;
    }

    /**
     * Create locator by class name
     * @param {string} className - Class name
     * @returns {string} CSS selector
     */
    static byClassName(className) {
        return `.${className}`;
    }

    /**
     * Create locator by CSS selector
     * @param {string} selector - CSS selector
     * @returns {string} CSS selector
     */
    static byCssSelector(selector) {
        return selector;
    }

    /**
     * Create locator by XPath
     * @param {string} xpath - XPath expression
     * @returns {string} XPath selector
     */
    static byXPath(xpath) {
        return xpath;
    }

    /**
     * Create locator by name attribute
     * @param {string} name - Name attribute value
     * @returns {string} CSS selector
     */
    static byName(name) {
        return `[name="${name}"]`;
    }

    /**
     * Create locator by tag name
     * @param {string} tagName - Tag name
     * @returns {string} CSS selector
     */
    static byTagName(tagName) {
        return tagName;
    }

    /**
     * Create locator by link text
     * @param {string} linkText - Link text
     * @returns {string} Text selector
     */
    static byLinkText(linkText) {
        return `text=${linkText}`;
    }

    /**
     * Create locator by partial link text
     * @param {string} partialLinkText - Partial link text
     * @returns {string} Text selector
     */
    static byPartialLinkText(partialLinkText) {
        return `text=${partialLinkText}`;
    }

    /**
     * Create locator by data-testid attribute
     * @param {string} testId - Data-testid value
     * @returns {string} CSS selector
     */
    static byDataTestId(testId) {
        return `[data-testid="${testId}"]`;
    }

    /**
     * Create locator by placeholder attribute
     * @param {string} placeholder - Placeholder value
     * @returns {string} CSS selector
     */
    static byPlaceholder(placeholder) {
        return `[placeholder="${placeholder}"]`;
    }

    /**
     * Create locator by value attribute
     * @param {string} value - Value attribute
     * @returns {string} CSS selector
     */
    static byValue(value) {
        return `[value="${value}"]`;
    }

    /**
     * Create locator by text content
     * @param {string} text - Text content
     * @returns {string} Text selector
     */
    static byText(text) {
        return `text=${text}`;
    }

    /**
     * Create locator by partial text content
     * @param {string} text - Partial text content
     * @returns {string} Text selector
     */
    static byPartialText(text) {
        return `text=${text}`;
    }

    /**
     * Create locator by containing class name
     * @param {string} className - Class name to contain
     * @returns {string} CSS selector
     */
    static byContainsClass(className) {
        return `[class*="${className}"]`;
    }

    /**
     * Create locator by class name starting with
     * @param {string} className - Class name prefix
     * @returns {string} CSS selector
     */
    static byStartsWithClass(className) {
        return `[class^="${className}"]`;
    }

    /**
     * Create locator by class name ending with
     * @param {string} className - Class name suffix
     * @returns {string} CSS selector
     */
    static byEndsWithClass(className) {
        return `[class$="${className}"]`;
    }

    /**
     * Create locator by role
     * @param {string} role - ARIA role
     * @returns {string} Role selector
     */
    static byRole(role) {
        return `role=${role}`;
    }

    /**
     * Create locator by label
     * @param {string} label - Label text
     * @returns {string} Label selector
     */
    static byLabel(label) {
        return `label=${label}`;
    }

    /**
     * Create locator by title
     * @param {string} title - Title attribute
     * @returns {string} CSS selector
     */
    static byTitle(title) {
        return `[title="${title}"]`;
    }

    /**
     * Create locator by alt text
     * @param {string} alt - Alt text
     * @returns {string} CSS selector
     */
    static byAltText(alt) {
        return `[alt="${alt}"]`;
    }

    /**
     * Create locator by aria-label
     * @param {string} label - Aria label
     * @returns {string} CSS selector
     */
    static byAriaLabel(label) {
        return `[aria-label="${label}"]`;
    }

    /**
     * Create locator by aria-labelledby
     * @param {string} id - Aria labelledby ID
     * @returns {string} CSS selector
     */
    static byAriaLabelledBy(id) {
        return `[aria-labelledby="${id}"]`;
    }

    /**
     * Create locator by aria-describedby
     * @param {string} id - Aria describedby ID
     * @returns {string} CSS selector
     */
    static byAriaDescribedBy(id) {
        return `[aria-describedby="${id}"]`;
    }

    /**
     * Create locator by nth child
     * @param {string} selector - Base selector
     * @param {number} index - Child index (1-based)
     * @returns {string} CSS selector
     */
    static byNthChild(selector, index) {
        return `${selector}:nth-child(${index})`;
    }

    /**
     * Create locator by first child
     * @param {string} selector - Base selector
     * @returns {string} CSS selector
     */
    static byFirstChild(selector) {
        return `${selector}:first-child`;
    }

    /**
     * Create locator by last child
     * @param {string} selector - Base selector
     * @returns {string} CSS selector
     */
    static byLastChild(selector) {
        return `${selector}:last-child`;
    }

    /**
     * Create locator by nth of type
     * @param {string} selector - Base selector
     * @param {number} index - Type index (1-based)
     * @returns {string} CSS selector
     */
    static byNthOfType(selector, index) {
        return `${selector}:nth-of-type(${index})`;
    }

    /**
     * Create locator by first of type
     * @param {string} selector - Base selector
     * @returns {string} CSS selector
     */
    static byFirstOfType(selector) {
        return `${selector}:first-of-type`;
    }

    /**
     * Create locator by last of type
     * @param {string} selector - Base selector
     * @returns {string} CSS selector
     */
    static byLastOfType(selector) {
        return `${selector}:last-of-type`;
    }

    /**
     * Create locator by not selector
     * @param {string} selector - Base selector
     * @param {string} exclude - Exclude selector
     * @returns {string} CSS selector
     */
    static byNot(selector, exclude) {
        return `${selector}:not(${exclude})`;
    }

    /**
     * Create locator by has selector
     * @param {string} parent - Parent selector
     * @param {string} child - Child selector
     * @returns {string} CSS selector
     */
    static byHas(parent, child) {
        return `${parent}:has(${child})`;
    }

    /**
     * Create locator by is selector
     * @param {string} selector - Selector
     * @returns {string} CSS selector
     */
    static byIs(selector) {
        return `:is(${selector})`;
    }

    /**
     * Create locator by where selector
     * @param {string} selector - Selector
     * @returns {string} CSS selector
     */
    static byWhere(selector) {
        return `:where(${selector})`;
    }
}

module.exports = Locators;

