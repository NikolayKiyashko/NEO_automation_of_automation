/**
 * Login Page Object Model
 * Implements Page Object Pattern for login functionality
 */

const BasePage = require('../../utils/BasePage');
const Locators = require('../../../locators/Locators');

class LoginPage extends BasePage {
    /**
     * Initialize login page
     * @param {import('@playwright/test').Page} page - Playwright page instance
     */
    constructor(page) {
        super(page, 'LoginPage');

        // Page locators
        this.usernameField = Locators.LoginPage.USERNAME_FIELD;
        this.passwordField = Locators.LoginPage.PASSWORD_FIELD;
        this.loginButton = Locators.LoginPage.LOGIN_BUTTON;
        this.rememberMeCheckbox = Locators.LoginPage.REMEMBER_ME_CHECKBOX;
        this.forgotPasswordLink = Locators.LoginPage.FORGOT_PASSWORD_LINK;
        this.registerLink = Locators.LoginPage.REGISTER_LINK;
        this.errorMessage = Locators.LoginPage.ERROR_MESSAGE;
        this.successMessage = Locators.LoginPage.SUCCESS_MESSAGE;
        this.loginForm = Locators.LoginPage.LOGIN_FORM;
        this.logo = Locators.LoginPage.LOGO;
        this.title = Locators.LoginPage.TITLE;
        this.subtitle = Locators.LoginPage.SUBTITLE;
    }

    // =============================================================================
    // NAVIGATION METHODS
    // =============================================================================

    /**
     * Navigate to login page
     */
    async navigateToLoginPage() {
        const loginUrl = `${this.config.baseUrl}/login`;
        await this.navigateTo(loginUrl);
        await this.waitForPageLoad();
        this.logger.step('Navigated to login page');
    }

    /**
     * Check if login page is loaded
     * @returns {Promise<boolean>} True if login page is loaded
     */
    async isLoginPageLoaded() {
        try {
            return await this.isElementVisible(this.loginForm) &&
                await this.isElementVisible(this.usernameField) &&
                await this.isElementVisible(this.passwordField) &&
                await this.isElementVisible(this.loginButton);
        } catch (error) {
            this.logger.error(`Failed to check if login page is loaded: ${error.message}`);
            return false;
        }
    }

    // =============================================================================
    // LOGIN METHODS
    // =============================================================================

    /**
     * Perform login action
     * @param {string} username - Username to login with
     * @param {string} password - Password to login with
     * @param {boolean} rememberMe - Whether to check remember me checkbox
     */
    async login(username, password, rememberMe = false) {
        try {
            this.logger.step(`Attempting to login with username: ${username}`);

            // Clear and fill username field
            await this.sendKeys(this.usernameField, username, true);
            this.logger.action(`Entered username: ${username}`);

            // Clear and fill password field
            await this.sendKeys(this.passwordField, password, true);
            this.logger.action(`Entered password: ${'*'.repeat(password.length)}`);

            // Handle remember me checkbox
            if (rememberMe) {
                await this.checkCheckbox(this.rememberMeCheckbox);
                this.logger.action('Checked remember me checkbox');
            }

            // Click login button
            await this.clickElement(this.loginButton);
            this.logger.action('Clicked login button');

            // Wait for page to process login
            await this.wait(2000);

        } catch (error) {
            this.logger.error(`Login failed: ${error.message}`);
            await this.takeScreenshot(`login_failed_${username}`);
            throw error;
        }
    }

    /**
     * Quick login without additional checks
     * @param {string} username - Username to login with
     * @param {string} password - Password to login with
     */
    async quickLogin(username, password) {
        await this.sendKeys(this.usernameField, username);
        await this.sendKeys(this.passwordField, password);
        await this.clickElement(this.loginButton);
        this.logger.step(`Quick login performed for user: ${username}`);
    }

    /**
     * Login using Enter key instead of clicking button
     * @param {string} username - Username to login with
     * @param {string} password - Password to login with
     */
    async loginWithEnterKey(username, password) {
        await this.sendKeys(this.usernameField, username);
        await this.sendKeys(this.passwordField, password);

        // Press Enter key on password field
        const passwordElement = await this.findElement(this.passwordField);
        await passwordElement.press('Enter');

        this.logger.step(`Login performed using Enter key for user: ${username}`);
    }

