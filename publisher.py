import paho.mqtt.client as mqtt
import random
import time

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.connect("localhost", 1883, 60)
client.loop_start()

print("Smart Room Publisher Started...\n")

while True:

    temperature = random.randint(24, 35)
    light_intensity = random.randint(100, 1000)
    air_quality = random.randint(300, 800)
    gas_smoke = random.randint(0, 100)

    motion = random.choice([
        "Motion Detected",
        "No Motion"
    ])

    data = [

    # FLOOR 1
    ("smartroom/floor1/temperature", f"{temperature} °C"),
    ("smartroom/floor1/light", f"{light_intensity} lux"),
    ("smartroom/floor1/airquality", f"{air_quality} ppm"),
    ("smartroom/floor1/gassmoke", f"{gas_smoke} ppm"),
    ("smartroom/floor1/motion", motion),

    # FLOOR 2
    ("smartroom/floor2/temperature", f"{temperature} °C"),
    ("smartroom/floor2/light", f"{light_intensity} lux"),
    ("smartroom/floor2/airquality", f"{air_quality} ppm"),
    ("smartroom/floor2/gassmoke", f"{gas_smoke} ppm"),
    ("smartroom/floor2/motion", motion)

    ]

    print("===== DATA SENT =====")

    for topic, message in data:

        client.publish(topic, message, qos=2)

        print(f"Topic   : {topic}")
        print(f"Message : {message}")
        print("---------------------")

    print()

    time.sleep(1.5)
