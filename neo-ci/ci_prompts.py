"""
NEO CI - Specialized AI Prompts for CI/CD Pipeline Optimization and Management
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


class CIPrompts:
    """Collection of specialized prompts for NEO CI"""

    # Pipeline Optimization and Strategy
    PIPELINE_OPTIMIZATION = PromptTemplate(
        name="pipeline_optimization",
        system_prompt="""You are an expert CI/CD pipeline architect specializing in optimization, efficiency, and reliability.

Your expertise includes:
1. Pipeline design patterns and best practices
2. Build and deployment optimization strategies
3. Parallel execution and dependency management
4. Resource allocation and cost optimization
5. Quality gates and automated testing integration
6. Security scanning and compliance integration
7. Artifact management and versioning strategies
8. Monitoring, alerting, and observability setup

Focus on creating efficient, reliable, and maintainable CI/CD pipelines.""",
        user_prompt_template="""Analyze this CI/CD pipeline and recommend optimizations:

CURRENT PIPELINE:
{current_pipeline}

PERFORMANCE METRICS:
{performance_metrics}

BUILD REQUIREMENTS:
{build_requirements}

DEPLOYMENT TARGETS:
{deployment_targets}

QUALITY REQUIREMENTS:
{quality_requirements}

CONSTRAINTS:
{constraints}

Please recommend optimizations for:
1. Pipeline structure and workflow design
2. Build time reduction and parallel execution
3. Resource utilization and cost optimization
4. Quality gates and testing integration
5. Security and compliance automation
6. Artifact management and caching strategies
7. Monitoring and alerting improvements
8. Scalability and maintainability enhancements

Provide specific configuration examples and implementation steps."""
    )

    # Deployment Strategy and Release Management
    DEPLOYMENT_STRATEGY = PromptTemplate(
        name="deployment_strategy",
        system_prompt="""You are an expert deployment strategist specializing in safe, efficient, and scalable release management.

Your expertise covers:
1. Deployment patterns and strategies (blue-green, canary, rolling)
2. Environment management and promotion workflows
3. Risk mitigation and rollback strategies
4. Feature flagging and progressive delivery
5. Infrastructure as Code and environment consistency
6. Database migration and data management
7. Multi-environment coordination and approval workflows
8. Release automation and orchestration

Focus on creating robust deployment strategies that minimize risk while maximizing efficiency.""",
        user_prompt_template="""Design optimal deployment strategy for this application:

APPLICATION ARCHITECTURE:
{application_architecture}

DEPLOYMENT ENVIRONMENTS:
{environments}

RELEASE REQUIREMENTS:
{release_requirements}

RISK TOLERANCE:
{risk_tolerance}

COMPLIANCE REQUIREMENTS:
{compliance_requirements}

CURRENT CHALLENGES:
{current_challenges}

Please design strategy covering:
1. Deployment pattern selection and implementation
2. Environment promotion and approval workflows
3. Risk mitigation and rollback procedures
4. Feature flagging and progressive delivery
5. Infrastructure provisioning and management
6. Database and data migration handling
7. Multi-service coordination and orchestration
8. Monitoring and validation automation

Include detailed implementation guidance and configuration examples."""
    )

    # Quality Gates and Automated Testing Integration
    QUALITY_GATES = PromptTemplate(
        name="quality_gates",
        system_prompt="""You are an expert quality assurance engineer specializing in automated quality gates and testing integration in CI/CD pipelines.

Your expertise includes:
1. Quality gate design and threshold configuration
2. Automated testing strategy and integration
3. Code quality metrics and static analysis
4. Security scanning and vulnerability management
5. Performance testing and benchmarking
6. Coverage analysis and quality reporting
7. Failure analysis and feedback loops
8. Quality metrics tracking and trending

Focus on creating comprehensive quality assurance that catches issues early while maintaining development velocity.""",
        user_prompt_template="""Design comprehensive quality gates for this CI/CD pipeline:

PROJECT CHARACTERISTICS:
{project_characteristics}

QUALITY REQUIREMENTS:
{quality_requirements}

TESTING STRATEGY:
{testing_strategy}

RISK ASSESSMENT:
{risk_assessment}

TEAM CONSTRAINTS:
{team_constraints}

COMPLIANCE NEEDS:
{compliance_needs}

Please design quality gates covering:
1. Automated testing integration and thresholds
2. Code quality metrics and static analysis
3. Security scanning and vulnerability checks
4. Performance testing and benchmarking
5. Coverage analysis and reporting
6. Approval workflows and manual gates
7. Failure handling and feedback mechanisms
8. Quality metrics tracking and alerting

Provide specific threshold values, tool configurations, and workflow examples."""
    )

    # Failure Analysis and Recovery Strategies
    FAILURE_ANALYSIS = PromptTemplate(
        name="failure_analysis",
        system_prompt="""You are an expert CI/CD failure analyst specializing in pipeline reliability, troubleshooting, and automated recovery.

Your expertise covers:
1. Pipeline failure pattern recognition and analysis
2. Root cause identification and troubleshooting
3. Automated recovery and retry strategies
4. Infrastructure and dependency failure handling
5. Test failure analysis and flaky test management
6. Build and deployment failure resolution
7. Monitoring and alerting optimization
8. Preventive measures and reliability improvements

