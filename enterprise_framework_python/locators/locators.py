"""
Centralized locator management system
Organizes all element locators by page and component
"""

from selenium.webdriver.common.by import By


class Locators:
    """Centralized locator definitions"""

    # =============================================================================
    # COMMON LOCATORS
    # =============================================================================

    class Common:
        """Common elements used across multiple pages"""

        LOADING_SPINNER = (
            By.CSS_SELECTOR,
            ".loading, .spinner, [data-testid='loading']",
        )
        ERROR_MESSAGE = (
            By.CSS_SELECTOR,
            ".error, .alert-danger, [data-testid='error']",
        )
        SUCCESS_MESSAGE = (
            By.CSS_SELECTOR,
            ".success, .alert-success, [data-testid='success']",
        )
        NOTIFICATION = (
            By.CSS_SELECTOR,
            ".notification, .toast, [data-testid='notification']",
        )
        MODAL = (By.CSS_SELECTOR, ".modal, .popup, [data-testid='modal']")
        CLOSE_BUTTON = (By.CSS_SELECTOR, ".close, .btn-close, [data-testid='close']")
        CANCEL_BUTTON = (
            By.CSS_SELECTOR,
            ".cancel, .btn-cancel, [data-testid='cancel']",
        )
        SAVE_BUTTON = (By.CSS_SELECTOR, ".save, .btn-save, [data-testid='save']")
        SUBMIT_BUTTON = (
            By.CSS_SELECTOR,
            ".submit, .btn-submit, [data-testid='submit']",
        )
        DELETE_BUTTON = (
            By.CSS_SELECTOR,
            ".delete, .btn-delete, [data-testid='delete']",
        )
        EDIT_BUTTON = (By.CSS_SELECTOR, ".edit, .btn-edit, [data-testid='edit']")
        ADD_BUTTON = (By.CSS_SELECTOR, ".add, .btn-add, [data-testid='add']")
        SEARCH_INPUT = (
            By.CSS_SELECTOR,
            "input[type='search'], input[placeholder*='search'], [data-testid='search']",
        )
        SEARCH_BUTTON = (By.CSS_SELECTOR, ".search-btn, [data-testid='search-button']")
        FILTER_DROPDOWN = (By.CSS_SELECTOR, ".filter, select[data-testid='filter']")
        SORT_DROPDOWN = (By.CSS_SELECTOR, ".sort, select[data-testid='sort']")
        PAGINATION = (By.CSS_SELECTOR, ".pagination, [data-testid='pagination']")
        BREADCRUMB = (By.CSS_SELECTOR, ".breadcrumb, [data-testid='breadcrumb']")

    # =============================================================================
    # LOGIN PAGE LOCATORS
    # =============================================================================

    class LoginPage:
        """Login page element locators"""

        USERNAME_FIELD = (By.ID, "username")
        PASSWORD_FIELD = (By.ID, "password")
        LOGIN_BUTTON = (By.ID, "login-button")
        REMEMBER_ME_CHECKBOX = (By.ID, "remember-me")
        FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Forgot Password?")
        REGISTER_LINK = (By.LINK_TEXT, "Register")
        ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message")
        SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".success-message")
        LOGIN_FORM = (By.ID, "login-form")
        LOGO = (By.CSS_SELECTOR, ".logo, [data-testid='logo']")
        TITLE = (By.CSS_SELECTOR, "h1, .page-title")
        SUBTITLE = (By.CSS_SELECTOR, "h2, .page-subtitle")

    # =============================================================================
    # DASHBOARD PAGE LOCATORS
    # =============================================================================

    class DashboardPage:
        """Dashboard page element locators"""

        WELCOME_MESSAGE = (By.CSS_SELECTOR, ".welcome-message")
        USER_MENU = (By.CSS_SELECTOR, ".user-menu, [data-testid='user-menu']")
        LOGOUT_BUTTON = (By.CSS_SELECTOR, ".logout, [data-testid='logout']")
        PROFILE_BUTTON = (By.CSS_SELECTOR, ".profile, [data-testid='profile']")
        SETTINGS_BUTTON = (By.CSS_SELECTOR, ".settings, [data-testid='settings']")
        NOTIFICATIONS_BELL = (
            By.CSS_SELECTOR,
            ".notifications, [data-testid='notifications']",
        )
        SEARCH_BAR = (By.CSS_SELECTOR, ".search-bar, [data-testid='search-bar']")
        QUICK_ACTIONS = (
            By.CSS_SELECTOR,
            ".quick-actions, [data-testid='quick-actions']",
        )
        STATS_CARDS = (By.CSS_SELECTOR, ".stats-card, [data-testid='stats-card']")
        RECENT_ACTIVITY = (
            By.CSS_SELECTOR,
            ".recent-activity, [data-testid='recent-activity']",
        )
        CHARTS_CONTAINER = (By.CSS_SELECTOR, ".charts, [data-testid='charts']")
        DATA_TABLE = (By.CSS_SELECTOR, ".data-table, [data-testid='data-table']")

    # =============================================================================
    # HEADER COMPONENT LOCATORS
    # =============================================================================

    class Header:
        """Header component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".header, [data-testid='header']")
        LOGO = (By.CSS_SELECTOR, ".logo, [data-testid='logo']")
        NAVIGATION_MENU = (By.CSS_SELECTOR, ".nav-menu, [data-testid='nav-menu']")
        NAVIGATION_ITEM = (By.CSS_SELECTOR, ".nav-item, [data-testid='nav-item']")
        USER_PROFILE = (By.CSS_SELECTOR, ".user-profile, [data-testid='user-profile']")
        LOGOUT_BUTTON = (By.CSS_SELECTOR, ".logout, [data-testid='logout']")
        SEARCH_BOX = (By.CSS_SELECTOR, ".search-box, [data-testid='search-box']")
        SEARCH_BUTTON = (By.CSS_SELECTOR, ".search-btn, [data-testid='search-button']")
        NOTIFICATION_ICON = (
            By.CSS_SELECTOR,
            ".notification-icon, [data-testid='notification-icon']",
        )
        CART_ICON = (By.CSS_SELECTOR, ".cart-icon, [data-testid='cart-icon']")
        MENU_TOGGLE = (By.CSS_SELECTOR, ".menu-toggle, [data-testid='menu-toggle']")

    # =============================================================================
    # FOOTER COMPONENT LOCATORS
    # =============================================================================

    class Footer:
        """Footer component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".footer, [data-testid='footer']")
        COPYRIGHT = (By.CSS_SELECTOR, ".copyright, [data-testid='copyright']")
        LINKS_SECTION = (By.CSS_SELECTOR, ".footer-links, [data-testid='footer-links']")
        SOCIAL_LINKS = (By.CSS_SELECTOR, ".social-links, [data-testid='social-links']")
        CONTACT_INFO = (By.CSS_SELECTOR, ".contact-info, [data-testid='contact-info']")
        NEWSLETTER_SIGNUP = (By.CSS_SELECTOR, ".newsletter, [data-testid='newsletter']")

    # =============================================================================
    # FORM COMPONENT LOCATORS
    # =============================================================================

    class Form:
        """Form component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".form, [data-testid='form']")
        INPUT_FIELD = (
            By.CSS_SELECTOR,
            "input[type='text'], input[type='email'], input[type='password']",
        )
        EMAIL_FIELD = (By.CSS_SELECTOR, "input[type='email'], [data-testid='email']")
        PASSWORD_FIELD = (
            By.CSS_SELECTOR,
            "input[type='password'], [data-testid='password']",
        )
        TEXTAREA = (By.CSS_SELECTOR, "textarea, [data-testid='textarea']")
        SELECT_DROPDOWN = (By.CSS_SELECTOR, "select, [data-testid='select']")
        CHECKBOX = (By.CSS_SELECTOR, "input[type='checkbox'], [data-testid='checkbox']")
        RADIO_BUTTON = (By.CSS_SELECTOR, "input[type='radio'], [data-testid='radio']")
        SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit'], .submit-btn")
        RESET_BUTTON = (By.CSS_SELECTOR, "button[type='reset'], .reset-btn")
        CANCEL_BUTTON = (By.CSS_SELECTOR, ".cancel-btn, [data-testid='cancel']")
        ERROR_MESSAGE = (By.CSS_SELECTOR, ".error, .field-error, [data-testid='error']")
        SUCCESS_MESSAGE = (
            By.CSS_SELECTOR,
            ".success, .field-success, [data-testid='success']",
        )
        REQUIRED_INDICATOR = (
            By.CSS_SELECTOR,
            ".required, .asterisk, [data-testid='required']",
        )

    # =============================================================================
    # MODAL COMPONENT LOCATORS
    # =============================================================================

    class Modal:
        """Modal component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".modal, .popup, [data-testid='modal']")
        BACKDROP = (By.CSS_SELECTOR, ".modal-backdrop, .popup-backdrop")
        HEADER = (By.CSS_SELECTOR, ".modal-header, .popup-header")
        TITLE = (By.CSS_SELECTOR, ".modal-title, .popup-title")
        BODY = (By.CSS_SELECTOR, ".modal-body, .popup-body")
        FOOTER = (By.CSS_SELECTOR, ".modal-footer, .popup-footer")
        CLOSE_BUTTON = (By.CSS_SELECTOR, ".close, .btn-close, [data-testid='close']")
        CONFIRM_BUTTON = (
            By.CSS_SELECTOR,
            ".confirm, .btn-confirm, [data-testid='confirm']",
        )
        CANCEL_BUTTON = (
            By.CSS_SELECTOR,
            ".cancel, .btn-cancel, [data-testid='cancel']",
        )

    # =============================================================================
    # TABLE COMPONENT LOCATORS
    # =============================================================================

    class Table:
        """Table component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".table, [data-testid='table']")
        HEADER = (By.CSS_SELECTOR, ".table-header, thead")
        BODY = (By.CSS_SELECTOR, ".table-body, tbody")
        ROW = (By.CSS_SELECTOR, ".table-row, tr")
        CELL = (By.CSS_SELECTOR, ".table-cell, td")
        HEADER_CELL = (By.CSS_SELECTOR, ".table-header-cell, th")
        SORT_BUTTON = (By.CSS_SELECTOR, ".sort-btn, [data-testid='sort']")
        FILTER_INPUT = (By.CSS_SELECTOR, ".filter-input, [data-testid='filter']")
        PAGINATION = (By.CSS_SELECTOR, ".pagination, [data-testid='pagination']")
        PAGE_SIZE_SELECTOR = (By.CSS_SELECTOR, ".page-size, [data-testid='page-size']")
        SEARCH_INPUT = (By.CSS_SELECTOR, ".table-search, [data-testid='table-search']")
        EXPORT_BUTTON = (By.CSS_SELECTOR, ".export-btn, [data-testid='export']")
        IMPORT_BUTTON = (By.CSS_SELECTOR, ".import-btn, [data-testid='import']")

    # =============================================================================
    # CARD COMPONENT LOCATORS
    # =============================================================================

    class Card:
        """Card component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".card, [data-testid='card']")
        HEADER = (By.CSS_SELECTOR, ".card-header, [data-testid='card-header']")
        TITLE = (By.CSS_SELECTOR, ".card-title, [data-testid='card-title']")
        BODY = (By.CSS_SELECTOR, ".card-body, [data-testid='card-body']")
        FOOTER = (By.CSS_SELECTOR, ".card-footer, [data-testid='card-footer']")
        IMAGE = (By.CSS_SELECTOR, ".card-image, [data-testid='card-image']")
        ACTIONS = (By.CSS_SELECTOR, ".card-actions, [data-testid='card-actions']")
        BADGE = (By.CSS_SELECTOR, ".card-badge, [data-testid='card-badge']")
        LINK = (By.CSS_SELECTOR, ".card-link, [data-testid='card-link']")

    # =============================================================================
    # BUTTON COMPONENT LOCATORS
    # =============================================================================

    class Button:
        """Button component element locators"""

        PRIMARY = (By.CSS_SELECTOR, ".btn-primary, [data-testid='btn-primary']")
        SECONDARY = (By.CSS_SELECTOR, ".btn-secondary, [data-testid='btn-secondary']")
        SUCCESS = (By.CSS_SELECTOR, ".btn-success, [data-testid='btn-success']")
        DANGER = (By.CSS_SELECTOR, ".btn-danger, [data-testid='btn-danger']")
        WARNING = (By.CSS_SELECTOR, ".btn-warning, [data-testid='btn-warning']")
        INFO = (By.CSS_SELECTOR, ".btn-info, [data-testid='btn-info']")
        LIGHT = (By.CSS_SELECTOR, ".btn-light, [data-testid='btn-light']")
        DARK = (By.CSS_SELECTOR, ".btn-dark, [data-testid='btn-dark']")
        LINK = (By.CSS_SELECTOR, ".btn-link, [data-testid='btn-link']")
        OUTLINE = (By.CSS_SELECTOR, ".btn-outline, [data-testid='btn-outline']")
        SMALL = (By.CSS_SELECTOR, ".btn-sm, [data-testid='btn-sm']")
        LARGE = (By.CSS_SELECTOR, ".btn-lg, [data-testid='btn-lg']")
        DISABLED = (By.CSS_SELECTOR, ".btn:disabled, [disabled]")

    # =============================================================================
    # INPUT COMPONENT LOCATORS
    # =============================================================================

    class Input:
        """Input component element locators"""

        TEXT = (By.CSS_SELECTOR, "input[type='text'], [data-testid='input-text']")
        EMAIL = (By.CSS_SELECTOR, "input[type='email'], [data-testid='input-email']")
        PASSWORD = (
            By.CSS_SELECTOR,
            "input[type='password'], [data-testid='input-password']",
        )
        NUMBER = (By.CSS_SELECTOR, "input[type='number'], [data-testid='input-number']")
        TEL = (By.CSS_SELECTOR, "input[type='tel'], [data-testid='input-tel']")
        URL = (By.CSS_SELECTOR, "input[type='url'], [data-testid='input-url']")
        SEARCH = (By.CSS_SELECTOR, "input[type='search'], [data-testid='input-search']")
        DATE = (By.CSS_SELECTOR, "input[type='date'], [data-testid='input-date']")
        TIME = (By.CSS_SELECTOR, "input[type='time'], [data-testid='input-time']")
        DATETIME = (
            By.CSS_SELECTOR,
            "input[type='datetime-local'], [data-testid='input-datetime']",
        )
        FILE = (By.CSS_SELECTOR, "input[type='file'], [data-testid='input-file']")
        HIDDEN = (By.CSS_SELECTOR, "input[type='hidden'], [data-testid='input-hidden']")
        DISABLED = (By.CSS_SELECTOR, "input:disabled, [disabled]")
        READONLY = (By.CSS_SELECTOR, "input[readonly], [readonly]")
        REQUIRED = (By.CSS_SELECTOR, "input[required], [required]")
        PLACEHOLDER = (By.CSS_SELECTOR, "input[placeholder], [placeholder]")

    # =============================================================================
    # DROPDOWN COMPONENT LOCATORS
    # =============================================================================

    class Dropdown:
        """Dropdown component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".dropdown, [data-testid='dropdown']")
        TOGGLE = (By.CSS_SELECTOR, ".dropdown-toggle, [data-testid='dropdown-toggle']")
        MENU = (By.CSS_SELECTOR, ".dropdown-menu, [data-testid='dropdown-menu']")
        ITEM = (By.CSS_SELECTOR, ".dropdown-item, [data-testid='dropdown-item']")
        DIVIDER = (
            By.CSS_SELECTOR,
            ".dropdown-divider, [data-testid='dropdown-divider']",
        )
        HEADER = (By.CSS_SELECTOR, ".dropdown-header, [data-testid='dropdown-header']")
        DISABLED = (By.CSS_SELECTOR, ".dropdown-item.disabled, [disabled]")

    # =============================================================================
    # NAVIGATION COMPONENT LOCATORS
    # =============================================================================

    class Navigation:
        """Navigation component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".nav, .navigation, [data-testid='nav']")
        ITEM = (By.CSS_SELECTOR, ".nav-item, [data-testid='nav-item']")
        LINK = (By.CSS_SELECTOR, ".nav-link, [data-testid='nav-link']")
        ACTIVE = (By.CSS_SELECTOR, ".nav-item.active, .active")
        DISABLED = (By.CSS_SELECTOR, ".nav-item.disabled, .disabled")
        DROPDOWN = (By.CSS_SELECTOR, ".nav-dropdown, [data-testid='nav-dropdown']")
        BRAND = (By.CSS_SELECTOR, ".navbar-brand, [data-testid='nav-brand']")
        TOGGLE = (By.CSS_SELECTOR, ".navbar-toggler, [data-testid='nav-toggle']")
        COLLAPSE = (By.CSS_SELECTOR, ".navbar-collapse, [data-testid='nav-collapse']")

    # =============================================================================
    # ALERT COMPONENT LOCATORS
    # =============================================================================

    class Alert:
        """Alert component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".alert, [data-testid='alert']")
        SUCCESS = (By.CSS_SELECTOR, ".alert-success, [data-testid='alert-success']")
        INFO = (By.CSS_SELECTOR, ".alert-info, [data-testid='alert-info']")
        WARNING = (By.CSS_SELECTOR, ".alert-warning, [data-testid='alert-warning']")
        DANGER = (By.CSS_SELECTOR, ".alert-danger, [data-testid='alert-danger']")
        DISMISSIBLE = (
            By.CSS_SELECTOR,
            ".alert-dismissible, [data-testid='alert-dismissible']",
        )
        CLOSE_BUTTON = (
            By.CSS_SELECTOR,
            ".alert-close, .close, [data-testid='alert-close']",
        )
        TITLE = (By.CSS_SELECTOR, ".alert-title, [data-testid='alert-title']")
        MESSAGE = (By.CSS_SELECTOR, ".alert-message, [data-testid='alert-message']")

    # =============================================================================
    # BADGE COMPONENT LOCATORS
    # =============================================================================

    class Badge:
        """Badge component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".badge, [data-testid='badge']")
        PRIMARY = (By.CSS_SELECTOR, ".badge-primary, [data-testid='badge-primary']")
        SECONDARY = (
            By.CSS_SELECTOR,
            ".badge-secondary, [data-testid='badge-secondary']",
        )
        SUCCESS = (By.CSS_SELECTOR, ".badge-success, [data-testid='badge-success']")
        DANGER = (By.CSS_SELECTOR, ".badge-danger, [data-testid='badge-danger']")
        WARNING = (By.CSS_SELECTOR, ".badge-warning, [data-testid='badge-warning']")
        INFO = (By.CSS_SELECTOR, ".badge-info, [data-testid='badge-info']")
        LIGHT = (By.CSS_SELECTOR, ".badge-light, [data-testid='badge-light']")
        DARK = (By.CSS_SELECTOR, ".badge-dark, [data-testid='badge-dark']")
        PILL = (By.CSS_SELECTOR, ".badge-pill, [data-testid='badge-pill']")

    # =============================================================================
    # PROGRESS COMPONENT LOCATORS
    # =============================================================================

    class Progress:
        """Progress component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".progress, [data-testid='progress']")
        BAR = (By.CSS_SELECTOR, ".progress-bar, [data-testid='progress-bar']")
        STRIPED = (
            By.CSS_SELECTOR,
            ".progress-bar-striped, [data-testid='progress-striped']",
        )
        ANIMATED = (
            By.CSS_SELECTOR,
            ".progress-bar-animated, [data-testid='progress-animated']",
        )
        LABEL = (By.CSS_SELECTOR, ".progress-label, [data-testid='progress-label']")
        VALUE = (By.CSS_SELECTOR, ".progress-value, [data-testid='progress-value']")

    # =============================================================================
    # SPINNER COMPONENT LOCATORS
    # =============================================================================

    class Spinner:
        """Spinner component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".spinner, .loading, [data-testid='spinner']")
        BORDER = (By.CSS_SELECTOR, ".spinner-border, [data-testid='spinner-border']")
        GROW = (By.CSS_SELECTOR, ".spinner-grow, [data-testid='spinner-grow']")
        SMALL = (By.CSS_SELECTOR, ".spinner-sm, [data-testid='spinner-sm']")
        TEXT = (By.CSS_SELECTOR, ".spinner-text, [data-testid='spinner-text']")

    # =============================================================================
    # TOOLTIP COMPONENT LOCATORS
    # =============================================================================

    class Tooltip:
        """Tooltip component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".tooltip, [data-testid='tooltip']")
        INNER = (By.CSS_SELECTOR, ".tooltip-inner, [data-testid='tooltip-inner']")
        ARROW = (By.CSS_SELECTOR, ".tooltip-arrow, [data-testid='tooltip-arrow']")
        TRIGGER = (
            By.CSS_SELECTOR,
            "[data-bs-toggle='tooltip'], [data-testid='tooltip-trigger']",
        )

    # =============================================================================
    # POPOVER COMPONENT LOCATORS
    # =============================================================================

    class Popover:
        """Popover component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".popover, [data-testid='popover']")
        HEADER = (By.CSS_SELECTOR, ".popover-header, [data-testid='popover-header']")
        BODY = (By.CSS_SELECTOR, ".popover-body, [data-testid='popover-body']")
        ARROW = (By.CSS_SELECTOR, ".popover-arrow, [data-testid='popover-arrow']")
        TRIGGER = (
            By.CSS_SELECTOR,
            "[data-bs-toggle='popover'], [data-testid='popover-trigger']",
        )

    # =============================================================================
    # CAROUSEL COMPONENT LOCATORS
    # =============================================================================

    class Carousel:
        """Carousel component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".carousel, [data-testid='carousel']")
        INNER = (By.CSS_SELECTOR, ".carousel-inner, [data-testid='carousel-inner']")
        ITEM = (By.CSS_SELECTOR, ".carousel-item, [data-testid='carousel-item']")
        ACTIVE = (By.CSS_SELECTOR, ".carousel-item.active, .active")
        PREV_BUTTON = (
            By.CSS_SELECTOR,
            ".carousel-control-prev, [data-testid='carousel-prev']",
        )
        NEXT_BUTTON = (
            By.CSS_SELECTOR,
            ".carousel-control-next, [data-testid='carousel-next']",
        )
        INDICATORS = (
            By.CSS_SELECTOR,
            ".carousel-indicators, [data-testid='carousel-indicators']",
        )
        INDICATOR = (
            By.CSS_SELECTOR,
            ".carousel-indicator, [data-testid='carousel-indicator']",
        )
        CAPTION = (
            By.CSS_SELECTOR,
            ".carousel-caption, [data-testid='carousel-caption']",
        )

    # =============================================================================
    # ACCORDION COMPONENT LOCATORS
    # =============================================================================

    class Accordion:
        """Accordion component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".accordion, [data-testid='accordion']")
        ITEM = (By.CSS_SELECTOR, ".accordion-item, [data-testid='accordion-item']")
        HEADER = (
            By.CSS_SELECTOR,
            ".accordion-header, [data-testid='accordion-header']",
        )
        BUTTON = (
            By.CSS_SELECTOR,
            ".accordion-button, [data-testid='accordion-button']",
        )
        COLLAPSE = (
            By.CSS_SELECTOR,
            ".accordion-collapse, [data-testid='accordion-collapse']",
        )
        BODY = (By.CSS_SELECTOR, ".accordion-body, [data-testid='accordion-body']")
        ACTIVE = (By.CSS_SELECTOR, ".accordion-item.active, .active")

    # =============================================================================
    # TABS COMPONENT LOCATORS
    # =============================================================================

    class Tabs:
        """Tabs component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".tabs, .nav-tabs, [data-testid='tabs']")
        NAV = (By.CSS_SELECTOR, ".nav, [data-testid='tabs-nav']")
        ITEM = (By.CSS_SELECTOR, ".nav-item, [data-testid='tab-item']")
        LINK = (By.CSS_SELECTOR, ".nav-link, [data-testid='tab-link']")
        ACTIVE = (By.CSS_SELECTOR, ".nav-link.active, .active")
        DISABLED = (By.CSS_SELECTOR, ".nav-link.disabled, .disabled")
        CONTENT = (By.CSS_SELECTOR, ".tab-content, [data-testid='tab-content']")
        PANEL = (By.CSS_SELECTOR, ".tab-pane, [data-testid='tab-panel']")
        ACTIVE_PANEL = (By.CSS_SELECTOR, ".tab-pane.active, .active")

    # =============================================================================
    # PAGINATION COMPONENT LOCATORS
    # =============================================================================

    class Pagination:
        """Pagination component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".pagination, [data-testid='pagination']")
        ITEM = (By.CSS_SELECTOR, ".page-item, [data-testid='page-item']")
        LINK = (By.CSS_SELECTOR, ".page-link, [data-testid='page-link']")
        ACTIVE = (By.CSS_SELECTOR, ".page-item.active, .active")
        DISABLED = (By.CSS_SELECTOR, ".page-item.disabled, .disabled")
        PREV = (By.CSS_SELECTOR, ".page-item:first-child, [data-testid='page-prev']")
        NEXT = (By.CSS_SELECTOR, ".page-item:last-child, [data-testid='page-next']")
        FIRST = (By.CSS_SELECTOR, "[data-testid='page-first']")
        LAST = (By.CSS_SELECTOR, "[data-testid='page-last']")
        ELLIPSIS = (
            By.CSS_SELECTOR,
            ".page-item.disabled .page-link, [data-testid='page-ellipsis']",
        )

    # =============================================================================
    # BREADCRUMB COMPONENT LOCATORS
    # =============================================================================

    class Breadcrumb:
        """Breadcrumb component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".breadcrumb, [data-testid='breadcrumb']")
        ITEM = (By.CSS_SELECTOR, ".breadcrumb-item, [data-testid='breadcrumb-item']")
        LINK = (By.CSS_SELECTOR, ".breadcrumb-item a, [data-testid='breadcrumb-link']")
        ACTIVE = (By.CSS_SELECTOR, ".breadcrumb-item.active, .active")
        SEPARATOR = (
            By.CSS_SELECTOR,
            ".breadcrumb-item + .breadcrumb-item::before, [data-testid='breadcrumb-separator']",
        )

    # =============================================================================
    # LIST COMPONENT LOCATORS
    # =============================================================================

    class List:
        """List component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".list, [data-testid='list']")
        ITEM = (By.CSS_SELECTOR, ".list-item, li, [data-testid='list-item']")
        LINK = (By.CSS_SELECTOR, ".list-item a, li a, [data-testid='list-link']")
        ACTIVE = (By.CSS_SELECTOR, ".list-item.active, .active")
        DISABLED = (By.CSS_SELECTOR, ".list-item.disabled, .disabled")
        DIVIDER = (
            By.CSS_SELECTOR,
            ".list-divider, .divider, [data-testid='list-divider']",
        )
        HEADER = (By.CSS_SELECTOR, ".list-header, [data-testid='list-header']")
        FOOTER = (By.CSS_SELECTOR, ".list-footer, [data-testid='list-footer']")

    # =============================================================================
    # GRID COMPONENT LOCATORS
    # =============================================================================

    class Grid:
        """Grid component element locators"""

        CONTAINER = (By.CSS_SELECTOR, ".grid, .row, [data-testid='grid']")
        ITEM = (By.CSS_SELECTOR, ".grid-item, .col, [data-testid='grid-item']")
        ROW = (By.CSS_SELECTOR, ".row, [data-testid='grid-row']")
        COLUMN = (By.CSS_SELECTOR, ".col, [data-testid='grid-col']")
        GUTTER = (By.CSS_SELECTOR, ".gutter, [data-testid='grid-gutter']")
        SPACING = (By.CSS_SELECTOR, ".spacing, [data-testid='grid-spacing']")

    # =============================================================================
    # UTILITY METHODS
    # =============================================================================

    @staticmethod
    def by_id(element_id: str) -> Tuple[str, str]:
        """Create locator by ID"""
        return (By.ID, element_id)

    @staticmethod
    def by_class_name(class_name: str) -> Tuple[str, str]:
        """Create locator by class name"""
        return (By.CLASS_NAME, class_name)

    @staticmethod
    def by_css_selector(selector: str) -> Tuple[str, str]:
        """Create locator by CSS selector"""
        return (By.CSS_SELECTOR, selector)

    @staticmethod
    def by_xpath(xpath: str) -> Tuple[str, str]:
        """Create locator by XPath"""
        return (By.XPATH, xpath)

    @staticmethod
    def by_name(name: str) -> Tuple[str, str]:
        """Create locator by name attribute"""
        return (By.NAME, name)

    @staticmethod
    def by_tag_name(tag_name: str) -> Tuple[str, str]:
        """Create locator by tag name"""
        return (By.TAG_NAME, tag_name)

    @staticmethod
    def by_link_text(link_text: str) -> Tuple[str, str]:
        """Create locator by link text"""
        return (By.LINK_TEXT, link_text)

    @staticmethod
    def by_partial_link_text(partial_link_text: str) -> Tuple[str, str]:
        """Create locator by partial link text"""
        return (By.PARTIAL_LINK_TEXT, partial_link_text)

    @staticmethod
    def by_data_testid(test_id: str) -> Tuple[str, str]:
        """Create locator by data-testid attribute"""
        return (By.CSS_SELECTOR, f"[data-testid='{test_id}']")

    @staticmethod
    def by_placeholder(placeholder: str) -> Tuple[str, str]:
        """Create locator by placeholder attribute"""
        return (By.CSS_SELECTOR, f"[placeholder='{placeholder}']")

    @staticmethod
    def by_value(value: str) -> Tuple[str, str]:
        """Create locator by value attribute"""
        return (By.CSS_SELECTOR, f"[value='{value}']")

    @staticmethod
    def by_text(text: str) -> Tuple[str, str]:
        """Create locator by text content"""
        return (By.XPATH, f"//*[text()='{text}']")

    @staticmethod
    def by_partial_text(text: str) -> Tuple[str, str]:
        """Create locator by partial text content"""
        return (By.XPATH, f"//*[contains(text(), '{text}')]")

    @staticmethod
    def by_contains_class(class_name: str) -> Tuple[str, str]:
        """Create locator by containing class name"""
        return (By.CSS_SELECTOR, f"[class*='{class_name}']")

    @staticmethod
    def by_starts_with_class(class_name: str) -> Tuple[str, str]:
        """Create locator by class name starting with"""
        return (By.CSS_SELECTOR, f"[class^='{class_name}']")

    @staticmethod
    def by_ends_with_class(class_name: str) -> Tuple[str, str]:
        """Create locator by class name ending with"""
        return (By.CSS_SELECTOR, f"[class$='{class_name}']")




