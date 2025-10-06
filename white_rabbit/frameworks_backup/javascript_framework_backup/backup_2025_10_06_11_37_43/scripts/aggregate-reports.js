/**
 * Ultimate Playwright Framework - Report Aggregator
 * Aggregates test results from different test types into comprehensive reports
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

// Colors for console output
const colors = {
    red: '\x1b[31m',
    green: '\x1b[32m',
    yellow: '\x1b[33m',
    blue: '\x1b[34m',
    magenta: '\x1b[35m',
    cyan: '\x1b[36m',
    white: '\x1b[37m',
    reset: '\x1b[0m'
};

// Function to print colored output
function printStatus(message, color = 'blue') {
    console.log(`${colors[color]}[INFO]${colors.reset} ${message}`);
}

function printSuccess(message) {
    console.log(`${colors.green}[SUCCESS]${colors.reset} ${message}`);
}

function printWarning(message) {
    console.log(`${colors.yellow}[WARNING]${colors.reset} ${message}`);
}

function printError(message) {
    console.log(`${colors.red}[ERROR]${colors.reset} ${message}`);
}

// Configuration
const config = {
    reportsDir: path.join(__dirname, '..', 'reports'),
    outputDir: path.join(__dirname, '..', 'reports', 'combined'),
    testTypes: ['smoke', 'e2e', 'performance', 'visual', 'security', 'api', 'unit', 'integration'],
    allureResultsDir: path.join(__dirname, '..', 'reports', 'allure'),
    allureReportDir: path.join(__dirname, '..', 'reports', 'allure-report')
};

/**
 * Create directory if it doesn't exist
 */
function ensureDir(dirPath) {
    if (!fs.existsSync(dirPath)) {
        fs.mkdirSync(dirPath, { recursive: true });
        printStatus(`Created directory: ${dirPath}`);
    }
}

/**
 * Copy files from source to destination
 */
function copyFiles(source, destination) {
    try {
        if (fs.existsSync(source)) {
            const stat = fs.statSync(source);
            if (stat.isDirectory()) {
                ensureDir(destination);
                const files = fs.readdirSync(source);
                files.forEach(file => {
                    const srcFile = path.join(source, file);
                    const destFile = path.join(destination, file);
                    copyFiles(srcFile, destFile);
                });
            } else {
                ensureDir(path.dirname(destination));
                fs.copyFileSync(source, destination);
            }
        }
    } catch (error) {
        printWarning(`Could not copy ${source} to ${destination}: ${error.message}`);
    }
}

/**
 * Aggregate test results from different test types
 */
function aggregateTestResults() {
    printStatus('Aggregating test results...');
    
    const aggregatedResults = {
        summary: {
            totalTests: 0,
            passed: 0,
            failed: 0,
            skipped: 0,
            duration: 0,
            testTypes: {}
        },
        details: {},
        timestamp: new Date().toISOString()
    };
    
    // Process each test type
    config.testTypes.forEach(testType => {
        const testDir = path.join(config.reportsDir, testType);
        if (fs.existsSync(testDir)) {
            printStatus(`Processing ${testType} test results...`);
            
            // Read test results
            const resultsFile = path.join(testDir, 'results.json');
            if (fs.existsSync(resultsFile)) {
                try {
                    const results = JSON.parse(fs.readFileSync(resultsFile, 'utf8'));
                    aggregatedResults.details[testType] = results;
                    aggregatedResults.summary.testTypes[testType] = {
                        total: results.total || 0,
                        passed: results.passed || 0,
                        failed: results.failed || 0,
                        skipped: results.skipped || 0,
                        duration: results.duration || 0
                    };
                    
                    aggregatedResults.summary.totalTests += results.total || 0;
                    aggregatedResults.summary.passed += results.passed || 0;
                    aggregatedResults.summary.failed += results.failed || 0;
                    aggregatedResults.summary.skipped += results.skipped || 0;
                    aggregatedResults.summary.duration += results.duration || 0;
                    
                    printSuccess(`Processed ${testType} results: ${results.total || 0} tests`);
                } catch (error) {
                    printWarning(`Could not parse ${testType} results: ${error.message}`);
                }
            } else {
                printWarning(`No results.json found for ${testType}`);
            }
            
            // Copy test artifacts
            const artifactsDir = path.join(config.outputDir, testType);
            copyFiles(testDir, artifactsDir);
        } else {
            printWarning(`Test directory not found: ${testDir}`);
        }
    });
    
    // Save aggregated results
    const aggregatedFile = path.join(config.outputDir, 'aggregated-results.json');
    fs.writeFileSync(aggregatedFile, JSON.stringify(aggregatedResults, null, 2));
    printSuccess(`Aggregated results saved to: ${aggregatedFile}`);
    
    return aggregatedResults;
}

/**
 * Generate HTML summary report
 */
