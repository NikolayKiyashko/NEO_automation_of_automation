/**
 * Smart Test Data Management System for JavaScript/Playwright
 * AI-powered test data generation, management, and validation
 */

const fs = require('fs').promises;
const path = require('path');
const crypto = require('crypto');

class DataType {
    static STRING = 'string';
    static INTEGER = 'integer';
    static FLOAT = 'float';
    static BOOLEAN = 'boolean';
    static DATE = 'date';
    static DATETIME = 'datetime';
    static EMAIL = 'email';
    static PHONE = 'phone';
    static URL = 'url';
    static CUSTOM = 'custom';
}

class DataSource {
    static GENERATED = 'generated';
    static API = 'api';
    static DATABASE = 'database';
    static FILE = 'file';
    static CACHED = 'cached';
    static MOCK = 'mock';
}

class DataField {
    constructor({
        name,
        dataType,
        required = false,
        unique = false,
        minValue = null,
        maxValue = null,
        pattern = null,
        defaultValue = null,
        description = ''
    }) {
        this.name = name;
        this.dataType = dataType;
        this.required = required;
        this.unique = unique;
        this.minValue = minValue;
        this.maxValue = maxValue;
        this.pattern = pattern;
        this.defaultValue = defaultValue;
        this.description = description;
    }
}

class TestDataSet {
    constructor({
        name,
        description,
        fields,
        dataSource,
        validationRules = {},
        metadata = {}
    }) {
        this.name = name;
        this.description = description;
        this.fields = fields;
        this.dataSource = dataSource;
        this.validationRules = validationRules;
        this.metadata = metadata;
    }
}

class DataGenerationResult {
    constructor({
        recordsGenerated,
        dataQualityScore,
        validationResults,
        errors = [],
        warnings = [],
        metadata = {}
    }) {
        this.recordsGenerated = recordsGenerated;
        this.dataQualityScore = dataQualityScore;
        this.validationResults = validationResults;
        this.errors = errors;
        this.warnings = warnings;
        this.metadata = metadata;
    }
}

class SmartTestDataManager {
    /**
     * Smart test data management system with AI capabilities
     */
    constructor(options = {}) {
        this.config = {
            testDataDir: options.testDataDir || './test-data',
            cacheDir: options.cacheDir || './cache',
            enableAI: options.enableAI || false,
            enableCaching: options.enableCaching || true,
            maxCacheSize: options.maxCacheSize || 1000,
            ...options
        };

        this.dataSets = new Map();
        this.cache = new Map();
        this.generators = this.initializeGenerators();
        
        this.ensureDirectories();
    }

    async ensureDirectories() {
        /**Ensure required directories exist */
        const dirs = [
            this.config.testDataDir,
            this.config.cacheDir
        ];

        for (const dir of dirs) {
            await fs.mkdir(dir, { recursive: true });
        }
    }

    initializeGenerators() {
        /**Initialize data generators for different types */
        return {
            [DataType.STRING]: this.generateString.bind(this),
            [DataType.INTEGER]: this.generateInteger.bind(this),
            [DataType.FLOAT]: this.generateFloat.bind(this),
            [DataType.BOOLEAN]: this.generateBoolean.bind(this),
            [DataType.DATE]: this.generateDate.bind(this),
            [DataType.DATETIME]: this.generateDateTime.bind(this),
            [DataType.EMAIL]: this.generateEmail.bind(this),
            [DataType.PHONE]: this.generatePhone.bind(this),
            [DataType.URL]: this.generateUrl.bind(this),
            [DataType.CUSTOM]: this.generateCustom.bind(this)
        };
    }

    async registerDataSet(dataSet) {
        /**Register a new test data set */
        if (!(dataSet instanceof TestDataSet)) {
            throw new Error('Data set must be instance of TestDataSet');
        }

        this.dataSets.set(dataSet.name, dataSet);
        
        // Save data set configuration
        await this.saveDataSetConfig(dataSet);
        
        return dataSet;
    }

    async saveDataSetConfig(dataSet) {
        /**Save data set configuration to file */
        const configPath = path.join(this.config.testDataDir, `${dataSet.name}.config.json`);
        
        const config = {
            name: dataSet.name,
            description: dataSet.description,
            fields: dataSet.fields.map(field => ({
                name: field.name,
                dataType: field.dataType,
                required: field.required,
                unique: field.unique,
                minValue: field.minValue,
                maxValue: field.maxValue,
                pattern: field.pattern,
                defaultValue: field.defaultValue,
                description: field.description
            })),
            dataSource: dataSet.dataSource,
            validationRules: dataSet.validationRules,
            metadata: dataSet.metadata
        };

        await fs.writeFile(configPath, JSON.stringify(config, null, 2));
    }

