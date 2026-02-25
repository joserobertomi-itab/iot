# MQTT Publish Flow and Message Schema

This document describes the production message contract used by the joystick publisher.

## Transport Contract

- Broker host: `7e54c74151f1478dba6643323da04d93.s1.eu.hivemq.cloud`
- Broker port: `8883` (TLS)
- Protocol: `mqtts`
- Topic: `casa/cozinha/camera/direcao`
- QoS: `1`
- Retain: `false`
- Producer model: publish-only

## Publish Flow

1. Joystick GPIO state is read in the runtime loop.
2. State is mapped to a direction label (`NORTE`, `SUL`, `LESTE`, `OESTE`, `CENTRO`).
3. A publish event occurs only when the direction changes from the previous published value.
4. The payload is serialized as JSON and sent to the topic.

`DESCONHECIDO` is not published.

## Payload Schema

### Required fields

- `sensor` (`string`, required): must be `camera_direcao`
- `valor` (`string`, required): one of `NORTE`, `SUL`, `LESTE`, `OESTE`, `CENTRO`
- `unidade` (`string`, required): must be `direcao`
- `timestamp` (`string`, required): UTC ISO-8601 in the format `YYYY-MM-DDTHH:MM:SSZ`

### Reference shape

```json
{
  "sensor": "camera_direcao",
  "valor": "NORTE",
  "unidade": "direcao",
  "timestamp": "2026-02-24T11:08:15Z"
}
```

### JSON Schema (informal)

```text
type: object
required: [sensor, valor, unidade, timestamp]
properties:
  sensor:
    type: string
    const: camera_direcao
  valor:
    type: string
    enum: [NORTE, SUL, LESTE, OESTE, CENTRO]
  unidade:
    type: string
    const: direcao
  timestamp:
    type: string
    pattern: ^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z$
additionalProperties: true
```

## Example Messages

```json
{
  "sensor": "camera_direcao",
  "valor": "LESTE",
  "unidade": "direcao",
  "timestamp": "2026-02-24T11:08:19Z"
}
```

```json
{
  "sensor": "camera_direcao",
  "valor": "CENTRO",
  "unidade": "direcao",
  "timestamp": "2026-02-24T11:08:23Z"
}
```

## Consumer Expectations

- Parse payload as JSON object.
- Validate `valor` against the enum before applying camera movement.
- Treat field names and values as case-sensitive.
- Keep the latest valid message as current direction state.
