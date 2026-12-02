# FitLife

> Простой CLI-калькулятор здоровья на Python

**FitLife** — это консольное приложение (MVP v1.0), которое рассчитывает ключевые параметры здоровья на основе введённых данных пользователя:

- **ИМТ** (Индекс массы тела) — по формуле `вес / рост²`
- **Норма воды** — по формуле `вес × 30 мл` с переводом в литры

## Требования

- Python 3.8+
- Никаких внешних зависимостей для работы приложения

## Установка и запуск

1. **Клонируйте репозиторий:**

   ```bash
   git clone git@github.com:vitalijacisin00-beep/FitLife.git
   cd fitlife
   ```

2. **Создайте виртуальное окружение (опционально):**

   ```bash
   python3 -m venv venv
   source venv/bin/activate   # Linux / macOS
   # venv\Scripts\activate    # Windows
   ```

3. **Запустите приложение:**

   ```bash
   python fit_life.py
   ```

4. **Введите данные:**
   - Имя
   - Возраст
   - Вес (кг)
   - Рост (метры, через точку, например `1.75`)


## Структура проекта

```
FitLife/
├── fit_life.py      # Основной скрипт
├── requirements.txt # Зависимости разработки
├── setup.cfg        # Конфигурация Flake8
├── pytest.ini       # Конфигурация Pytest
├── tests/           # Тесты
│   ├── conftest.py
│   ├── test_code_structure.py
│   └── test_main.py
├── LICENSE
└── README.md
```

## Автор

Проект разработан в рамках **Яндекс Практикума**. Разработчик - Vitaliy Yatsishin

## Лицензия

MIT — см. файл [LICENSE](LICENSE).