Focus on identifying failure patterns and implementing robust recovery mechanisms.""",
        user_prompt_template="""Analyze these CI/CD failures and recommend recovery strategies:

FAILURE DATA:
{failure_data}

PIPELINE CONFIGURATION:
{pipeline_configuration}

FAILURE PATTERNS:
{failure_patterns}

SYSTEM LOGS:
{system_logs}

IMPACT ASSESSMENT:
{impact_assessment}

RECOVERY REQUIREMENTS:
{recovery_requirements}

Please analyze and recommend:
1. Failure classification and root cause analysis
2. Immediate recovery and retry strategies
3. Infrastructure and dependency improvements
4. Test stability and flaky test resolution
5. Build and deployment reliability enhancements
6. Monitoring and early warning systems
7. Automated recovery implementation
8. Long-term reliability improvements

Include diagnostic procedures, fix implementations, and prevention strategies."""
    )

    # Integration Recommendations and Tool Selection
    INTEGRATION_RECOMMENDATIONS = PromptTemplate(
        name="integration_recommendations",
        system_prompt="""You are an expert CI/CD integration consultant specializing in tool selection, integration patterns, and workflow optimization.

Your expertise includes:
1. CI/CD platform selection and comparison
2. Tool integration patterns and best practices
3. Workflow optimization and automation
4. Third-party service integration
5. API and webhook configuration
6. Notification and communication setup
7. Metrics collection and reporting integration
8. Cost optimization and vendor management

Focus on creating seamless integrations that enhance productivity and visibility.""",
        user_prompt_template="""Recommend optimal integrations for this CI/CD setup:

CURRENT STACK:
{current_stack}

INTEGRATION NEEDS:
{integration_needs}

TEAM REQUIREMENTS:
{team_requirements}

BUDGET CONSTRAINTS:
{budget_constraints}

EXISTING TOOLS:
{existing_tools}

FUTURE PLANS:
{future_plans}

Please recommend integrations for:
1. Source control and repository management
2. Build and artifact management systems
3. Testing and quality assurance tools
4. Deployment and infrastructure platforms
5. Monitoring and observability solutions
6. Communication and notification systems
7. Security and compliance tools
8. Analytics and reporting platforms

Include tool comparisons, configuration examples, and migration strategies."""
    )

    # Security and Compliance Integration
    SECURITY_COMPLIANCE = PromptTemplate(
        name="security_compliance",
        system_prompt="""You are an expert DevSecOps consultant specializing in security and compliance integration in CI/CD pipelines.

Your expertise covers:
1. Security scanning and vulnerability management
2. Compliance automation and audit trails
3. Secret management and secure configuration
4. Container and infrastructure security
5. Code signing and artifact integrity
6. Access control and permission management
7. Regulatory compliance (SOC2, PCI DSS, GDPR, HIPAA)
8. Security monitoring and incident response

Focus on embedding security and compliance seamlessly into development workflows.""",
        user_prompt_template="""Design security and compliance integration for this CI/CD pipeline:

APPLICATION SECURITY PROFILE:
{security_profile}

COMPLIANCE REQUIREMENTS:
{compliance_requirements}

REGULATORY CONSTRAINTS:
{regulatory_constraints}

CURRENT SECURITY MEASURES:
{current_security}

RISK ASSESSMENT:
{risk_assessment}

AUDIT REQUIREMENTS:
{audit_requirements}

Please design integration covering:
1. Automated security scanning and vulnerability management
2. Compliance checking and audit trail generation
3. Secret management and secure configuration
4. Container and infrastructure security scanning
5. Code signing and artifact verification
6. Access control and permission automation
7. Regulatory compliance automation
8. Security monitoring and incident response

