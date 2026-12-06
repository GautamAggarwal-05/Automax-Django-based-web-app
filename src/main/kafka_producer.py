
import json
import environ
from kafka import KafkaProducer

env = environ.Env()

producer = None

def get_producer():
    global producer

    if not env.bool("ENABLE_KAFKA", default=False):
        return None

    if producer is None:
        producer = KafkaProducer(
            bootstrap_servers=env("BOOTSTRAP_SERVERS"),
            value_serializer=lambda v: json.dumps(
                v, default=str
            ).encode("utf-8")
        )

    return producer


def publish_listing_created(listing):

    kafka_producer = get_producer()

    if kafka_producer is None:
        return

    event = {
        "event": "LISTING_CREATED",
        "listing_id": str(listing.id),
        "model": listing.model,
        "brand": listing.brand
    }

    kafka_producer.send("listing-event", value=event)
    kafka_producer.flush()
