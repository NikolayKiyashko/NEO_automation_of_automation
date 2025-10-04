import { chromium, firefox, webkit } from '@playwright/test';

/**
 * Ultimate Driver Factory for Playwright Enterprise Framework
 * Provides comprehensive browser management with advanced configuration
 */
export class DriverFactory {
    static browsers = new Map();
    static contexts = new Map();
    static pages = new Map();

    /**
     * Create browser instance with advanced configuration
     * @param {string} browserType - Browser type (chromium, firefox, webkit)
     * @param {Object} options - Browser launch options
     * @returns {Promise<Browser>} Browser instance
     */
    static async createBrowser(browserType = 'chromium', options = {}) {
        const defaultOptions = {
            headless: process.env.HEADLESS === 'true' || false,
            args: [
                '--no-sandbox',
                '--disable-setuid-sandbox',
                '--disable-dev-shm-usage',
                '--disable-accelerated-2d-canvas',
                '--disable-gpu',
                '--window-size=1920,1080'
            ],
            ignoreDefaultArgs: ['--enable-automation'],
            ...options
        };

        let browser;

        switch (browserType.toLowerCase()) {
            case 'chromium':
                browser = await chromium.launch(defaultOptions);
                break;
            case 'firefox':
                browser = await firefox.launch(defaultOptions);
                break;
            case 'webkit':
                browser = await webkit.launch(defaultOptions);
                break;
            default:
                throw new Error(`Unsupported browser type: ${browserType}`);
        }

        this.browsers.set(browserType, browser);
        return browser;
    }

    /**
     * Create browser context with advanced configuration
     * @param {Browser} browser - Browser instance
     * @param {Object} contextOptions - Context options
     * @returns {Promise<BrowserContext>} Browser context
     */
    static async createContext(browser, contextOptions = {}) {
        const defaultContextOptions = {
            viewport: { width: 1920, height: 1080 },
            ignoreHTTPSErrors: true,
            userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            locale: 'en-US',
            timezoneId: 'America/New_York',
            geolocation: { longitude: -74.006, latitude: 40.7128 },
            permissions: ['geolocation'],
            ...contextOptions
        };

        const context = await browser.newContext(defaultContextOptions);
        this.contexts.set(context, defaultContextOptions);

        // Setup context interceptors
        await this.setupContextInterceptors(context);

        return context;
    }

    /**
     * Create page with advanced configuration
     * @param {BrowserContext} context - Browser context
     * @param {Object} pageOptions - Page options
     * @returns {Promise<Page>} Page instance
     */
    static async createPage(context, pageOptions = {}) {
        const page = await context.newPage();

        // Setup page interceptors
        await this.setupPageInterceptors(page);

        // Setup page event handlers
        await this.setupPageEventHandlers(page);

        this.pages.set(page, pageOptions);
        return page;
    }

    /**
     * Setup context interceptors for monitoring
     * @param {BrowserContext} context - Browser context
     */
    static async setupContextInterceptors(context) {
        // Route handling
        context.on('request', request => {
            console.log(`[Context] Request: ${request.method()} ${request.url()}`);
        });

        context.on('response', response => {
            if (!response.ok()) {
                console.warn(`[Context] Failed Response: ${response.status()} ${response.url()}`);
            }
        });

        context.on('requestfailed', request => {
            console.error(`[Context] Request Failed: ${request.url()} - ${request.failure()?.errorText}`);
        });
    }

    /**
     * Setup page interceptors for monitoring and debugging
     * @param {Page} page - Page instance
     */
    static async setupPageInterceptors(page) {
        // Network monitoring
        page.on('request', request => {
            console.log(`[Page] Request: ${request.method()} ${request.url()}`);
        });

        page.on('response', response => {
            if (!response.ok()) {
                console.warn(`[Page] Failed Response: ${response.status()} ${response.url()}`);
            }
        });

        page.on('requestfailed', request => {
            console.error(`[Page] Request Failed: ${request.url()} - ${request.failure()?.errorText}`);
        });

        // Console monitoring
        page.on('console', msg => {
            const type = msg.type();
            const text = msg.text();

            switch (type) {
                case 'error':
                    console.error(`[Page Console Error] ${text}`);
                    break;
                case 'warning':
                    console.warn(`[Page Console Warning] ${text}`);
                    break;
                case 'log':
                    console.log(`[Page Console Log] ${text}`);
                    break;
            }
        });

        // Page error monitoring
        page.on('pageerror', error => {
            console.error(`[Page Error] ${error.message}`);
        });

        // Dialog handling
        page.on('dialog', async dialog => {
            console.log(`[Page Dialog] ${dialog.type()}: ${dialog.message()}`);
            await dialog.accept();
        });
    }

