# 🎬 NEO Framework - Demo Guide

## Демонстрация возможностей

### [START] Быстрый старт (30 секунд)

```bash
# 1. Start всей инфраструктуры
docker-compose up -d

# 2. Ожидание startа serviceов
sleep 30

# 3. Start интерактивного workflow
python follow_the_white_rabbit.py
```

### [TARGET] Что происходит в демо:

1. **Check здоровья serviceов** [OK]
   - 5 микроserviceов NEO
   - 2 внешних serviceа (Allure, Selenium Hub)

2. **Сбор данных проекта** [INFO]
   - URL сайта для analysisа
   - Дополнительные параметры (опционально)

3. **Parsing веб-сайта** [PARSE]
   - Stealth режим
   - Обход защиты от ботов
   - Analysis структуры сайта

4. **Generation enterprise фреймворка** [BUILD]
   - Page Object Model
   - Тестовые файлы
   - Configuration
   - Docker файлы
   - CI/CD пайплайны

5. **Подготовка к выполнению тестов** 🧪
   - Список createdных файлов
   - Инструкции по startу

### [STATS] Результат демо:

```
generated_framework/
├── src/
│   ├── config/framework_config.py
│   ├── pages/login_page.py
│   ├── locators/locator_factory.py
│   └── utils/
├── tests/
│   ├── conftest.py
│   ├── test_login.py
│   └── test_homepage.py
├── config/
│   ├── dev.yaml
│   ├── staging.yaml
│   ├── prod.yaml
│   └── local.yaml
├── requirements.txt
└── setup.py
```

### 🎭 Сценарии демонстрации:

#### Сценарий 1: Новый проект
```bash
python follow_the_white_rabbit.py
# Выберите: new
# Введите: example.com
# Результат: Полный enterprise фреймворк
```

#### Сценарий 2: Существующий проект
```bash
python follow_the_white_rabbit.py
# Выберите: existing
# Введите: путь к проекту
# Результат: Улучшение существующего фреймворка
```

### [FIX] Технические детали демо:

- **Время startа**: ~30 секунд
- **Время parsingа**: ~5-10 секунд
- **Время генерации**: ~10-15 секунд
- **Общее время**: ~1-2 минуты

### 📈 Метрики производительности:

- **Serviceы**: 5 микроserviceов
- **Контейнеры**: 7 Docker контейнеров
- **Шаблоны**: 50+ Jinja2 шаблонов
- **Generation**: 12+ файлов за раз
- **Тесты**: 2 готовых теста

### [TARGET] Ключевые особенности демо:

1. **Интерактивность** - пошаговое руководство
2. **Валидация** - check входных данных
3. **Обработка ошибок** - graceful degradation
4. **Прогресс-бары** - визуальная обратная связь
5. **Красивый вывод** - Rich консольный интерфейс

### [START] Готовые команды для демо:

```bash
# Полная демонстрация
docker-compose up -d && sleep 30 && python follow_the_white_rabbit.py

# Check здоровья
python quick_health_check.py

# Остановка
docker-compose down
```

### [SUCCESS] Заключение демо:

**NEO Framework** демонстрирует:
- [OK] Современную микроserviceную архитектуру
- [OK] Полную автоматизацию тестирования
- [OK] Enterprise-grade возможности
- [OK] Готовность к продакшену

**"You have taken the red pill. Welcome to the real world of test automation!"** 🐰

---

*NEO Framework - Enterprise Test Automation Framework*
