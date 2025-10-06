/**
 * Allure Test Categories Configuration for JavaScript/Playwright
 * Defines new test categories for enhanced reporting
 */

const { allure } = require('allure-playwright');

class TestCategory {
    static E2E = 'e2e';
    static API = 'api';
    static UNIT = 'unit';
    static PERFORMANCE = 'performance';
    static SECURITY = 'security';
    
    // New categories from enhanced features
    static VISUAL = 'visual';
    static ACCESSIBILITY = 'accessibility';
    static AI_GENERATED = 'ai_generated';
    static DATA_VALIDATION = 'data_validation';
    static CROSS_BROWSER = 'cross_browser';
    static RESPONSIVE = 'responsive';
    static USABILITY = 'usability';
    static COMPATIBILITY = 'compatibility';
    static INTEGRATION = 'integration';
    static SMOKE = 'smoke';
    static REGRESSION = 'regression';
}

class AllureTestCategories {
    /**
     * Enhanced Allure test categorization system for JavaScript
     */
    constructor() {
        this.categoryConfigs = this.loadCategoryConfigurations();
        this.categoryHierarchy = this.buildCategoryHierarchy();
    }

    loadCategoryConfigurations() {
        return {
            [TestCategory.VISUAL]: {
                name: 'Visual Testing',
                description: 'Visual regression and UI consistency testing',
                color: '#FF6B6B',
                icon: '👁️',
                subcategories: [
                    'visual_regression',
                    'screenshot_comparison',
                    'layout_testing',
                    'ui_consistency'
                ],
                metrics: ['similarity_score', 'difference_count', 'visual_coverage']
            },
            
            [TestCategory.ACCESSIBILITY]: {
                name: 'Accessibility Testing',
                description: 'WCAG compliance and accessibility validation',
                color: '#4ECDC4',
                icon: '♿',
                subcategories: [
                    'wcag_compliance',
                    'screen_reader_testing',
                    'keyboard_navigation',
                    'color_contrast'
                ],
                metrics: ['accessibility_score', 'wcag_violations', 'compliance_percentage']
            },
            
            [TestCategory.AI_GENERATED]: {
                name: 'AI-Generated Tests',
                description: 'Tests created and maintained by AI systems',
                color: '#45B7D1',
                icon: '🤖',
                subcategories: [
                    'auto_generated_tests',
                    'smart_test_suggestions',
                    'predictive_testing',
                    'intelligent_maintenance'
                ],
                metrics: ['confidence_score', 'generation_accuracy', 'maintenance_efficiency']
            },
            
            [TestCategory.DATA_VALIDATION]: {
                name: 'Data Validation Testing',
                description: 'Test data quality and validation testing',
                color: '#96CEB4',
                icon: '📊',
                subcategories: [
                    'data_quality',
                    'schema_validation',
                    'data_integrity',
                    'data_transformation'
                ],
                metrics: ['data_quality_score', 'validation_coverage', 'error_rate']
            },
            
            [TestCategory.CROSS_BROWSER]: {
                name: 'Cross-Browser Testing',
                description: 'Multi-browser compatibility testing',
                color: '#FECA57',
                icon: '🌐',
                subcategories: [
                    'browser_compatibility',
                    'cross_platform',
                    'version_testing',
                    'feature_support'
                ],
                metrics: ['browser_coverage', 'compatibility_score', 'feature_support']
            },
            
            [TestCategory.RESPONSIVE]: {
                name: 'Responsive Testing',
                description: 'Multi-device and responsive design testing',
                color: '#FF9FF3',
                icon: '📱',
                subcategories: [
                    'mobile_testing',
                    'tablet_testing',
                    'desktop_testing',
                    'breakpoint_testing'
                ],
                metrics: ['device_coverage', 'responsive_score', 'layout_consistency']
            },
            
            [TestCategory.USABILITY]: {
                name: 'Usability Testing',
                description: 'User experience and usability validation',
                color: '#54A0FF',
                icon: '👤',
                subcategories: [
                    'user_journey',
                    'task_completion',
                    'user_satisfaction',
                    'usability_metrics'
                ],
                metrics: ['task_success_rate', 'user_satisfaction', 'efficiency_metrics']
            },
            
            [TestCategory.COMPATIBILITY]: {
                name: 'Compatibility Testing',
                description: 'System and environment compatibility',
                color: '#5F27CD',
                icon: '🔧',
                subcategories: [
                    'os_compatibility',
                    'browser_compatibility',
                    'device_compatibility',
                    'version_compatibility'
                ],
                metrics: ['compatibility_score', 'supported_environments', 'coverage_percentage']
            },
            
            [TestCategory.INTEGRATION]: {
                name: 'Integration Testing',
                description: 'System integration and component testing',
                color: '#00D2D3',
                icon: '🔗',
                subcategories: [
                    'api_integration',
                    'database_integration',
                    'service_integration',
                    'third_party_integration'
                ],
                metrics: ['integration_coverage', 'service_health', 'data_flow_validation']
            },
            
            [TestCategory.SMOKE]: {
                name: 'Smoke Testing',
                description: 'Basic functionality verification',
                color: '#FF6348',
                icon: '💨',
                subcategories: [
                    'critical_paths',
                    'basic_functionality',
                    'deployment_verification',
                    'health_checks'
                ],
                metrics: ['smoke_coverage', 'critical_path_success', 'deployment_health']
            },
            
            [TestCategory.REGRESSION]: {
                name: 'Regression Testing',
                description: 'Regression and change impact testing',
                color: '#FF4757',
                icon: '🔄',
                subcategories: [
                    'functional_regression',
                    'performance_regression',
                    'security_regression',
                    'visual_regression'
                ],
                metrics: ['regression_coverage', 'change_impact', 'stability_metrics']
            }
        };
    }

