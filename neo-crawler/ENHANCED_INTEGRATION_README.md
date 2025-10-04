# NEO Framework - Enhanced Integration

## [START] Улучшенная integration краулера и парсера

Система автоматического analysisа веб-сайтов с максимальным сбором данных для генерации пользовательских сценариев.

## [INFO] Возможности

### [OK] Автоматический сбор данных
- **Краулинг**: Находит и обходит все страницы сайта
- **Parsing**: Детально analysisирует каждую страницу
- **Integration**: Объединяет данные от обоих serviceов

### [OK] Глубокий analysis
- **3 уровня analysisа**: basic, standard, deep
- **Извлечение форм**: Все формы и их поля
- **Извлечение элементов**: Интерактивные элементы
- **Извлечение ссылок**: Навигационная структура
- **Метаданные**: Заголовки, описания, ключевые слова

### [OK] Generation сценариев
- **Навигация**: Исследование структуры сайта
- **Работа с формами**: Заполнение и отправка
- **Поиск и фильтрация**: Использование поисковых функций
- **Адаптивность**: Testing на разных устройствах

## [TOOL] Использование

### Быстрый analysis
```bash
python quick_integration.py https://example.com
```

### Детальный analysis
```bash
python run_enhanced_integration.py https://example.com 10 standard
```

### Параметры
- `URL` - адрес сайта для analysisа
- `max_pages` - максимальное количество страниц (по умолчанию: 10)
- `depth` - глубина analysisа: basic, standard, deep (по умолчанию: standard)

## [STATS] Результаты

### JSON файлы
- `enhanced_analysis_[site].json` - полные результаты analysisа
- Детальная информация о каждой странице
- Сгенерированные пользовательские сценарии
- Статистика и метрики

### Консольный вывод
- Прогресс выполнения
- Краткая сводка результатов
- Список пользовательских сценариев
- Точки взаимодействия пользователя

## [FIX] Архитектура

### Компоненты
1. **EnhancedCrawlerIntegrationManager** - основной менеджер интеграции
2. **NEOWebCrawler** - краулер для обхода страниц
3. **NEO-Parser** - парсер для analysisа контента
4. **DataExtractor** - извлечение структурированных данных

### Процесс работы
1. **Краулинг** - обход сайта и сбор страниц
2. **Parsing** - детальный analysis каждой страницы
3. **Analysis** - агрегация и analysis собранных данных
4. **Generation** - createdие пользовательских сценариев

## 📈 Метрики

### Собираемые данные
- Количество страниц
- Количество форм
- Количество интерактивных элементов
- Количество ссылок
- Время выполнения
- Successсть parsingа

### Пользовательские сценарии
- Приоритет (high, medium, low)
- Описание шагов
- Ожидаемые элементы
- Бизнес-ценность

## [START] Примеры использования

### Analysis простого сайта
```bash
python quick_integration.py https://example.com
```

### Глубокий analysis API
```bash
python run_enhanced_integration.py https://httpbin.org 20 deep
```

### Analysis GitHub
```bash
python run_enhanced_integration.py https://github.com 15 standard
```

## [CHECK] Требования

### Serviceы
- NEO-Parser (порт 8001)
- NEO-Crawler (порт 8005)

### Зависимости
- Python 3.11+
- requests
- asyncio
- json

## 📝 Логи

### Уровни логирования
- `[INTEGRATION]` - общий процесс интеграции
- `[STEP X]` - этапы выполнения
- `[PARSE]` - процесс parsingа
- `[OK]` - successе execution
- `[WARNING]` - предупреждения
- `[ERROR]` - ошибки

## [TARGET] Результаты

### Пример вывода
```
[RESULTS] Результаты analysisа:
  Страниц: 5
  Форм: 1
  Элементов: 6347
  Ссылок: 1464
  Сценариев: 3
  Время: 24.2с

[SCENARIOS] Сценарии:
  1. Навигация по сайту
  2. Взаимодействие с формами
  3. Адаптивный дизайн
```

## [FIX] Setup

### Configuration serviceов
```python
integration = EnhancedCrawlerIntegrationManager(
    crawler_url="http://localhost:8005",
    parser_url="http://localhost:8001"
)
```

### Параметры analysisа
```python
results = await integration.full_website_analysis(
    start_url="https://example.com",
    max_pages=10,
    stealth_mode=True,
    analysis_depth="standard"
)
```

## 📚 Документация

- [NEO-Parser README](../neo-parser/README.md)
- [NEO-Crawler README](./README.md)
- [API Reference](../docs/API_REFERENCE.md)

## 🤝 Поддержка

При возникновении проблем:
1. Проверьте доступность serviceов
2. Убедитесь в корректности URL
3. Проверьте логи на наличие ошибок
4. Обратитесь к документации

---

**NEO Framework** - Продвинутая система автоматизации тестирования веб-приложений
