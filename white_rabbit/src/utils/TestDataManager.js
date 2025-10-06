/**
 * Test Data Manager for Playwright Enterprise Framework
 * Comprehensive test data generation and management
 */
export class TestDataManager {
    constructor(options = {}) {
        this.options = {
            locale: 'en-US',
            seed: Date.now(),
            dataPath: './test-data',
            cacheEnabled: true,
            ...options
        };
        this.cache = new Map();
        this.generators = new Map();
        this.setupGenerators();
    }

    /**
     * Setup data generators
     */
    setupGenerators() {
        // Personal data generators
        this.generators.set('firstName', this.generateFirstName.bind(this));
        this.generators.set('lastName', this.generateLastName.bind(this));
        this.generators.set('fullName', this.generateFullName.bind(this));
        this.generators.set('email', this.generateEmail.bind(this));
        this.generators.set('phone', this.generatePhone.bind(this));
        this.generators.set('address', this.generateAddress.bind(this));

        // Business data generators
        this.generators.set('company', this.generateCompany.bind(this));
        this.generators.set('jobTitle', this.generateJobTitle.bind(this));
        this.generators.set('department', this.generateDepartment.bind(this));

        // Financial data generators
        this.generators.set('creditCard', this.generateCreditCard.bind(this));
        this.generators.set('bankAccount', this.generateBankAccount.bind(this));
        this.generators.set('currency', this.generateCurrency.bind(this));

        // Technical data generators
        this.generators.set('username', this.generateUsername.bind(this));
        this.generators.set('password', this.generatePassword.bind(this));
        this.generators.set('url', this.generateUrl.bind(this));
        this.generators.set('ipAddress', this.generateIpAddress.bind(this));

        // Date and time generators
        this.generators.set('date', this.generateDate.bind(this));
        this.generators.set('time', this.generateTime.bind(this));
        this.generators.set('datetime', this.generateDateTime.bind(this));

        // Text generators
        this.generators.set('text', this.generateText.bind(this));
        this.generators.set('sentence', this.generateSentence.bind(this));
        this.generators.set('paragraph', this.generateParagraph.bind(this));

        // Numeric generators
        this.generators.set('number', this.generateNumber.bind(this));
        this.generators.set('price', this.generatePrice.bind(this));
        this.generators.set('percentage', this.generatePercentage.bind(this));
    }

    /**
     * Generate test data based on type and options
     * @param {string} type - Data type to generate
     * @param {Object} options - Generation options
     * @returns {any} Generated data
     */
    generate(type, options = {}) {
        const cacheKey = `${type}-${JSON.stringify(options)}`;

        if (this.options.cacheEnabled && this.cache.has(cacheKey)) {
            return this.cache.get(cacheKey);
        }

        const generator = this.generators.get(type);
        if (!generator) {
            throw new Error(`Unknown data type: ${type}`);
        }

        const data = generator(options);

        if (this.options.cacheEnabled) {
            this.cache.set(cacheKey, data);
        }

        return data;
    }

    /**
     * Generate multiple test data items
     * @param {string} type - Data type to generate
     * @param {number} count - Number of items to generate
     * @param {Object} options - Generation options
     * @returns {Array} Array of generated data
     */
    generateMultiple(type, count, options = {}) {
        const results = [];

        for (let i = 0; i < count; i++) {
            const itemOptions = { ...options, index: i };
            results.push(this.generate(type, itemOptions));
        }

        return results;
    }

    /**
     * Generate user profile data
     * @param {Object} options - Generation options
     * @returns {Object} Complete user profile
     */
    generateUserProfile(options = {}) {
        const firstName = this.generate('firstName', options);
        const lastName = this.generate('lastName', options);

        return {
            firstName,
            lastName,
            fullName: `${firstName} ${lastName}`,
            email: this.generate('email', { firstName, lastName, ...options }),
            username: this.generate('username', { firstName, lastName, ...options }),
            phone: this.generate('phone', options),
            address: this.generate('address', options),
            company: this.generate('company', options),
            jobTitle: this.generate('jobTitle', options),
            department: this.generate('department', options),
            dateOfBirth: this.generate('date', {
                min: new Date(1950, 0, 1),
                max: new Date(2000, 11, 31),
                ...options
            }),
            ...options.customFields
        };
    }

