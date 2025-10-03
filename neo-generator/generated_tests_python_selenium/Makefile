# Makefile for Python+Selenium Test Framework
# Comprehensive automation for testing, building, and deployment

# =============================================================================
# VARIABLES
# =============================================================================

# Project information
PROJECT_NAME = python-selenium-tests
VERSION = 1.0.0
DOCKER_REGISTRY = localhost:5000

# Directories
SRC_DIR = e2e_tests
REPORTS_DIR = reports
SCREENSHOTS_DIR = screenshots
LOGS_DIR = logs
VIDEOS_DIR = videos
ALLURE_RESULTS_DIR = allure-results
ALLURE_REPORTS_DIR = allure-reports

# Docker images
CHROME_IMAGE = $(PROJECT_NAME):chrome
FIREFOX_IMAGE = $(PROJECT_NAME):firefox
EDGE_IMAGE = $(PROJECT_NAME):edge
MULTI_BROWSER_IMAGE = $(PROJECT_NAME):multi
DEV_IMAGE = $(PROJECT_NAME):dev
CI_IMAGE = $(PROJECT_NAME):ci
PERFORMANCE_IMAGE = $(PROJECT_NAME):perf
SECURITY_IMAGE = $(PROJECT_NAME):sec

# Test parameters
TEST_BROWSER = chrome
TEST_HEADLESS = true
TEST_WINDOW_SIZE = 1920,1080
TEST_BASE_URL = http://localhost:3000
TEST_PARALLEL = false
TEST_MAX_WORKERS = 4
TEST_RETRY_COUNT = 2
TEST_DEBUG = false

