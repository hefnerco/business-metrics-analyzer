# ПЗ № 6. Вариант А

Мы с Ильёй делали вариант с Celery и Redis. Я использовал общую реализацию из его репозитория и добавил импорт продаж за месяц. Если отправить тот же набор ещё раз, новые продажи не появятся. Если изменить набор за уже импортированный месяц, API вернёт 409.

## Запуск

Выполните эти команды из папки `pz06` при запущенном Docker.

```sh
docker compose -f compose.variant_a.yaml up --build -d
docker compose -f compose.variant_a.yaml exec api python -m scripts.seed_data
docker compose -f compose.variant_a.yaml exec api python -m scripts.demo_variant_a
```

Команда `seed_data` нужна один раз для пустой базы. У ПЗ № 6 своя база в каталоге `pz06` или в томе Docker.

В [Swagger](http://127.0.0.1:8000/docs) можно добавить продажу через `POST /sales`, запустить пересчёт через `POST /kpi/recalculate/2026-01` и посмотреть результат через `GET /tasks/{task_id}`. Для остановки выполните `docker compose -f compose.variant_a.yaml down`.

## Проверка

Для тестов без Docker подойдёт отдельное окружение Python 3.12.

```sh
python -m pip install -r requirements.txt
python -m pytest --cov=src --cov-report=term-missing
```

Я дважды запустил пересчёт через Redis 7.4.8. Обе задачи вернули `SUCCESS`. [Проверка с Redis](docs/services/redis_check.md) · [Отчёт pytest](docs/services/test_results.txt)

[Фоновые задачи](docs/services/background_tasks.md) · [Клиент курсов валют](docs/services/rate_client.md) · [Замер времени запросов](docs/services/async_vs_sync.md)

[Командная презентация](docs/services/PZ06_team.pptx) · [Текст для защиты](docs/services/team_notes.md) · [Контрольные вопросы](docs/services/control_questions.md)