    async generateTestData(dataSetName, options = {}) {
        /**
         * Generate test data for a registered data set
         */
        const dataSet = this.dataSets.get(dataSetName);
        if (!dataSet) {
            throw new Error(`Data set '${dataSetName}' not found`);
        }

        const {
            count = 10,
            useCache = true,
            validate = true
        } = options;

        try {
            // Check cache first
            if (useCache && this.config.enableCaching) {
                const cachedData = await this.getCachedData(dataSetName, count);
                if (cachedData) {
                    return cachedData;
                }
            }

            // Generate new data
            const generatedData = await this.generateDataRecords(dataSet, count);
            
            // Validate data if requested
            let validationResults = {};
            if (validate) {
                validationResults = await this.validateGeneratedData(dataSet, generatedData);
            }

            // Calculate data quality score
            const dataQualityScore = this.calculateDataQualityScore(validationResults);

            // Create result
            const result = new DataGenerationResult({
                recordsGenerated: generatedData.length,
                dataQualityScore: dataQualityScore,
                validationResults: validationResults,
                metadata: {
                    dataSetName: dataSetName,
                    generationTime: new Date().toISOString(),
                    options: options
                }
            });

            // Cache result
            if (useCache && this.config.enableCaching) {
                await this.cacheData(dataSetName, count, result);
            }

            // Save generated data
            await this.saveGeneratedData(dataSetName, generatedData);

            return result;

        } catch (error) {
            console.error('Error generating test data:', error);
            throw error;
        }
    }

    async generateDataRecords(dataSet, count) {
        /**Generate individual data records */
        const records = [];
        
        for (let i = 0; i < count; i++) {
            const record = {};
            
            for (const field of dataSet.fields) {
                try {
                    record[field.name] = await this.generateFieldValue(field, records);
                } catch (error) {
                    console.error(`Error generating field ${field.name}:`, error);
                    record[field.name] = field.defaultValue || null;
                }
            }
            
            records.push(record);
        }
        
        return records;
    }

    async generateFieldValue(field, existingRecords) {
        /**Generate value for a specific field */
        const generator = this.generators[field.dataType];
        if (!generator) {
            throw new Error(`No generator for data type: ${field.dataType}`);
        }

        let value;
        let attempts = 0;
        const maxAttempts = 100;

        do {
            value = await generator(field);
            
            // Check uniqueness constraint
            if (field.unique && existingRecords.some(record => record[field.name] === value)) {
                value = null; // Will retry
            }
            
            attempts++;
        } while (value === null && attempts < maxAttempts);

        if (value === null && attempts >= maxAttempts) {
            throw new Error(`Could not generate unique value for field ${field.name} after ${maxAttempts} attempts`);
        }

        return value;
    }

    generateString(field) {
        /**Generate string value */
        const options = {
            length: { min: field.minValue || 5, max: field.maxValue || 20 },
            pattern: field.pattern
        };

        if (options.pattern) {
            return this.generatePatternString(options.pattern, options.length);
        }

        return this.generateRandomString(options.length);
    }

    generateInteger(field) {
        /**Generate integer value */
        const min = field.minValue || 1;
        const max = field.maxValue || 1000;
        return Math.floor(Math.random() * (max - min + 1)) + min;
    }

    generateFloat(field) {
        /**Generate float value */
        const min = field.minValue || 0;
        const max = field.maxValue || 100;
        const decimals = 2;
        return parseFloat((Math.random() * (max - min) + min).toFixed(decimals));
    }

    generateBoolean(field) {
        /**Generate boolean value */
        return Math.random() < 0.5;
    }

    generateDate(field) {
        /**Generate date value */
        const start = field.minValue ? new Date(field.minValue) : new Date('2020-01-01');
        const end = field.maxValue ? new Date(field.maxValue) : new Date();
        const randomTime = start.getTime() + Math.random() * (end.getTime() - start.getTime());
        return new Date(randomTime).toISOString().split('T')[0];
    }

    generateDateTime(field) {
        /**Generate datetime value */
        const start = field.minValue ? new Date(field.minValue) : new Date('2020-01-01');
        const end = field.maxValue ? new Date(field.maxValue) : new Date();
        const randomTime = start.getTime() + Math.random() * (end.getTime() - start.getTime());
        return new Date(randomTime).toISOString();
    }

    generateEmail(field) {
        /**Generate email value */
        const domains = ['example.com', 'test.com', 'demo.org'];
        const username = this.generateRandomString({ min: 5, max: 10 });
        const domain = domains[Math.floor(Math.random() * domains.length)];
        return `${username}@${domain}`;
    }

    generatePhone(field) {
        /**Generate phone value */
        const areaCode = Math.floor(Math.random() * 900) + 100;
        const exchange = Math.floor(Math.random() * 900) + 100;
        const number = Math.floor(Math.random() * 9000) + 1000;
        return `(${areaCode}) ${exchange}-${number}`;
    }

