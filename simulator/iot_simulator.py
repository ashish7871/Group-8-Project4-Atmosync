import json
import random
import time
import uuid
from datetime import datetime, timezone

from faker import Faker

fake = Faker()

COMMODITIES = [
    "Tomatoes",
    "Potatoes",
    "Apples",
    "Bananas",
    "Mangoes",
    "Onions",
]

LOCATIONS = [
    "Mumbai",
    "Delhi",
    "Kolkata",
    "Chennai",
    "Bangalore",
    "Hyderabad",
]

def generate_sensor_data():
    return {
        "event_id": str(uuid.uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "container_id": f"CONT-{random.randint(1000, 9999)}",
        "commodity": random.choice(COMMODITIES),
        "origin": random.choice(LOCATIONS),
        "destination": random.choice(LOCATIONS),
        "temperature_c": round(random.uniform(2, 35), 2),
        "humidity_percent": round(random.uniform(40, 95), 2),
        "vibration": round(random.uniform(0.1, 5.0), 2),
    }


if __name__ == "__main__":
    print("AtmoSync IoT Simulator Started")
    print("=" * 50)

    while True:
        sensor_data = generate_sensor_data()

        print(json.dumps(sensor_data, indent=2))

        time.sleep(2)