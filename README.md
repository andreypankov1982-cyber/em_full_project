# Тестовое задание — UI автотесты Effective Mobile

## 📌 Особенность сайта

На момент выполнения задания сайт отдавал A/B версию БЕЗ верхнего меню.
Тесты реализованы под стабильную версию сайта (как в задании), где меню присутствует.

## 🚀 Стек
- Python + Pytest
- Playwright
- Allure
- Docker

## ▶ Локальный запуск

### Установка
```
pip install -r requirements.txt
playwright install
```

### Запуск
```
pytest -v
```

### Allure отчёт
```
allure serve allure-results
```

## ▶ Docker
```
docker build -t em-tests .
docker run --rm em-tests
```
