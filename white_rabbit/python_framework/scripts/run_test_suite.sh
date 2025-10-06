#!/bin/bash

# Ultimate Test Framework - Test Suite Runner
# Executes all test types in the correct sequence with proper dependencies

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Configuration
DOCKER_COMPOSE_FILE="docker/docker-compose.yml"
TEST_SEQUENCE=(
    "unit-test-runner"
    "integration-test-runner"
    "performance-test-runner"
    "security-test-runner"
    "visual-test-runner"
    "accessibility-test-runner"
    "ai-generated-test-runner"
    "data-validation-test-runner"
    "cross-browser-test-runner"
    "responsive-test-runner"
    "usability-test-runner"
    "compatibility-test-runner"
    "smoke-test-runner"
    "regression-test-runner"
    "e2e-test-runner"
)

# Function to print colored output
print_step() {
    echo -e "${BLUE}🚀 $1${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_info() {
    echo -e "${CYAN}ℹ️  $1${NC}"
}

# Function to check if Docker is running
check_docker() {
    if ! docker info > /dev/null 2>&1; then
        print_error "Docker is not running. Please start Docker first."
        exit 1
    fi
}

# Function to start infrastructure services
start_infrastructure() {
    print_step "Starting infrastructure services..."
    
    # Start core services first
    docker-compose -f $DOCKER_COMPOSE_FILE up -d \
        selenium-hub \
        chrome-node \
        firefox-node \
        test-database \
        redis \
        test-api \
        mock-server
    
    # Wait for services to be healthy
    print_info "Waiting for services to be healthy..."
    sleep 30
    
    # Check if services are ready
    print_info "Checking service health..."
    
    # Check Selenium Hub
    if ! curl -f http://localhost:4444/wd/hub/status > /dev/null 2>&1; then
        print_warning "Selenium Hub is not ready, waiting..."
        sleep 10
    fi
    
    # Check Test API
    if ! curl -f http://localhost:8000/health > /dev/null 2>&1; then
        print_warning "Test API is not ready, waiting..."
        sleep 10
    fi
    
    print_success "Infrastructure services started successfully"
}

# Function to run a single test type
run_test_type() {
    local test_runner=$1
    local test_type=$(echo $test_runner | sed 's/-test-runner//')
    
    print_step "Running $test_type tests..."
    
    # Start the specific test runner
    if docker-compose -f $DOCKER_COMPOSE_FILE up --build $test_runner; then
        print_success "$test_type tests completed successfully"
        return 0
    else
        print_error "$test_type tests failed"
        return 1
    fi
}

# Function to run all tests in sequence
run_test_suite() {
    print_step "Starting comprehensive test suite execution..."
    
    local failed_tests=()
    local passed_tests=()
    
    for test_runner in "${TEST_SEQUENCE[@]}"; do
        local test_type=$(echo $test_runner | sed 's/-test-runner//')
        
        print_info "Executing $test_type tests..."
        
        if run_test_type $test_runner; then
            passed_tests+=($test_type)
        else
            failed_tests+=($test_type)
            
            # Ask user if they want to continue
            echo -e "${YELLOW}Test type '$test_type' failed. Continue with remaining tests? (y/n):${NC}"
            read -r response
            if [[ ! "$response" =~ ^[Yy]$ ]]; then
                print_error "Test suite execution stopped by user"
                break
            fi
        fi
        
        # Small delay between test types
        sleep 5
    done
    
    # Generate summary report
    print_test_summary "$passed_tests" "$failed_tests"
}

