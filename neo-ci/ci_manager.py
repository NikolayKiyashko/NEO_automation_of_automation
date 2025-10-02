"""
NEO CI - CI/CD Management Module
"""

import os
import yaml
import json
from pathlib import Path
from typing import Dict, Any, List, Optional
import tempfile
import subprocess


class CIManager:
    """CI/CD pipeline manager for multiple platforms"""

    def __init__(self):
        """Initialize CI manager"""
        self.supported_platforms = {
            "github": {
                "name": "GitHub Actions",
                "config_file": ".github/workflows/neo-tests.yml",
                "template": "github_actions_template.yml",
            },
            "gitlab": {
                "name": "GitLab CI",
                "config_file": ".gitlab-ci.yml",
                "template": "gitlab_ci_template.yml",
            },
            "jenkins": {
                "name": "Jenkins",
                "config_file": "Jenkinsfile",
                "template": "jenkinsfile_template",
            },
            "azure": {
                "name": "Azure DevOps",
                "config_file": "azure-pipelines.yml",
                "template": "azure_pipelines_template.yml",
            },
        }

        # Store pipeline configurations
        self.pipelines = {}

    def get_supported_platforms(self) -> Dict[str, Any]:
        """Get supported CI platforms"""
        return self.supported_platforms

    def create_pipeline(
        self,
        pipeline_id: str,
        project_name: str,
        repository_url: Optional[str],
        branch: str,
        test_framework: str,
        test_directory: str,
        ci_platform: str,
        triggers: List[str],
        environment_vars: Optional[Dict[str, str]],
        notifications: Optional[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """Create CI/CD pipeline configuration"""

        try:
            if ci_platform not in self.supported_platforms:
                return {
                    "success": False,
                    "error": f"Unsupported CI platform: {ci_platform}",
                }

            platform_info = self.supported_platforms[ci_platform]

            # Generate configuration
            config_content = self._generate_config_content(
                ci_platform=ci_platform,
                project_name=project_name,
                test_framework=test_framework,
                test_directory=test_directory,
                triggers=triggers,
                environment_vars=environment_vars,
                notifications=notifications,
            )

            # Create output directory
            output_dir = Path(f"pipelines/{pipeline_id}")
            output_dir.mkdir(parents=True, exist_ok=True)

            # Save configuration file
            config_file = output_dir / platform_info["config_file"].split("/")[-1]
            config_file.write_text(config_content)

            # Generate additional files
            additional_files = self._generate_additional_files(
                ci_platform, test_framework, output_dir
            )

            # Store pipeline configuration
            self.pipelines[pipeline_id] = {
                "project_name": project_name,
                "repository_url": repository_url,
                "branch": branch,
                "test_framework": test_framework,
                "test_directory": test_directory,
                "ci_platform": ci_platform,
                "config_file": str(config_file),
                "output_directory": str(output_dir),
            }

            return {
                "success": True,
                "config_files": [str(config_file)] + additional_files,
                "setup_instructions": self._generate_setup_instructions(
                    ci_platform, platform_info["config_file"]
                ),
            }

        except Exception as e:
            return {"success": False, "error": str(e)}

    def _generate_config_content(
        self,
        ci_platform: str,
        project_name: str,
        test_framework: str,
        test_directory: str,
        triggers: List[str],
        environment_vars: Optional[Dict[str, str]],
        notifications: Optional[Dict[str, Any]],
    ) -> str:
        """Generate CI configuration content"""

        if ci_platform == "github":
            return self._generate_github_actions_config(
                project_name, test_framework, test_directory, triggers, environment_vars
            )
        elif ci_platform == "gitlab":
            return self._generate_gitlab_ci_config(
                project_name, test_framework, test_directory, triggers, environment_vars
            )
        elif ci_platform == "jenkins":
            return self._generate_jenkinsfile_config(
                project_name, test_framework, test_directory, environment_vars
            )
        elif ci_platform == "azure":
            return self._generate_azure_pipelines_config(
                project_name, test_framework, test_directory, triggers, environment_vars
            )
        else:
            raise ValueError(f"Unsupported platform: {ci_platform}")

    def _generate_github_actions_config(
        self,
        project_name: str,
        test_framework: str,
        test_directory: str,
        triggers: List[str],
        environment_vars: Optional[Dict[str, str]],
    ) -> str:
        """Generate GitHub Actions workflow"""

        # Convert triggers
        github_triggers = []
        if "push" in triggers:
            github_triggers.append("push")
        if "pull_request" in triggers:
            github_triggers.append("pull_request")

        config = {
            "name": f"{project_name} - NEO Tests",
            "on": github_triggers,
            "jobs": {
                "test": {
                    "runs-on": "ubuntu-latest",
                    "steps": [{"name": "Checkout code", "uses": "actions/checkout@v3"}],
                }
            },
        }

        # Add environment variables
        if environment_vars:
            config["jobs"]["test"]["env"] = environment_vars

        # Add framework-specific steps
        if test_framework.startswith("python"):
            config["jobs"]["test"]["steps"].extend(
                [
                    {
                        "name": "Set up Python",
                        "uses": "actions/setup-python@v4",
                        "with": {"python-version": "3.11"},
                    },
                    {
                        "name": "Install dependencies",
                        "run": f"cd {test_directory} && pip install -r requirements.txt",
                    },
                    {
                        "name": "Run tests",
                        "run": f"cd {test_directory} && pytest -v --json-report --json-report-file=test_results.json",
                    },
                ]
            )
        else:  # JavaScript
            config["jobs"]["test"]["steps"].extend(
                [
                    {
                        "name": "Set up Node.js",
                        "uses": "actions/setup-node@v3",
                        "with": {"node-version": "18"},
                    },
                    {
                        "name": "Install dependencies",
                        "run": f"cd {test_directory} && npm install",
                    },
                    {"name": "Run tests", "run": f"cd {test_directory} && npm test"},
                ]
            )

        # Add test results upload
        config["jobs"]["test"]["steps"].append(
            {
                "name": "Upload test results",
                "uses": "actions/upload-artifact@v3",
                "if": "always()",
                "with": {
                    "name": "test-results",
                    "path": f"{test_directory}/test_results.json",
                },
            }
        )

        return yaml.dump(config, default_flow_style=False, sort_keys=False)

    def _generate_gitlab_ci_config(
        self,
        project_name: str,
        test_framework: str,
        test_directory: str,
        triggers: List[str],
        environment_vars: Optional[Dict[str, str]],
    ) -> str:
        """Generate GitLab CI configuration"""

        config = {
            "stages": ["test"],
            "variables": environment_vars or {},
            "test_job": {
                "stage": "test",
                "script": [],
                "artifacts": {
                    "reports": {"junit": f"{test_directory}/test_results.xml"},
                    "paths": [f"{test_directory}/test_results.json"],
                    "when": "always",
                },
            },
        }

        # Add framework-specific configuration
        if test_framework.startswith("python"):
            config["test_job"]["image"] = "python:3.11"
            config["test_job"]["before_script"] = [
                f"cd {test_directory}",
                "pip install -r requirements.txt",
            ]
            config["test_job"]["script"] = [
                "pytest -v --json-report --json-report-file=test_results.json --junitxml=test_results.xml"
            ]
        else:  # JavaScript
            config["test_job"]["image"] = "node:18"
            config["test_job"]["before_script"] = [
                f"cd {test_directory}",
                "npm install",
            ]
            config["test_job"]["script"] = ["npm test"]

        return yaml.dump(config, default_flow_style=False, sort_keys=False)

    def _generate_jenkinsfile_config(
        self,
        project_name: str,
        test_framework: str,
        test_directory: str,
        environment_vars: Optional[Dict[str, str]],
    ) -> str:
        """Generate Jenkinsfile"""

        env_vars = ""
        if environment_vars:
            env_vars = "\n".join(
                [f"        {k} = '{v}'" for k, v in environment_vars.items()]
            )

        if test_framework.startswith("python"):
            jenkinsfile = f"""pipeline {{
    agent any
    
    environment {{
{env_vars}
    }}
    
    stages {{
        stage('Setup') {{
            steps {{
                dir('{test_directory}') {{
                    sh 'python -m venv venv'
                    sh '. venv/bin/activate && pip install -r requirements.txt'
                }}
            }}
        }}
        
        stage('Test') {{
            steps {{
                dir('{test_directory}') {{
                    sh '. venv/bin/activate && pytest -v --json-report --json-report-file=test_results.json --junitxml=test_results.xml'
                }}
            }}
            post {{
                always {{
                    junit '{test_directory}/test_results.xml'
                    archiveArtifacts artifacts: '{test_directory}/test_results.json', allowEmptyArchive: true
                }}
            }}
        }}
    }}
}}"""
        else:  # JavaScript
            jenkinsfile = f"""pipeline {{
    agent any
    
    environment {{
{env_vars}
    }}
    
    stages {{
        stage('Setup') {{
            steps {{
                dir('{test_directory}') {{
                    sh 'npm install'
                }}
            }}
        }}
        
        stage('Test') {{
            steps {{
                dir('{test_directory}') {{
                    sh 'npm test'
                }}
            }}
        }}
    }}
}}"""

        return jenkinsfile

    def _generate_azure_pipelines_config(
        self,
        project_name: str,
        test_framework: str,
        test_directory: str,
        triggers: List[str],
        environment_vars: Optional[Dict[str, str]],
    ) -> str:
        """Generate Azure Pipelines configuration"""

        config = {
            "trigger": ["main"] if "push" in triggers else [],
            "pr": ["main"] if "pull_request" in triggers else [],
            "pool": {"vmImage": "ubuntu-latest"},
            "variables": environment_vars or {},
            "steps": [],
        }

        if test_framework.startswith("python"):
            config["steps"] = [
                {"task": "UsePythonVersion@0", "inputs": {"versionSpec": "3.11"}},
                {
                    "script": f"cd {test_directory} && pip install -r requirements.txt",
                    "displayName": "Install dependencies",
                },
                {
                    "script": f"cd {test_directory} && pytest -v --json-report --json-report-file=test_results.json --junitxml=test_results.xml",
                    "displayName": "Run tests",
                },
                {
                    "task": "PublishTestResults@2",
                    "inputs": {
                        "testResultsFiles": f"{test_directory}/test_results.xml",
                        "testRunTitle": "Python Tests",
                    },
                },
            ]
        else:  # JavaScript
            config["steps"] = [
                {"task": "NodeTool@0", "inputs": {"versionSpec": "18.x"}},
                {
                    "script": f"cd {test_directory} && npm install",
                    "displayName": "Install dependencies",
                },
                {
                    "script": f"cd {test_directory} && npm test",
                    "displayName": "Run tests",
                },
            ]

        return yaml.dump(config, default_flow_style=False, sort_keys=False)

    def _generate_additional_files(
        self, ci_platform: str, test_framework: str, output_dir: Path
    ) -> List[str]:
        """Generate additional files needed for CI"""
        additional_files = []

        # Generate README with setup instructions
        readme_content = f"""# CI/CD Setup for {ci_platform.title()}

## Generated by NEO Framework

This directory contains the CI/CD configuration for running tests with {test_framework}.

### Setup Instructions

1. Copy the configuration file to your repository root
2. Commit and push the changes
3. The pipeline will automatically run on the configured triggers

### Configuration Files

- Main configuration: See the generated config file
- Test framework: {test_framework}

### Generated by NEO Framework
This configuration was automatically generated by the NEO Universal Testing Framework.
"""

        readme_file = output_dir / "README.md"
        readme_file.write_text(readme_content)
        additional_files.append(str(readme_file))

        return additional_files

    def _generate_setup_instructions(
        self, ci_platform: str, config_file_path: str
    ) -> List[str]:
        """Generate setup instructions for the CI platform"""

        instructions = [
            f"1. Copy the generated configuration file to your repository",
            f"2. Place it at: {config_file_path}",
            f"3. Commit and push the changes to your repository",
            f"4. The {ci_platform} pipeline will automatically start",
        ]

        if ci_platform == "github":
            instructions.extend(
                [
                    "5. Go to your GitHub repository",
                    "6. Click on 'Actions' tab to see the workflow runs",
                    "7. Configure any required secrets in repository settings",
                ]
            )
        elif ci_platform == "gitlab":
            instructions.extend(
                [
                    "5. Go to your GitLab project",
                    "6. Click on 'CI/CD' > 'Pipelines' to see runs",
                    "7. Configure variables in project settings if needed",
                ]
            )
        elif ci_platform == "jenkins":
            instructions.extend(
                [
                    "5. Configure Jenkins to monitor your repository",
                    "6. Set up webhook or polling for automatic triggers",
                    "7. Install required plugins (Pipeline, Git, etc.)",
                ]
            )
        elif ci_platform == "azure":
            instructions.extend(
                [
                    "5. Go to Azure DevOps project",
                    "6. Create new pipeline from existing YAML",
                    "7. Configure service connections if needed",
                ]
            )

        return instructions

    def generate_config(
        self,
        ci_platform: str,
        test_framework: str,
        test_directory: str = "tests",
        environment_vars: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        """Generate CI configuration without creating pipeline"""

        try:
            config_content = self._generate_config_content(
                ci_platform=ci_platform,
                project_name="Generated Config",
                test_framework=test_framework,
                test_directory=test_directory,
                triggers=["push", "pull_request"],
                environment_vars=environment_vars,
                notifications=None,
            )

            platform_info = self.supported_platforms[ci_platform]

            return {
                "success": True,
                "config_content": config_content,
                "config_file_path": platform_info["config_file"],
                "setup_instructions": self._generate_setup_instructions(
                    ci_platform, platform_info["config_file"]
                ),
            }

        except Exception as e:
            return {"success": False, "error": str(e)}

    def validate_config(self, ci_platform: str, config_content: str) -> Dict[str, Any]:
        """Validate CI configuration"""

        try:
            if ci_platform in ["github", "gitlab", "azure"]:
                # Try to parse as YAML
                yaml.safe_load(config_content)
                return {"valid": True, "message": "Configuration is valid YAML"}
            elif ci_platform == "jenkins":
                # Basic validation for Jenkinsfile
                if "pipeline" in config_content and "stages" in config_content:
                    return {"valid": True, "message": "Jenkinsfile appears to be valid"}
                else:
                    return {
                        "valid": False,
                        "error": "Jenkinsfile must contain 'pipeline' and 'stages'",
                    }

        except yaml.YAMLError as e:
            return {"valid": False, "error": f"Invalid YAML: {str(e)}"}
        except Exception as e:
            return {"valid": False, "error": str(e)}

    def get_pipeline_details(self, pipeline_id: str) -> Dict[str, Any]:
        """Get detailed pipeline information"""

        if pipeline_id not in self.pipelines:
            return {"error": "Pipeline not found"}

        pipeline_config = self.pipelines[pipeline_id]

        return {
            "configuration": pipeline_config,
            "files": self._list_pipeline_files(pipeline_id),
            "status": "active",
        }

    def _list_pipeline_files(self, pipeline_id: str) -> List[str]:
        """List files in pipeline directory"""

        pipeline_dir = Path(f"pipelines/{pipeline_id}")
        if pipeline_dir.exists():
            return [str(f) for f in pipeline_dir.glob("*")]
        return []

    async def execute_pipeline(self, pipeline_id: str) -> Dict[str, Any]:
        """Execute pipeline (simulation)"""

        # This is a simulation - in real implementation,
        # this would trigger the actual CI platform

        try:
            pipeline_config = self.pipelines.get(pipeline_id)
            if not pipeline_config:
                return {"success": False, "error": "Pipeline not found"}

            # Simulate pipeline execution
            import asyncio

            await asyncio.sleep(2)  # Simulate execution time

            return {
                "success": True,
                "message": "Pipeline executed successfully",
                "execution_time": 2.0,
            }

        except Exception as e:
            return {"success": False, "error": str(e)}

    def delete_pipeline(self, pipeline_id: str):
        """Delete pipeline and its files"""

        # Remove pipeline directory
        pipeline_dir = Path(f"pipelines/{pipeline_id}")
        if pipeline_dir.exists():
            import shutil

            shutil.rmtree(pipeline_dir)

        # Remove from pipelines dict
        if pipeline_id in self.pipelines:
            del self.pipelines[pipeline_id]