    /**
     * Generate company data
     * @param {Object} options - Generation options
     * @returns {Object} Company information
     */
    generateCompanyData(options = {}) {
        return {
            name: this.generate('company', options),
            industry: this.generateIndustry(options),
            size: this.generateCompanySize(options),
            website: this.generate('url', options),
            phone: this.generate('phone', options),
            address: this.generate('address', options),
            foundedYear: this.generate('number', { min: 1900, max: new Date().getFullYear(), ...options }),
            revenue: this.generate('price', { min: 1000000, max: 1000000000, ...options }),
            employees: this.generate('number', { min: 1, max: 10000, ...options }),
            ...options.customFields
        };
    }

    /**
     * Generate form data for testing
     * @param {string} formType - Type of form
     * @param {Object} options - Generation options
     * @returns {Object} Form data
     */
    generateFormData(formType, options = {}) {
        switch (formType) {
            case 'registration':
                return this.generateRegistrationForm(options);
            case 'contact':
                return this.generateContactForm(options);
            case 'payment':
                return this.generatePaymentForm(options);
            case 'login':
                return this.generateLoginForm(options);
            default:
                return this.generateGenericForm(options);
        }
    }

    /**
     * Generate registration form data
     */
    generateRegistrationForm(options = {}) {
        const profile = this.generateUserProfile(options);
        return {
            ...profile,
            password: this.generate('password', options),
            confirmPassword: options.password || this.generate('password', options),
            agreeToTerms: true,
            newsletter: Math.random() > 0.5,
            ...options.customFields
        };
    }

    /**
     * Generate contact form data
     */
    generateContactForm(options = {}) {
        return {
            name: this.generate('fullName', options),
            email: this.generate('email', options),
            phone: this.generate('phone', options),
            company: this.generate('company', options),
            subject: this.generate('sentence', { maxLength: 50, ...options }),
            message: this.generate('paragraph', { minSentences: 2, maxSentences: 5, ...options }),
            inquiryType: this.generateInquiryType(options),
            ...options.customFields
        };
    }

    /**
     * Generate payment form data
     */
    generatePaymentForm(options = {}) {
        return {
            cardNumber: this.generate('creditCard', options),
            expiryDate: this.generateExpiryDate(options),
            cvv: this.generate('number', { min: 100, max: 999, ...options }),
            cardholderName: this.generate('fullName', options),
            billingAddress: this.generate('address', options),
            amount: this.generate('price', { min: 1, max: 10000, ...options }),
            currency: this.generate('currency', options),
            ...options.customFields
        };
    }

    /**
     * Generate login form data
     */
    generateLoginForm(options = {}) {
        return {
            email: this.generate('email', options),
            username: this.generate('username', options),
            password: this.generate('password', options),
            rememberMe: Math.random() > 0.5,
            ...options.customFields
        };
    }

    /**
     * Generate API test data
     * @param {string} endpoint - API endpoint
     * @param {string} method - HTTP method
     * @param {Object} options - Generation options
     * @returns {Object} API test data
     */
    generateApiData(endpoint, method, options = {}) {
        const endpointData = this.parseEndpoint(endpoint);

        switch (method.toUpperCase()) {
            case 'GET':
                return this.generateGetData(endpointData, options);
            case 'POST':
                return this.generatePostData(endpointData, options);
            case 'PUT':
            case 'PATCH':
                return this.generatePutData(endpointData, options);
            case 'DELETE':
                return this.generateDeleteData(endpointData, options);
            default:
                return {};
        }
    }

    /**
     * Load test data from file
     * @param {string} filename - Data file name
     * @param {Object} options - Loading options
     * @returns {Promise<Array>} Loaded data
     */
    async loadTestData(filename, options = {}) {
        try {
            // In a real implementation, this would load from file system
            // For now, return mock data based on filename
            const mockData = this.getMockData(filename);
            return this.processLoadedData(mockData, options);
        } catch (error) {
            console.error(`Failed to load test data from ${filename}:`, error);
            return [];
        }
    }

