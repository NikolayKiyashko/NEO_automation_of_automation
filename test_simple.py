import requests
import json

# Тест простого эндпоинта
print("Тестируем корневой эндпоинт...")
try:
    response = requests.get("http://localhost:8000/")
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {response.json()}")
except Exception as e:
    print(f"Ошибка: {e}")

print("\nТестируем эндпоинт анализа...")
try:
    response = requests.post("http://localhost:8000/analyze-website", json={
        "url": "https://nkiyashko.ru",
        "analysis_level": "basic",
        "max_pages": 1,
        "headless": True
    })
    print(f"Статус: {response.status_code}")
    if response.status_code != 200:
        print(f"Ответ: {response.text}")
    else:
        result = response.json()
        print(f"Успех! Статус анализа: {result.get('status', 'unknown')}")
except Exception as e:
    print(f"Ошибка: {e}")
