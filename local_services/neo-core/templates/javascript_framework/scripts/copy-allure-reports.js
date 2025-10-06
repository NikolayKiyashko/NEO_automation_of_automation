#!/usr/bin/env node
/**
 * Copy Allure reports to Allure server
 * This script ensures that test reports are properly copied to the Allure server
 */

const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

function copyAllureReports() {
    console.log('📊 Copying Allure reports to server...');

    const allureDir = path.join(__dirname, '../../reports/allure');

    // Check if allure directory exists
    if (!fs.existsSync(allureDir)) {
        console.log('❌ No Allure reports directory found');
        return false;
    }

    // Check if there are any report files
    const files = fs.readdirSync(allureDir);
    if (files.length === 0) {
        console.log('❌ No Allure report files found');
        return false;
    }

    console.log(`📁 Found ${files.length} report files`);

    try {
        // Copy reports to Allure server
        execSync(`docker cp ${allureDir}/. allure-server:/app/allure-results/`, {
            stdio: 'inherit',
            cwd: path.join(__dirname, '../..')
        });

        console.log('✅ Reports copied to Allure server successfully!');
        console.log('🌐 View reports at: http://localhost:5050');

        return true;
    } catch (error) {
        console.error('❌ Failed to copy reports to Allure server:', error.message);
        console.log('💡 Make sure Allure server is running: docker-compose -f docker/docker-compose.ci.yml up -d');
        return false;
    }
}

function waitForAllureProcessing() {
    console.log('⏳ Waiting for Allure to process reports...');

    // Wait for Allure to process the new results
    setTimeout(() => {
        console.log('✅ Allure processing completed');
        console.log('🔗 Reports should now be visible at: http://localhost:5050');
    }, 5000);
}

// Main execution
if (require.main === module) {
    const success = copyAllureReports();

    if (success) {
        waitForAllureProcessing();
    } else {
        process.exit(1);
    }
}

module.exports = { copyAllureReports };
