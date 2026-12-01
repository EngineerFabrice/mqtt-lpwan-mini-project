"""Shared settings and helpers for the Part A MQTT scripts.

Every value the brief fixes (topics, QoS, interval, threshold, client ID) lives here,
so the three scripts stay consistent. Broker host/port can be overridden with the
environment variables MQTT_HOST and MQTT_PORT (e.g. to use test.mosquitto.org).
"""

from __future__ import annotations

import os
from datetime import datetime

import paho.mqtt.client as mqtt

# --- Broker -----------------------------------------------------------------
BROKER_HOST = os.environ.get("MQTT_HOST", "localhost")
BROKER_PORT = int(os.environ.get("MQTT_PORT", "1883"))

# Keep-alive in seconds. The broker declares a client dead after 1.5 x keep-alive
# with no traffic, then publishes its LWT. 10 s keeps the LWT demo short (~15 s).
KEEPALIVE_S = 10

# --- Topics (Mini Project 4.1, procedure steps 3-7) -------------------------
TEMPERATURE_TOPIC = "factory/line3/temperature"
STATUS_TOPIC = "factory/line3/status"
ALERT_SUBSCRIPTION = "factory/+/temperature"  # single-level wildcard: any line

# --- Messaging ----------------------------------------------------------------
QOS = 1  # default for every publish/subscribe in the brief
STATUS_ONLINE = "online"
STATUS_OFFLINE = "offline"

# --- Sensor simulation --------------------------------------------------------
SENSOR_CLIENT_ID = "line3-temp-sensor"
PUBLISH_INTERVAL_S = 5.0
TEMP_MIN = 60.0
TEMP_MAX = 95.0

# --- Alerting -----------------------------------------------------------------
ALERT_THRESHOLD = 90.0


def make_client(client_id: str) -> mqtt.Client:
    """Create a paho-mqtt 2.x client using the version-2 callback API.

    MQTT 3.1.1 with a clean session: the demo does not rely on persistent sessions,
    only on retained messages and the LWT.
    """
    return mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
        client_id=client_id,
        protocol=mqtt.MQTTv311,
        clean_session=True,
    )


def timestamp() -> str:
    """Local time with milliseconds, used as the prefix of every log line."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]


def log(source: str, message: str) -> None:
    """Print one timestamped line and flush, so piped/teed logs stay in order."""
    print(f"{timestamp()} [{source}] {message}", flush=True)
