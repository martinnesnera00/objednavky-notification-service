import logging
import signal
import threading
from pathlib import Path

from confluent_kafka import Consumer

from app.config import get_kafka_settings

TOPIC = 'orders'
HEARTBEAT = Path("/tmp/heartbeat")

logger = logging.getLogger(__name__)
stop = threading.Event()

def handle_shutdown(signum, frame):
    logger.info("Received %s, shutting down", signal.Signals(signum).name)
    stop.set()


def main():
    signal.signal(signal.SIGTERM, handle_shutdown)
    signal.signal(signal.SIGINT, handle_shutdown)

    kafka_settings = get_kafka_settings()
    config = {
        "bootstrap.servers": kafka_settings.bootstrap_servers,
        "group.id": kafka_settings.group_id,
        "auto.offset.reset": "earliest"
    }

    with Consumer(config) as consumer:
        logger.info("Consumer started")
        consumer.subscribe([TOPIC])

        while not stop.is_set():
            HEARTBEAT.touch()
            msg = consumer.poll(timeout=1.0)
            if msg is None:
                continue

            error = msg.error()
            if error:
                if error.fatal():
                    logger.error('Fatal consumer error: %s', error)
                    break
                logger.warning('Consumer error: %s', error)
                continue

            value = msg.value()
            if value is None:
                continue

            logger.info(
                'Consumed message: value=%s, partition=%s, offset=%s',
                value.decode("utf-8"),
                msg.partition(),
                msg.offset(),
            )

    logger.info('Consumer stopped')

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    main()