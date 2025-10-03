/**
 * Playwright Configuration
 * Comprehensive configuration for Playwright test automation
 */

const { defineConfig, devices } = require('@playwright/test');

module.exports = defineConfig({
    // Test directory
    testDir: './e2e_tests',

    // Test file patterns
    testMatch: [
        '**/tests/**/*.test.js',
        '**/tests/**/*.spec.js'
    ],

    // Test ignore patterns
    testIgnore: [
        '**/node_modules/**',
        '**/dist/**',
        '**/build/**',
        '**/coverage/**'
    ],

    // Global test timeout
    timeout: 30000,

    // Global expect timeout
    expect: {
        timeout: 10000
    },

    // Global setup and teardown
    globalSetup: require.resolve('./utils/global-setup.js'),
    globalTeardown: require.resolve('./utils/global-teardown.js'),

    // Test setup and teardown
    use: {
        // Base URL for tests
        baseURL: process.env.BASE_URL || 'http://localhost:3000',

        // Browser context options
        viewport: { width: 1280, height: 720 },
        ignoreHTTPSErrors: true,

        // Screenshot options
        screenshot: 'only-on-failure',
        video: 'retain-on-failure',
        trace: 'retain-on-failure',

        // Action timeout
        actionTimeout: 10000,
        navigationTimeout: 30000,

        // Browser options
        launchOptions: {
            slowMo: 100,
            headless: process.env.HEADLESS !== 'false'
        },

        // Test data
        testData: require('./test_data/TestData'),

        // Test configuration
        testConfig: require('./settings/TestConfig')
    },

    // Projects for different browsers and configurations
    projects: [
        // Desktop Chrome
        {
            name: 'chrome',
            use: { ...devices['Desktop Chrome'] }
        },

        // Desktop Firefox
        {
            name: 'firefox',
            use: { ...devices['Desktop Firefox'] }
        },

        // Desktop Safari
        {
            name: 'safari',
            use: { ...devices['Desktop Safari'] }
        },

        // Mobile Chrome
        {
            name: 'mobile-chrome',
            use: { ...devices['Pixel 5'] }
        },

        // Mobile Safari
        {
            name: 'mobile-safari',
            use: { ...devices['iPhone 12'] }
        },

        // Tablet
        {
            name: 'tablet',
            use: { ...devices['iPad Pro'] }
        }
    ],

    // Reporter configuration
    reporter: [
        ['html', { outputFolder: 'reports/html' }],
        ['json', { outputFile: 'reports/results.json' }],
        ['junit', { outputFile: 'reports/results.xml' }],
        ['allure-playwright', { outputFolder: 'reports/allure' }]
    ],

    // Output directory
    outputDir: 'test-results/',

    // Retry configuration
    retries: process.env.CI ? 2 : 0,

    // Workers configuration
    workers: process.env.CI ? 1 : undefined,

    // Web server configuration
    webServer: {
        command: 'npm run start',
        port: 3000,
        reuseExistingServer: !process.env.CI
    }
});