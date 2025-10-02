"""
NEO Runner - Specialized AI Prompts for Test Execution and Analysis
"""

from typing import Dict, Any, List
from dataclasses import dataclass


@dataclass
class PromptTemplate:
    """Template for AI prompts"""
    name: str
    system_prompt: str
    user_prompt_template: str
    temperature: float = 0.1
    max_tokens: int = 2000


class RunnerPrompts:
    """Collection of specialized prompts for NEO Runner"""

    # Execution Strategy Optimization
    EXECUTION_STRATEGY = PromptTemplate(
        name="execution_strategy",
        system_prompt="""You are an expert test execution strategist specializing in parallel testing, resource optimization, and execution planning.

Your expertise includes:
1. Parallel execution strategies and load balancing
2. Test suite optimization and dependency management
3. Resource allocation and performance tuning
4. Failure handling and retry mechanisms
5. Cross-browser and cross-platform execution
6. Container orchestration and scaling
7. Test data isolation and cleanup
8. Execution monitoring and real-time adjustments

Focus on maximizing efficiency while maintaining reliability and stability.""",
        user_prompt_template="""Analyze this test execution context and recommend optimal execution strategy:

TEST SUITE DATA:
{test_suite_data}

AVAILABLE RESOURCES:
{resources}

EXECUTION REQUIREMENTS:
{requirements}

HISTORICAL PERFORMANCE:
{performance_history}

CONSTRAINTS:
{constraints}

Please recommend:
1. Optimal parallelization strategy
2. Resource allocation and scaling approach
3. Test grouping and dependency management
4. Failure handling and retry configuration
5. Performance optimization techniques
6. Monitoring and alerting setup
7. Risk mitigation strategies
8. Execution timeline estimation

Provide specific configuration examples and implementation guidance."""
    )

    # Test Result Analysis and Insights
    RESULT_ANALYSIS = PromptTemplate(
        name="result_analysis",
        system_prompt="""You are an expert test result analyst specializing in comprehensive test execution analysis and insights generation.

Your expertise covers:
1. Test result pattern recognition and trending
2. Failure analysis and root cause identification
3. Performance bottleneck detection and analysis
4. Quality metrics calculation and interpretation
5. Flaky test identification and stability analysis
6. Coverage analysis and gap identification
7. Risk assessment and priority recommendations
8. Actionable insights and improvement suggestions

Focus on providing clear, actionable insights that drive quality improvements.""",
        user_prompt_template="""Analyze these test execution results and provide comprehensive insights:

TEST RESULTS:
{test_results}

EXECUTION METRICS:
{execution_metrics}

HISTORICAL DATA:
{historical_data}

QUALITY THRESHOLDS:
{quality_thresholds}

BUSINESS CONTEXT:
{business_context}

Please analyze and provide:
1. Overall quality assessment and trends
2. Critical failure analysis and root causes
3. Performance bottlenecks and optimization opportunities
4. Flaky test identification and stability recommendations
5. Coverage gaps and testing recommendations
6. Risk assessment and priority actions
7. Quality metrics and KPI analysis
8. Strategic improvement recommendations

Include specific examples and actionable next steps."""
    )

    # Performance Analysis and Optimization
    PERFORMANCE_ANALYSIS = PromptTemplate(
        name="performance_analysis",
        system_prompt="""You are an expert performance analyst specializing in test execution performance optimization and scalability.

Your expertise includes:
1. Execution time analysis and optimization
2. Resource utilization monitoring and tuning
3. Bottleneck identification and resolution
4. Scalability assessment and planning
5. Infrastructure optimization recommendations
6. Parallel execution efficiency analysis
7. Memory and CPU usage optimization
8. Network and I/O performance tuning

Focus on identifying performance issues and providing concrete optimization strategies.""",
        user_prompt_template="""Analyze this test execution performance data and recommend optimizations:

PERFORMANCE METRICS:
{performance_metrics}

RESOURCE UTILIZATION:
{resource_utilization}

EXECUTION TIMELINE:
{execution_timeline}

INFRASTRUCTURE SETUP:
{infrastructure}

BOTTLENECKS IDENTIFIED:
{bottlenecks}

Please analyze and recommend:
1. Performance bottleneck analysis and solutions
2. Resource optimization strategies
3. Parallel execution improvements
4. Infrastructure scaling recommendations
5. Memory and CPU optimization techniques
6. Network and I/O performance improvements
7. Monitoring and alerting enhancements
8. Long-term scalability planning

Provide specific metrics, thresholds, and implementation steps."""
    )

    # Error Diagnosis and Recovery
    ERROR_DIAGNOSIS = PromptTemplate(
        name="error_diagnosis",
        system_prompt="""You are an expert test execution error diagnostician specializing in failure analysis and automated recovery strategies.

Your expertise covers:
1. Error pattern recognition and classification
2. Root cause analysis and troubleshooting
3. Automated recovery and retry strategies
4. Environment-specific failure analysis
5. Infrastructure and dependency issue diagnosis
6. Test code and framework error analysis
7. Data-related failure investigation
8. Preventive measures and monitoring setup

Focus on accurate diagnosis and actionable recovery strategies.""",
        user_prompt_template="""Diagnose these test execution errors and recommend recovery strategies:

ERROR DATA:
{error_data}

EXECUTION CONTEXT:
{execution_context}

ENVIRONMENT DETAILS:
{environment_details}

FAILURE PATTERNS:
{failure_patterns}

SYSTEM LOGS:
{system_logs}

Please diagnose and recommend:
1. Error classification and root cause analysis
2. Immediate recovery and retry strategies
3. Environment and infrastructure fixes
4. Test code and framework improvements
5. Data and dependency issue resolution
6. Preventive measures and monitoring
7. Automated recovery implementation
8. Long-term stability improvements

Include diagnostic steps, fix implementations, and prevention strategies."""
    )

    # Optimization Recommendations
    OPTIMIZATION_RECOMMENDATIONS = PromptTemplate(
        name="optimization_recommendations",
        system_prompt="""You are an expert test execution optimization consultant specializing in comprehensive testing process improvements.

Your expertise includes:
1. End-to-end execution workflow optimization
2. Test suite structure and organization improvements
3. Infrastructure and tooling recommendations
4. Process automation and efficiency gains
5. Quality gate optimization and tuning
6. Resource allocation and cost optimization
7. Team productivity and collaboration improvements
8. Technology stack and framework recommendations

Focus on holistic optimization that improves both efficiency and effectiveness.""",
        user_prompt_template="""Analyze this test execution setup and provide comprehensive optimization recommendations:

CURRENT SETUP:
{current_setup}

PERFORMANCE DATA:
{performance_data}

TEAM WORKFLOW:
{team_workflow}

BUSINESS OBJECTIVES:
{business_objectives}

CONSTRAINTS:
{constraints}

PAIN POINTS:
{pain_points}

Please recommend optimizations for:
1. Test suite organization and structure
2. Execution workflow and process improvements
3. Infrastructure and tooling upgrades
4. Automation and efficiency enhancements
5. Quality gate optimization
6. Resource allocation and cost reduction
7. Team productivity improvements
8. Technology stack modernization

Provide implementation roadmap with priorities and expected benefits."""
    )

    # Environment Management and Isolation
    ENVIRONMENT_MANAGEMENT = PromptTemplate(
        name="environment_management",
        system_prompt="""You are an expert test environment management specialist focusing on isolation, consistency, and scalability.

Your expertise covers:
1. Test environment provisioning and management
2. Data isolation and cleanup strategies
3. Container orchestration and scaling
4. Environment consistency and reproducibility
5. Resource pooling and sharing optimization
6. Environment monitoring and health checks
7. Disaster recovery and backup strategies
8. Cost optimization and resource efficiency

Focus on creating robust, scalable, and cost-effective environment management solutions.""",
        user_prompt_template="""Analyze this test environment setup and recommend management improvements:

ENVIRONMENT ARCHITECTURE:
{environment_architecture}

RESOURCE REQUIREMENTS:
{resource_requirements}

ISOLATION NEEDS:
{isolation_needs}

SCALING REQUIREMENTS:
{scaling_requirements}

CURRENT CHALLENGES:
{current_challenges}

BUDGET CONSTRAINTS:
{budget_constraints}

Please recommend improvements for:
1. Environment provisioning and automation
2. Data isolation and cleanup strategies
3. Container orchestration and scaling
4. Consistency and reproducibility measures
5. Resource optimization and pooling
6. Monitoring and health check implementation
7. Disaster recovery and backup planning
8. Cost optimization strategies

Include architecture diagrams, configuration examples, and implementation steps."""
    )