    // =============================================================================
    // VALIDATION METHODS
    // =============================================================================

    /**
     * Check if login was successful
     * @returns {Promise<boolean>} True if login was successful
     */
    async isLoginSuccessful() {
        try {
            // Check for success indicators
            const successIndicators = [
                this.successMessage,
                Locators.Common.USER_MENU,
                Locators.Common.LOGOUT_BUTTON
            ];

            for (const indicator of successIndicators) {
                if (await this.isElementVisible(indicator, 5000)) {
                    this.logger.verification('Login successful - success indicator found');
                    return true;
                }
            }

            // Check if we're no longer on login page
            const currentUrl = await this.getCurrentUrl();
            if (!currentUrl.includes('/login') && (currentUrl.includes('/dashboard') || currentUrl.includes('/home'))) {
                this.logger.verification('Login successful - redirected to dashboard');
                return true;
            }

            return false;

        } catch (error) {
            this.logger.error(`Failed to check login success: ${error.message}`);
            return false;
        }
    }

    /**
     * Check if login failed
     * @returns {Promise<boolean>} True if login failed
     */
    async isLoginFailed() {
        try {
            return await this.isElementVisible(this.errorMessage, 5000);
        } catch (error) {
            this.logger.error(`Failed to check login failure: ${error.message}`);
            return false;
        }
    }

    /**
     * Get login error message
     * @returns {Promise<string|null>} Error message if present, null otherwise
     */
    async getErrorMessage() {
        try {
            if (await this.isElementVisible(this.errorMessage, 2000)) {
                const errorText = await this.getText(this.errorMessage);
                this.logger.debug(`Login error message: ${errorText}`);
                return errorText;
            }
            return null;
        } catch (error) {
            this.logger.error(`Failed to get error message: ${error.message}`);
            return null;
        }
    }

    /**
     * Get login success message
     * @returns {Promise<string|null>} Success message if present, null otherwise
     */
    async getSuccessMessage() {
        try {
            if (await this.isElementVisible(this.successMessage, 2000)) {
                const successText = await this.getText(this.successMessage);
                this.logger.debug(`Login success message: ${successText}`);
                return successText;
            }
            return null;
        } catch (error) {
            this.logger.error(`Failed to get success message: ${error.message}`);
            return null;
        }
    }

    // =============================================================================
    // FIELD VALIDATION METHODS
    // =============================================================================

    /**
     * Check if username field is visible
     * @returns {Promise<boolean>} True if username field is visible
     */
    async isUsernameFieldVisible() {
        return await this.isElementVisible(this.usernameField);
    }

    /**
     * Check if password field is visible
     * @returns {Promise<boolean>} True if password field is visible
     */
    async isPasswordFieldVisible() {
        return await this.isElementVisible(this.passwordField);
    }

    /**
     * Check if login button is visible
     * @returns {Promise<boolean>} True if login button is visible
     */
    async isLoginButtonVisible() {
        return await this.isElementVisible(this.loginButton);
    }

    /**
     * Check if login button is enabled
     * @returns {Promise<boolean>} True if login button is enabled
     */
    async isLoginButtonEnabled() {
        try {
            const loginElement = await this.findElement(this.loginButton);
            return await loginElement.isEnabled();
        } catch (error) {
            this.logger.error(`Failed to check if login button is enabled: ${error.message}`);
            return false;
        }
    }

    /**
     * Get username field value
     * @returns {Promise<string>} Username field value
     */
    async getUsernameFieldValue() {
        return await this.getAttribute(this.usernameField, 'value');
    }

    /**
     * Get password field value
     * @returns {Promise<string>} Password field value
     */
    async getPasswordFieldValue() {
        return await this.getAttribute(this.passwordField, 'value');
    }

    /**
     * Clear username field
     */
    async clearUsernameField() {
        await this.sendKeys(this.usernameField, '', true);
        this.logger.action('Cleared username field');
    }

