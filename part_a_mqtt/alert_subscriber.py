"""Temperature alert service for all lines (Mini Project 4.1, step 7).

Subscribes at QoS 1 to the wildcard topic factory/+/temperature ("+" matches any one
level, i.e. any production line) and prints an ALERT line only when a reading is
above the threshold (default 90.0).

Every received reading is still written to evidence/logs/alert_subscriber.log
(file only, not the console), as proof that this subscriber also receives every
reading, while the console shows only alerts, as the brief asks.

Usage:
    python part_a_mqtt/alert_subscriber.py [--threshold 90.0] [--topic factory/+/temperature]
"""

from __future__ import annotations

import argparse
import sys

import paho.mqtt.client as mqtt

import config
from config import log

SOURCE = "alert"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Temperature threshold alert subscriber")
    parser.add_argument("--threshold", type=float, default=config.ALERT_THRESHOLD,
                        help="alert when a reading is above this value (default: %(default)s)")
    parser.add_argument("--topic", default=config.ALERT_SUBSCRIPTION,
                        help="subscription filter (default: %(default)s)")
    return parser.parse_args()


def on_connect(client: mqtt.Client, userdata: dict, flags, reason_code, properties) -> None:
    if reason_code.is_failure:
        log(SOURCE, f"connection refused: {reason_code}")
        return
    log(SOURCE, f"connected to {config.BROKER_HOST}:{config.BROKER_PORT} "
                f"as '{config.ALERT_CLIENT_ID}'")
    client.subscribe(userdata["topic"], qos=config.QOS)
    log(SOURCE, f"subscribed to {userdata['topic']} (QoS {config.QOS}), "
                f"threshold {userdata['threshold']:.1f}")


def on_message(client: mqtt.Client, userdata: dict, message: mqtt.MQTTMessage) -> None:
    payload = message.payload.decode("utf-8", errors="replace")
    origin = "retained" if message.retain else "live"
    try:
        value = float(payload)
    except ValueError:
        log(SOURCE, f"ignored non-numeric payload '{payload}' on {message.topic}")
        return

    if value > userdata["threshold"]:
        log(SOURCE, f"ALERT {message.topic} = {value:.1f} exceeds threshold "
                    f"{userdata['threshold']:.1f} ({origin})")
    else:
        log(SOURCE, f"ok    {message.topic} = {value:.1f} ({origin})", console=False)


def on_disconnect(client: mqtt.Client, userdata, flags, reason_code, properties) -> None:
    log(SOURCE, f"disconnected: {reason_code}")


def main() -> int:
    args = parse_args()
    config.open_log("alert_subscriber")
    client = config.make_client(config.ALERT_CLIENT_ID)
    client.user_data_set({"threshold": args.threshold, "topic": args.topic})
    client.on_connect = on_connect
    client.on_message = on_message
    client.on_disconnect = on_disconnect

    try:
        client.connect(config.BROKER_HOST, config.BROKER_PORT, keepalive=config.KEEPALIVE_S)
    except OSError as exc:
        log(SOURCE, f"cannot reach broker {config.BROKER_HOST}:{config.BROKER_PORT}: {exc}")
        return 1

    try:
        client.loop_forever()
    except KeyboardInterrupt:
        log(SOURCE, "Ctrl+C received, disconnecting")
        client.disconnect()
    return 0


if __name__ == "__main__":
    sys.exit(main())
