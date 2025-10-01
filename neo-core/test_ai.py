"""
Test script for NEO Core AI Analyzer
"""

import yaml
import json
from ai_analyzer import AIAnalyzer

def test_ai_analyzer():
    """Test AI analyzer with sample configuration"""
    
    # Load test configuration
    with open('test_config.yaml', 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    
    print("🧪 Testing NEO Core AI Analyzer")
    print("=" * 50)
    
    # Test without OpenAI API key (fallback mode)
    print("\n1. Testing fallback mode (no API key)...")
    try:
        analyzer = AIAnalyzer(openai_api_key="")
    except ValueError as e:
        print(f"✅ Expected error: {e}")
    
    # Test with mock API key
    print("\n2. Testing with mock API key...")
    try:
        analyzer = AIAnalyzer(openai_api_key="mock-key")
        
        # Prepare project data
        project_data = {
            "name": config["project"]["name"],
            "url": config["project"]["url"],
            "credentials": config.get("credentials", {}),
            "documentation": config.get("documentation", {}),
            "settings": config.get("settings", {})
        }
        
        print(f"📊 Analyzing project: {project_data['name']}")
        print(f"🌐 URL: {project_data['url']}")
        
        # Analyze project
        result = analyzer.analyze_project(project_data)
        
        print(f"\n📋 Analysis Result:")
        print(f"Status: {result['status']}")
        
        if result['status'] == 'success':
            test_plan = result['test_plan']
            print(f"\n🎯 Test Plan:")
            print(f"Priority: {test_plan['priority']}")
            print(f"Estimated Time: {test_plan['estimated_time']}")
            print(f"Test Types: {', '.join(test_plan['test_types'])}")
            
            print(f"\n🛤️ Critical Paths:")
            for path in test_plan['critical_paths']:
                print(f"  - {path}")
            
            print(f"\n🔗 API Endpoints:")
            for endpoint in test_plan['api_endpoints']:
                print(f"  - {endpoint}")
            
            print(f"\n🎨 UI Elements:")
            for element in test_plan['ui_elements']:
                print(f"  - {element}")
            
            print(f"\n📜 Business Rules:")
            for rule in result['business_rules']:
                print(f"  - {rule}")
            
            print(f"\n📝 Test Scenarios:")
            for scenario in result['test_scenarios']:
                print(f"  - {scenario['name']}: {scenario['description']}")
        
        else:
            print(f"❌ Analysis failed: {result.get('error', 'Unknown error')}")
            if 'fallback' in result:
                print("🔄 Using fallback plan...")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "=" * 50)
    print("✅ Test completed!")

if __name__ == "__main__":
    test_ai_analyzer()
