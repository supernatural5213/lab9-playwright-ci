# lab9-playwright-ci

Лабораторная работа №9 по дисциплине «Тестирование программного обеспечения»:
запуск автоматизированных UI-тестов Playwright/pytest в GitHub Actions.

* `delivery.html` — форма расчёта доставки (из ЛР8): от 10000 тг доставка бесплатная, иначе город 1000 тг, область 2000 тг.
* `conftest.py`, `test_delivery_ui.py` — 12 тестовых случаев (TC-01…TC-12).
* `.github/workflows/ui-tests.yml` — workflow: push, pull_request, workflow_dispatch.

Локальный запуск:

```
python -m http.server 8000 --bind 127.0.0.1
python -m pytest -v --browser chromium
```

## Результаты CI

Workflow запускается автоматически при push и pull request; отчёт `report.xml`,
скриншоты и trace упавших тестов, а также `server.log` сохраняются в артефакте `ui-test-results`.