    /**
     * Setup page event handlers
     * @param {Page} page - Page instance
     */
    static async setupPageEventHandlers(page) {
        // Load event handlers
        page.on('load', () => {
            console.log('[Page] Load event fired');
        });

        page.on('domcontentloaded', () => {
            console.log('[Page] DOMContentLoaded event fired');
        });

        // Frame handling
        page.on('framenavigated', frame => {
            if (frame === page.mainFrame()) {
                console.log(`[Page] Main frame navigated to: ${frame.url()}`);
            }
        });

        // Worker handling
        page.on('worker', worker => {
            console.log(`[Page] Worker created: ${worker.url()}`);
        });
    }

    /**
     * Create browser with stealth configuration
     * @param {string} browserType - Browser type
     * @param {Object} options - Stealth options
     * @returns {Promise<Browser>} Stealth browser instance
     */
    static async createStealthBrowser(browserType = 'chromium', options = {}) {
        const stealthOptions = {
            args: [
                '--no-sandbox',
                '--disable-setuid-sandbox',
                '--disable-dev-shm-usage',
                '--disable-blink-features=AutomationControlled',
                '--disable-features=VizDisplayCompositor',
                '--disable-extensions-except',
                '--disable-extensions',
                '--no-first-run',
                '--no-default-browser-check',
                '--disable-default-apps',
                '--disable-popup-blocking',
                '--disable-translate',
                '--disable-background-timer-throttling',
                '--disable-backgrounding-occluded-windows',
                '--disable-renderer-backgrounding',
                '--disable-field-trial-config',
                '--disable-back-forward-cache',
                '--disable-ipc-flooding-protection',
                '--enable-features=NetworkService,NetworkServiceInProcess',
                '--force-color-profile=srgb',
                '--metrics-recording-only',
                '--use-mock-keychain',
                '--disable-component-extensions-with-background-pages',
                '--disable-background-networking',
                '--disable-sync',
                '--disable-translate',
                '--hide-scrollbars',
                '--mute-audio',
                '--no-first-run',
                '--safebrowsing-disable-auto-update',
                '--ignore-ssl-errors',
                '--ignore-certificate-errors',
                '--ignore-certificate-errors-spki-list',
                '--ignore-ssl-errors-list',
                '--disable-web-security',
                '--allow-running-insecure-content',
                '--disable-features=TranslateUI',
                '--disable-ipc-flooding-protection'
            ],
            ...options
        };

        return await this.createBrowser(browserType, stealthOptions);
    }

    /**
     * Create context with stealth configuration
     * @param {Browser} browser - Browser instance
     * @param {Object} options - Stealth context options
     * @returns {Promise<BrowserContext>} Stealth context
     */
    static async createStealthContext(browser, options = {}) {
        const stealthContextOptions = {
            viewport: { width: 1366, height: 768 },
            userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            locale: 'en-US',
            timezoneId: 'America/New_York',
            geolocation: { longitude: -74.006, latitude: 40.7128 },
            permissions: ['geolocation'],
            extraHTTPHeaders: {
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
                'Upgrade-Insecure-Requests': '1',
                'Sec-Fetch-Site': 'none',
                'Sec-Fetch-Mode': 'navigate',
                'Sec-Fetch-User': '?1',
                'Sec-Fetch-Dest': 'document',
                'Cache-Control': 'max-age=0'
            },
            ...options
        };

        const context = await this.createContext(browser, stealthContextOptions);

        // Add stealth scripts
        await this.addStealthScripts(context);

        return context;
    }

