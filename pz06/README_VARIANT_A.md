# Локальный запуск варианта А

Выполните команды из папки `pz06` в отдельном окружении Python 3.12.

```sh
python -m pip install -r requirements.txt
python -m alembic upgrade head
python -m scripts.seed_data
docker run -d --name bma-redis -p 127.0.0.1:6379:6379 redis:7-alpine
```

Заполняйте только пустую базу. В двух терминалах с тем же окружением запустите API и обработчик задач.

```sh
python -m uvicorn src.api.main_variant_a:app
```

```sh
python -m celery -A src.worker.celery_app:celery_app worker --pool=solo --loglevel=info
```

В третьем терминале выполните `python -m scripts.demo_variant_a`. Скрипт отправит запрос на пересчёт и проверит его статус. Те же запросы можно отправить через [Swagger](http://127.0.0.1:8000/docs). Для остановки Redis выполните `docker stop bma-redis`.

[Запуск всех сервисов одной командой](README.md) · [Проверка с Redis](docs/services/redis_check.md)
