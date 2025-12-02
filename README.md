# UI-тесты главной страницы effective-mobile.ru  
### Playwright + Pytest + PageObject + Allure + Docker + CI

Полноценный проект UI-тестирования, выполненный в рамках задания AQA Python Junior.  
Проект демонстрирует навыки автоматизации, модульности, работы с Page Object Model, работы с Allure и CI-практикой.

---

## 🚀 Функциональность проекта

- Проверка интерактивных кнопок
- Проверка навигации и переходов
- Проверка корректности загрузки страницы
- Обработка ошибок
- Генерация Allure-отчетов
- Запуск в Docker
- Автозапуск тестов в CI (GitHub Actions)

---

## 🧬 Стек технологий

- **Python 3.12**  
- **Playwright**  
- **Pytest**  
- **Allure-pytest**  
- **Docker**  
- **GitHub Actions**  
- **PageObject Model**  

---

## 📁 Структура проекта

em_full_project/
│
├── pages/ # PageObject-слой
│ ├── base_page.py
│ └── main_page.py
│
├── tests/ # UI-тесты
│ ├── test_cta_buttons.py
│ ├── test_navigation.py
│ └── test_ui_smoke.py
│
├── docs/ # Документы
│ └── bug_report_effective_mobile.docx
│
├── Dockerfile # Docker-образ для запуска тестов
├── requirements.txt # Зависимости
├── pytest.ini # Конфигурация Pytest
└── README.md # Этот файл

yaml
Копировать код

---

## ▶ Как запустить тесты локально

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
playwright install
2. Запуск тестов
bash
Копировать код
pytest -v
3. C Allure-отчётом
bash
Копировать код
pytest --alluredir=allure-results
allure serve allure-results
🐳 Запуск в Docker
1. Собрать образ
bash
Копировать код
docker build -t em_ui_tests .
2. Запуск
bash
Копировать код
docker run --rm em_ui_tests
⚙ GitHub Actions (CI)
Автозапуск тестов при каждом пуше.
Файл .github/workflows/tests.yml:

yaml
Копировать код
name: UI Tests

on:
  push:
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout repository
        uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.12'

      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          python -m playwright install

      - name: Run tests
        run: pytest -v
🐞 Баг-репорт
В каталоге docs/ лежит полный баг-репорт проекта:

✔ корректно оформлен
✔ в формате .docx
✔ подходит для HR и заказчиков

🧠 Особенности и плюсы решения
Реализован PageObject

Обработаны исключения Playwright

Ожидания выбраны оптимально

Добавлены шаги для Allure

Контролируется состояние DOM

Тесты легко масштабируются

README оформлен по стандартам GitHub

Присутствует Docker + CI → проект production-ready

📌 Автор
Андрей Паньков
AQA Engineer / AI Developer
GitHub: https://github.com/andreypankov1982-cyber