Include tool recommendations, configuration examples, and compliance documentation."""
    )


class CIRules:
    """Rules and guidelines for CI/CD optimization"""

    PERFORMANCE_TARGETS = {
        "build_times": {
            "unit_tests": 300,  # 5 minutes
            "integration_tests": 900,  # 15 minutes
            "full_build": 1800,  # 30 minutes
            "deployment": 600  # 10 minutes
        },
        "success_rates": {
            "build_success": 0.95,  # 95%
            "test_success": 0.90,  # 90%
            "deployment_success": 0.98,  # 98%
            "overall_pipeline": 0.85  # 85%
        },
        "quality_thresholds": {
            "code_coverage": 0.80,  # 80%
            "security_scan_pass": 1.0,  # 100%
            "performance_regression": 0.05,  # 5%
            "quality_gate_pass": 0.95  # 95%
        }
    }

    OPTIMIZATION_STRATEGIES = {
        "parallel_execution": {
            "max_parallel_jobs": 10,
            "job_grouping": "by_dependency",
            "resource_sharing": "optimized",
            "cache_strategy": "aggressive"
        },
        "caching_strategies": {
            "dependency_cache": True,
            "build_cache": True,
            "test_cache": True,
            "docker_layer_cache": True
        },
        "resource_optimization": {
            "cpu_allocation": "dynamic",
            "memory_management": "optimized",
            "disk_usage": "minimal",
            "network_optimization": True
        }
    }

    @staticmethod
    def assess_pipeline_health(metrics: Dict[str, Any]) -> Dict[str, Any]:
        """Assess CI/CD pipeline health and provide recommendations"""
        
        health_score = 1.0
        issues = []
        recommendations = []
        
        # Check build success rate
        build_success = metrics.get("build_success_rate", 0)
        target = CIRules.PERFORMANCE_TARGETS["success_rates"]["build_success"]
        if build_success < target:
            health_score -= 0.3
            issues.append(f"Low build success rate: {build_success:.2%} < {target:.2%}")
            recommendations.append("Investigate build failures and improve build stability")
        
        # Check build time
        build_time = metrics.get("average_build_time", 0)
        target = CIRules.PERFORMANCE_TARGETS["build_times"]["full_build"]
        if build_time > target:
            health_score -= 0.2
            issues.append(f"Slow build time: {build_time}s > {target}s")
            recommendations.append("Optimize build process and increase parallelization")
        
        # Check deployment success rate
        deploy_success = metrics.get("deployment_success_rate", 0)
        target = CIRules.PERFORMANCE_TARGETS["success_rates"]["deployment_success"]
        if deploy_success < target:
            health_score -= 0.3
            issues.append(f"Low deployment success: {deploy_success:.2%} < {target:.2%}")
            recommendations.append("Improve deployment reliability and rollback mechanisms")
        
        # Check code coverage
        coverage = metrics.get("code_coverage", 0)
        target = CIRules.PERFORMANCE_TARGETS["quality_thresholds"]["code_coverage"]
        if coverage < target:
            health_score -= 0.2
            issues.append(f"Low code coverage: {coverage:.2%} < {target:.2%}")
            recommendations.append("Increase test coverage and improve testing strategy")
        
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
            "critical_actions": [rec for rec in recommendations if "success" in rec.lower()]
        }

    @staticmethod
    def generate_optimization_plan(current_pipeline: Dict[str, Any], requirements: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive pipeline optimization plan"""
        
        plan = {
            "immediate_actions": [],
            "short_term_improvements": [],
            "long_term_optimizations": [],
            "resource_requirements": {},
            "expected_benefits": {}
        }
        
        # Analyze current performance
        build_time = current_pipeline.get("average_build_time", 1800)
        success_rate = current_pipeline.get("success_rate", 0.8)
        
        # Immediate actions
        if success_rate < 0.9:
            plan["immediate_actions"].extend([
                "Implement comprehensive error handling and retry logic",
                "Add detailed logging and monitoring",
                "Create failure notification and escalation procedures"
            ])
        
        if build_time > 1200:  # 20 minutes
            plan["immediate_actions"].extend([
                "Enable parallel job execution",
                "Implement dependency caching",
                "Optimize Docker image layers"
            ])
        
        # Short-term improvements
        plan["short_term_improvements"].extend([
            "Implement automated quality gates",
            "Add security scanning integration",
            "Set up performance regression detection",
            "Create deployment automation"
        ])
        
        # Long-term optimizations
        plan["long_term_optimizations"].extend([
            "Implement advanced deployment strategies (blue-green, canary)",
            "Add comprehensive observability and analytics",
            "Create self-healing pipeline capabilities",
            "Implement AI-powered optimization"
        ])
        
        # Expected benefits
        plan["expected_benefits"] = {
            "build_time_reduction": "40-60%",
            "success_rate_improvement": "15-25%",
            "deployment_frequency": "3-5x increase",
            "mean_time_to_recovery": "50-70% reduction"
        }
        
        return plan


# Convenience functions for prompt usage
def get_pipeline_optimization_prompt(pipeline: Dict, metrics: Dict, requirements: Dict) -> str:
    """Get formatted pipeline optimization prompt"""
    
    prompt = CIPrompts.PIPELINE_OPTIMIZATION
    return prompt.user_prompt_template.format(
        current_pipeline=pipeline,
        performance_metrics=metrics,
        build_requirements=requirements,
        deployment_targets={},
        quality_requirements={},
        constraints={}
    )


def get_deployment_strategy_prompt(architecture: Dict, environments: List, requirements: Dict) -> str:
    """Get formatted deployment strategy prompt"""
    
    prompt = CIPrompts.DEPLOYMENT_STRATEGY
    return prompt.user_prompt_template.format(
        application_architecture=architecture,
        environments=environments,
        release_requirements=requirements,
        risk_tolerance="medium",
        compliance_requirements={},
        current_challenges=[]
    )


def get_quality_gates_prompt(project: Dict, quality_reqs: Dict, testing_strategy: Dict) -> str:
    """Get formatted quality gates prompt"""
    
    prompt = CIPrompts.QUALITY_GATES
    return prompt.user_prompt_template.format(
        project_characteristics=project,
        quality_requirements=quality_reqs,
        testing_strategy=testing_strategy,
        risk_assessment={},
        team_constraints={},
        compliance_needs={}
    )
