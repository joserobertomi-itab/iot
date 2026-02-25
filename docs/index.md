# Project Documentation

This folder contains documentation for the current state of the Raspberry Pi joystick MQTT publisher.

## Documentation map

- `mqtt_publish_schema.md`
  - MQTT topic contract and JSON payload schema.
  - Field definitions, examples, QoS/retain behavior.
- `run_and_test.md`
  - Setup, calibration, run commands, and end-to-end publish validation.
- `troubleshooting.md`
  - Common issues and fixes for MQTT connectivity, calibration, and runtime behavior.

## Current project behavior

- Reads joystick states on Raspberry Pi GPIO pins (`17`, `27`).
- Resolves movement to direction labels (`NORTE`, `SUL`, `LESTE`, `OESTE`, `CENTRO`).
- Publishes direction changes to HiveMQ Cloud topic:
  - `casa/cozinha/camera/direcao`
- Sends JSON payloads with:
  - `sensor`
  - `valor`
  - `unidade`
  - `timestamp`

For the top-level overview and quickstart, see the root `README.md`.