    /**
     * Clear password field
     */
    async clearPasswordField() {
        await this.sendKeys(this.passwordField, '', true);
        this.logger.action('Cleared password field');
    }

    /**
     * Clear all form fields
     */
    async clearAllFields() {
        await this.clearUsernameField();
        await this.clearPasswordField();
        this.logger.action('Cleared all form fields');
    }

    // =============================================================================
    // REMEMBER ME FUNCTIONALITY
    // =============================================================================

    /**
     * Check remember me checkbox
     */
    async checkRememberMe() {
        await this.checkCheckbox(this.rememberMeCheckbox);
        this.logger.action('Checked remember me checkbox');
    }

    /**
     * Uncheck remember me checkbox
     */
    async uncheckRememberMe() {
        await this.uncheckCheckbox(this.rememberMeCheckbox);
        this.logger.action('Unchecked remember me checkbox');
    }

    /**
     * Check if remember me checkbox is checked
     * @returns {Promise<boolean>} True if remember me is checked
     */
    async isRememberMeChecked() {
        try {
            const rememberElement = await this.findElement(this.rememberMeCheckbox);
            return await rememberElement.isChecked();
        } catch (error) {
            this.logger.error(`Failed to check remember me status: ${error.message}`);
            return false;
        }
    }

    // =============================================================================
    // LINK METHODS
    // =============================================================================

    /**
     * Click forgot password link
     */
    async clickForgotPasswordLink() {
        await this.clickElement(this.forgotPasswordLink);
        this.logger.action('Clicked forgot password link');
    }

    /**
     * Click register link
     */
    async clickRegisterLink() {
        await this.clickElement(this.registerLink);
        this.logger.action('Clicked register link');
    }

    /**
     * Check if forgot password link is visible
     * @returns {Promise<boolean>} True if forgot password link is visible
     */
    async isForgotPasswordLinkVisible() {
        return await this.isElementVisible(this.forgotPasswordLink);
    }

    /**
     * Check if register link is visible
     * @returns {Promise<boolean>} True if register link is visible
     */
    async isRegisterLinkVisible() {
        return await this.isElementVisible(this.registerLink);
    }

    // =============================================================================
    // PAGE ELEMENT METHODS
    // =============================================================================

    /**
     * Get login page title
     * @returns {Promise<string>} Page title
     */
    async getPageTitle() {
        return await this.getText(this.title);
    }

