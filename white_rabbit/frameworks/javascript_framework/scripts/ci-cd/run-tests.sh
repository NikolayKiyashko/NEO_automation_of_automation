#!/bin/bash

# Ultimate Playwright Framework - Run Tests in CI/CD
# This script runs different types of tests using Docker containers

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Default values
TEST_TYPE="all"
WORKERS=4
HEADLESS=true
BASE_URL="http://test-app:3000"

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --type)
            TEST_TYPE="$2"
            shift 2
            ;;
        --workers)
            WORKERS="$2"
            shift 2
            ;;
        --headed)
            HEADLESS=false
            shift
            ;;
        --base-url)
            BASE_URL="$2"
            shift 2
            ;;
        --help)
            echo "Usage: $0 [OPTIONS]"
            echo "Options:"
            echo "  --type TYPE        Test type: smoke, e2e, performance, visual, api, all (default: all)"
            echo "  --workers NUM      Number of workers (default: 4)"
            echo "  --headed          Run tests in headed mode (default: headless)"
            echo "  --base-url URL    Base URL for tests (default: http://test-app:3000)"
            echo "  --help            Show this help message"
            exit 0
            ;;
        *)
            print_error "Unknown option: $1"
            exit 1
            ;;
    esac
done

print_status "Starting Playwright test execution..."
print_status "Test type: $TEST_TYPE"
print_status "Workers: $WORKERS"
print_status "Headless: $HEADLESS"
print_status "Base URL: $BASE_URL"

# Navigate to the docker directory
cd "$(dirname "$0")/../docker"

# Function to run test container
run_test_container() {
    local test_name=$1
    local test_command=$2
    local container_name="test-runner-$test_name"
    
    print_status "Running $test_name tests..."
    
    # Build and run test container
    docker-compose run --rm \
        -e NODE_ENV=test \
        -e TEST_TYPE=$test_name \
        -e HEADLESS=$HEADLESS \
        -e WORKERS=$WORKERS \
        -e BASE_URL=$BASE_URL \
        --name $container_name \
        test-runner \
        $test_command
    
    if [ $? -eq 0 ]; then
        print_success "$test_name tests completed successfully"
    else
        print_error "$test_name tests failed"
        return 1
    fi
}

# Function to copy test results to Allure
copy_results_to_allure() {
    local test_type=$1
    print_status "Copying $test_type test results to Allure..."
    
    # Create test results directory if it doesn't exist
    docker exec allure-server mkdir -p /app/allure-results/$test_type
    
    # Copy results from test container to Allure server
    if docker cp test-runner-$test_type:/app/reports/allure/. allure-server:/app/allure-results/$test_type/ 2>/dev/null; then
        print_success "Results copied to Allure for $test_type"
    else
        print_warning "Could not copy results for $test_type (container may not exist)"
    fi
}

# Run tests based on type
case $TEST_TYPE in
    "smoke")
        run_test_container "smoke" "npm run test:smoke"
        copy_results_to_allure "smoke"
        ;;
    "e2e")
        run_test_container "e2e" "npm run test:e2e"
        copy_results_to_allure "e2e"
        ;;
    "performance")
        run_test_container "performance" "npm run test:performance"
        copy_results_to_allure "performance"
        ;;
    "visual")
        run_test_container "visual" "npm run test:visual"
        copy_results_to_allure "visual"
        ;;
    "api")
        run_test_container "api" "npm run test:api"
        copy_results_to_allure "api"
        ;;
    "all")
        print_status "Running all test types..."
        
        # Run smoke tests
        run_test_container "smoke" "npm run test:smoke"
        copy_results_to_allure "smoke"
        
        # Run E2E tests
        run_test_container "e2e" "npm run test:e2e"
        copy_results_to_allure "e2e"
        
        # Run performance tests
        run_test_container "performance" "npm run test:performance"
        copy_results_to_allure "performance"
        
        # Run visual tests
        run_test_container "visual" "npm run test:visual"
        copy_results_to_allure "visual"
        
        # Run API tests
        run_test_container "api" "npm run test:api"
        copy_results_to_allure "api"
        
        print_success "All test types completed!"
        ;;
    *)
        print_error "Unknown test type: $TEST_TYPE"
        print_status "Available types: smoke, e2e, performance, visual, api, all"
        exit 1
        ;;
esac

# Generate Allure report
print_status "Generating Allure report..."
if curl -X POST http://localhost:5050/generate-report > /dev/null 2>&1; then
    print_success "Allure report generated successfully"
    print_status "View reports at: http://localhost:5050"
else
    print_warning "Could not generate Allure report"
fi

print_success "Test execution completed!"
print_status "Test results available at:"
echo "  📊 Allure Reports: http://localhost:5050"
echo "  📈 Prometheus: http://localhost:9090"
echo "  📊 Grafana: http://localhost:3001"
