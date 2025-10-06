import { defineConfig, devices } from '@playwright/test';

/**
 * Ultimate Playwright Configuration for Enterprise Framework
 * Comprehensive configuration with advanced features and multi-environment support
 */
export default defineConfig({
    // Test directory
    testDir: './src/tests',

    // Test file patterns
    testMatch: [
        '**/tests/**/*.spec.js',
        '**/tests/**/*.test.js',
        '**/e2e/**/*.spec.js',
        '**/e2e/**/*.test.js'
    ],

    // Global test configuration
    fullyParallel: true,
    forbidOnly: !!process.env.CI,
    retries: process.env.CI ? 2 : 0,
    workers: process.env.CI ? 4 : undefined,

    // Timeout configurations
    timeout: 60000,
    expect: {
        timeout: 10000,
        toHaveScreenshot: { threshold: 0.2 },
        toMatchSnapshot: { threshold: 0.2 }
    },

    // Global test setup and teardown
    globalSetup: './src/hooks/global-setup.js',
    globalTeardown: './src/hooks/global-teardown.js',

    // Reporter configuration
    reporter: [
        // HTML Reporter
        ['html', {
            outputFolder: 'reports/html',
            open: process.env.CI ? 'never' : 'on-failure',
            host: '0.0.0.0',
            port: 9323
        }],

        // JSON Reporter
        ['json', {
            outputFile: 'reports/json/test-results.json'
        }],

        // Allure Reporter
        ['allure-playwright', {
            detail: true,
            outputFolder: 'reports/allure',
            suiteTitle: false,
            environmentInfo: {
                framework: 'playwright',
                version: '1.40.0',
                browser: 'chromium'
            }
        }],

        // JUnit Reporter
        ['junit', {
            outputFile: 'reports/junit/results.xml',
            includeProjectInTestName: true
        }],

        // Custom Reporter for CI
        ...(process.env.CI ? [
            ['github'],
            ['blob', {
                outputFile: 'reports/blob/blob-report.zip'
            }]
        ] : [])
    ],

    // Global test options
    use: {
        // Base URL for all tests
        baseURL: process.env.BASE_URL || 'http://localhost:3000',

        // Browser configuration
        headless: process.env.HEADLESS === 'true' || false,
        viewport: { width: 1920, height: 1080 },

        // Timeouts
        actionTimeout: 30000,
        navigationTimeout: 30000,

        // Screenshot and video configuration
        screenshot: 'only-on-failure',
        video: 'retain-on-failure',
        trace: 'on-first-retry',

        // Ignore HTTPS errors
        ignoreHTTPSErrors: true,

        // Browser context options
        locale: 'en-US',
        timezoneId: 'America/New_York',

        // Geolocation
        geolocation: { longitude: -74.006, latitude: 40.7128 },
        permissions: ['geolocation'],

        // User agent
        userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',

        // Extra HTTP headers
        extraHTTPHeaders: {
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8'
        }
    },

    // Test projects configuration
    projects: [
        // Desktop Browsers
        {
            name: 'chromium',
            use: {
                ...devices['Desktop Chrome'],
                channel: 'chrome'
            },
        },
        {
            name: 'firefox',
            use: {
                ...devices['Desktop Firefox'],
            },
        },
        {
            name: 'webkit',
            use: {
                ...devices['Desktop Safari'],
            },
        },

        // Mobile Browsers
        {
            name: 'mobile-chrome',
            use: {
                ...devices['Pixel 5'],
            },
        },
        {
            name: 'mobile-safari',
            use: {
                ...devices['iPhone 12'],
            },
        },

        // Tablet
        {
            name: 'tablet',
            use: {
                ...devices['iPad Pro'],
            },
        },

        // Performance Testing
        {
            name: 'performance',
            testMatch: '**/performance/**/*.spec.js',
            use: {
                ...devices['Desktop Chrome'],
                trace: 'on',
                video: 'on',
                screenshot: 'on'
            },
        },

        // Security Testing
        {
            name: 'security',
            testMatch: '**/security/**/*.spec.js',
            use: {
                ...devices['Desktop Chrome'],
                trace: 'on',
                video: 'on',
                screenshot: 'on'
            },
        },

        // Visual Testing
        {
            name: 'visual',
            testMatch: '**/visual/**/*.spec.js',
            use: {
                ...devices['Desktop Chrome'],
                screenshot: 'only-on-failure',
                video: 'retain-on-failure'
            },
        },

        // API Testing
        {
            name: 'api',
            testMatch: '**/integration/api/**/*.spec.js',
            use: {
                baseURL: process.env.API_BASE_URL || 'http://localhost:8000'
            },
        },

        // Unit Testing
        {
            name: 'unit',
            testMatch: '**/unit/**/*.spec.js',
            use: {
                baseURL: 'http://localhost:3000'
            },
        },

        // Smoke Testing
        {
            name: 'smoke',
            testMatch: '**/e2e/smoke/**/*.spec.js',
            use: {
                ...devices['Desktop Chrome'],
                retries: 0
            },
        },

        // Regression Testing
        {
            name: 'regression',
            testMatch: '**/e2e/regression/**/*.spec.js',
            use: {
                ...devices['Desktop Chrome'],
                retries: 1
            },
        },

        // Cross-browser Testing
        {
            name: 'cross-browser',
            testMatch: '**/e2e/cross-browser/**/*.spec.js',
            use: {
                ...devices['Desktop Chrome'],
            },
        }
    ],

    // Web server configuration for local development
    webServer: process.env.CI ? undefined : {
        command: 'npm run start:test',
        url: 'http://localhost:3000',
        reuseExistingServer: !process.env.CI,
        timeout: 120000,
        env: {
            NODE_ENV: 'test'
        }
    },

    // Output directory for test artifacts
    outputDir: 'reports/test-results',

    // Test ignore patterns
    testIgnore: [
        '**/node_modules/**',
        '**/dist/**',
        '**/build/**',
        '**/coverage/**'
    ],

    // Update snapshots configuration
    updateSnapshots: 'missing',

    // Preserve output directory
    preserveOutput: 'always',

    // Maximum failures before stopping
    maxFailures: process.env.CI ? 10 : undefined,

    // Test timeout for slow operations
    globalTimeout: 600000,

    // Metadata for reports
    metadata: {
        testEnvironment: process.env.NODE_ENV || 'development',
        testVersion: process.env.npm_package_version || '1.0.0',
        testBranch: process.env.GITHUB_REF_NAME || 'main',
        testCommit: process.env.GITHUB_SHA || 'local'
    }
});
