import argparse
import sys

from settings.mqtt_settings import (
    MQTT_CLIENT_ID,
    MQTT_HOST,
    MQTT_PASSWORD,
    MQTT_PORT,
    MQTT_TOPIC,
    MQTT_USERNAME,
)
from settings.gpio_settings import setup_gpio
from scripts.calibration import load_calibration, calibration_file_exists, run_setup
from scripts.mqtt_publisher import MqttDirectionPublisher
from scripts.runtime import run_loop


def main() -> None:
    """Entrypoint for the joystick compass application."""
    parser = argparse.ArgumentParser(description="Joystick compass with cardinal calibration.")
    parser.add_argument(
        "--setup",
        "--calibrate",
        dest="run_setup",
        action="store_true",
        help="Force run calibration setup (recalibrate).",
    )
    args = parser.parse_args()

    setup_gpio()

    if args.run_setup or not calibration_file_exists():
        run_setup()

    mapping = load_calibration()
    if mapping is None:
        print("Erro: não foi possível carregar a calibração. Execute com --setup.", file=sys.stderr)
        sys.exit(1)

    publisher = MqttDirectionPublisher(
        host=MQTT_HOST,
        port=MQTT_PORT,
        username=MQTT_USERNAME,
        password=MQTT_PASSWORD,
        topic=MQTT_TOPIC,
        client_id=MQTT_CLIENT_ID,
    )
    publisher.connect()

    try:
        run_loop(mapping, publish_direction=publisher.publish_direction)
    finally:
        publisher.close()


if __name__ == "__main__":
    main()
