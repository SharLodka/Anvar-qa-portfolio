# QA Engineer Portfolio — Анвар

![Python](https://shields.io)
![Playwright](https://shields.io)
![Pytest](https://shields.io)
![PostgreSQL](https://shields.io)
![Postman](https://shields.io)

Привет! Я **QA Engineer** (Manual + базовый Automation на Python). В этом репозитории собраны примеры тестовой документации, UI-автотестов, SQL-запросов и API-проверок из моих проектных и pet-задач.

---

### Коммерческий кейс (Продакшен)

* **[POS & Inventory System (`pos-inventory-qa`)](./pos-inventory-qa)** — тестирование и автоматизация системы кассового и складского учёта для розничного фермерского магазина:
  * **[Тест-кейсы](./pos-inventory-qa/test_cases.md)** — проверки кассы, встроенных весов, складской разделки полутуши с усушкой и изоляции исторических чеков.
  * **[UI-автотесты](./pos-inventory-qa/test_sales_journal.py)** — сквозной E2E-сценарий на `Python + Pytest + Playwright` (создание товара → взвешивание → оплата картой → проверка чека).

---

### Артефакты тестирования и практика

| Раздел | Файл | Описание |
|---|---|---|
| **Test Cases** | [test-cases-login.md](./test-cases/web-app-login/test-cases-login.md) | Функциональные и негативные сценарии проверки авторизации |
| **Checklist** | [web-app-login-checklist.md](./checklists/web-app-login-checklist.md) | Чек-лист дымового и регрессионного тестирования формы входа |
| **Bug Report** | [bug-report-login-error.md](./bug-reports/bug-report-login-error.md) | Оформленный дефект с шагами, фактическим и ожидаемым результатом |
| **API Testing** | [api-testing-notes.md](./api-testing/api-testing-notes.md) | Тестирование REST API, проверка статус-кодов и JSON-ответов |
| **SQL** | [sql-queries.md](./sql/sql-queries.md) | Выборка, фильтрация и проверка целостности данных в БД |
| **Python API** | [api_request_example.py](./python/api_request_example.py) | Базовая автоматизация HTTP-запросов на Python |

---

### Контакты

* **Telegram:** [@SharLodka](https://t.me)
* **Email:** mr.99anvar@mail.ru
* **Резюме:** [hh.ru (Анвар — QA Engineer)](https://hh.ru)