    /**
     * Save test data to file
     * @param {string} filename - Data file name
     * @param {Array} data - Data to save
     * @param {Object} options - Saving options
     * @returns {Promise<boolean>} Success status
     */
    async saveTestData(filename, data, options = {}) {
        try {
            // In a real implementation, this would save to file system
            console.log(`Saving test data to ${filename}:`, data.length, 'items');
            return true;
        } catch (error) {
            console.error(`Failed to save test data to ${filename}:`, error);
            return false;
        }
    }

    /**
     * Clear cache
     */
    clearCache() {
        this.cache.clear();
    }

    /**
     * Get cache statistics
     * @returns {Object} Cache statistics
     */
    getCacheStats() {
        return {
            size: this.cache.size,
            keys: Array.from(this.cache.keys()),
            memoryUsage: process.memoryUsage?.() || {}
        };
    }

    // Private helper methods

    generateFirstName(options = {}) {
        const names = [
            'James', 'John', 'Robert', 'Michael', 'William', 'David', 'Richard', 'Charles',
            'Joseph', 'Thomas', 'Christopher', 'Daniel', 'Paul', 'Mark', 'Donald', 'George',
            'Kenneth', 'Steven', 'Edward', 'Brian', 'Ronald', 'Anthony', 'Kevin', 'Jason',
            'Mary', 'Patricia', 'Jennifer', 'Linda', 'Elizabeth', 'Barbara', 'Susan', 'Jessica',
            'Sarah', 'Karen', 'Nancy', 'Lisa', 'Betty', 'Helen', 'Sandra', 'Donna', 'Carol'
        ];
        return this.randomChoice(names, options);
    }

    generateLastName(options = {}) {
        const names = [
            'Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis',
            'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson',
            'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin', 'Lee', 'Perez', 'Thompson',
            'White', 'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson', 'Walker',
            'Young', 'Allen', 'King', 'Wright', 'Scott', 'Torres', 'Nguyen', 'Hill', 'Flores'
        ];
        return this.randomChoice(names, options);
    }

    generateFullName(options = {}) {
        const firstName = this.generateFirstName(options);
        const lastName = this.generateLastName(options);
        return `${firstName} ${lastName}`;
    }

    generateEmail(options = {}) {
        const domains = ['example.com', 'test.com', 'demo.org', 'sample.net', 'mock.io'];
        const firstName = options.firstName || this.generateFirstName();
        const lastName = options.lastName || this.generateLastName();
        const domain = this.randomChoice(domains);
        const random = Math.random().toString(36).substring(2, 8);
        return `${firstName.toLowerCase()}.${lastName.toLowerCase()}.${random}@${domain}`;
    }

    generatePhone(options = {}) {
        const formats = [
            '(###) ###-####',
            '###-###-####',
            '###.###.####',
            '+1 ### ### ####'
        ];
        const format = this.randomChoice(formats);
        return format.replace(/#/g, () => Math.floor(Math.random() * 10));
    }

    generateAddress(options = {}) {
        const streets = ['Main St', 'Oak Ave', 'Elm St', 'Park Rd', 'Cedar Ln', 'Pine St', 'Maple Ave'];
        const cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 'San Antonio'];
        const states = ['NY', 'CA', 'TX', 'FL', 'IL', 'PA', 'OH'];

        return {
            street: `${Math.floor(Math.random() * 9999) + 1} ${this.randomChoice(streets)}`,
            city: this.randomChoice(cities),
            state: this.randomChoice(states),
            zipCode: Math.floor(Math.random() * 90000) + 10000,
            country: 'United States'
        };
    }

    generateCompany(options = {}) {
        const prefixes = ['Global', 'Advanced', 'Dynamic', 'Innovative', 'Premier', 'Elite', 'Prime'];
        const suffixes = ['Technologies', 'Solutions', 'Systems', 'Services', 'Industries', 'Corp', 'Group'];
        const prefix = this.randomChoice(prefixes);
        const suffix = this.randomChoice(suffixes);
        return `${prefix} ${suffix}`;
    }

    generateJobTitle(options = {}) {
        const titles = [
            'Software Engineer', 'Product Manager', 'Data Analyst', 'UX Designer',
            'Marketing Specialist', 'Sales Representative', 'Project Manager',
            'Business Analyst', 'DevOps Engineer', 'Quality Assurance Engineer'
        ];
        return this.randomChoice(titles);
    }

