#!/bin/bash
# NEO Framework Infrastructure Startup Script
# Starts persistent services for CI/CD testing

set -e

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
COMPOSE_FILE="$PROJECT_ROOT/docker/docker-compose.ci.yml"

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

# Check if Docker is running
check_docker() {
    if ! docker info >/dev/null 2>&1; then
        log_error "Docker is not running. Please start Docker first."
        exit 1
    fi
    log_success "Docker is running"
}

# Check if docker-compose is available
check_docker_compose() {
    if ! command -v docker-compose >/dev/null 2>&1; then
        log_error "docker-compose is not installed. Please install docker-compose first."
        exit 1
    fi
    log_success "docker-compose is available"
}

# Start infrastructure services
start_infrastructure() {
    log_info "Starting NEO Framework infrastructure..."
    
    # Start persistent services
    docker-compose -f "$COMPOSE_FILE" up -d \
        selenium-hub \
        chrome-node-1 \
        chrome-node-2 \
        firefox-node-1 \
        allure-server \
        redis \
        test-database \
        prometheus \
        grafana
    
    log_success "Infrastructure services started"
}

# Wait for services to be ready
wait_for_services() {
    log_info "Waiting for services to be ready..."
    
    local max_attempts=60
    local attempt=1
    
    # Wait for Selenium Hub
    log_info "Waiting for Selenium Hub..."
    while [ $attempt -le $max_attempts ]; do
        if curl -s -f http://localhost:4444/wd/hub/status >/dev/null 2>&1; then
            log_success "Selenium Hub is ready"
            break
        fi
        
        if [ $attempt -eq $max_attempts ]; then
            log_error "Selenium Hub failed to start within expected time"
            return 1
        fi
        
        log_info "Attempt $attempt/$max_attempts - waiting for Selenium Hub..."
        sleep 5
        ((attempt++))
    done
    
    # Wait for Allure Server
    log_info "Waiting for Allure Server..."
    attempt=1
    while [ $attempt -le $max_attempts ]; do
        if curl -s -f http://localhost:5050 >/dev/null 2>&1; then
            log_success "Allure Server is ready"
            break
        fi
        
        if [ $attempt -eq $max_attempts ]; then
            log_error "Allure Server failed to start within expected time"
            return 1
        fi
        
        log_info "Attempt $attempt/$max_attempts - waiting for Allure Server..."
        sleep 5
        ((attempt++))
    done
    
    # Wait for Redis
    log_info "Waiting for Redis..."
    attempt=1
    while [ $attempt -le $max_attempts ]; do
        if docker exec neo-redis redis-cli ping >/dev/null 2>&1; then
            log_success "Redis is ready"
            break
        fi
        
        if [ $attempt -eq $max_attempts ]; then
            log_error "Redis failed to start within expected time"
            return 1
        fi
        
        log_info "Attempt $attempt/$max_attempts - waiting for Redis..."
        sleep 5
        ((attempt++))
    done
    
    # Wait for PostgreSQL
    log_info "Waiting for PostgreSQL..."
    attempt=1
    while [ $attempt -le $max_attempts ]; do
        if docker exec neo-test-db pg_isready -U test_user -d test_db >/dev/null 2>&1; then
            log_success "PostgreSQL is ready"
            break
        fi
        
        if [ $attempt -eq $max_attempts ]; then
            log_error "PostgreSQL failed to start within expected time"
            return 1
        fi
        
        log_info "Attempt $attempt/$max_attempts - waiting for PostgreSQL..."
        sleep 5
        ((attempt++))
    done
    
    # Wait for Prometheus
    log_info "Waiting for Prometheus..."
    attempt=1
    while [ $attempt -le $max_attempts ]; do
        if curl -s -f http://localhost:9090/-/healthy >/dev/null 2>&1; then
            log_success "Prometheus is ready"
            break
        fi
        
        if [ $attempt -eq $max_attempts ]; then
            log_warning "Prometheus failed to start within expected time"
            break
        fi
        
        log_info "Attempt $attempt/$max_attempts - waiting for Prometheus..."
        sleep 5
        ((attempt++))
    done
    
    # Wait for Grafana
    log_info "Waiting for Grafana..."
    attempt=1
    while [ $attempt -le $max_attempts ]; do
        if curl -s -f http://localhost:3000/api/health >/dev/null 2>&1; then
            log_success "Grafana is ready"
            break
        fi
        
        if [ $attempt -eq $max_attempts ]; then
            log_warning "Grafana failed to start within expected time"
            break
        fi
        
        log_info "Attempt $attempt/$max_attempts - waiting for Grafana..."
        sleep 5
        ((attempt++))
    done
}

# Show service status
show_status() {
    log_info "Infrastructure Status:"
    echo ""
    
    # Docker Compose status
    docker-compose -f "$COMPOSE_FILE" ps
    echo ""
    
    # Selenium Grid status
    log_info "Selenium Grid Status:"
    if curl -s -f http://localhost:4444/wd/hub/status >/dev/null 2>&1; then
        curl -s http://localhost:4444/wd/hub/status | jq '.' 2>/dev/null || echo "Selenium Hub is running but jq is not available"
    else
        log_error "Selenium Hub is not responding"
    fi
    echo ""
    
    # Allure Server status
    log_info "Allure Server Status:"
    if curl -s -f http://localhost:5050 >/dev/null 2>&1; then
        echo "Allure Server is running at http://localhost:5050"
    else
        log_error "Allure Server is not responding"
    fi
    echo ""
    
    # Service URLs
    log_info "Service URLs:"
    echo "  - Selenium Hub: http://localhost:4444"
    echo "  - Allure Server: http://localhost:5050"
    echo "  - Prometheus: http://localhost:9090"
    echo "  - Grafana: http://localhost:3000 (admin/admin)"
    echo "  - Redis: localhost:6379"
    echo "  - PostgreSQL: localhost:5432 (test_user/test_password)"
    echo ""
}

# Main execution
main() {
    log_info "NEO Framework Infrastructure Startup"
    log_info "===================================="
    
    # Parse command line arguments
    while [[ $# -gt 0 ]]; do
        case $1 in
            --stop)
                log_info "Stopping infrastructure..."
                docker-compose -f "$COMPOSE_FILE" down
                log_success "Infrastructure stopped"
                exit 0
                ;;
            --restart)
                log_info "Restarting infrastructure..."
                docker-compose -f "$COMPOSE_FILE" down
                sleep 5
                start_infrastructure
                wait_for_services
                show_status
                exit 0
                ;;
            --status)
                show_status
                exit 0
                ;;
            -h|--help)
                echo "Usage: $0 [OPTIONS]"
                echo ""
                echo "Options:"
                echo "  --stop       Stop infrastructure services"
                echo "  --restart    Restart infrastructure services"
                echo "  --status     Show infrastructure status"
                echo "  -h, --help   Show this help"
                exit 0
                ;;
            *)
                log_error "Unknown option: $1"
                exit 1
                ;;
        esac
    done
    
    # Check prerequisites
    check_docker
    check_docker_compose
    
    # Start infrastructure
    start_infrastructure
    
    # Wait for services
    wait_for_services
    
    # Show status
    show_status
    
    log_success "NEO Framework infrastructure is ready!"
    log_info "You can now run tests using: ./scripts/ci-cd/run-tests.sh"
}

# Run main function
main "$@"