function generateHTMLReport(aggregatedResults) {
    printStatus('Generating HTML summary report...');
    
    const htmlContent = `
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ultimate Playwright Framework - Test Results Summary</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        .header h1 {
            margin: 0;
            font-size: 2.5em;
            font-weight: 300;
        }
        .header p {
            margin: 10px 0 0 0;
            opacity: 0.9;
        }
        .summary {
            padding: 30px;
            border-bottom: 1px solid #eee;
        }
        .summary-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        .summary-card {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 6px;
            text-align: center;
            border-left: 4px solid #007bff;
        }
        .summary-card.passed { border-left-color: #28a745; }
        .summary-card.failed { border-left-color: #dc3545; }
        .summary-card.skipped { border-left-color: #ffc107; }
        .summary-card.duration { border-left-color: #17a2b8; }
        .summary-card h3 {
            margin: 0 0 10px 0;
            font-size: 2em;
            color: #333;
        }
        .summary-card p {
            margin: 0;
            color: #666;
            font-weight: 500;
        }
        .test-types {
            padding: 30px;
        }
        .test-type {
            background: #f8f9fa;
            margin: 15px 0;
            border-radius: 6px;
            overflow: hidden;
            border: 1px solid #dee2e6;
        }
        .test-type-header {
            background: #e9ecef;
            padding: 15px 20px;
            font-weight: 600;
            color: #495057;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .test-type-details {
            padding: 20px;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
            gap: 15px;
        }
        .test-type-stat {
            text-align: center;
        }
        .test-type-stat h4 {
            margin: 0 0 5px 0;
            font-size: 1.5em;
            color: #333;
        }
        .test-type-stat p {
            margin: 0;
            color: #666;
            font-size: 0.9em;
        }
        .footer {
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            color: #666;
            border-top: 1px solid #dee2e6;
        }
        .timestamp {
            font-size: 0.9em;
            opacity: 0.8;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎭 Ultimate Playwright Framework</h1>
            <p>Comprehensive Test Results Summary</p>
        </div>
        
        <div class="summary">
            <h2>📊 Test Summary</h2>
            <div class="summary-grid">
                <div class="summary-card">
                    <h3>${aggregatedResults.summary.totalTests}</h3>
                    <p>Total Tests</p>
                </div>
                <div class="summary-card passed">
                    <h3>${aggregatedResults.summary.passed}</h3>
                    <p>Passed</p>
                </div>
                <div class="summary-card failed">
                    <h3>${aggregatedResults.summary.failed}</h3>
                    <p>Failed</p>
                </div>
                <div class="summary-card skipped">
                    <h3>${aggregatedResults.summary.skipped}</h3>
                    <p>Skipped</p>
                </div>
                <div class="summary-card duration">
                    <h3>${Math.round(aggregatedResults.summary.duration / 1000)}s</h3>
                    <p>Duration</p>
                </div>
            </div>
        </div>
        
        <div class="test-types">
            <h2>🧪 Test Types Breakdown</h2>
            ${Object.entries(aggregatedResults.summary.testTypes).map(([type, stats]) => `
                <div class="test-type">
                    <div class="test-type-header">
                        <span>${type.toUpperCase()} Tests</span>
                        <span>${stats.total} tests</span>
                    </div>
                    <div class="test-type-details">
                        <div class="test-type-stat">
                            <h4>${stats.passed}</h4>
                            <p>Passed</p>
                        </div>
                        <div class="test-type-stat">
                            <h4>${stats.failed}</h4>
                            <p>Failed</p>
                        </div>
                        <div class="test-type-stat">
                            <h4>${stats.skipped}</h4>
                            <p>Skipped</p>
                        </div>
                        <div class="test-type-stat">
                            <h4>${Math.round(stats.duration / 1000)}s</h4>
                            <p>Duration</p>
                        </div>
                    </div>
                </div>
            `).join('')}
        </div>
        
        <div class="footer">
            <p>Generated by Ultimate Playwright Framework</p>
            <p class="timestamp">${new Date(aggregatedResults.timestamp).toLocaleString()}</p>
        </div>
    </div>
</body>
</html>`;
    
    const htmlFile = path.join(config.outputDir, 'test-summary.html');
    fs.writeFileSync(htmlFile, htmlContent);
    printSuccess(`HTML report generated: ${htmlFile}`);
}

/**
 * Generate Allure report
 */
function generateAllureReport() {
    printStatus('Generating Allure report...');
    
    try {
        // Ensure Allure results directory exists
        ensureDir(config.allureResultsDir);
        
        // Generate Allure report
        execSync(`npx allure generate ${config.allureResultsDir} --clean -o ${config.allureReportDir}`, {
            stdio: 'inherit',
            cwd: path.join(__dirname, '..')
        });
        
        printSuccess(`Allure report generated: ${config.allureReportDir}`);
        
        // Copy Allure report to combined directory
        const allureCombinedDir = path.join(config.outputDir, 'allure-report');
        copyFiles(config.allureReportDir, allureCombinedDir);
        
    } catch (error) {
        printWarning(`Could not generate Allure report: ${error.message}`);
    }
}

/**
 * Main aggregation function
 */
async function main() {
    printStatus('🚀 Starting report aggregation...');
    
    try {
        // Create output directory
        ensureDir(config.outputDir);
        
        // Aggregate test results
        const aggregatedResults = aggregateTestResults();
        
        // Generate HTML report
        generateHTMLReport(aggregatedResults);
        
        // Generate Allure report
        generateAllureReport();
        
        // Print summary
        printSuccess('✅ Report aggregation completed successfully!');
        printStatus('📊 Summary:');
        printStatus(`   Total Tests: ${aggregatedResults.summary.totalTests}`);
        printStatus(`   Passed: ${aggregatedResults.summary.passed}`);
        printStatus(`   Failed: ${aggregatedResults.summary.failed}`);
        printStatus(`   Skipped: ${aggregatedResults.summary.skipped}`);
        printStatus(`   Duration: ${Math.round(aggregatedResults.summary.duration / 1000)}s`);
        
        printStatus('📁 Generated reports:');
        printStatus(`   Combined Results: ${config.outputDir}`);
        printStatus(`   HTML Summary: ${path.join(config.outputDir, 'test-summary.html')}`);
        printStatus(`   Allure Report: ${path.join(config.outputDir, 'allure-report')}`);
        
    } catch (error) {
        printError(`❌ Report aggregation failed: ${error.message}`);
        process.exit(1);
    }
}

// Run if called directly
if (require.main === module) {
    main();
}

module.exports = {
    aggregateTestResults,
    generateHTMLReport,
    generateAllureReport,
    main
};