    /**
     * Add stealth scripts to context
     * @param {BrowserContext} context - Browser context
     */
    static async addStealthScripts(context) {
        // Remove webdriver property
        await context.addInitScript(() => {
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined,
            });
        });

        // Mock plugins
        await context.addInitScript(() => {
            Object.defineProperty(navigator, 'plugins', {
                get: () => [1, 2, 3, 4, 5],
            });
        });

        // Mock languages
        await context.addInitScript(() => {
            Object.defineProperty(navigator, 'languages', {
                get: () => ['en-US', 'en'],
            });
        });

        // Mock permissions
        await context.addInitScript(() => {
            const originalQuery = window.navigator.permissions.query;
            window.navigator.permissions.query = (parameters) => (
                parameters.name === 'notifications' ?
                    Promise.resolve({ state: Notification.permission }) :
                    originalQuery(parameters)
            );
        });

        // Mock chrome object
        await context.addInitScript(() => {
            window.chrome = {
                runtime: {},
                loadTimes: function () { },
                csi: function () { },
                app: {}
            };
        });
    }

    /**
     * Create mobile browser context
     * @param {Browser} browser - Browser instance
     * @param {Object} device - Mobile device configuration
     * @returns {Promise<BrowserContext>} Mobile context
     */
    static async createMobileContext(browser, device = 'iPhone 12') {
        const mobileContextOptions = {
            ...browser.devices()[device],
            locale: 'en-US',
            timezoneId: 'America/New_York',
            geolocation: { longitude: -74.006, latitude: 40.7128 },
            permissions: ['geolocation'],
        };

        return await this.createContext(browser, mobileContextOptions);
    }

    /**
     * Create browser with proxy configuration
     * @param {string} browserType - Browser type
     * @param {Object} proxyConfig - Proxy configuration
     * @param {Object} options - Browser options
     * @returns {Promise<Browser>} Browser with proxy
     */
    static async createBrowserWithProxy(browserType, proxyConfig, options = {}) {
        const proxyOptions = {
            ...options,
            proxy: {
                server: proxyConfig.server,
                username: proxyConfig.username,
                password: proxyConfig.password,
                bypass: proxyConfig.bypass
            }
        };

        return await this.createBrowser(browserType, proxyOptions);
    }

    /**
     * Create browser with custom user agent
     * @param {string} browserType - Browser type
     * @param {string} userAgent - Custom user agent
     * @param {Object} options - Browser options
     * @returns {Promise<Browser>} Browser with custom user agent
     */
    static async createBrowserWithUserAgent(browserType, userAgent, options = {}) {
        const browser = await this.createBrowser(browserType, options);
        const context = await browser.newContext({
            userAgent: userAgent,
            viewport: { width: 1920, height: 1080 }
        });

        return { browser, context };
    }

    /**
     * Create browser with extensions
     * @param {string} browserType - Browser type
     * @param {Array<string>} extensionPaths - Extension file paths
     * @param {Object} options - Browser options
     * @returns {Promise<Browser>} Browser with extensions
     */
    static async createBrowserWithExtensions(browserType, extensionPaths, options = {}) {
        if (browserType !== 'chromium') {
            throw new Error('Extensions are only supported in Chromium');
        }

        const extensionOptions = {
            ...options,
            args: [
                ...(options.args || []),
                ...extensionPaths.map(path => `--load-extension=${path}`)
            ]
        };

        return await this.createBrowser(browserType, extensionOptions);
    }

    /**
     * Get browser capabilities
     * @param {Browser} browser - Browser instance
     * @returns {Object} Browser capabilities
     */
    static async getBrowserCapabilities(browser) {
        const page = await browser.newPage();
        const capabilities = await page.evaluate(() => {
            return {
                userAgent: navigator.userAgent,
                platform: navigator.platform,
                language: navigator.language,
                languages: navigator.languages,
                cookieEnabled: navigator.cookieEnabled,
                onLine: navigator.onLine,
                doNotTrack: navigator.doNotTrack,
                hardwareConcurrency: navigator.hardwareConcurrency,
                maxTouchPoints: navigator.maxTouchPoints,
                vendor: navigator.vendor,
                vendorSub: navigator.vendorSub,
                productSub: navigator.productSub,
                screen: {
                    width: screen.width,
                    height: screen.height,
                    availWidth: screen.availWidth,
                    availHeight: screen.availHeight,
                    colorDepth: screen.colorDepth,
                    pixelDepth: screen.pixelDepth
                },
                window: {
                    innerWidth: window.innerWidth,
                    innerHeight: window.innerHeight,
                    outerWidth: window.outerWidth,
                    outerHeight: window.outerHeight,
                    devicePixelRatio: window.devicePixelRatio
                }
            };
        });

        await page.close();
        return capabilities;
    }

    /**
     * Close browser and clean up resources
     * @param {string} browserType - Browser type
     */
    static async closeBrowser(browserType) {
        const browser = this.browsers.get(browserType);
        if (browser) {
            await browser.close();
            this.browsers.delete(browserType);
        }
    }

    /**
     * Close all browsers and clean up resources
     */
    static async closeAllBrowsers() {
        for (const [browserType, browser] of this.browsers.entries()) {
            await browser.close();
        }
        this.browsers.clear();
        this.contexts.clear();
        this.pages.clear();
    }

    /**
     * Get browser statistics
     * @returns {Object} Browser statistics
     */
    static getBrowserStats() {
        return {
            browsers: this.browsers.size,
            contexts: this.contexts.size,
            pages: this.pages.size,
            browserTypes: Array.from(this.browsers.keys())
        };
    }

    /**
     * Create remote browser connection
     * @param {string} wsEndpoint - WebSocket endpoint
     * @param {Object} options - Connection options
     * @returns {Promise<Browser>} Remote browser
     */
    static async createRemoteBrowser(wsEndpoint, options = {}) {
        const browser = await chromium.connectOverCDP(wsEndpoint, options);
        this.browsers.set('remote', browser);
        return browser;
    }

    /**
     * Create browser with custom launch options
     * @param {string} browserType - Browser type
     * @param {Object} customOptions - Custom launch options
     * @returns {Promise<Browser>} Browser with custom options
     */
    static async createCustomBrowser(browserType, customOptions = {}) {
        const options = {
            headless: false,
            slowMo: 0,
            devtools: false,
            ...customOptions
        };

        return await this.createBrowser(browserType, options);
    }
}