    /**
     * Get login page subtitle
     * @returns {Promise<string>} Page subtitle
     */
    async getPageSubtitle() {
        return await this.getText(this.subtitle);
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

    // =============================================================================
    // FORM VALIDATION METHODS
    // =============================================================================

    /**
     * Check if login form is valid
     * @returns {Promise<boolean>} True if form is valid
     */
    async isFormValid() {
        try {
            // Check if all required fields are present and visible
            const requiredFields = [this.usernameField, this.passwordField, this.loginButton];

            for (const field of requiredFields) {
                if (!(await this.isElementVisible(field))) {
                    this.logger.debug(`Form validation failed - field not visible: ${field}`);
                    return false;
                }
            }

            // Check if login button is enabled
            if (!(await this.isLoginButtonEnabled())) {
                this.logger.debug('Form validation failed - login button not enabled');
                return false;
            }

            this.logger.verification('Login form is valid');
            return true;

        } catch (error) {
            this.logger.error(`Form validation failed: ${error.message}`);
            return false;
        }
    }

    /**
     * Get form validation errors
     * @returns {Promise<Array<string>>} List of validation errors
     */
    async getFormValidationErrors() {
        const errors = [];

        try {
            // Check for field validation errors
            if (!(await this.isUsernameFieldVisible())) {
                errors.push('Username field is not visible');
            }

            if (!(await this.isPasswordFieldVisible())) {
                errors.push('Password field is not visible');
            }

            if (!(await this.isLoginButtonVisible())) {
                errors.push('Login button is not visible');
            }

            if (!(await this.isLoginButtonEnabled())) {
                errors.push('Login button is not enabled');
            }

            // Check for error messages
            if (await this.isElementVisible(this.errorMessage)) {
                const errorText = await this.getText(this.errorMessage);
                errors.push(`Form error: ${errorText}`);
            }

        } catch (error) {
            this.logger.error(`Failed to get form validation errors: ${error.message}`);
            errors.push(`Validation error: ${error.message}`);
        }

        return errors;
    }

    // =============================================================================
    // WAIT METHODS
    // =============================================================================

    /**
     * Wait for login form to be visible
     * @param {number} timeout - Timeout in milliseconds
     */
    async waitForLoginForm(timeout = 10000) {
        await this.waitForElementVisible(this.loginForm, timeout);
        this.logger.step('Login form is visible');
    }

    /**
     * Wait for login success indicators
     * @param {number} timeout - Timeout in milliseconds
     * @returns {Promise<boolean>} True if login was successful
     */
    async waitForLoginSuccess(timeout = 10000) {
        try {
            // Wait for success indicators
            const successIndicators = [
                this.successMessage,
                Locators.Common.USER_MENU,
                Locators.Common.LOGOUT_BUTTON
            ];

            for (const indicator of successIndicators) {
                if (await this.isElementVisible(indicator, timeout)) {
                    this.logger.verification('Login success detected');
                    return true;
                }
            }

            // Check URL change
            const currentUrl = await this.getCurrentUrl();
            await this.waitForUrlChange(currentUrl, timeout);
            const newUrl = await this.getCurrentUrl();
            if (newUrl.includes('/dashboard') || newUrl.includes('/home')) {
                this.logger.verification('Login success - URL changed to dashboard');
                return true;
            }

            return false;

        } catch (error) {
            this.logger.error(`Failed to wait for login success: ${error.message}`);
            return false;
        }
    }

    /**
     * Wait for login error message
     * @param {number} timeout - Timeout in milliseconds
     * @returns {Promise<boolean>} True if error message appeared
     */
    async waitForLoginError(timeout = 5000) {
        try {
            return await this.isElementVisible(this.errorMessage, timeout);
        } catch (error) {
            this.logger.error(`Failed to wait for login error: ${error.message}`);
            return false;
        }
    }

    // =============================================================================
    // ADVANCED METHODS
    // =============================================================================

    /**
     * Login with validation
     * @param {string} username - Username to login with
     * @param {string} password - Password to login with
     * @param {Object} options - Login options
     * @returns {Promise<boolean>} True if login was successful
     */
    async loginWithValidation(username, password, options = {}) {
        const {
            rememberMe = false,
            validateForm = true,
            waitForSuccess = true,
            timeout = 10000
        } = options;

        try {
            // Validate form if requested
            if (validateForm && !(await this.isFormValid())) {
                const errors = await this.getFormValidationErrors();
                this.logger.error(`Form validation failed: ${errors.join(', ')}`);
                return false;
            }

            // Perform login
            await this.login(username, password, rememberMe);

            // Wait for success if requested
            if (waitForSuccess) {
                return await this.waitForLoginSuccess(timeout);
            }

            return true;

        } catch (error) {
            this.logger.error(`Login with validation failed: ${error.message}`);
            return false;
        }
    }

    /**
     * Test login with different credentials
     * @param {Array<Object>} credentials - Array of credential objects
     * @returns {Promise<Array<Object>>} Results of login attempts
     */
    async testLoginWithCredentials(credentials) {
        const results = [];

        for (const cred of credentials) {
            try {
                this.logger.step(`Testing login with username: ${cred.username}`);

                // Clear form
                await this.clearAllFields();

                // Attempt login
                await this.login(cred.username, cred.password);

                // Check result
                const success = await this.isLoginSuccessful();
                const errorMessage = await this.getErrorMessage();

                results.push({
                    username: cred.username,
                    success: success,
                    errorMessage: errorMessage,
                    timestamp: new Date().toISOString()
                });

                this.logger.verification(`Login test for ${cred.username}: ${success ? 'SUCCESS' : 'FAILED'}`);

            } catch (error) {
                results.push({
                    username: cred.username,
                    success: false,
                    errorMessage: error.message,
                    timestamp: new Date().toISOString()
                });
            }
        }

        return results;
    }
}

module.exports = LoginPage;