# Function to print test summary
print_test_summary() {
    local passed_tests=("$@")
    local failed_tests=("${@:$((${#passed_tests[@]}+1))}")
    
    echo -e "\n${PURPLE}📊 TEST SUITE EXECUTION SUMMARY${NC}"
    echo -e "${PURPLE}================================${NC}"
    
    if [ ${#passed_tests[@]} -gt 0 ]; then
        echo -e "\n${GREEN}✅ PASSED TESTS (${#passed_tests[@]}):${NC}"
        for test in "${passed_tests[@]}"; do
            echo -e "  ${GREEN}✓${NC} $test"
        done
    fi
    
    if [ ${#failed_tests[@]} -gt 0 ]; then
        echo -e "\n${RED}❌ FAILED TESTS (${#failed_tests[@]}):${NC}"
        for test in "${failed_tests[@]}"; do
            echo -e "  ${RED}✗${NC} $test"
        done
    fi
    
    echo -e "\n${CYAN}📈 Total Test Types: $(( ${#passed_tests[@]} + ${#failed_tests[@]} ))${NC}"
    echo -e "${GREEN}📈 Passed: ${#passed_tests[@]}${NC}"
    echo -e "${RED}📈 Failed: ${#failed_tests[@]}${NC}"
    
    if [ ${#failed_tests[@]} -eq 0 ]; then
        echo -e "\n${GREEN}🎉 All tests passed successfully!${NC}"
    else
        echo -e "\n${YELLOW}⚠️  Some tests failed. Check the logs for details.${NC}"
    fi
}

# Function to start report aggregation
start_report_aggregation() {
    print_step "Starting report aggregation..."
    
    # Start Allure server
    docker-compose -f $DOCKER_COMPOSE_FILE up -d allure-server
    
    # Run report aggregator
    docker-compose -f $DOCKER_COMPOSE_FILE up report-aggregator
    
    print_success "Report aggregation completed"
    print_info "Allure reports available at: http://localhost:5050"
}

# Function to cleanup
cleanup() {
    print_step "Cleaning up test environment..."
    
    # Stop all services
    docker-compose -f $DOCKER_COMPOSE_FILE down
    
    # Remove unused images (optional)
    if [ "$1" = "--clean" ]; then
        print_info "Removing unused Docker images..."
        docker image prune -f
    fi
    
    print_success "Cleanup completed"
}

# Function to show help
show_help() {
    echo -e "${CYAN}Ultimate Test Framework - Test Suite Runner${NC}"
    echo -e "${CYAN}==========================================${NC}"
    echo ""
    echo "Usage: $0 [OPTIONS]"
    echo ""
    echo "Options:"
    echo "  --help, -h          Show this help message"
    echo "  --infrastructure    Start only infrastructure services"
    echo "  --test-type TYPE    Run specific test type only"
    echo "  --parallel          Run tests in parallel (experimental)"
    echo "  --clean             Clean up Docker images after execution"
    echo "  --no-aggregation    Skip report aggregation"
    echo ""
    echo "Available test types:"
    for test_runner in "${TEST_SEQUENCE[@]}"; do
        local test_type=$(echo $test_runner | sed 's/-test-runner//')
        echo "  - $test_type"
    done
    echo ""
    echo "Examples:"
    echo "  $0                          # Run full test suite"
    echo "  $0 --test-type unit         # Run only unit tests"
    echo "  $0 --infrastructure         # Start infrastructure only"
    echo "  $0 --clean                  # Run tests and clean up"
}

# Function to run specific test type
run_specific_test() {
    local test_type=$1
    local test_runner="${test_type}-test-runner"
    
    # Check if test type exists
    if [[ ! " ${TEST_SEQUENCE[@]} " =~ " ${test_runner} " ]]; then
        print_error "Unknown test type: $test_type"
        echo "Available test types:"
        for test_runner in "${TEST_SEQUENCE[@]}"; do
            local type=$(echo $test_runner | sed 's/-test-runner//')
            echo "  - $type"
        done
        exit 1
    fi
    
    print_step "Running specific test type: $test_type"
    
    # Start infrastructure if needed
    start_infrastructure
    
    # Run the specific test
    run_test_type $test_runner
    
    # Start report aggregation
    start_report_aggregation
}

# Function to run tests in parallel (experimental)
run_parallel_tests() {
    print_step "Running tests in parallel (experimental)..."
    print_warning "Parallel execution may cause resource conflicts"
    
    # Start infrastructure
    start_infrastructure
    
    # Start all test runners in parallel
    local pids=()
    for test_runner in "${TEST_SEQUENCE[@]}"; do
        local test_type=$(echo $test_runner | sed 's/-test-runner//')
        print_info "Starting $test_type tests in background..."
        
        docker-compose -f $DOCKER_COMPOSE_FILE up --build $test_runner &
        pids+=($!)
    done
    
    # Wait for all tests to complete
    print_info "Waiting for all tests to complete..."
    for pid in "${pids[@]}"; do
        wait $pid
    done
    
    # Start report aggregation
    start_report_aggregation
}

# Main execution
main() {
    # Parse command line arguments
    case "${1:-}" in
        --help|-h)
            show_help
            exit 0
            ;;
        --infrastructure)
            check_docker
            start_infrastructure
            exit 0
            ;;
        --test-type)
            if [ -z "${2:-}" ]; then
                print_error "Test type not specified"
                show_help
                exit 1
            fi
            check_docker
            run_specific_test "$2"
            ;;
        --parallel)
            check_docker
            run_parallel_tests
            ;;
        --clean)
            check_docker
            run_test_suite
            start_report_aggregation
            cleanup --clean
            ;;
        --no-aggregation)
            check_docker
            run_test_suite
            ;;
        "")
            check_docker
            run_test_suite
            start_report_aggregation
            ;;
        *)
            print_error "Unknown option: $1"
            show_help
            exit 1
            ;;
    esac
}

# Run main function
main "$@"
