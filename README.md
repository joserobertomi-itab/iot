# Joystick Compass + MQTT Publisher (Raspberry Pi 4)

This project reads a 2-axis joystick on a Raspberry Pi 4, renders a simple ASCII compass in the terminal, and publishes camera direction commands via MQTT to HiveMQ Cloud.

## Project layout

- `main.py` – application entrypoint
- `settings/gpio_settings.py` – GPIO pin configuration and setup
- `settings/mqtt_settings.py` – MQTT broker/topic credentials (can be overridden by env vars)
- `scripts/compass.py` – compass drawing and joystick reading logic
- `scripts/mqtt_publisher.py` – publish-only MQTT client
- `scripts/runtime.py` – main runtime loop
- `docs/index.md` – documentation hub

## Hardware

- Raspberry Pi 4
- 2-axis joystick (digital outputs for X and Y)

Pins (BCM numbering):

- `X_PIN = 17`
- `Y_PIN = 27`

Wire your joystick so that its X and Y digital outputs connect to these pins, with appropriate ground and VCC according to the joystick datasheet.

## Software requirements

- Python 3.13+
- `RPi.GPIO` Python package
- `paho-mqtt` Python package

Install dependencies with:

```bash
pip install RPi.GPIO paho-mqtt
```

## Running

From the `joystick_task` directory:

```bash
python main.py
```

Move the joystick to see the compass update in the terminal. Press `Ctrl+C` to exit.

On each direction change, the app publishes to:

- Topic: `casa/cozinha/camera/direcao`
- Broker: `7e54c74151f1478dba6643323da04d93.s1.eu.hivemq.cloud`
- Port: `8883` (TLS)

Payload format is JSON, for example:

```json
{
  "sensor": "camera_direcao",
  "valor": "NORTE",
  "unidade": "direcao",
  "timestamp": "2026-02-24T11:08:15Z"
}
```

## MQTT configuration

Defaults are set in `settings/mqtt_settings.py`, but you can override with environment variables:

- `MQTT_HOST`
- `MQTT_PORT`
- `MQTT_TOPIC`
- `MQTT_USERNAME`
- `MQTT_PASSWORD`
- `MQTT_CLIENT_ID`

## Publish schema documentation

See `docs/mqtt_publish_schema.md` for the publish flow and message schema contract.

## Documentation

- `docs/index.md` – docs hub
- `docs/mqtt_publish_schema.md` – MQTT message contract
- `docs/run_and_test.md` – setup, run, and validation guide
- `docs/troubleshooting.md` – common issues and fixes