    generateDepartment(options = {}) {
        const departments = [
            'Engineering', 'Marketing', 'Sales', 'Human Resources', 'Finance',
            'Operations', 'Customer Success', 'Product', 'Design', 'Analytics'
        ];
        return this.randomChoice(departments);
    }

    generateCreditCard(options = {}) {
        const types = ['Visa', 'Mastercard', 'American Express', 'Discover'];
        const type = this.randomChoice(types);

        let number;
        switch (type) {
            case 'Visa':
                number = '4' + '1'.repeat(15);
                break;
            case 'Mastercard':
                number = '5' + '1'.repeat(15);
                break;
            case 'American Express':
                number = '3' + '1'.repeat(14);
                break;
            case 'Discover':
                number = '6' + '1'.repeat(15);
                break;
        }

        return {
            number: number.replace(/1/g, () => Math.floor(Math.random() * 10)),
            type,
            cvv: Math.floor(Math.random() * 900) + 100
        };
    }

    generateBankAccount(options = {}) {
        return {
            accountNumber: Math.random().toString().substring(2, 12),
            routingNumber: Math.floor(Math.random() * 900000000) + 100000000,
            bankName: this.generateCompany(),
            accountType: this.randomChoice(['Checking', 'Savings'])
        };
    }

    generateCurrency(options = {}) {
        const currencies = ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD'];
        return this.randomChoice(currencies);
    }

    generateUsername(options = {}) {
        const firstName = options.firstName || this.generateFirstName();
        const lastName = options.lastName || this.generateLastName();
        const random = Math.random().toString(36).substring(2, 8);
        return `${firstName.toLowerCase()}.${lastName.toLowerCase()}.${random}`;
    }

    generatePassword(options = {}) {
        const length = options.length || 12;
        const includeSpecial = options.includeSpecial !== false;
        const includeNumbers = options.includeNumbers !== false;
        const includeUppercase = options.includeUppercase !== false;

        let chars = 'abcdefghijklmnopqrstuvwxyz';
        if (includeUppercase) chars += 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
        if (includeNumbers) chars += '0123456789';
        if (includeSpecial) chars += '!@#$%^&*()_+-=[]{}|;:,.<>?';

        let password = '';
        for (let i = 0; i < length; i++) {
            password += chars.charAt(Math.floor(Math.random() * chars.length));
        }

        return password;
    }

    generateUrl(options = {}) {
        const protocols = ['http', 'https'];
        const domains = ['example.com', 'test.org', 'demo.net', 'sample.io'];
        const paths = ['', '/about', '/contact', '/products', '/services'];

        const protocol = this.randomChoice(protocols);
        const domain = this.randomChoice(domains);
        const path = this.randomChoice(paths);

        return `${protocol}://${domain}${path}`;
    }

    generateIpAddress(options = {}) {
        return `${Math.floor(Math.random() * 256)}.${Math.floor(Math.random() * 256)}.${Math.floor(Math.random() * 256)}.${Math.floor(Math.random() * 256)}`;
    }

    generateDate(options = {}) {
        const min = options.min || new Date(2020, 0, 1);
        const max = options.max || new Date();
        const date = new Date(min.getTime() + Math.random() * (max.getTime() - min.getTime()));
        return date.toISOString().split('T')[0];
    }

