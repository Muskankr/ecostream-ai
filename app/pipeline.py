import time
import random

def run_pipeline():
    while True:
        data = {
            "temperature": random.randint(30,50),
            "humidity": random.randint(35,60),
            "air_quality": random.randint(50,90)
        }

        alert = ""
        if data["temperature"] > 45:
            alert = "High Temperature Alert"
        elif data["air_quality"] < 60:
            alert = "Pollution Alert"

        print("Sensor Data:", data, alert)
        time.sleep(2)