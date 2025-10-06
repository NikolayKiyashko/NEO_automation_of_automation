# 🗂️ Исправленная структура white_rabbit

## ✅ ПРАВИЛЬНАЯ СТРУКТУРА

```
white_rabbit/
├── frameworks/                          # 🎯 АКТИВНЫЕ ФРЕЙМВОРКИ
│   ├── python_framework/               # 🐍 Python фреймворк (новый)
│   │   ├── src/
│   │   │   ├── pages/
│   │   │   │   └── nkiyashko_main_page.py
│   │   │   ├── tests/
│   │   │   │   ├── smoke/
│   │   │   │   ├── functional/
│   │   │   │   ├── ui/
│   │   │   │   └── security/
│   │   │   ├── locators/
│   │   │   └── utils/
│   │   ├── requirements.txt
│   │   ├── pytest.ini
│   │   └── README.md
│   │
│   └── javascript_framework/           # 🟨 JavaScript фреймворк (новый)
│       ├── src/
│       │   ├── pages/
│       │   │   └── nkiyashko-main-page.js
│       │   ├── tests/
│       │   │   ├── smoke/
│       │   │   ├── functional/
│       │   │   ├── ui/
│       │   │   └── security/
│       │   ├── locators/
│       │   └── utils/
│       ├── package.json
│       ├── playwright.config.js
│       └── README.md
│
├── frameworks_backup/                   # 📦 БЭКАПЫ И СТАРЫЕ ВЕРСИИ
│   ├── python_framework_backup/        # 🐍 Бэкап старого Python фреймворка
│   ├── python_framework_old/           # 🐍 Старый Python фреймворк (src/)
│   └── javascript_framework_backup/    # 🟨 Бэкап старого JavaScript фреймворка
│
├── docker/                             # 🐳 Docker конфигурация
├── docs/                               # 📚 Документация
├── monitoring/                         # 📊 Мониторинг
├── reports/                            # 📈 Отчеты
├── scripts/                            # 🔧 Скрипты
├── test_data/                          # 🧪 Тестовые данные
├── requirements.txt                    # 🐍 Python зависимости (общие)
├── pytest.ini                         # 🐍 pytest конфигурация (общая)
└── README.md                           # 📖 Основная документация
```

## 🎯 КЛЮЧЕВЫЕ ИЗМЕНЕНИЯ

### ✅ ЧТО ИСПРАВЛЕНО:

1. **`frameworks/`** - содержит только АКТИВНЫЕ фреймворки:
   - `python_framework/` - новый Python фреймворк для nkiyashko.ru
   - `javascript_framework/` - новый JavaScript фреймворк для nkiyashko.ru

2. **`frameworks_backup/`** - содержит все бэкапы и старые версии:
   - `python_framework_backup/` - бэкап старого Python фреймворка
   - `python_framework_old/` - старый Python фреймворк (из src/)
   - `javascript_framework_backup/` - бэкап старого JavaScript фреймворка

3. **Удалены дублирующие папки:**
   - ❌ `src/` (перемещено в `frameworks_backup/python_framework_old/`)
   - ❌ `temp_existing/` (удалено)
   - ❌ `backups/` (перемещено в `frameworks_backup/`)

## 🚀 КАК ИСПОЛЬЗОВАТЬ

### **Для работы с Python фреймворком:**
```bash
cd white_rabbit/frameworks/python_framework
pip install -r requirements.txt
pytest -m smoke
```

### **Для работы с JavaScript фреймворком:**
```bash
cd white_rabbit/frameworks/javascript_framework
npm install
npm run test:smoke
```

### **Для доступа к старым версиям:**
```bash
# Старый Python фреймворк
cd white_rabbit/frameworks_backup/python_framework_old

# Бэкап старого Python фреймворка
cd white_rabbit/frameworks_backup/python_framework_backup

# Бэкап старого JavaScript фреймворка
cd white_rabbit/frameworks_backup/javascript_framework_backup
```

## 📊 СТАТИСТИКА СТРУКТУРЫ

- **Активные фреймворки:** 2 (Python + JavaScript)
- **Бэкапы:** 3 (старые версии сохранены)
- **Новых тестов:** 15 сценариев в каждом фреймворке
- **Селекторов:** 20+ готовых селекторов
- **Page Objects:** Полнофункциональные классы

## ✅ РЕЗУЛЬТАТ

Теперь структура логична и понятна:
- **`frameworks/`** - для активной работы
- **`frameworks_backup/`** - для хранения старых версий
- **Четкое разделение** между Python и JavaScript фреймворками
- **Все бэкапы сохранены** и доступны при необходимости

---

**Исправлено:** 6 октября 2025, 13:50
**Статус:** ✅ СТРУКТУРА ИСПРАВЛЕНА