    generateUrl(field) {
        /**Generate URL value */
        const protocols = ['http', 'https'];
        const domains = ['example.com', 'test.com', 'demo.org'];
        const paths = ['', '/page', '/api', '/test'];
        
        const protocol = protocols[Math.floor(Math.random() * protocols.length)];
        const domain = domains[Math.floor(Math.random() * domains.length)];
        const path = paths[Math.floor(Math.random() * paths.length)];
        
        return `${protocol}://${domain}${path}`;
    }

    generateCustom(field) {
        /**Generate custom value based on field configuration */
        // This would integrate with external AI services or custom generators
        return `custom_${Math.random().toString(36).substring(7)}`;
    }

    generateRandomString(options) {
        /**Generate random string with specified length */
        const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
        const length = Math.floor(Math.random() * (options.max - options.min + 1)) + options.min;
        let result = '';
        
        for (let i = 0; i < length; i++) {
            result += chars.charAt(Math.floor(Math.random() * chars.length));
        }
        
        return result;
    }

    generatePatternString(pattern, options) {
        /**Generate string matching specific pattern */
        // Simplified pattern generation - in real implementation would use regex
        const length = Math.floor(Math.random() * (options.max - options.min + 1)) + options.min;
        
        if (pattern === 'alphanumeric') {
            return this.generateRandomString(options);
        } else if (pattern === 'numeric') {
            return Math.floor(Math.random() * Math.pow(10, length)).toString();
        }
        
        return this.generateRandomString(options);
    }

    async validateGeneratedData(dataSet, records) {
        /**Validate generated data against field constraints */
        const validationResults = {
            field_validations: {},
            record_validations: [],
            summary: {
                total_records: records.length,
                valid_records: 0,
                invalid_records: 0,
                validation_errors: []
            }
        };

        for (const field of dataSet.fields) {
            validationResults.field_validations[field.name] = {
                valid_count: 0,
                invalid_count: 0,
                errors: []
            };
        }

        for (let i = 0; i < records.length; i++) {
            const record = records[i];
            const recordValidation = {
                record_index: i,
                valid: true,
                errors: []
            };

            for (const field of dataSet.fields) {
                const fieldValidation = await this.validateFieldValue(field, record[field.name], records, i);
                
                validationResults.field_validations[field.name].valid_count += fieldValidation.valid ? 1 : 0;
                validationResults.field_validations[field.name].invalid_count += fieldValidation.valid ? 0 : 1;
                
                if (!fieldValidation.valid) {
                    validationResults.field_validations[field.name].errors.push(...fieldValidation.errors);
                    recordValidation.valid = false;
                    recordValidation.errors.push(...fieldValidation.errors);
                }
            }

            validationResults.record_validations.push(recordValidation);
            validationResults.summary.valid_records += recordValidation.valid ? 1 : 0;
            validationResults.summary.invalid_records += recordValidation.valid ? 0 : 1;
        }

        return validationResults;
    }

    async validateFieldValue(field, value, allRecords, currentIndex) {
        /**Validate individual field value */
        const validation = {
            valid: true,
            errors: []
        };

        // Required field validation
        if (field.required && (value === null || value === undefined || value === '')) {
            validation.valid = false;
            validation.errors.push(`Required field ${field.name} is empty`);
        }

        // Unique field validation
        if (field.unique && value !== null && value !== undefined) {
            const duplicateIndex = allRecords.findIndex((record, index) => 
                index !== currentIndex && record[field.name] === value
            );
            
            if (duplicateIndex !== -1) {
                validation.valid = false;
                validation.errors.push(`Duplicate value for unique field ${field.name}: ${value}`);
            }
        }

        // Type validation
        if (value !== null && value !== undefined) {
            const typeValidation = this.validateDataType(field.dataType, value);
            if (!typeValidation.valid) {
                validation.valid = false;
                validation.errors.push(...typeValidation.errors);
            }
        }

        // Range validation
        if (field.minValue !== null || field.maxValue !== null) {
            const rangeValidation = this.validateRange(field, value);
            if (!rangeValidation.valid) {
                validation.valid = false;
                validation.errors.push(...rangeValidation.errors);
            }
        }

        return validation;
    }

    validateDataType(dataType, value) {
        /**Validate data type */
        const validation = { valid: true, errors: [] };

        switch (dataType) {
            case DataType.INTEGER:
                if (!Number.isInteger(Number(value))) {
                    validation.valid = false;
                    validation.errors.push(`Expected integer, got ${typeof value}: ${value}`);
                }
                break;
            case DataType.FLOAT:
                if (isNaN(Number(value))) {
                    validation.valid = false;
                    validation.errors.push(`Expected number, got ${typeof value}: ${value}`);
                }
                break;
            case DataType.BOOLEAN:
                if (typeof value !== 'boolean') {
                    validation.valid = false;
                    validation.errors.push(`Expected boolean, got ${typeof value}: ${value}`);
                }
                break;
            case DataType.EMAIL:
                if (!this.isValidEmail(value)) {
                    validation.valid = false;
                    validation.errors.push(`Invalid email format: ${value}`);
                }
                break;
            case DataType.URL:
                if (!this.isValidUrl(value)) {
                    validation.valid = false;
                    validation.errors.push(`Invalid URL format: ${value}`);
                }
                break;
        }

        return validation;
    }

