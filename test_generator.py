import requests
import json

# Test data
test_data = {
    "project_name": "example",
    "framework_type": "enterprise",
    "testing_frameworks": ["selenium"],
    "include_email_integration": True,
    "include_api_testing": True,
    "include_docker": True,
    "output_dir": "./test_output",
    "project_data": {},
    "test_plan": {}
}

print("Sending request to generator...")
print(f"Data: {json.dumps(test_data, indent=2)}")

# Send request
response = requests.post(
    "http://localhost:8002/generate-enterprise-framework",
    json=test_data
)

print(f"Status: {response.status_code}")
print(f"Response: {response.text}")

# Also check health
health_response = requests.get("http://localhost:8002/health")
print(f"Health Status: {health_response.status_code}")
print(f"Health Response: {health_response.text}")
