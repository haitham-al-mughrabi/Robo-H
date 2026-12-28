import random
import secrets
from datetime import datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TelemetryDataGenerator:
    """
    Robot Framework library for IoT/telemetry test data:
    sensor readings, device payloads, MQTT topics and threshold alerts.

    Examples:
    | ${reading}= | Generate Sensor Reading | metric=temperature |
    | ${payload}= | Generate Telemetry Payload |
    | ${alert}= | Generate Threshold Alert |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    METRICS = {
        "temperature": ("C", -10.0, 55.0),
        "humidity": ("%", 0.0, 100.0),
        "pressure": ("hPa", 950.0, 1050.0),
        "co2": ("ppm", 350.0, 2000.0),
        "voltage": ("V", 0.0, 240.0),
        "current": ("A", 0.0, 50.0),
        "vibration": ("mm/s", 0.0, 20.0),
        "flow_rate": ("L/min", 0.0, 100.0),
        "battery": ("%", 0.0, 100.0),
        "signal_strength": ("dBm", -110.0, -50.0),
    }
    DEVICE_TYPES = ["Sensor", "Gateway", "Meter", "Controller", "Tracker", "Actuator"]
    QUALITIES = ["good", "good", "good", "good", "uncertain", "bad"]
    SEVERITIES = ["low", "medium", "high", "critical"]

    def _now_iso(self):
        return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

    def _sensor_id(self):
        return f"SNS-{''.join(random.choices('0123456789', k=6))}"

    def _device_id(self):
        return f"DEV-{''.join(random.choices('0123456789ABCDEF', k=8))}"

    @keyword("Get Telemetry Metrics")
    def get_telemetry_metrics(self):
        """Returns the supported telemetry metric names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Telemetry Metrics |
        """
        return list(self.METRICS.keys())

    @keyword("Generate Sensor Reading")
    def generate_sensor_reading(self, metric=None, sensor_id=None, timestamp=None):
        """Generates a single sensor reading.

        Returns keys: sensor_id, metric, value, unit, timestamp, quality.

        Arguments:
        - ``metric`` (default ``None``): Optional metric value; the default or a generated value is used when omitted.
        - ``sensor_id`` (default ``None``): Optional sensor identifier; generated when omitted.
        - ``timestamp`` (default ``None``): Optional timestamp value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``sensor_id``, ``metric``, ``value``, ``unit``, ``timestamp``, ``quality``.

        Example:
        | ${result}= | Generate Sensor Reading |
        """
        metric = metric or random.choice(list(self.METRICS.keys()))
        if metric not in self.METRICS:
            raise ValueError(f"Unsupported metric '{metric}'. Use one of: {', '.join(self.METRICS)}")
        unit, low, high = self.METRICS[metric]
        value = round(random.uniform(float(low), float(high)), 2)
        if metric == "signal_strength":
            value = round(value, 1)
        return {
            "sensor_id": sensor_id or self._sensor_id(),
            "metric": metric,
            "value": value,
            "unit": unit,
            "timestamp": timestamp or self._now_iso(),
            "quality": random.choice(self.QUALITIES),
        }

    @keyword("Generate Telemetry Payload")
    def generate_telemetry_payload(self, device_id=None, metrics=None, timestamp=None):
        """Generates a telemetry payload with several metric readings.

        Arguments:
            device_id: Optional device identifier.
            metrics: Optional list of metric names; random subset when omitted.
            timestamp: Optional ISO timestamp.

        Returns keys: device_id, timestamp, firmware, battery_percent,
        signal_dbm, readings (list of sensor readings), metadata.

        Returns:
        Dictionary with keys: ``device_id``, ``timestamp``, ``firmware``, ``battery_percent``, ``signal_dbm``, ``readings``, ``metadata``, ``protocol``, ``environment``.

        Example:
        | ${result}= | Generate Telemetry Payload |
        """
        device_id = device_id or self._device_id()
        if metrics is None:
            chosen = random.sample(list(self.METRICS.keys()), k=min(random.randint(2, 4), len(self.METRICS)))
        elif isinstance(metrics, str):
            chosen = [item.strip() for item in metrics.split(",") if item.strip()]
        else:
            chosen = list(metrics)
        ts = timestamp or self._now_iso()
        sensor_id = self._sensor_id()
        readings = [
            self.generate_sensor_reading(metric=item, sensor_id=sensor_id, timestamp=ts)
            for item in chosen
        ]
        return {
            "device_id": device_id,
            "timestamp": ts,
            "firmware": f"{random.randint(1, 3)}.{random.randint(0, 9)}.{random.randint(0, 9)}",
            "battery_percent": random.randint(5, 100),
            "signal_dbm": random.randint(-105, -55),
            "readings": readings,
            "metadata": {"protocol": random.choice(["mqtt", "http", "coap"]), "environment": "test"},
        }

    @keyword("Generate MQTT Topic")
    def generate_mqtt_topic(self, tenant="acme", site="riyadh-01", device_id=None, direction="telemetry"):
        """Generates an MQTT topic like ``acme/riyadh-01/DEV-1234ABCD/telemetry``.

        Arguments:
        - ``tenant`` (default ``'acme'``): Optional storage tenant dictionary used to link fields.
        - ``site`` (default ``'riyadh-01'``): Optional site value; the default or a generated value is used when omitted.
        - ``device_id`` (default ``None``): Optional device identifier; generated when omitted.
        - ``direction`` (default ``'telemetry'``): Optional direction value; the default or a generated value is used when omitted.

        Returns:
        Generated string value.

        Example:
        | ${result}= | Generate MQTT Topic |
        """
        device = device_id or self._device_id()
        return f"{tenant}/{site}/{device}/{direction}"

    @keyword("Generate Device Registration")
    def generate_device_registration(self, device_type=None, tenant="acme", site="riyadh-01"):
        """Generates a device registration payload with identity and connectivity details.

        Arguments:
        - ``device_type`` (default ``None``): Optional device type override; a realistic value is chosen when omitted.
        - ``tenant`` (default ``'acme'``): Optional storage tenant dictionary used to link fields.
        - ``site`` (default ``'riyadh-01'``): Optional site value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``device_id``, ``device_type``, ``model``, ``firmware``, ``serial_number``, ``tenant``, ``site``, ``mqtt_topic``, ``status``, ``registered_at``.

        Example:
        | ${result}= | Generate Device Registration |
        """
        kind = device_type or random.choice(self.DEVICE_TYPES)
        device_id = self._device_id()
        return {
            "device_id": device_id,
            "device_type": kind,
            "model": f"{kind}-{random.randint(100, 999)}",
            "firmware": f"{random.randint(1, 3)}.{random.randint(0, 9)}.{random.randint(0, 9)}",
            "serial_number": f"SN{secrets.token_hex(6).upper()}",
            "tenant": tenant,
            "site": site,
            "mqtt_topic": self.generate_mqtt_topic(tenant=tenant, site=site, device_id=device_id),
            "status": random.choice(["active", "active", "provisioned", "offline"]),
            "registered_at": self._now_iso(),
        }

    @keyword("Generate Telemetry Batch")
    def generate_telemetry_batch(self, count=3, device_id=None, metrics=None):
        """Generates multiple telemetry payloads for one device with increasing timestamps.

        Arguments:
        - ``count`` (default ``3``): Number of items to generate or process.
        - ``device_id`` (default ``None``): Optional device identifier; generated when omitted.
        - ``metrics`` (default ``None``): Optional metrics value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Telemetry Batch |
        """
        device_id = device_id or self._device_id()
        base = datetime.now(timezone.utc).replace(microsecond=0)
        batch = []
        for index in range(int(count)):
            ts = (base + timedelta(seconds=index * 10)).isoformat().replace("+00:00", "Z")
            batch.append(
                self.generate_telemetry_payload(device_id=device_id, metrics=metrics, timestamp=ts)
            )
        return batch

    @keyword("Generate Threshold Alert")
    def generate_threshold_alert(self, metric=None, device_id=None, value=None, threshold=None):
        """Generates a telemetry threshold-alert payload.

        Arguments:
        - ``metric`` (default ``None``): Optional metric value; the default or a generated value is used when omitted.
        - ``device_id`` (default ``None``): Optional device identifier; generated when omitted.
        - ``value`` (default ``None``): Value to use or validate.
        - ``threshold`` (default ``None``): Optional threshold value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``alert_id``, ``device_id``, ``metric``, ``value``, ``threshold``, ``unit``, ``severity``, ``triggered_at``, ``message``.

        Example:
        | ${result}= | Generate Threshold Alert |
        """
        metric = metric or random.choice(list(self.METRICS.keys()))
        unit, low, high = self.METRICS.get(metric, ("", 0.0, 100.0))
        threshold = float(threshold) if threshold is not None else round(float(high) * 0.85, 2)
        value = float(value) if value is not None else round(threshold + random.uniform(1, 25), 2)
        return {
            "alert_id": f"ALR-{secrets.token_hex(4).upper()}",
            "device_id": device_id or self._device_id(),
            "metric": metric,
            "value": value,
            "threshold": threshold,
            "unit": unit,
            "severity": random.choice(self.SEVERITIES),
            "triggered_at": self._now_iso(),
            "message": f"{metric} reading {value}{unit} exceeded threshold {threshold}{unit}",
        }
