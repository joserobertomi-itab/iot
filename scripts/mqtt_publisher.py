"""MQTT publish-only client for joystick camera direction commands."""

import json
import ssl
from dataclasses import dataclass, field
from datetime import datetime, timezone

import paho.mqtt.client as mqtt


@dataclass(slots=True)
class MqttDirectionPublisher:
    """Small wrapper around paho-mqtt to publish direction commands."""

    host: str
    port: int
    username: str
    password: str
    topic: str
    client_id: str
    _connected: bool = field(init=False, default=False, repr=False)
    _client: mqtt.Client = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self._client = mqtt.Client(
            callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
            client_id=self.client_id,
        )
        self._client.username_pw_set(self.username, self.password)
        self._client.tls_set(
            cert_reqs=ssl.CERT_REQUIRED,
            tls_version=ssl.PROTOCOL_TLS_CLIENT,
        )
        self._client.on_connect = self._on_connect
        self._client.on_disconnect = self._on_disconnect

    def connect(self) -> None:
        """Open MQTT connection and start network loop."""
        self._client.connect(self.host, self.port, keepalive=60)
        self._client.loop_start()

    def publish_direction(self, direction: str) -> None:
        """Publish direction command to the configured topic."""
        if not self._connected:
            return
        payload = {
            "sensor": "camera_direcao",
            "valor": direction,
            "unidade": "direcao",
            "timestamp": datetime.now(timezone.utc)
            .replace(microsecond=0)
            .isoformat()
            .replace("+00:00", "Z"),
        }
        payload_raw = json.dumps(payload, ensure_ascii=True)
        self._client.publish(self.topic, payload_raw, qos=1, retain=False)
        print(f"[MQTT] Published -> {self.topic}: {payload_raw}")

    def close(self) -> None:
        """Close MQTT connection safely."""
        self._client.loop_stop()
        self._client.disconnect()

    def _on_connect(
        self,
        _client: mqtt.Client,
        _userdata: object,
        _flags: mqtt.ConnectFlags,
        reason_code: mqtt.ReasonCode,
        _properties: mqtt.Properties | None,
    ) -> None:
        # paho-mqtt v2 passes a ReasonCode object; do not construct a new one
        # from `0` here because some versions resolve names instead of numeric ids.
        try:
            self._connected = int(reason_code) == 0
        except Exception:
            self._connected = str(reason_code).lower() == "success"
        if self._connected:
            print("[MQTT] Connected to HiveMQ Cloud.")
        else:
            print(f"[MQTT] Connection failed: {reason_code}")

    def _on_disconnect(
        self,
        _client: mqtt.Client,
        _userdata: object,
        _disconnect_flags: mqtt.DisconnectFlags,
        reason_code: mqtt.ReasonCode,
        _properties: mqtt.Properties | None,
    ) -> None:
        self._connected = False
        print(f"[MQTT] Disconnected: {reason_code}")
