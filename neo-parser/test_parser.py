"""
Test script for NEO Parser Service
"""

import json
from web_parser import WebParser
from document_parser import DocumentParser


def test_web_parser():
    """Test web parser with sample URL"""

    print("[WEB] Testing NEO Web Parser")
    print("=" * 50)

    parser = WebParser()

    # Test with a simple website
    test_url = "https://httpbin.org/html"

    print(f"\n[PARSE] Parsing URL: {test_url}")

    try:
        result = parser.parse_web_application(test_url, parse_level="deep")

        if "error" in result:
            print(f"[ERROR] Error: {result['error']}")
            return

        print(f"\n[SUCCESS] Parsing successful!")
        print(f"[INFO] Title: {result['basic_info']['title']}")
        print(f"[INFO] Domain: {result['basic_info']['domain']}")
        print(f"[INFO] Page size: {result['metadata']['page_size']} bytes")
        print(f"[INFO] Response time: {result['metadata']['response_time']:.2f}s")

        # Show elements found
        elements = result.get("elements", {})
        print(f"\n[ELEMENTS] Elements found:")
        for element_type, element_list in elements.items():
            if isinstance(element_list, list):
                print(f"  - {element_type}: {len(element_list)} items")
            elif isinstance(element_list, dict):
                print(f"  - {element_type}: {len(element_list)} items")

        # Show API endpoints
        api_endpoints = result.get("api_endpoints", [])
        if api_endpoints:
            print(f"\n[API] API Endpoints found:")
            for endpoint in api_endpoints[:5]:  # Show first 5
                print(f"  - {endpoint['method']} {endpoint['url']}")

        print(f"\n[SAVE] Full result saved to 'web_parse_result.json'")
        with open("web_parse_result.json", "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)

    except Exception as e:
        print(f"[ERROR] Error: {e}")


def test_document_parser():
    """Test document parser with sample files"""

    print("\n\n[DOC] Testing NEO Document Parser")
    print("=" * 50)

    parser = DocumentParser()

    # Test with different file types
    test_files = ["test_sample.txt", "test_sample.md"]

    # Create sample files for testing
    create_sample_files()

    for file_path in test_files:
        print(f"\n[PARSE] Parsing file: {file_path}")

        try:
            result = parser.parse_document(file_path)

            if result["status"] == "error":
                print(f"[ERROR] Error: {result['error']}")
                continue

            print(f"[SUCCESS] Parsing successful!")
            print(f"[INFO] Type: {result['type']}")
            print(f"[INFO] File size: {result['metadata']['file_size']} bytes")

            # Show content summary
            if result["type"] == "text":
                lines = result.get("lines", [])
                print(f"[INFO] Lines: {len(lines)}")
                if lines:
                    print(f"[INFO] First line: {lines[0][:50]}...")

            elif result["type"] == "markdown":
                headers = result.get("headers", [])
                links = result.get("links", [])
                print(f"[INFO] Headers: {len(headers)}")
                print(f"[INFO] Links: {len(links)}")

            print(f"[SAVE] Full result saved to '{file_path}_parse_result.json'")
            with open(f"{file_path}_parse_result.json", "w", encoding="utf-8") as f:
                json.dump(result, f, indent=2, ensure_ascii=False)

        except Exception as e:
            print(f"[ERROR] Error: {e}")


def create_sample_files():
    """Create sample files for testing"""

    # Create sample text file
    with open("test_sample.txt", "w", encoding="utf-8") as f:
        f.write(
            """Sample Test Document
====================

This is a sample text document for testing the NEO Parser.

Sections:
1. Introduction
2. Features
3. Usage
4. Conclusion

Features:
- Text parsing
- Line counting
- Header extraction
- Content analysis

Usage:
The parser can extract text content, count lines, and identify headers.

Conclusion:
This is a simple test document to verify parser functionality.
"""
        )

    # Create sample markdown file
    with open("test_sample.md", "w", encoding="utf-8") as f:
        f.write(
            """# NEO Parser Test Document

## Introduction

This is a sample **Markdown** document for testing the NEO Parser.

## Features

- Text parsing
- Header extraction
- Link detection
- Code block extraction

### Sub-features

1. **Bold text** support
2. *Italic text* support
3. `Code snippets` support

## Usage

The parser can extract:

- Headers at different levels
- Links like [GitHub](https://github.com)
- Code blocks:

```python
def hello_world():
    print("Hello, World!")
```

## Conclusion

This document tests various Markdown features.

> This is a blockquote for testing.

---

*End of document*
"""
        )


def main():
    """Run all tests"""
    print("🧪 NEO Parser Service - Test Suite")
    print("=" * 60)

    test_web_parser()
    test_document_parser()

    print("\n" + "=" * 60)
    print("[SUCCESS] All tests completed!")


if __name__ == "__main__":
    main()