# Colors for output
RED = \033[0;31m
GREEN = \033[0;32m
YELLOW = \033[1;33m
BLUE = \033[0;34m
PURPLE = \033[0;35m
CYAN = \033[0;36m
WHITE = \033[1;37m
NC = \033[0m # No Color

# =============================================================================
# HELP
# =============================================================================

.PHONY: help
help: ## Show this help message
	@echo "$(WHITE)Python+Selenium Test Framework$(NC)"
	@echo "$(WHITE)================================$(NC)"
	@echo ""
	@echo "$(CYAN)Available commands:$(NC)"
	@echo ""
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  $(GREEN)%-20s$(NC) %s\n", $$1, $$2}' $(MAKEFILE_LIST)
	@echo ""
	@echo "$(YELLOW)Examples:$(NC)"
	@echo "  make install          # Install dependencies"
	@echo "  make test-chrome      # Run Chrome tests"
	@echo "  make test-all         # Run all browser tests"
	@echo "  make build-all        # Build all Docker images"
	@echo "  make docker-up        # Start all services"
	@echo "  make clean            # Clean up generated files"

# =============================================================================
# INSTALLATION
# =============================================================================

.PHONY: install
install: ## Install Python dependencies
	@echo "$(BLUE)Installing Python dependencies...$(NC)"
	pip install -r requirements.txt
	@echo "$(GREEN)Dependencies installed successfully!$(NC)"

.PHONY: install-dev
install-dev: ## Install development dependencies
	@echo "$(BLUE)Installing development dependencies...$(NC)"
	pip install -r requirements-dev.txt
	@echo "$(GREEN)Development dependencies installed successfully!$(NC)"

.PHONY: install-all
install-all: install install-dev ## Install all dependencies
	@echo "$(GREEN)All dependencies installed successfully!$(NC)"

# =============================================================================
# TESTING
# =============================================================================

.PHONY: test
test: ## Run tests with default browser
	@echo "$(BLUE)Running tests with $(TEST_BROWSER)...$(NC)"
	pytest $(SRC_DIR) -v --tb=short

.PHONY: test-chrome
test-chrome: ## Run Chrome tests
	@echo "$(BLUE)Running Chrome tests...$(NC)"
	pytest $(SRC_DIR) -v --tb=short -m chrome

.PHONY: test-firefox
test-firefox: ## Run Firefox tests
	@echo "$(BLUE)Running Firefox tests...$(NC)"
	pytest $(SRC_DIR) -v --tb=short -m firefox

.PHONY: test-edge
test-edge: ## Run Edge tests
	@echo "$(BLUE)Running Edge tests...$(NC)"
	pytest $(SRC_DIR) -v --tb=short -m edge

.PHONY: test-all
test-all: test-chrome test-firefox test-edge ## Run all browser tests
	@echo "$(GREEN)All browser tests completed!$(NC)"

.PHONY: test-parallel
test-parallel: ## Run tests in parallel
	@echo "$(BLUE)Running tests in parallel...$(NC)"
	pytest $(SRC_DIR) -v --tb=short -n $(TEST_MAX_WORKERS)

.PHONY: test-headless
test-headless: ## Run tests in headless mode
	@echo "$(BLUE)Running tests in headless mode...$(NC)"
	TEST_HEADLESS=true pytest $(SRC_DIR) -v --tb=short

.PHONY: test-debug
test-debug: ## Run tests in debug mode
	@echo "$(BLUE)Running tests in debug mode...$(NC)"
	TEST_DEBUG=true pytest $(SRC_DIR) -v --tb=short -s

.PHONY: test-smoke
test-smoke: ## Run smoke tests
	@echo "$(BLUE)Running smoke tests...$(NC)"
	pytest $(SRC_DIR) -v --tb=short -m smoke

.PHONY: test-regression
test-regression: ## Run regression tests
	@echo "$(BLUE)Running regression tests...$(NC)"
	pytest $(SRC_DIR) -v --tb=short -m regression

.PHONY: test-performance
test-performance: ## Run performance tests
	@echo "$(BLUE)Running performance tests...$(NC)"
	pytest $(SRC_DIR) -v --tb=short -m performance

.PHONY: test-security
test-security: ## Run security tests
	@echo "$(BLUE)Running security tests...$(NC)"
	pytest $(SRC_DIR) -v --tb=short -m security

.PHONY: test-unit
test-unit: ## Run unit tests
	@echo "$(BLUE)Running unit tests...$(NC)"
	pytest unit_tests -v --tb=short

.PHONY: test-integration
test-integration: ## Run integration tests
	@echo "$(BLUE)Running integration tests...$(NC)"
	pytest integration_tests -v --tb=short

.PHONY: test-e2e
test-e2e: ## Run end-to-end tests
	@echo "$(BLUE)Running end-to-end tests...$(NC)"
	pytest e2e_tests -v --tb=short

.PHONY: test-load
test-load: ## Run load tests
	@echo "$(BLUE)Running load tests...$(NC)"
	pytest load_tests -v --tb=short

.PHONY: test-stress
test-stress: ## Run stress tests
	@echo "$(BLUE)Running stress tests...$(NC)"
	pytest stress_tests -v --tb=short

# =============================================================================
# REPORTING
# =============================================================================

.PHONY: report-html
report-html: ## Generate HTML report
	@echo "$(BLUE)Generating HTML report...$(NC)"
	pytest $(SRC_DIR) -v --tb=short --html=$(REPORTS_DIR)/report.html --self-contained-html
	@echo "$(GREEN)HTML report generated: $(REPORTS_DIR)/report.html$(NC)"

.PHONY: report-allure
report-allure: ## Generate Allure report
	@echo "$(BLUE)Generating Allure report...$(NC)"
	pytest $(SRC_DIR) -v --tb=short --alluredir=$(ALLURE_RESULTS_DIR)
	allure generate $(ALLURE_RESULTS_DIR) -o $(ALLURE_REPORTS_DIR) --clean
	@echo "$(GREEN)Allure report generated: $(ALLURE_REPORTS_DIR)/index.html$(NC)"

.PHONY: report-open
report-open: ## Open HTML report in browser
	@echo "$(BLUE)Opening HTML report...$(NC)"
	@if [ -f "$(REPORTS_DIR)/report.html" ]; then \
		python -m webbrowser $(REPORTS_DIR)/report.html; \
	else \
		echo "$(RED)Report not found. Run 'make report-html' first.$(NC)"; \
	fi

.PHONY: report-allure-open
report-allure-open: ## Open Allure report in browser
	@echo "$(BLUE)Opening Allure report...$(NC)"
	@if [ -f "$(ALLURE_REPORTS_DIR)/index.html" ]; then \
		python -m webbrowser $(ALLURE_REPORTS_DIR)/index.html; \
	else \
		echo "$(RED)Allure report not found. Run 'make report-allure' first.$(NC)"; \
	fi

.PHONY: report-serve
report-serve: ## Serve Allure report
	@echo "$(BLUE)Serving Allure report...$(NC)"
	allure serve $(ALLURE_RESULTS_DIR)

# =============================================================================
# DOCKER BUILD
# =============================================================================

.PHONY: build-chrome
build-chrome: ## Build Chrome Docker image
	@echo "$(BLUE)Building Chrome Docker image...$(NC)"
	docker build --target chrome -t $(CHROME_IMAGE) .
	@echo "$(GREEN)Chrome image built: $(CHROME_IMAGE)$(NC)"

.PHONY: build-firefox
build-firefox: ## Build Firefox Docker image
	@echo "$(BLUE)Building Firefox Docker image...$(NC)"
	docker build --target firefox -t $(FIREFOX_IMAGE) .
	@echo "$(GREEN)Firefox image built: $(FIREFOX_IMAGE)$(NC)"

.PHONY: build-edge
build-edge: ## Build Edge Docker image
	@echo "$(BLUE)Building Edge Docker image...$(NC)"
	docker build --target edge -t $(EDGE_IMAGE) .
	@echo "$(GREEN)Edge image built: $(EDGE_IMAGE)$(NC)"

.PHONY: build-multi
build-multi: ## Build multi-browser Docker image
	@echo "$(BLUE)Building multi-browser Docker image...$(NC)"
	docker build --target multi-browser -t $(MULTI_BROWSER_IMAGE) .
	@echo "$(GREEN)Multi-browser image built: $(MULTI_BROWSER_IMAGE)$(NC)"

.PHONY: build-dev
build-dev: ## Build development Docker image
	@echo "$(BLUE)Building development Docker image...$(NC)"
	docker build --target development -t $(DEV_IMAGE) .
	@echo "$(GREEN)Development image built: $(DEV_IMAGE)$(NC)"

.PHONY: build-ci
build-ci: ## Build CI Docker image
	@echo "$(BLUE)Building CI Docker image...$(NC)"
	docker build --target ci -t $(CI_IMAGE) .
	@echo "$(GREEN)CI image built: $(CI_IMAGE)$(NC)"

.PHONY: build-performance
build-performance: ## Build performance Docker image
	@echo "$(BLUE)Building performance Docker image...$(NC)"
	docker build --target performance -t $(PERFORMANCE_IMAGE) .
	@echo "$(GREEN)Performance image built: $(PERFORMANCE_IMAGE)$(NC)"

.PHONY: build-security
build-security: ## Build security Docker image
	@echo "$(BLUE)Building security Docker image...$(NC)"
	docker build --target security -t $(SECURITY_IMAGE) .
	@echo "$(GREEN)Security image built: $(SECURITY_IMAGE)$(NC)"

.PHONY: build-all
build-all: build-chrome build-firefox build-edge build-multi build-dev build-ci build-performance build-security ## Build all Docker images
	@echo "$(GREEN)All Docker images built successfully!$(NC)"

# =============================================================================
# DOCKER COMPOSE
# =============================================================================

.PHONY: docker-up
docker-up: ## Start all services with Docker Compose
	@echo "$(BLUE)Starting all services...$(NC)"
	docker-compose up -d
	@echo "$(GREEN)All services started!$(NC)"

.PHONY: docker-down
docker-down: ## Stop all services
	@echo "$(BLUE)Stopping all services...$(NC)"
	docker-compose down
	@echo "$(GREEN)All services stopped!$(NC)"

.PHONY: docker-restart
docker-restart: docker-down docker-up ## Restart all services
	@echo "$(GREEN)All services restarted!$(NC)"

.PHONY: docker-logs
docker-logs: ## Show logs for all services
	@echo "$(BLUE)Showing logs for all services...$(NC)"
	docker-compose logs -f

.PHONY: docker-logs-chrome
docker-logs-chrome: ## Show logs for Chrome tests
	@echo "$(BLUE)Showing logs for Chrome tests...$(NC)"
	docker-compose logs -f chrome-tests

.PHONY: docker-logs-firefox
docker-logs-firefox: ## Show logs for Firefox tests
	@echo "$(BLUE)Showing logs for Firefox tests...$(NC)"
	docker-compose logs -f firefox-tests

.PHONY: docker-logs-edge
docker-logs-edge: ## Show logs for Edge tests
	@echo "$(BLUE)Showing logs for Edge tests...$(NC)"
	docker-compose logs -f edge-tests

.PHONY: docker-status
docker-status: ## Show status of all services
	@echo "$(BLUE)Service status:$(NC)"
	docker-compose ps

# =============================================================================
# DOCKER TESTING
# =============================================================================

.PHONY: docker-test-chrome
docker-test-chrome: ## Run Chrome tests in Docker
	@echo "$(BLUE)Running Chrome tests in Docker...$(NC)"
	docker-compose up chrome-tests

.PHONY: docker-test-firefox
docker-test-firefox: ## Run Firefox tests in Docker
	@echo "$(BLUE)Running Firefox tests in Docker...$(NC)"
	docker-compose up firefox-tests

.PHONY: docker-test-edge
docker-test-edge: ## Run Edge tests in Docker
	@echo "$(BLUE)Running Edge tests in Docker...$(NC)"
	docker-compose up edge-tests

.PHONY: docker-test-all
docker-test-all: ## Run all browser tests in Docker
	@echo "$(BLUE)Running all browser tests in Docker...$(NC)"
	docker-compose up chrome-tests firefox-tests edge-tests

.PHONY: docker-test-multi
docker-test-multi: ## Run multi-browser tests in Docker
	@echo "$(BLUE)Running multi-browser tests in Docker...$(NC)"
	docker-compose up multi-browser-tests

.PHONY: docker-test-ci
docker-test-ci: ## Run CI tests in Docker
	@echo "$(BLUE)Running CI tests in Docker...$(NC)"
	docker-compose up ci-tests

.PHONY: docker-test-performance
docker-test-performance: ## Run performance tests in Docker
	@echo "$(BLUE)Running performance tests in Docker...$(NC)"
	docker-compose up performance-tests

.PHONY: docker-test-security
docker-test-security: ## Run security tests in Docker
	@echo "$(BLUE)Running security tests in Docker...$(NC)"
	docker-compose up security-tests

# =============================================================================
# DEVELOPMENT
# =============================================================================

.PHONY: dev
dev: ## Start development environment
	@echo "$(BLUE)Starting development environment...$(NC)"
	docker-compose up dev-environment

.PHONY: dev-shell
dev-shell: ## Open shell in development container
	@echo "$(BLUE)Opening development shell...$(NC)"
	docker-compose exec dev-environment bash

.PHONY: dev-logs
dev-logs: ## Show development logs
	@echo "$(BLUE)Showing development logs...$(NC)"
	docker-compose logs -f dev-environment

# =============================================================================
# CLEANUP
# =============================================================================

.PHONY: clean
clean: ## Clean up generated files
	@echo "$(BLUE)Cleaning up generated files...$(NC)"
	rm -rf $(REPORTS_DIR)/*
	rm -rf $(SCREENSHOTS_DIR)/*
	rm -rf $(LOGS_DIR)/*
	rm -rf $(VIDEOS_DIR)/*
	rm -rf $(ALLURE_RESULTS_DIR)/*
	rm -rf $(ALLURE_REPORTS_DIR)/*
	rm -rf .pytest_cache/
	rm -rf __pycache__/
	rm -rf .coverage
	rm -rf htmlcov/
	@echo "$(GREEN)Cleanup completed!$(NC)"

.PHONY: clean-docker
clean-docker: ## Clean up Docker images and containers
	@echo "$(BLUE)Cleaning up Docker resources...$(NC)"
	docker-compose down --rmi all --volumes --remove-orphans
	docker system prune -f
	@echo "$(GREEN)Docker cleanup completed!$(NC)"

.PHONY: clean-all
clean-all: clean clean-docker ## Clean up everything
	@echo "$(GREEN)Complete cleanup completed!$(NC)"

# =============================================================================
# UTILITIES
# =============================================================================

.PHONY: lint
lint: ## Run linting
	@echo "$(BLUE)Running linting...$(NC)"
	flake8 $(SRC_DIR)
	pylint $(SRC_DIR)
	@echo "$(GREEN)Linting completed!$(NC)"

.PHONY: format
format: ## Format code
	@echo "$(BLUE)Formatting code...$(NC)"
	black $(SRC_DIR)
	isort $(SRC_DIR)
	@echo "$(GREEN)Code formatting completed!$(NC)"

.PHONY: check
check: lint format ## Run all checks
	@echo "$(GREEN)All checks completed!$(NC)"

.PHONY: test-coverage
test-coverage: ## Run tests with coverage
	@echo "$(BLUE)Running tests with coverage...$(NC)"
	pytest $(SRC_DIR) -v --tb=short --cov=$(SRC_DIR) --cov-report=html --cov-report=term
	@echo "$(GREEN)Coverage report generated: htmlcov/index.html$(NC)"

.PHONY: test-coverage-open
test-coverage-open: ## Open coverage report in browser
	@echo "$(BLUE)Opening coverage report...$(NC)"
	@if [ -f "htmlcov/index.html" ]; then \
		python -m webbrowser htmlcov/index.html; \
	else \
		echo "$(RED)Coverage report not found. Run 'make test-coverage' first.$(NC)"; \
	fi

.PHONY: test-watch
test-watch: ## Run tests in watch mode
	@echo "$(BLUE)Running tests in watch mode...$(NC)"
	ptw $(SRC_DIR) --runner "pytest -v --tb=short"

.PHONY: test-debug-single
test-debug-single: ## Run a single test in debug mode
	@echo "$(BLUE)Running single test in debug mode...$(NC)"
	@read -p "Enter test file path: " test_file; \
	pytest $$test_file -v --tb=short -s --pdb

.PHONY: test-debug-class
test-debug-class: ## Run a test class in debug mode
	@echo "$(BLUE)Running test class in debug mode...$(NC)"
	@read -p "Enter test class path: " test_class; \
	pytest $$test_class -v --tb=short -s --pdb

.PHONY: test-debug-method
test-debug-method: ## Run a test method in debug mode
	@echo "$(BLUE)Running test method in debug mode...$(NC)"
	@read -p "Enter test method path: " test_method; \
	pytest $$test_method -v --tb=short -s --pdb

# =============================================================================
# DOCUMENTATION
# =============================================================================

.PHONY: docs
docs: ## Generate documentation
	@echo "$(BLUE)Generating documentation...$(NC)"
	sphinx-build -b html docs docs/_build/html
	@echo "$(GREEN)Documentation generated: docs/_build/html/index.html$(NC)"

.PHONY: docs-open
docs-open: ## Open documentation in browser
	@echo "$(BLUE)Opening documentation...$(NC)"
	@if [ -f "docs/_build/html/index.html" ]; then \
		python -m webbrowser docs/_build/html/index.html; \
	else \
		echo "$(RED)Documentation not found. Run 'make docs' first.$(NC)"; \
	fi

.PHONY: docs-serve
docs-serve: ## Serve documentation
	@echo "$(BLUE)Serving documentation...$(NC)"
	cd docs && python -m http.server 8000

# =============================================================================
# DEPLOYMENT
# =============================================================================

.PHONY: deploy
deploy: ## Deploy to production
	@echo "$(BLUE)Deploying to production...$(NC)"
	@echo "$(YELLOW)Deployment not implemented yet.$(NC)"

.PHONY: deploy-staging
deploy-staging: ## Deploy to staging
	@echo "$(BLUE)Deploying to staging...$(NC)"
	@echo "$(YELLOW)Staging deployment not implemented yet.$(NC)"

# =============================================================================
# MONITORING
# =============================================================================

.PHONY: monitor
monitor: ## Start monitoring
	@echo "$(BLUE)Starting monitoring...$(NC)"
	docker-compose up prometheus grafana
	@echo "$(GREEN)Monitoring started!$(NC)"

.PHONY: monitor-open
monitor-open: ## Open monitoring dashboards
	@echo "$(BLUE)Opening monitoring dashboards...$(NC)"
	python -m webbrowser http://localhost:9090  # Prometheus
	python -m webbrowser http://localhost:3001  # Grafana

# =============================================================================
# SECURITY
# =============================================================================

.PHONY: security-scan
security-scan: ## Run security scan
	@echo "$(BLUE)Running security scan...$(NC)"
	bandit -r $(SRC_DIR)
	safety check
	@echo "$(GREEN)Security scan completed!$(NC)"

.PHONY: security-test
security-test: ## Run security tests
	@echo "$(BLUE)Running security tests...$(NC)"
	docker-compose up security-tests
	@echo "$(GREEN)Security tests completed!$(NC)"

# =============================================================================
# PERFORMANCE
# =============================================================================

.PHONY: performance-test
performance-test: ## Run performance tests
	@echo "$(BLUE)Running performance tests...$(NC)"
	docker-compose up performance-tests
	@echo "$(GREEN)Performance tests completed!$(NC)"

.PHONY: load-test
load-test: ## Run load tests
	@echo "$(BLUE)Running load tests...$(NC)"
	docker-compose up jmeter k6
	@echo "$(GREEN)Load tests completed!$(NC)"

# =============================================================================
# MAINTENANCE
# =============================================================================

.PHONY: update
update: ## Update dependencies
	@echo "$(BLUE)Updating dependencies...$(NC)"
	pip install --upgrade pip
	pip install --upgrade -r requirements.txt
	@echo "$(GREEN)Dependencies updated!$(NC)"

.PHONY: backup
backup: ## Backup test results
	@echo "$(BLUE)Backing up test results...$(NC)"
	tar -czf backup_$(shell date +%Y%m%d_%H%M%S).tar.gz $(REPORTS_DIR) $(SCREENSHOTS_DIR) $(LOGS_DIR) $(VIDEOS_DIR)
	@echo "$(GREEN)Backup completed!$(NC)"

.PHONY: restore
restore: ## Restore test results
	@echo "$(BLUE)Restoring test results...$(NC)"
	@read -p "Enter backup file path: " backup_file; \
	tar -xzf $$backup_file
	@echo "$(GREEN)Restore completed!$(NC)"

# =============================================================================
# DEFAULT TARGET
# =============================================================================

.DEFAULT_GOAL := help