import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class EnergyDataGenerator:
    """
    Robot Framework library for energy/utility test data: meters, readings,
    consumption bills, solar generation, tariffs, outages and energy mix.

    Examples:
    | ${reading}= | Generate Meter Reading |
    | ${bill}= | Generate Consumption Bill | kwh=420 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    METER_TYPES = ["Electricity", "Water", "Gas", "District Cooling"]
    TARIFFS = {
        "Residential": 0.18,
        "Commercial": 0.30,
        "Industrial": 0.32,
        "Agricultural": 0.16,
    }
    SOURCES = ["Solar", "Wind", "Gas", "Oil", "Nuclear", "Hydro"]
    OUTAGE_TYPES = ["Planned Maintenance", "Unplanned Fault", "Overload", "Weather"]
    VAT_RATE = 15.0

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Meter Types")
    def get_meter_types(self):
        """Returns supported utility meter types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Meter Types |
        """
        return list(self.METER_TYPES)

    @keyword("Get Tariff Plans")
    def get_tariff_plans(self):
        """Returns tariff plan name to per-kWh/per-unit rate mapping.

        Arguments:
        No arguments.

        Returns:
        Supported value(s) returned by the keyword.

        Example:
        | ${values}= | Get Tariff Plans |
        """
        return dict(self.TARIFFS)

    @keyword("Get Energy Sources")
    def get_energy_sources(self):
        """Returns supported energy generation sources.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Energy Sources |
        """
        return list(self.SOURCES)

    @keyword("Generate Meter")
    def generate_meter(self, meter_type=None, customer_id=None):
        """Generates a utility meter dictionary.

        Arguments:
        - ``meter_type`` (default ``None``): Optional meter type override; a realistic value is chosen when omitted.
        - ``customer_id`` (default ``None``): Optional customer identifier; generated when omitted.

        Returns:
        Dictionary with keys: ``meter_id``, ``meter_type``, ``serial_number``, ``customer_id``, ``tariff_plan``, ``installation_date``, ``status``, ``region``, ``unit``.

        Example:
        | ${result}= | Generate Meter |
        """
        meter_type = meter_type or random.choice(self.METER_TYPES)
        if meter_type not in self.METER_TYPES:
            raise ValueError(f"Unsupported meter_type '{meter_type}'")
        return {
            "meter_id": f"MTR-{secrets.token_hex(5).upper()}",
            "meter_type": meter_type,
            "serial_number": f"SN{secrets.token_hex(6).upper()}",
            "customer_id": customer_id or f"cus_{secrets.token_hex(5)}",
            "tariff_plan": random.choice(list(self.TARIFFS.keys())),
            "installation_date": (date.today() - timedelta(days=random.randint(30, 2000))).isoformat(),
            "status": random.choice(["active", "active", "active", "suspended", "disconnected"]),
            "region": random.choice(["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]),
            "unit": "kWh" if meter_type == "Electricity" else random.choice(["m3", "GJ", "ton"]),
        }

    @keyword("Generate Meter Reading")
    def generate_meter_reading(self, meter=None, reading_value=None, timestamp=None):
        """Generates a meter reading for a meter.

        Arguments:
        - ``meter`` (default ``None``): Optional meter value; the default or a generated value is used when omitted.
        - ``reading_value`` (default ``None``): Optional reading value override; generated when omitted.
        - ``timestamp`` (default ``None``): Optional timestamp value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``reading_id``, ``meter_id``, ``meter_type``, ``reading_value``, ``unit``, ``timestamp``, ``source``, ``quality``.

        Example:
        | ${result}= | Generate Meter Reading |
        """
        meter = meter or self.generate_meter()
        value = round(float(reading_value), 2) if reading_value is not None else round(random.uniform(50, 5000), 2)
        return {
            "reading_id": f"rdg_{secrets.token_hex(5)}",
            "meter_id": meter.get("meter_id"),
            "meter_type": meter.get("meter_type"),
            "reading_value": value,
            "unit": meter.get("unit", "kWh"),
            "timestamp": timestamp or self._iso(self._now()),
            "source": random.choice(["smart_meter", "manual", "api", "estimated"]),
            "quality": random.choice(["valid", "valid", "valid", "estimated"]),
        }

    @keyword("Generate Consumption Bill")
    def generate_consumption_bill(
        self,
        meter=None,
        kwh=None,
        tariff_plan=None,
        include_vat=True,
        currency="SAR",
    ):
        """Generates an energy bill with reconciled subtotal, VAT and total.

        Returns keys: invoice_id, meter_id, customer_id, billing_period_start,
        billing_period_end, consumption, unit, tariff_plan, rate, subtotal,
        vat_rate, vat_amount, total, currency, due_date, status.

        Arguments:
        - ``meter`` (default ``None``): Optional meter value; the default or a generated value is used when omitted.
        - ``kwh`` (default ``None``): Optional kwh value; the default or a generated value is used when omitted.
        - ``tariff_plan`` (default ``None``): Optional tariff plan value; the default or a generated value is used when omitted.
        - ``include_vat`` (default ``True``): Boolean flag controlling include vat.
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).

        Returns:
        Dictionary with keys: ``invoice_id``, ``meter_id``, ``customer_id``, ``billing_period_start``, ``billing_period_end``, ``consumption``, ``unit``, ``tariff_plan``, ``rate``, ``subtotal``, ``vat_rate``, ``vat_amount``, ``total``, ``currency``, ``due_date``, ``status``.

        Example:
        | ${result}= | Generate Consumption Bill |
        """
        meter = meter or self.generate_meter()
        plan = tariff_plan or meter.get("tariff_plan", "Residential")
        if plan not in self.TARIFFS:
            raise ValueError(f"Unsupported tariff_plan '{plan}'")
        consumption = round(float(kwh), 2) if kwh is not None else round(random.uniform(100, 2500), 2)
        rate = self.TARIFFS[plan]
        subtotal = round(consumption * rate, 2)
        vat_rate = self.VAT_RATE if include_vat else 0.0
        vat_amount = round(subtotal * vat_rate / 100.0, 2)
        period_end = date.today()
        period_start = period_end - timedelta(days=30)
        return {
            "invoice_id": f"ein_{secrets.token_hex(5)}",
            "meter_id": meter.get("meter_id"),
            "customer_id": meter.get("customer_id"),
            "billing_period_start": period_start.isoformat(),
            "billing_period_end": period_end.isoformat(),
            "consumption": consumption,
            "unit": meter.get("unit", "kWh"),
            "tariff_plan": plan,
            "rate": rate,
            "subtotal": subtotal,
            "vat_rate": vat_rate,
            "vat_amount": vat_amount,
            "total": round(subtotal + vat_amount, 2),
            "currency": currency,
            "due_date": (period_end + timedelta(days=14)).isoformat(),
            "status": random.choice(["unpaid", "paid", "paid", "overdue"]),
        }

    @keyword("Generate Solar Generation")
    def generate_solar_generation(self, capacity_kw=None, hours=None, date_str=None):
        """Generates a daily solar generation record with consistent energy calculation.

        Arguments:
        - ``capacity_kw`` (default ``None``): Optional system capacity in kilowatts.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``date_str`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.

        Returns:
        Dictionary with keys: ``generation_id``, ``site_id``, ``date``, ``capacity_kw``, ``peak_sun_hours``, ``performance_ratio``, ``generated_kwh``, ``co2_avoided_kg``, ``inverter_status``.

        Example:
        | ${result}= | Generate Solar Generation |
        """
        capacity = float(capacity_kw) if capacity_kw is not None else float(random.choice([5.0, 10.0, 25.0, 50.0, 100.0]))
        daylight = float(hours) if hours is not None else round(random.uniform(4.5, 8.5), 1)
        efficiency = random.uniform(0.72, 0.88)
        generated_kwh = round(capacity * daylight * efficiency, 2)
        return {
            "generation_id": f"sol_{secrets.token_hex(5)}",
            "site_id": f"site_{secrets.token_hex(4)}",
            "date": date_str or date.today().isoformat(),
            "capacity_kw": capacity,
            "peak_sun_hours": daylight,
            "performance_ratio": round(efficiency, 2),
            "generated_kwh": generated_kwh,
            "co2_avoided_kg": round(generated_kwh * 0.7, 2),
            "inverter_status": random.choice(["online", "online", "online", "fault", "offline"]),
        }

    @keyword("Generate Outage Incident")
    def generate_outage_incident(self, region=None, severity=None):
        """Generates a power/utility outage incident.

        Arguments:
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``region``, ``outage_type``, ``severity``, ``started_at``, ``ended_at``, ``duration_minutes``, ``affected_customers``, ``status``, ``cause``.

        Example:
        | ${result}= | Generate Outage Incident |
        """
        started = self._now() - timedelta(hours=random.randint(1, 48))
        duration = random.randint(15, 1440)
        ended = started + timedelta(minutes=duration)
        return {
            "incident_id": f"out_{secrets.token_hex(5)}",
            "region": region or random.choice(["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina", "Abha"]),
            "outage_type": random.choice(self.OUTAGE_TYPES),
            "severity": severity or random.choice(["minor", "moderate", "major", "critical"]),
            "started_at": self._iso(started),
            "ended_at": self._iso(ended) if random.random() < 0.75 else None,
            "duration_minutes": duration,
            "affected_customers": random.randint(10, 25000),
            "status": random.choice(["resolved", "resolved", "ongoing", "monitoring"]),
            "cause": random.choice(["Equipment failure", "Storm damage", "Scheduled work", "Overload", "Cable fault"]),
        }

    @keyword("Generate Energy Mix")
    def generate_energy_mix(self, total_mwh=None):
        """Generates a generation mix where source percentages sum to 100.

        Arguments:
        - ``total_mwh`` (default ``None``): Optional total mwh value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``mix_id``, ``date``, ``total_mwh``, ``sources``, ``source``, ``percentage``, ``mwh``.

        Example:
        | ${result}= | Generate Energy Mix |
        """
        weights = [random.random() for _ in self.SOURCES]
        total_weight = sum(weights)
        percentages = [round(w / total_weight * 100, 2) for w in weights]
        diff = round(100.0 - sum(percentages), 2)
        percentages[0] = round(percentages[0] + diff, 2)
        total = float(total_mwh) if total_mwh is not None else round(random.uniform(10000, 500000), 2)
        return {
            "mix_id": f"mix_{secrets.token_hex(4)}",
            "date": date.today().isoformat(),
            "total_mwh": total,
            "sources": [
                {
                    "source": source,
                    "percentage": pct,
                    "mwh": round(total * pct / 100.0, 2),
                }
                for source, pct in zip(self.SOURCES, percentages)
            ],
        }