    buildCategoryHierarchy() {
        return {
            core_testing: [
                TestCategory.E2E,
                TestCategory.API,
                TestCategory.UNIT,
                TestCategory.INTEGRATION
            ],
            quality_assurance: [
                TestCategory.VISUAL,
                TestCategory.ACCESSIBILITY,
                TestCategory.USABILITY,
                TestCategory.DATA_VALIDATION
            ],
            compatibility: [
                TestCategory.CROSS_BROWSER,
                TestCategory.RESPONSIVE,
                TestCategory.COMPATIBILITY
            ],
            performance_security: [
                TestCategory.PERFORMANCE,
                TestCategory.SECURITY
            ],
            automation: [
                TestCategory.AI_GENERATED,
                TestCategory.SMOKE,
                TestCategory.REGRESSION
            ]
        };
    }

    applyCategoryDecorator(category, options = {}) {
        const config = this.categoryConfigs[category];
        
        return function decorator(target, propertyKey, descriptor) {
            const originalMethod = descriptor.value;
            
            descriptor.value = async function(...args) {
                // Apply Allure annotations
                allure.feature(config?.name || category);
                
                if (options.subcategory) {
                    allure.story(options.subcategory);
                }
                
                allure.label('test_category', category);
                
                if (options.severity) {
                    allure.severity(options.severity);
                }
                
                if (options.owner) {
                    allure.owner(options.owner);
                }
                
                if (options.epic) {
                    allure.epic(options.epic);
                }

                // Execute original test
                return await originalMethod.apply(this, args);
            };
            
            return descriptor;
        };
    }

    getCategoryMetrics(category) {
        const config = this.categoryConfigs[category];
        return config?.metrics || [];
    }

    getCategorySubcategories(category) {
        const config = this.categoryConfigs[category];
        return config?.subcategories || [];
    }

    createCategoryReport(testResults) {
        const report = {
            summary: {
                total_categories: Object.keys(testResults).length,
                total_tests: Object.values(testResults)
                    .reduce((sum, results) => sum + (results.tests?.length || 0), 0),
                passed_tests: Object.values(testResults)
                    .reduce((sum, results) => sum + (results.tests?.filter(t => t.status === 'passed').length || 0), 0),
                failed_tests: Object.values(testResults)
                    .reduce((sum, results) => sum + (results.tests?.filter(t => t.status === 'failed').length || 0), 0)
            },
            categories: {}
        };

        for (const [category, results] of Object.entries(testResults)) {
            const config = this.categoryConfigs[category];
            report.categories[category] = {
                name: config?.name || category,
                description: config?.description || '',
                icon: config?.icon || '',
                color: config?.color || '#000000',
                metrics: this.calculateCategoryMetrics(category, results),
                subcategories: this.analyzeSubcategories(category, results),
                trends: this.calculateTrends(category, results)
            };
        }

        return report;
    }

