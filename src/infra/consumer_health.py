import logging
from aiokafka import AIOKafkaConsumer

logger = logging.getLogger(__name__)

async def check_kafka_consumer(bootstrap_servers: str) -> bool:
    consumer = AIOKafkaConsumer(
        bootstrap_servers=bootstrap_servers,
        group_id="healthcheck",
        enable_auto_commit=False,
    )
    try:
        await consumer.start()
        topics = await consumer.topics()
        logger.info(f"Kafka health: OK, available topics: {list(topics)}")
        return True
    except Exception as e:
        logger.error(f"Kafka health check failed: {e}")
        return False
    finally:
        await consumer.stop()
