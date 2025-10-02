# 🕵️ NEO Stealth Parser - Максимально незаметный парсер

## 🎯 Что это?

Супер-стелс парсер, который обходит практически все защиты от ботов:
- ✅ Cloudflare
- ✅ reCAPTCHA  
- ✅ Bot detection
- ✅ Rate limiting
- ✅ IP blocking
- ✅ Headless detection

## 🚀 Возможности

### 🛡️ Методы обхода защит
1. **CloudScraper** - быстрый обход Cloudflare
2. **Requests-HTML** - рендеринг JavaScript
3. **Undetected Chrome** - максимально незаметный Selenium

### 👤 Человекоподобное поведение
- Случайные задержки между действиями
- Реалистичные движения мыши
- Постепенная прокрутка страниц
- Имитация печати

### 🎭 Маскировка
- Ротация User-Agent'ов
- Поддержка прокси
- Скрытие автоматизации
- Реальные заголовки браузера

## 📦 Установка

```bash
# Установить зависимости
pip install -r requirements.txt

# Для Windows может потребоваться:
pip install --upgrade selenium undetected-chromedriver
```

## 🔧 Использование

### 1. Через API

```python
import requests

# Обычный парсинг
response = requests.post("http://localhost:8001/parse-web", json={
    "url": "https://example.com",
    "parse_level": "medium",
    "use_stealth": False
})

# Стелс-парсинг
response = requests.post("http://localhost:8001/parse-stealth", json={
    "url": "https://protected-site.com",
    "parse_level": "deep",
    "headless": True,
    "use_proxy": False
})
```

### 2. Прямое использование

```python
from stealth_web_parser import StealthWebParser

# Создание парсера
parser = StealthWebParser(
    headless=True,      # Скрытый режим
    use_proxy=False,    # Без прокси
    proxy_list=[]       # Список прокси
)

# Парсинг с автоматическим выбором метода
result = parser.parse_with_multiple_methods(
    url="https://example.com",
    parse_level="medium"  # basic, medium, deep
)

print(f"Успешный метод: {result['successful_method']}")
print(f"Данные: {result['data']}")
```

### 3. Настройка прокси

```python
# В stealth_config.py добавьте прокси:
FREE_PROXIES = [
    "123.456.789.0:8080",
    "987.654.321.0:3128"
]

# Или премиум прокси с авторизацией:
PREMIUM_PROXIES = [
    {
        "proxy": "premium.proxy.com:8080",
        "auth": {"username": "user", "password": "pass"}
    }
]
```

## 🧪 Тестирование

```bash
# Запуск тестов
python test_stealth_parser.py

# Тесты включают:
# - Базовый парсинг
# - Обход детектирования ботов  
# - Обход Cloudflare
# - Человекоподобное поведение
```

## ⚙️ Конфигурация

### Уровни парсинга:
- **basic** - только базовая информация
- **medium** - формы, кнопки, ссылки, навигация
- **deep** - + CSS, JavaScript, API endpoints

### Настройки безопасности:
```python
# В stealth_config.py
HUMAN_BEHAVIOR = {
    "min_delay": 1.5,           # Минимальная задержка
    "max_delay": 4.0,           # Максимальная задержка
    "typing_delay": 0.1,        # Задержка печати
    "scroll_delay": 0.5,        # Задержка прокрутки
}
```

## 🎯 Примеры использования

### Парсинг защищенного сайта
```python
parser = StealthWebParser(headless=False)  # Видимый браузер
result = parser.parse_with_multiple_methods(
    "https://bot.sannysoft.com/",  # Детектор ботов
    "medium"
)
```

### Обход Cloudflare
```python
parser = StealthWebParser()
html = parser._bypass_cloudflare("https://protected-site.com")
if html:
    print("Cloudflare обойден!")
```

### Массовый парсинг с прокси
```python
proxy_list = ["proxy1:8080", "proxy2:8080"]
parser = StealthWebParser(use_proxy=True, proxy_list=proxy_list)

urls = ["site1.com", "site2.com", "site3.com"]
for url in urls:
    result = parser.parse_with_multiple_methods(url)
    # Обработка результата
```

## 🚨 Важные предупреждения

### ⚠️ Этические соображения
- Используйте только для легальных целей
- Соблюдайте robots.txt
- Не перегружайте серверы
- Уважайте авторские права

### 🛡️ Безопасность
- Некоторые сайты могут заблокировать IP
- Используйте VPN при необходимости
- Тестируйте на собственных сайтах
- Делайте паузы между запросами

### 🔧 Технические ограничения
- Chrome должен быть установлен
- Может потребоваться много RAM
- Selenium работает медленнее обычных запросов
- Некоторые защиты все равно могут сработать

## 📊 Мониторинг

### Логи
Парсер пишет подробные логи:
```
INFO: Попытка парсинга через CloudScraper...
INFO: Cloudflare успешно обойден!
INFO: Загружаем страницу: https://example.com
```

### Метрики
```python
result = {
    "successful_method": "cloudscraper",
    "methods_tried": ["cloudscraper"],
    "data": {...},
    "metadata": {
        "timestamp": "2024-01-01T12:00:00Z",
        "parse_level": "medium"
    }
}
```

## 🔄 Обновления

Регулярно обновляйте:
- User-Agent'ы в `stealth_config.py`
- Chrome и ChromeDriver
- Список рабочих прокси
- Методы обхода защит

## 🆘 Устранение проблем

### Chrome не запускается
```bash
# Установите Chrome
# Windows: скачайте с google.com/chrome
# Linux: apt install google-chrome-stable
```

### Selenium не работает
```bash
pip uninstall selenium
pip install selenium==4.15.2
```

### Прокси не работают
```python
# Проверьте прокси:
import requests
response = requests.get("http://httpbin.org/ip", 
                       proxies={"http": "proxy:port"})
print(response.json())
```

## 📈 Производительность

### Скорость методов:
1. **CloudScraper** - ~2-5 секунд
2. **Requests-HTML** - ~10-15 секунд  
3. **Selenium** - ~20-30 секунд

### Оптимизация:
- Используйте headless режим
- Отключите изображения
- Кешируйте результаты
- Используйте пулы соединений

## 🤝 Вклад в проект

Приветствуются:
- Новые методы обхода
- Улучшения производительности
- Исправления багов
- Документация

---

**Помните: с большой силой приходит большая ответственность! 🕷️**
