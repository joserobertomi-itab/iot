# Troubleshooting

This page covers common issues for the joystick MQTT publisher and how to resolve them quickly.

## MQTT Connection Problems

### Symptom

- No `[MQTT] Connected to HiveMQ Cloud.` log appears.
- Connection failed logs appear repeatedly.

### Checks

- Validate broker host/port:
  - Host: `7e54c74151f1478dba6643323da04d93.s1.eu.hivemq.cloud`
  - Port: `8883` (TLS)
- Confirm credentials are correct.
- Ensure internet connectivity from Raspberry Pi.
- Verify system date/time is correct (TLS can fail if clock is wrong).

### Fix

- Sync time:

```bash
timedatectl status
```

- If needed:

```bash
sudo timedatectl set-ntp true
```

## No Messages Received by Subscriber

### Symptom

- Publisher runs, but subscriber receives nothing.

### Checks

- Topic exact match: `casa/cozinha/camera/direcao`
- Subscriber connects to correct endpoint:
  - `8883` for MQTT/TLS CLI clients
  - `8884` for WebSocket clients (HiveMQ Web Client)
- Confirm publisher logs include:
  - `[MQTT] Published -> casa/cozinha/camera/direcao: ...`

### Fix

- Re-check topic typo/case sensitivity.
- Reconnect subscriber with valid credentials.
- Move joystick to trigger direction changes.

## Messages Appear Only Once (or Too Rarely)

### Why this happens

The application publishes only when the direction changes. Keeping joystick in the same direction does not send repeated messages.

### What to do

- Move joystick to a different direction and back.
- This behavior is expected and reduces broker traffic.

## `DESCONHECIDO` Direction in Console

### Symptom

- Compass display shows `DESCONHECIDO`.

### Cause

- Current raw GPIO state is not mapped by calibration.

### Fix

- Re-run calibration:

```bash
python main.py --setup
```

- Follow all five positions carefully and keep joystick stable at each prompt.

## Calibration File Issues

### Symptom

- App asks for setup unexpectedly or fails to map directions correctly.

### Checks

- File exists:
  - `settings/compass_calibration.json`
- File content is valid JSON.

### Fix

- Re-run setup to regenerate calibration file.

## GPIO / Wiring Problems

### Symptom

- Direction does not change despite joystick movement.
- Wrong direction detected.

### Checks

- Wiring to configured pins:
  - `X_PIN = 17`
  - `Y_PIN = 27`
- Ground and VCC are connected according to joystick module requirements.
- Pull-up configuration is expected by code (`GPIO.PUD_UP`).

### Fix

- Correct wiring and run calibration again.

## Dependency Errors

### Symptom

- Import errors for `RPi.GPIO` or `paho.mqtt`.

### Fix

```bash
pip install -e .
```

or:

```bash
pip install RPi.GPIO paho-mqtt
```