    validateRange(field, value) {
        /**Validate value range */
        const validation = { valid: true, errors: [] };

        if (field.minValue !== null && value < field.minValue) {
            validation.valid = false;
            validation.errors.push(`Value ${value} below minimum ${field.minValue}`);
        }

        if (field.maxValue !== null && value > field.maxValue) {
            validation.valid = false;
            validation.errors.push(`Value ${value} above maximum ${field.maxValue}`);
        }

        return validation;
    }

    isValidEmail(email) {
        /**Validate email format */
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    }

    isValidUrl(url) {
        /**Validate URL format */
        try {
            new URL(url);
            return true;
        } catch {
            return false;
        }
    }

    calculateDataQualityScore(validationResults) {
        /**Calculate overall data quality score */
        const totalValidations = Object.values(validationResults.field_validations)
            .reduce((sum, field) => sum + field.valid_count + field.invalid_count, 0);
        
        const totalValid = Object.values(validationResults.field_validations)
            .reduce((sum, field) => sum + field.valid_count, 0);

        return totalValidations > 0 ? totalValid / totalValidations : 1.0;
    }

    async saveGeneratedData(dataSetName, data) {
        /**Save generated data to file */
        const dataPath = path.join(this.config.testDataDir, `${dataSetName}_generated.json`);
        await fs.writeFile(dataPath, JSON.stringify(data, null, 2));
    }

    async getCachedData(dataSetName, count) {
        /**Get cached data if available */
        const cacheKey = `${dataSetName}_${count}`;
        return this.cache.get(cacheKey);
    }

    async cacheData(dataSetName, count, result) {
        /**Cache generated data */
        const cacheKey = `${dataSetName}_${count}`;
        this.cache.set(cacheKey, result);

        // Implement cache size limit
        if (this.cache.size > this.config.maxCacheSize) {
            const firstKey = this.cache.keys().next().value;
            this.cache.delete(firstKey);
        }
    }

    async loadDataSetFromFile(filePath) {
        /**Load data set configuration from file */
        try {
            const configData = await fs.readFile(filePath, 'utf8');
            const config = JSON.parse(configData);

            const fields = config.fields.map(fieldConfig => new DataField(fieldConfig));
            
            const dataSet = new TestDataSet({
                name: config.name,
                description: config.description,
                fields: fields,
                dataSource: config.dataSource,
                validationRules: config.validationRules,
                metadata: config.metadata
            });

            this.dataSets.set(dataSet.name, dataSet);
            return dataSet;

        } catch (error) {
            console.error('Error loading data set from file:', error);
            throw error;
        }
    }

    async exportDataSet(dataSetName, format = 'json') {
        /**Export data set configuration */
        const dataSet = this.dataSets.get(dataSetName);
        if (!dataSet) {
            throw new Error(`Data set '${dataSetName}' not found`);
        }

        const exportData = {
            name: dataSet.name,
            description: dataSet.description,
            fields: dataSet.fields.map(field => ({
                name: field.name,
                dataType: field.dataType,
                required: field.required,
                unique: field.unique,
                minValue: field.minValue,
                maxValue: field.maxValue,
                pattern: field.pattern,
                defaultValue: field.defaultValue,
                description: field.description
            })),
            dataSource: dataSet.dataSource,
            validationRules: dataSet.validationRules,
            metadata: dataSet.metadata
        };

        if (format === 'json') {
            return JSON.stringify(exportData, null, 2);
        } else if (format === 'yaml') {
            // Would need yaml library for full YAML support
            return JSON.stringify(exportData, null, 2);
        }

        throw new Error(`Unsupported export format: ${format}`);
    }

    getDataSetNames() {
        /**Get list of registered data set names */
        return Array.from(this.dataSets.keys());
    }

    getDataSet(dataSetName) {
        /**Get data set by name */
        return this.dataSets.get(dataSetName);
    }

    clearCache() {
        /**Clear all cached data */
        this.cache.clear();
    }

    getCacheStats() {
        /**Get cache statistics */
        return {
            size: this.cache.size,
            maxSize: this.config.maxCacheSize,
            keys: Array.from(this.cache.keys())
        };
    }
}

module.exports = {
    SmartTestDataManager,
    DataType,
    DataSource,
    DataField,
    TestDataSet,
    DataGenerationResult
};
