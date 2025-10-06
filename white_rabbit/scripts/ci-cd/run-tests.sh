#!/bin/bash
# NEO Framework CI/CD Test Runner
# Executes tests in Docker containers with automatic cleanup

set -e

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
TEST_TYPE="${TEST_TYPE:-smoke}"
BROWSER="${BROWSER:-chrome}"
HEADLESS="${HEADLESS:-true}"
PARALLEL_WORKERS="${PARALLEL_WORKERS:-4}"
ALLURE_RESULTS_DIR="${ALLURE_RESULTS_DIR:-/app/reports/allure}"
TIMEOUT="${TIMEOUT:-1800}"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logging functions
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Cleanup function
cleanup() {
    log_info "Cleaning up test containers..."
    
    # Stop and remove test containers
    docker-compose -f "$PROJECT_ROOT/docker/docker-compose.ci.yml" stop test-runner 2>/dev/null || true
    docker-compose -f "$PROJECT_ROOT/docker/docker-compose.ci.yml" rm -f test-runner 2>/dev/null || true
    
    # Clean up dangling containers
    docker container prune -f >/dev/null 2>&1 || true
    
    log_success "Cleanup completed"
}

# Set up trap for cleanup
trap cleanup EXIT INT TERM

# Check if infrastructure is running
check_infrastructure() {
    log_info "Checking infrastructure health..."
    
    # Check Selenium Hub
    if ! curl -s -f http://localhost:4444/wd/hub/status >/dev/null 2>&1; then
        log_error "Selenium Hub is not running. Please start infrastructure first:"
        log_error "docker-compose -f docker/docker-compose.ci.yml up -d"
        exit 1
    fi
    
    # Check Allure Server
    if ! curl -s -f http://localhost:5050 >/dev/null 2>&1; then
        log_error "Allure Server is not running. Please start infrastructure first:"
        log_error "docker-compose -f docker/docker-compose.ci.yml up -d"
        exit 1
    fi
    
    log_success "Infrastructure is healthy"
}

# Wait for infrastructure to be ready
wait_for_infrastructure() {
    log_info "Waiting for infrastructure to be ready..."
    
    local max_attempts=30
    local attempt=1
    
    while [ $attempt -le $max_attempts ]; do
        if curl -s -f http://localhost:4444/wd/hub/status >/dev/null 2>&1 && \
           curl -s -f http://localhost:5050 >/dev/null 2>&1; then
            log_success "Infrastructure is ready"
            return 0
        fi
        
        log_info "Attempt $attempt/$max_attempts - waiting for infrastructure..."
        sleep 10
        ((attempt++))
    done
    
    log_error "Infrastructure failed to become ready within expected time"
    exit 1
}

# Run tests
run_tests() {
    log_info "Starting test execution..."
    log_info "Test Type: $TEST_TYPE"
    log_info "Browser: $BROWSER"
    log_info "Headless: $HEADLESS"
    log_info "Parallel Workers: $PARALLEL_WORKERS"
    log_info "Timeout: ${TIMEOUT}s"
    
    # Create test runner container
    docker-compose -f "$PROJECT_ROOT/docker/docker-compose.ci.yml" run --rm \
        -e TEST_TYPE="$TEST_TYPE" \
        -e BROWSER="$BROWSER" \
        -e HEADLESS="$HEADLESS" \
        -e PARALLEL_WORKERS="$PARALLEL_WORKERS" \
        -e GRID_URL="http://selenium-hub:4444/wd/hub" \
        -e ALLURE_RESULTS_DIR="$ALLURE_RESULTS_DIR" \
        -e PYTHONPATH="/app" \
        -v "$PROJECT_ROOT:/app" \
        --network neo-ci-network \
        --name "neo-test-runner-$(date +%s)" \
        test-runner \
        timeout "$TIMEOUT" python -m pytest \
            "src/tests/$TEST_TYPE/" \
            "--alluredir=$ALLURE_RESULTS_DIR/$TEST_TYPE" \
            "-v" \
            "--tb=short" \
            "--maxfail=5" \
            "-n $PARALLEL_WORKERS" \
            "--dist=worksteal" \
            "--strict-markers" \
            "--disable-warnings"
    
    local test_exit_code=$?
    
    if [ $test_exit_code -eq 0 ]; then
        log_success "Tests completed successfully"
    else
        log_warning "Tests completed with exit code: $test_exit_code"
    fi
    
    return $test_exit_code
}

# Generate Allure report
generate_report() {
    log_info "Generating Allure report..."
    
    # Wait a moment for results to be written
    sleep 5
    
    # Generate report using Allure Server API
    local report_id
    report_id=$(curl -s -X POST \
        -H "Content-Type: application/json" \
        -d "{\"results_directory\": \"$TEST_TYPE\"}" \
        http://localhost:5050/generate-report | \
        jq -r '.data.uuid' 2>/dev/null || echo "unknown")
    
    if [ "$report_id" != "unknown" ] && [ "$report_id" != "null" ]; then
        log_success "Report generated with ID: $report_id"
        log_info "View report at: http://localhost:5050/latest-report"
    else
        log_warning "Could not generate report automatically"
        log_info "Check results at: http://localhost:5050"
    fi
}

# Main execution
main() {
    log_info "NEO Framework CI/CD Test Runner"
    log_info "=================================="
    
    # Parse command line arguments
    while [[ $# -gt 0 ]]; do
        case $1 in
            -t|--test-type)
                TEST_TYPE="$2"
                shift 2
                ;;
            -b|--browser)
                BROWSER="$2"
                shift 2
                ;;
            -w|--workers)
                PARALLEL_WORKERS="$2"
                shift 2
                ;;
            --timeout)
                TIMEOUT="$2"
                shift 2
                ;;
            --headless)
                HEADLESS="true"
                shift
                ;;
            --no-headless)
                HEADLESS="false"
                shift
                ;;
            -h|--help)
                echo "Usage: $0 [OPTIONS]"
                echo ""
                echo "Options:"
                echo "  -t, --test-type TYPE     Test type (smoke, e2e, integration, etc.)"
                echo "  -b, --browser BROWSER    Browser (chrome, firefox)"
                echo "  -w, --workers NUM        Number of parallel workers"
                echo "  --timeout SECONDS        Test timeout in seconds"
                echo "  --headless               Run in headless mode"
                echo "  --no-headless            Run with GUI"
                echo "  -h, --help               Show this help"
                exit 0
                ;;
            *)
                log_error "Unknown option: $1"
                exit 1
                ;;
        esac
    done
    
    # Validate test type
    case "$TEST_TYPE" in
        smoke|e2e|integration|unit|performance|security|visual|accessibility|data_validation|ai_generated)
            ;;
        *)
            log_error "Invalid test type: $TEST_TYPE"
            log_error "Valid types: smoke, e2e, integration, unit, performance, security, visual, accessibility, data_validation, ai_generated"
            exit 1
            ;;
    esac
    
    # Check if test directory exists
    if [ ! -d "$PROJECT_ROOT/src/tests/$TEST_TYPE" ]; then
        log_error "Test directory not found: $PROJECT_ROOT/src/tests/$TEST_TYPE"
        exit 1
    fi
    
    # Check infrastructure
    check_infrastructure
    
    # Wait for infrastructure to be ready
    wait_for_infrastructure
    
    # Run tests
    run_tests
    local test_result=$?
    
    # Generate report
    generate_report
    
    # Exit with test result
    exit $test_result
}

# Run main function
main "$@"
