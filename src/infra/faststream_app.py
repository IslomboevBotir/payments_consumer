from faststream import FastStream

from src.infra.kafka_consumer_app import create_kafka_app


def faststream_app() -> FastStream:
    factory = FastStream(broker=create_kafka_app())
    return factory
