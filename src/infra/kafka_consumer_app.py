from faststream.kafka import KafkaBroker

from src.core.settings import get_settings

settings = get_settings()


def create_kafka_app() -> KafkaBroker:
    broker = KafkaBroker(
        bootstrap_servers=settings.bootstrap_servers,
    )
    return broker


