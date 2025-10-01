"""
NEO Framework - Integration Test
Tests the complete workflow from parsing to test generation
"""

import requests
import json
import time
from typing import Dict, Any


class NEOIntegrationTest:
    """Integration test for NEO Framework"""

    def __init__(self):
        self.base_urls = {
            "core": "http://localhost:8000",
            "parser": "http://localhost:8001",
            "generator": "http://localhost:8002",
        }
        self.test_project = {
            "url": "https://httpbin.org/html",
            "name": "Integration Test Project",
            "credentials": {"username": "testuser", "password": "testpass"},
            "documentation": {"requirements": "Sample requirements document"},
            "settings": {"parsing_level": "deep", "test_types": ["e2e", "api"]},
        }

    def test_health_checks(self) -> bool:
        """Test all services are healthy"""
        print("🏥 Testing service health...")

        for service, url in self.base_urls.items():
            try:
                response = requests.get(f"{url}/health", timeout=5)
                if response.status_code == 200:
                    print(f"✅ {service} service is healthy")
                else:
                    print(f"❌ {service} service returned {response.status_code}")
                    return False
            except Exception as e:
                print(f"❌ {service} service is not responding: {e}")
                return False

        return True

    def test_ai_analysis(self) -> Dict[str, Any]:
        """Test AI analysis in neo-core"""
        print("\n🤖 Testing AI analysis...")

        try:
            response = requests.post(
                f"{self.base_urls['core']}/analyze-project",
                json=self.test_project,
                timeout=30,
            )

            if response.status_code == 200:
                result = response.json()
                print("✅ AI analysis successful")
                return result
            else:
                print(f"❌ AI analysis failed: {response.status_code}")
                return {}

        except Exception as e:
            print(f"❌ AI analysis error: {e}")
            return {}

    def test_web_parsing(self) -> Dict[str, Any]:
        """Test web parsing in neo-parser"""
        print("\n🌐 Testing web parsing...")

        try:
            response = requests.post(
                f"{self.base_urls['parser']}/parse-web",
                json={
                    "url": self.test_project["url"],
                    "parse_level": self.test_project["settings"]["parsing_level"],
                },
                timeout=30,
            )

            if response.status_code == 200:
                result = response.json()
                print("✅ Web parsing successful")
                return result.get("data", {})
            else:
                print(f"❌ Web parsing failed: {response.status_code}")
                return {}

        except Exception as e:
            print(f"❌ Web parsing error: {e}")
            return {}

    def test_test_generation(
        self, project_data: Dict[str, Any], test_plan: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Test test generation in neo-generator"""
        print("\n🧪 Testing test generation...")

        try:
            response = requests.post(
                f"{self.base_urls['generator']}/generate-advanced-tests",
                json={
                    "project_data": project_data,
                    "test_plan": test_plan,
                    "framework": "python_selenium",
                    "output_dir": "integration_tests_output",
                },
                timeout=30,
            )

            if response.status_code == 200:
                result = response.json()
                print("✅ Test generation successful")
                return result
            else:
                print(f"❌ Test generation failed: {response.status_code}")
                return {}

        except Exception as e:
            print(f"❌ Test generation error: {e}")
            return {}

    def test_complete_workflow(self) -> bool:
        """Test complete workflow from start to finish"""
        print("🚀 Testing complete NEO Framework workflow")
        print("=" * 60)

        # Step 1: Health checks
        if not self.test_health_checks():
            print("❌ Health checks failed - stopping test")
            return False

        # Step 2: AI Analysis
        ai_result = self.test_ai_analysis()
        if not ai_result:
            print("❌ AI analysis failed - stopping test")
            return False

        # Step 3: Web Parsing
        parsed_data = self.test_web_parsing()
        if not parsed_data:
            print("❌ Web parsing failed - stopping test")
            return False

        # Step 4: Test Generation
        test_plan = ai_result.get("test_plan", {})
        if not test_plan:
            # Create fallback test plan
            test_plan = {
                "test_types": ["e2e", "api"],
                "test_scenarios": [
                    {
                        "name": "Basic Navigation",
                        "description": "Test basic page navigation",
                        "steps": ["Navigate to page", "Verify elements"],
                        "expected_result": "Page loads successfully",
                    }
                ],
                "timestamp": "2024-01-01T00:00:00Z",
            }

        generation_result = self.test_test_generation(parsed_data, test_plan)
        if not generation_result:
            print("❌ Test generation failed - stopping test")
            return False

        # Step 5: Verify results
        print("\n📊 Integration Test Results:")
        print(f"✅ AI Analysis: {ai_result.get('status', 'unknown')}")
        print(
            f"✅ Web Parsing: {parsed_data.get('metadata', {}).get('status', 'unknown')}"
        )
        print(f"✅ Test Generation: {generation_result.get('status', 'unknown')}")
        print(f"📁 Generated files: {generation_result.get('total_files', 0)}")

        # Save results
        self.save_integration_results(ai_result, parsed_data, generation_result)

        print("\n🎉 Complete workflow test successful!")
        return True

    def save_integration_results(
        self,
        ai_result: Dict[str, Any],
        parsed_data: Dict[str, Any],
        generation_result: Dict[str, Any],
    ):
        """Save integration test results"""
        results = {
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "test_project": self.test_project,
            "ai_analysis": ai_result,
            "parsed_data": parsed_data,
            "generation_result": generation_result,
            "status": "success",
        }

        with open("integration_test_results.json", "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)

        print("📋 Results saved to integration_test_results.json")


def main():
    """Run integration test"""
    print("🧪 NEO Framework - Integration Test Suite")
    print("=" * 60)

    # Wait a moment for services to start
    print("⏳ Waiting for services to start...")
    time.sleep(3)

    # Run integration test
    integration_test = NEOIntegrationTest()
    success = integration_test.test_complete_workflow()

    if success:
        print("\n✅ All integration tests passed!")
        return 0
    else:
        print("\n❌ Integration tests failed!")
        return 1


if __name__ == "__main__":
    exit(main())