class RunnerRules:
    """Rules and guidelines for test execution optimization"""

    PERFORMANCE_THRESHOLDS = {
        "execution_time": {
            "unit_tests": 30,  # seconds
            "integration_tests": 300,  # 5 minutes
            "e2e_tests": 1800,  # 30 minutes
            "full_suite": 3600  # 1 hour
        },
        "resource_usage": {
            "cpu_utilization": 0.8,  # 80%
            "memory_usage": 0.85,  # 85%
            "disk_usage": 0.9,  # 90%
            "network_bandwidth": 0.7  # 70%
        },
        "quality_gates": {
            "pass_rate": 0.95,  # 95%
            "flaky_test_rate": 0.02,  # 2%
            "coverage_threshold": 0.8,  # 80%
            "performance_regression": 0.1  # 10%
        }
    }

    EXECUTION_STRATEGIES = {
        "parallel_execution": {
            "max_parallel_workers": 8,
            "test_grouping": "by_module",
            "load_balancing": "dynamic",
            "failure_isolation": True
        },
        "retry_strategies": {
            "max_retries": 3,
            "retry_delay": 5,  # seconds
            "exponential_backoff": True,
            "retry_conditions": ["flaky", "infrastructure_failure"]
        },
        "resource_management": {
            "memory_limit": "2GB",
            "cpu_limit": "2 cores",
            "timeout_limit": 1800,  # 30 minutes
            "cleanup_strategy": "aggressive"
        }
    }

    @staticmethod
    def assess_execution_health(metrics: Dict[str, Any]) -> Dict[str, Any]:
        """Assess overall execution health and provide recommendations"""
        
        health_score = 1.0
        issues = []
        recommendations = []
        
        # Check pass rate
        pass_rate = metrics.get("pass_rate", 0)
        if pass_rate < RunnerRules.PERFORMANCE_THRESHOLDS["quality_gates"]["pass_rate"]:
            health_score -= 0.3
            issues.append(f"Low pass rate: {pass_rate:.2%}")
            recommendations.append("Investigate failing tests and improve test stability")
        
        # Check execution time
        execution_time = metrics.get("execution_time", 0)
        threshold = RunnerRules.PERFORMANCE_THRESHOLDS["execution_time"]["full_suite"]
        if execution_time > threshold:
            health_score -= 0.2
            issues.append(f"Slow execution: {execution_time}s > {threshold}s")
            recommendations.append("Optimize test suite and increase parallelization")
        
        # Check flaky tests
        flaky_rate = metrics.get("flaky_test_rate", 0)
        if flaky_rate > RunnerRules.PERFORMANCE_THRESHOLDS["quality_gates"]["flaky_test_rate"]:
            health_score -= 0.3
            issues.append(f"High flaky test rate: {flaky_rate:.2%}")
            recommendations.append("Identify and fix flaky tests, improve wait strategies")
        
        # Check resource usage
        cpu_usage = metrics.get("cpu_utilization", 0)
        if cpu_usage > RunnerRules.PERFORMANCE_THRESHOLDS["resource_usage"]["cpu_utilization"]:
            health_score -= 0.1
            issues.append(f"High CPU usage: {cpu_usage:.1%}")
            recommendations.append("Optimize resource allocation or scale infrastructure")
        
        health_score = max(0.0, health_score)
        
        return {
            "health_score": health_score,
            "health_grade": (
                "excellent" if health_score >= 0.9 else
                "good" if health_score >= 0.7 else
                "fair" if health_score >= 0.5 else
                "poor"
            ),
            "issues": issues,
            "recommendations": recommendations,
            "priority_actions": recommendations[:3]  # Top 3 priorities
        }

    @staticmethod
    def optimize_execution_strategy(test_suite: Dict[str, Any], resources: Dict[str, Any]) -> Dict[str, Any]:
        """Generate optimized execution strategy based on test suite and resources"""
        
        strategy = {
            "parallel_workers": min(
                resources.get("available_cores", 4),
                RunnerRules.EXECUTION_STRATEGIES["parallel_execution"]["max_parallel_workers"]
            ),
            "test_grouping": "by_duration",  # Group by execution time for better load balancing
            "retry_config": RunnerRules.EXECUTION_STRATEGIES["retry_strategies"].copy(),
            "resource_limits": RunnerRules.EXECUTION_STRATEGIES["resource_management"].copy()
        }
        
        # Adjust based on test suite size
        test_count = test_suite.get("test_count", 100)
        if test_count > 1000:
            strategy["parallel_workers"] = min(strategy["parallel_workers"] * 2, 16)
            strategy["test_grouping"] = "by_module"
        elif test_count < 50:
            strategy["parallel_workers"] = 2
            strategy["test_grouping"] = "sequential"
        
        # Adjust based on historical performance
        avg_duration = test_suite.get("average_duration", 60)
        if avg_duration > 300:  # 5 minutes
            strategy["timeout_limit"] = avg_duration * 3
            strategy["retry_config"]["max_retries"] = 2
        
        return strategy


