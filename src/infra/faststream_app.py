import asyncio

from faststream import FastStream

from src.infra.consumer_health import check_kafka_consumer
from src.infra.kafka_consumer_app import create_kafka_app
from src.core.settings import get_settings
from src.core.logging import setup_logging

settings = get_settings()
logger = setup_logging()


def faststream_app() -> FastStream:
    is_healthy = asyncio.run(check_kafka_consumer(settings.KAFKA_URL))
    if not is_healthy:
        logger.error("Kafka health check failed. Exiting before starting FastStream.")
        raise SystemExit(1)

    logger.info("Kafka connection OK. Starting FastStream consumer...")
    factory = FastStream(broker=create_kafka_app())
    return factory


app = faststream_app()