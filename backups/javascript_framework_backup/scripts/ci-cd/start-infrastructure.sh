#!/bin/bash

# Ultimate Playwright Framework - Start CI/CD Infrastructure
# This script starts the persistent infrastructure services for CI/CD

set -e

echo "🚀 Starting Playwright CI/CD Infrastructure..."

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

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    print_error "Docker is not running. Please start Docker and try again."
    exit 1
fi

# Check if docker-compose is available
if ! command -v docker-compose &> /dev/null; then
    print_error "docker-compose is not installed. Please install docker-compose and try again."
    exit 1
fi

# Navigate to the docker directory
cd "$(dirname "$0")/../docker"

print_status "Starting persistent infrastructure services..."

# Start persistent infrastructure
docker-compose -f docker-compose.ci.yml up -d

print_status "Waiting for services to be ready..."

# Wait for services to be ready
sleep 10

# Check service health
print_status "Checking service health..."

# Check test application
if curl -f http://localhost:3000 > /dev/null 2>&1; then
    print_success "Test application is running on http://localhost:3000"
else
    print_warning "Test application is not responding"
fi

# Check API mock server
if curl -f http://localhost:8080 > /dev/null 2>&1; then
    print_success "API mock server is running on http://localhost:8080"
else
    print_warning "API mock server is not responding"
fi

# Check PostgreSQL
if docker exec test-postgres pg_isready -U test_user > /dev/null 2>&1; then
    print_success "PostgreSQL is running on localhost:5432"
else
    print_warning "PostgreSQL is not responding"
fi

# Check Redis
if docker exec test-redis redis-cli ping > /dev/null 2>&1; then
    print_success "Redis is running on localhost:6379"
else
    print_warning "Redis is not responding"
fi

# Check Allure server
if curl -f http://localhost:5050 > /dev/null 2>&1; then
    print_success "Allure server is running on http://localhost:5050"
else
    print_warning "Allure server is not responding"
fi

# Check Prometheus
if curl -f http://localhost:9090 > /dev/null 2>&1; then
    print_success "Prometheus is running on http://localhost:9090"
else
    print_warning "Prometheus is not responding"
fi

# Check Grafana
if curl -f http://localhost:3001 > /dev/null 2>&1; then
    print_success "Grafana is running on http://localhost:3001"
else
    print_warning "Grafana is not responding"
fi

print_success "Infrastructure services started successfully!"
print_status "Services available:"
echo "  📊 Allure Reports: http://localhost:5050"
echo "  📈 Prometheus: http://localhost:9090"
echo "  📊 Grafana: http://localhost:3001"
echo "  🌐 Test App: http://localhost:3000"
echo "  🔌 API Mock: http://localhost:8080"
echo "  🐘 PostgreSQL: localhost:5432"
echo "  🔴 Redis: localhost:6379"

print_status "Infrastructure is ready for test execution!"
print_warning "Note: These services will continue running until manually stopped."
print_status "To stop services, run: docker-compose -f docker-compose.ci.yml down"
