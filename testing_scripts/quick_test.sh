#!/bin/bash

# NEO Framework v2.0 - Quick Smoke Test
# Purpose: Rapid verification of core functionality (30 minutes)

echo "🚀 NEO Framework v2.0 - Quick Smoke Test"
echo "========================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Test results tracking
TOTAL_TESTS=0
PASSED_TESTS=0
FAILED_TESTS=0

# Function to log test results
log_test() {
    local test_name="$1"
    local result="$2"
    local details="$3"
    
    TOTAL_TESTS=$((TOTAL_TESTS + 1))
    
    if [ "$result" = "PASS" ]; then
        echo -e "✅ ${GREEN}PASS${NC} - $test_name"
        PASSED_TESTS=$((PASSED_TESTS + 1))
    else
        echo -e "❌ ${RED}FAIL${NC} - $test_name"
        if [ ! -z "$details" ]; then
            echo -e "   ${YELLOW}Details: $details${NC}"
        fi
        FAILED_TESTS=$((FAILED_TESTS + 1))
    fi
}

# Function to test HTTP endpoint
test_endpoint() {
    local name="$1"
    local url="$2"
    local timeout="${3:-5}"
    
    if curl -s -f --max-time "$timeout" "$url" > /dev/null 2>&1; then
        log_test "$name" "PASS"
        return 0
    else
        log_test "$name" "FAIL" "HTTP request failed or timeout"
        return 1
    fi
}

# Function to test JSON API endpoint
test_json_api() {
    local name="$1"
    local url="$2"
    local method="${3:-GET}"
    local data="$4"
    local timeout="${5:-10}"
    
    local response
    if [ "$method" = "POST" ] && [ ! -z "$data" ]; then
        response=$(curl -s --max-time "$timeout" -X POST \
            -H "Content-Type: application/json" \
            -d "$data" "$url" 2>/dev/null)
    else
        response=$(curl -s --max-time "$timeout" "$url" 2>/dev/null)
    fi
    
    if [ $? -eq 0 ] && echo "$response" | python3 -m json.tool > /dev/null 2>&1; then
        log_test "$name" "PASS"
        return 0
    else
        log_test "$name" "FAIL" "Invalid JSON response or request failed"
        return 1
    fi
}

echo -e "\n${BLUE}Phase 1: Environment Check${NC}"
echo "=========================="

# Check if Python is available
if command -v python3 &> /dev/null; then
    log_test "Python 3 availability" "PASS"
else
    log_test "Python 3 availability" "FAIL" "Python 3 not found"
fi

# Check if Docker is available
if command -v docker &> /dev/null; then
    log_test "Docker availability" "PASS"
else
    log_test "Docker availability" "FAIL" "Docker not found"
fi

# Check if curl is available
if command -v curl &> /dev/null; then
    log_test "Curl availability" "PASS"
else
    log_test "Curl availability" "FAIL" "Curl not found"
fi

# Check if main orchestrator exists
if [ -f "neo_framework_orchestrator.py" ]; then
    log_test "Framework orchestrator exists" "PASS"
else
    log_test "Framework orchestrator exists" "FAIL" "neo_framework_orchestrator.py not found"
fi

echo -e "\n${BLUE}Phase 2: Service Health Check${NC}"
echo "=============================="

# Define services
declare -A services=(
    ["NEO-Core"]="http://localhost:8000/health"
    ["NEO-Parser"]="http://localhost:8001/health"
    ["NEO-Generator"]="http://localhost:8002/health"
    ["NEO-Runner"]="http://localhost:8003/health"
    ["NEO-CI"]="http://localhost:8004/health"
)

# Test each service health endpoint
for service_name in "${!services[@]}"; do
    test_endpoint "$service_name Health" "${services[$service_name]}"
done

echo -e "\n${BLUE}Phase 3: Basic API Functionality${NC}"
echo "================================"

# Test NEO-Core AI analysis
test_json_api "NEO-Core AI Analysis" \
    "http://localhost:8000/analyze-project" \
    "POST" \
    '{"project_type": "web", "description": "Quick test project"}'

# Test NEO-Parser web parsing
test_json_api "NEO-Parser Web Parsing" \
    "http://localhost:8001/parse-web" \
    "POST" \
    '{"url": "https://httpbin.org/get", "parse_level": "basic"}'

# Test NEO-Generator test generation
test_json_api "NEO-Generator Test Generation" \
    "http://localhost:8002/generate-tests" \
    "POST" \
    '{"framework": "pytest", "project_data": {"name": "test"}, "test_plan": {"scenarios": ["basic"]}}'

# Test NEO-Runner (simple endpoint)
test_endpoint "NEO-Runner Status" "http://localhost:8003/"

# Test NEO-CI (simple endpoint) 
test_endpoint "NEO-CI Status" "http://localhost:8004/"

echo -e "\n${BLUE}Phase 4: Dashboard Access${NC}"
echo "========================"

# Test Performance Dashboard
test_endpoint "Performance Dashboard" "http://localhost:5000"

# Test Grafana (if available)
test_endpoint "Grafana Dashboard" "http://localhost:3000"

# Test Prometheus (if available)
test_endpoint "Prometheus Metrics" "http://localhost:9090"

echo -e "\n${BLUE}Phase 5: Framework Orchestrator${NC}"
echo "==============================="

# Test orchestrator health command
if python3 neo_framework_orchestrator.py health > /dev/null 2>&1; then
    log_test "Framework Orchestrator Health Command" "PASS"
else
    log_test "Framework Orchestrator Health Command" "FAIL" "Command execution failed"
fi

echo -e "\n${BLUE}Phase 6: File System Check${NC}"
echo "=========================="

# Check important directories and files
declare -a important_paths=(
    "neo-core"
    "neo-parser"
    "neo-generator"
    "neo-runner" 
    "neo-ci"
    "docker-compose.yml"
    "docker-compose.prod.yml"
    "framework_tests"
    "performance_optimization"
)

for path in "${important_paths[@]}"; do
    if [ -e "$path" ]; then
        log_test "Path exists: $path" "PASS"
    else
        log_test "Path exists: $path" "FAIL" "Path not found"
    fi
done

echo -e "\n${BLUE}Test Summary${NC}"
echo "============"

# Calculate success rate
if [ $TOTAL_TESTS -gt 0 ]; then
    SUCCESS_RATE=$((PASSED_TESTS * 100 / TOTAL_TESTS))
else
    SUCCESS_RATE=0
fi

echo -e "Total Tests: $TOTAL_TESTS"
echo -e "Passed: ${GREEN}$PASSED_TESTS${NC}"
echo -e "Failed: ${RED}$FAILED_TESTS${NC}"
echo -e "Success Rate: ${GREEN}$SUCCESS_RATE%${NC}"

# Determine overall result
if [ $SUCCESS_RATE -ge 90 ]; then
    echo -e "\n🎉 ${GREEN}QUICK TEST PASSED${NC} - Framework is ready for use!"
    exit 0
elif [ $SUCCESS_RATE -ge 70 ]; then
    echo -e "\n⚠️  ${YELLOW}QUICK TEST PARTIAL${NC} - Some issues detected, but core functionality works"
    exit 1
else
    echo -e "\n❌ ${RED}QUICK TEST FAILED${NC} - Significant issues detected, framework needs attention"
    exit 2
fi
