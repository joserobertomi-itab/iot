"""MQTT connection settings for HiveMQ Cloud."""

import os

MQTT_HOST = os.getenv("MQTT_HOST", "7e54c74151f1478dba6643323da04d93.s1.eu.hivemq.cloud")
MQTT_PORT = int(os.getenv("MQTT_PORT", "8883"))
MQTT_TOPIC = os.getenv("MQTT_TOPIC", "casa/cozinha/camera/direcao")
MQTT_USERNAME = os.getenv("MQTT_USERNAME", "hivemq.webclient.1771787216235")
MQTT_PASSWORD = os.getenv("MQTT_PASSWORD", "K*4#B$1k7S.Rqai2EAhr")
MQTT_CLIENT_ID = os.getenv("MQTT_CLIENT_ID", "rpi4-joystick-camera-publisher")