    calculateCategoryMetrics(category, results) {
        const tests = results.tests || [];
        const metrics = {
            total_tests: tests.length,
            passed_tests: tests.filter(t => t.status === 'passed').length,
            failed_tests: tests.filter(t => t.status === 'failed').length,
            success_rate: tests.length > 0 ? tests.filter(t => t.status === 'passed').length / tests.length : 0
        };

        // Category-specific metrics
        const categoryMetrics = this.getCategoryMetrics(category);
        for (const metric of categoryMetrics) {
            if (results[metric] !== undefined) {
                metrics[metric] = results[metric];
            }
        }

        return metrics;
    }

    analyzeSubcategories(category, results) {
        const subcategories = this.getCategorySubcategories(category);
        const analysis = {};

        for (const subcategory of subcategories) {
            if (results[subcategory]) {
                const subcategoryTests = results[subcategory].tests || [];
                analysis[subcategory] = {
                    total_tests: subcategoryTests.length,
                    passed_tests: subcategoryTests.filter(t => t.status === 'passed').length,
                    success_rate: subcategoryTests.length > 0 
                        ? subcategoryTests.filter(t => t.status === 'passed').length / subcategoryTests.length 
                        : 0
                };
            }
        }

        return analysis;
    }

    calculateTrends(category, results) {
        // This would typically use historical data
        // For now, return basic trend indicators
        return {
            stability: 'stable',
            trend: 'improving',
            volatility: 'low'
        };
    }
}

// Convenience decorators for easy use
function visualTest(subcategory = null, options = {}) {
    const categories = new AllureTestCategories();
    return categories.applyCategoryDecorator(TestCategory.VISUAL, { subcategory, ...options });
}

function accessibilityTest(subcategory = null, options = {}) {
    const categories = new AllureTestCategories();
    return categories.applyCategoryDecorator(TestCategory.ACCESSIBILITY, { subcategory, ...options });
}

function aiGeneratedTest(subcategory = null, options = {}) {
    const categories = new AllureTestCategories();
    return categories.applyCategoryDecorator(TestCategory.AI_GENERATED, { subcategory, ...options });
}

function dataValidationTest(subcategory = null, options = {}) {
    const categories = new AllureTestCategories();
    return categories.applyCategoryDecorator(TestCategory.DATA_VALIDATION, { subcategory, ...options });
}

function crossBrowserTest(subcategory = null, options = {}) {
    const categories = new AllureTestCategories();
    return categories.applyCategoryDecorator(TestCategory.CROSS_BROWSER, { subcategory, ...options });
}

function responsiveTest(subcategory = null, options = {}) {
    const categories = new AllureTestCategories();
    return categories.applyCategoryDecorator(TestCategory.RESPONSIVE, { subcategory, ...options });
}

function usabilityTest(subcategory = null, options = {}) {
    const categories = new AllureTestCategories();
    return categories.applyCategoryDecorator(TestCategory.USABILITY, { subcategory, ...options });
}

function compatibilityTest(subcategory = null, options = {}) {
    const categories = new AllureTestCategories();
    return categories.applyCategoryDecorator(TestCategory.COMPATIBILITY, { subcategory, ...options });
}

function integrationTest(subcategory = null, options = {}) {
    const categories = new AllureTestCategories();
    return categories.applyCategoryDecorator(TestCategory.INTEGRATION, { subcategory, ...options });
}

function smokeTest(subcategory = null, options = {}) {
    const categories = new AllureTestCategories();
    return categories.applyCategoryDecorator(TestCategory.SMOKE, { subcategory, ...options });
}

function regressionTest(subcategory = null, options = {}) {
    const categories = new AllureTestCategories();
    return categories.applyCategoryDecorator(TestCategory.REGRESSION, { subcategory, ...options });
}

module.exports = {
    TestCategory,
    AllureTestCategories,
    visualTest,
    accessibilityTest,
    aiGeneratedTest,
    dataValidationTest,
    crossBrowserTest,
    responsiveTest,
    usabilityTest,
    compatibilityTest,
    integrationTest,
    smokeTest,
    regressionTest
};
