import paho.mqtt.client as mqtt


def on_connect(client, userdata, flags, reason_code, properties):
    print("Connected to MQTT Broker")

    client.subscribe("smartroom/#", qos=2)

    print("Subscribed to all Smart Room topics")
    print("Waiting for messages...\n")


def on_message(client, userdata, msg):
    print("=== DATA RECEIVED ===")
    print(f"Topic   : {msg.topic}")
    print(f"Message : {msg.payload.decode()}")
    print("=====================\n")


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.on_connect = on_connect
client.on_message = on_message

client.connect("localhost", 1883, 60)

client.loop_forever()
