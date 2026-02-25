# Run and Test Guide

This runbook explains how to execute and validate the joystick MQTT publisher end-to-end.

## Prerequisites

- Raspberry Pi with joystick connected to GPIO pins:
  - `X_PIN = 17`
  - `Y_PIN = 27`
- Python `3.13+`
- Internet access to HiveMQ Cloud

Install dependencies from project root:

```bash
pip install -e .
```

If you do not use editable install:

```bash
pip install RPi.GPIO paho-mqtt
```

## 1) Calibrate Joystick

Run calibration once (or when wiring changes):

```bash
python main.py --setup
```

The calibration flow asks for:

1. `CENTRO (REPOUSO)`
2. `NORTE (CIMA)`
3. `SUL (BAIXO)`
4. `LESTE (DIREITA)`
5. `OESTE (ESQUERDA)`

Calibration data is saved to `settings/compass_calibration.json`.

## 2) Run Publisher

Start the application:

```bash
python main.py
```

Expected terminal signs:

- MQTT connection log:
  - `[MQTT] Connected to HiveMQ Cloud.`
- Compass screen updating with direction labels.
- Publish logs when direction changes:
  - `[MQTT] Published -> casa/cozinha/camera/direcao: {...}`

## 3) Validate Incoming Messages

### Option A: HiveMQ Web Client

- Use WebSocket endpoint:
  - Host: `7e54c74151f1478dba6643323da04d93.s1.eu.hivemq.cloud`
  - Port: `8884`
- Authenticate with configured username/password.
- Subscribe to:
  - `casa/cozinha/camera/direcao`

Move joystick and confirm JSON payloads are received.

### Option B: CLI Subscriber (`mosquitto_sub`)

```bash
mosquitto_sub \
  -h 7e54c74151f1478dba6643323da04d93.s1.eu.hivemq.cloud \
  -p 8883 \
  -u 'hivemq.webclient.1771787216235' \
  -P 'K*4#B$1k7S.Rqai2EAhr' \
  --capath /etc/ssl/certs \
  -t 'casa/cozinha/camera/direcao' \
  -v
```

Expected message format:

```json
{"sensor":"camera_direcao","valor":"NORTE","unidade":"direcao","timestamp":"2026-02-24T11:08:15Z"}
```

## 4) Test Checklist

- MQTT client connects successfully.
- Topic is exactly `casa/cozinha/camera/direcao`.
- Payload contains `sensor`, `valor`, `unidade`, `timestamp`.
- `valor` is one of `NORTE`, `SUL`, `LESTE`, `OESTE`, `CENTRO`.
- Messages are published on direction changes only.
- `DESCONHECIDO` is not published.

## Optional: Override MQTT Settings

You can override defaults with environment variables before running:

- `MQTT_HOST`
- `MQTT_PORT`
- `MQTT_TOPIC`
- `MQTT_USERNAME`
- `MQTT_PASSWORD`
- `MQTT_CLIENT_ID`