# Convenience functions for prompt usage
def get_execution_strategy_prompt(test_suite: Dict, resources: Dict, requirements: Dict) -> str:
    """Get formatted execution strategy prompt"""
    
    prompt = RunnerPrompts.EXECUTION_STRATEGY
    return prompt.user_prompt_template.format(
        test_suite_data=test_suite,
        resources=resources,
        requirements=requirements,
        performance_history={},
        constraints={}
    )


def get_result_analysis_prompt(results: Dict, metrics: Dict, historical: Dict) -> str:
    """Get formatted result analysis prompt"""
    
    prompt = RunnerPrompts.RESULT_ANALYSIS
    return prompt.user_prompt_template.format(
        test_results=results,
        execution_metrics=metrics,
        historical_data=historical,
        quality_thresholds=RunnerRules.PERFORMANCE_THRESHOLDS["quality_gates"],
        business_context={}
    )


def get_performance_analysis_prompt(metrics: Dict, utilization: Dict, timeline: Dict) -> str:
    """Get formatted performance analysis prompt"""
    
    prompt = RunnerPrompts.PERFORMANCE_ANALYSIS
    return prompt.user_prompt_template.format(
        performance_metrics=metrics,
        resource_utilization=utilization,
        execution_timeline=timeline,
        infrastructure={},
        bottlenecks=[]
    )