    generateTime(options = {}) {
        const hours = Math.floor(Math.random() * 24);
        const minutes = Math.floor(Math.random() * 60);
        const seconds = Math.floor(Math.random() * 60);
        return `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
    }

    generateDateTime(options = {}) {
        return `${this.generateDate(options)}T${this.generateTime(options)}`;
    }

    generateText(options = {}) {
        const words = [
            'lorem', 'ipsum', 'dolor', 'sit', 'amet', 'consectetur', 'adipiscing', 'elit',
            'sed', 'do', 'eiusmod', 'tempor', 'incididunt', 'ut', 'labore', 'et', 'dolore',
            'magna', 'aliqua', 'enim', 'ad', 'minim', 'veniam', 'quis', 'nostrud'
        ];

        const wordCount = options.wordCount || Math.floor(Math.random() * 10) + 5;
        const text = [];

        for (let i = 0; i < wordCount; i++) {
            text.push(this.randomChoice(words));
        }

        return text.join(' ');
    }

    generateSentence(options = {}) {
        const text = this.generateText(options);
        return text.charAt(0).toUpperCase() + text.slice(1) + '.';
    }

    generateParagraph(options = {}) {
        const minSentences = options.minSentences || 3;
        const maxSentences = options.maxSentences || 7;
        const sentenceCount = Math.floor(Math.random() * (maxSentences - minSentences + 1)) + minSentences;

        const sentences = [];
        for (let i = 0; i < sentenceCount; i++) {
            sentences.push(this.generateSentence(options));
        }

        return sentences.join(' ');
    }

    generateNumber(options = {}) {
        const min = options.min || 0;
        const max = options.max || 100;
        return Math.floor(Math.random() * (max - min + 1)) + min;
    }

    generatePrice(options = {}) {
        const min = options.min || 0;
        const max = options.max || 1000;
        const price = Math.random() * (max - min) + min;
        return parseFloat(price.toFixed(2));
    }

    generatePercentage(options = {}) {
        const min = options.min || 0;
        const max = options.max || 100;
        const percentage = Math.random() * (max - min) + min;
        return parseFloat(percentage.toFixed(2));
    }

    generateIndustry(options = {}) {
        const industries = [
            'Technology', 'Healthcare', 'Finance', 'Education', 'Retail',
            'Manufacturing', 'Consulting', 'Media', 'Real Estate', 'Transportation'
        ];
        return this.randomChoice(industries);
    }

    generateCompanySize(options = {}) {
        const sizes = ['1-10', '11-50', '51-200', '201-500', '501-1000', '1000+'];
        return this.randomChoice(sizes);
    }

    generateInquiryType(options = {}) {
        const types = ['General', 'Sales', 'Support', 'Partnership', 'Media', 'Other'];
        return this.randomChoice(types);
    }

    generateExpiryDate(options = {}) {
        const currentYear = new Date().getFullYear();
        const year = currentYear + Math.floor(Math.random() * 10) + 1;
        const month = Math.floor(Math.random() * 12) + 1;
        return `${month.toString().padStart(2, '0')}/${year.toString().substring(2)}`;
    }

    parseEndpoint(endpoint) {
        // Simple endpoint parsing
        const parts = endpoint.split('/').filter(part => part);
        return {
            resource: parts[0] || 'unknown',
            action: parts[1] || 'list',
            id: parts[2] || null
        };
    }

    generateGetData(endpointData, options) {
        return {
            query: options.query || {},
            params: options.params || {},
            headers: options.headers || {}
        };
    }

    generatePostData(endpointData, options) {
        return {
            body: options.body || this.generateFormData(endpointData.resource, options),
            headers: options.headers || { 'Content-Type': 'application/json' }
        };
    }

    generatePutData(endpointData, options) {
        return this.generatePostData(endpointData, options);
    }

    generateDeleteData(endpointData, options) {
        return {
            params: options.params || { id: this.generate('number', { min: 1, max: 1000 }) },
            headers: options.headers || {}
        };
    }

    generateGenericForm(options) {
        return {
            name: this.generate('fullName', options),
            email: this.generate('email', options),
            message: this.generate('paragraph', options),
            ...options.customFields
        };
    }

    getMockData(filename) {
        // Mock data based on filename
        const mockDataMap = {
            'users.json': [
                { id: 1, name: 'John Doe', email: 'john@example.com' },
                { id: 2, name: 'Jane Smith', email: 'jane@example.com' }
            ],
            'products.json': [
                { id: 1, name: 'Product A', price: 29.99 },
                { id: 2, name: 'Product B', price: 49.99 }
            ]
        };

        return mockDataMap[filename] || [];
    }

    processLoadedData(data, options) {
        if (options.transform) {
            return data.map(options.transform);
        }
        return data;
    }

    randomChoice(array, options = {}) {
        const index = Math.floor(Math.random() * array.length);
        return array[index];
    }
}