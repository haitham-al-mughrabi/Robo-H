import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class EnvironmentalDataGenerator:
    """
    Robot Framework library for environmental-monitoring test data: air/water/
    noise readings, emission records, permits and spill incidents.

    Examples:
    | ${air}= | Generate Air Quality Reading |
    | ${permit}= | Generate Environmental Permit |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    STATIONS = ["RUH-AIR-01", "JED-AIR-02", "DMM-AIR-03", "INDUSTRIAL-04", "CORNICHE-05"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina", "Jubail", "Yanbu"]
    WATER_SOURCES = ["Tap", "Groundwater", "Surface Water", "Desalinated", "Wastewater Effluent"]
    POLLUTANTS = ["PM2.5", "PM10", "NO2", "SO2", "O3", "CO", "VOC"]
    PERMIT_TYPES = ["Air Emission", "Water Discharge", "Waste Handling", "Noise", "Hazardous Materials"]
    PERMIT_STATUSES = ["draft", "submitted", "under_review", "approved", "active", "expired", "revoked"]
    INCIDENT_TYPES = ["Chemical Spill", "Oil Leak", "Air Emission Exceedance", "Water Contamination", "Illegal Dumping", "Noise Complaint"]
    SEVERITIES = ["minor", "moderate", "major", "critical"]
    INCIDENT_STATUSES = ["reported", "investigating", "contained", "remediated", "closed"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Air Pollutants")
    def get_air_pollutants(self):
        """Returns supported air pollutant names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Air Pollutants |
        """
        return list(self.POLLUTANTS)

    @keyword("Get Permit Types")
    def get_permit_types(self):
        """Returns supported environmental permit types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Permit Types |
        """
        return list(self.PERMIT_TYPES)

    @keyword("Generate Air Quality Reading")
    def generate_air_quality_reading(self, station=None, pollutant=None):
        """Generates an air-quality station reading with AQI-like status.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``pollutant`` (default ``None``): Optional pollutant value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``reading_id``, ``station_id``, ``pollutant``, ``value``, ``unit``, ``limit``, ``status``, ``temperature_c``, ``humidity_percent``, ``wind_speed_kmh``, ``recorded_at``.

        Example:
        | ${result}= | Generate Air Quality Reading |
        """
        station = station or random.choice(self.STATIONS)
        pollutant = pollutant or random.choice(self.POLLUTANTS)
        ranges = {
            "PM2.5": (2, 120, "ug/m3"), "PM10": (10, 300, "ug/m3"),
            "NO2": (5, 180, "ppb"), "SO2": (1, 120, "ppb"),
            "O3": (10, 160, "ppb"), "CO": (0.1, 12, "ppm"), "VOC": (0.05, 3, "ppm"),
        }
        low, high, unit = ranges.get(pollutant, (1, 100, "ug/m3"))
        value = round(random.uniform(low, high), 2)
        limit = round(high * 0.7, 2)
        status = "normal" if value <= limit else ("warning" if value <= high * 0.9 else "exceeded")
        return {
            "reading_id": f"air_{secrets.token_hex(4)}",
            "station_id": station,
            "pollutant": pollutant,
            "value": value,
            "unit": unit,
            "limit": limit,
            "status": status,
            "temperature_c": round(random.uniform(18, 46), 1),
            "humidity_percent": round(random.uniform(10, 80), 1),
            "wind_speed_kmh": round(random.uniform(0, 40), 1),
            "recorded_at": self._iso(self._now()),
        }

    @keyword("Generate Water Quality Reading")
    def generate_water_quality_reading(self, source=None, location=None):
        """Generates a water-quality sample reading.

        Arguments:
        - ``source`` (default ``None``): Optional source value; the default or a generated value is used when omitted.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``sample_id``, ``source``, ``location``, ``ph``, ``turbidity_ntu``, ``chlorine_mg_l``, ``tds_mg_l``, ``nitrate_mg_l``, ``bacteria_present``, ``compliant``, ``sampled_at``.

        Example:
        | ${result}= | Generate Water Quality Reading |
        """
        source = source or random.choice(self.WATER_SOURCES)
        ph = round(random.uniform(5.5, 9.0), 2)
        turbidity = round(random.uniform(0.1, 12.0), 2)
        chlorine = round(random.uniform(0.0, 3.5), 2)
        compliant = 6.5 <= ph <= 8.5 and turbidity <= 5.0 and chlorine <= 2.5
        return {
            "sample_id": f"wat_{secrets.token_hex(4)}",
            "source": source,
            "location": location or random.choice(self.CITIES),
            "ph": ph,
            "turbidity_ntu": turbidity,
            "chlorine_mg_l": chlorine,
            "tds_mg_l": random.randint(50, 1200),
            "nitrate_mg_l": round(random.uniform(0, 60), 1),
            "bacteria_present": random.random() < 0.1,
            "compliant": compliant,
            "sampled_at": self._iso(self._now()),
        }

    @keyword("Generate Noise Reading")
    def generate_noise_reading(self, location=None, zone_type=None):
        """Generates a noise-level measurement against a zone limit.

        Arguments:
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``zone_type`` (default ``None``): Optional zone type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``noise_id``, ``location``, ``zone_type``, ``decibels``, ``limit_db``, ``exceeded``, ``exceedance_db``, ``measured_at``.

        Example:
        | ${result}= | Generate Noise Reading |
        """
        zone_type = zone_type or random.choice(["residential", "commercial", "industrial", "hospital", "school"])
        limits = {"residential": 55, "commercial": 65, "industrial": 75, "hospital": 45, "school": 50}
        limit = limits.get(zone_type, 55)
        db = round(random.uniform(35, 95), 1)
        return {
            "noise_id": f"noi_{secrets.token_hex(4)}",
            "location": location or random.choice(self.CITIES),
            "zone_type": zone_type,
            "decibels": db,
            "limit_db": limit,
            "exceeded": db > limit,
            "exceedance_db": round(max(0.0, db - limit), 1),
            "measured_at": self._iso(self._now()),
        }

    @keyword("Generate Emission Record")
    def generate_emission_record(self, facility=None, pollutant=None):
        """Generates a facility stack/emission record with compliance flag.

        Arguments:
        - ``facility`` (default ``None``): Optional storage facility dictionary used to link fields.
        - ``pollutant`` (default ``None``): Optional pollutant value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``emission_id``, ``facility``, ``stack_id``, ``pollutant``, ``measured_value``, ``limit_value``, ``unit``, ``compliant``, ``exceedance_percent``, ``period_start``, ``period_end``, ``recorded_at``.

        Example:
        | ${result}= | Generate Emission Record |
        """
        facility = facility or random.choice(["Jubail Plant 1", "Yanbu Refinery", "Riyadh Factory 3", "Jeddah Plant 2", "Dammam Terminal"])
        pollutant = pollutant or random.choice(self.POLLUTANTS)
        measured = round(random.uniform(5, 500), 2)
        limit = round(random.uniform(50, 300), 2)
        return {
            "emission_id": f"ems_{secrets.token_hex(4)}",
            "facility": facility,
            "stack_id": f"STK-{random.randint(1, 12):02d}",
            "pollutant": pollutant,
            "measured_value": measured,
            "limit_value": limit,
            "unit": random.choice(["mg/m3", "ppb", "kg/h"]),
            "compliant": measured <= limit,
            "exceedance_percent": round(max(0.0, (measured - limit) / limit * 100), 1) if limit else 0.0,
            "period_start": (date.today() - timedelta(days=1)).isoformat(),
            "period_end": date.today().isoformat(),
            "recorded_at": self._iso(self._now()),
        }

    @keyword("Generate Environmental Permit")
    def generate_environmental_permit(self, permit_type=None, status=None):
        """Generates an environmental permit with validity and conditions.

        Arguments:
        - ``permit_type`` (default ``None``): Optional permit type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``permit_type``, ``holder``, ``facility``, ``city``, ``status``, ``issued_date``, ``expiry_date``, ``conditions``, ``fees``, ``currency``.

        Example:
        | ${result}= | Generate Environmental Permit |
        """
        permit_type = permit_type or random.choice(self.PERMIT_TYPES)
        if permit_type not in self.PERMIT_TYPES:
            raise ValueError(f"Unsupported permit_type '{permit_type}'")
        issued = date.today() - timedelta(days=random.randint(0, 300))
        expires = issued + timedelta(days=random.choice([365, 730, 1095]))
        return {
            "permit_id": f"envp_{secrets.token_hex(4)}",
            "permit_number": f"ENV-{date.today().year}-{random.randint(10000, 99999)}",
            "permit_type": permit_type,
            "holder": random.choice(["Al Noor Trading Co.", "Gulf Petrochem", "Desert Manufacturing", "Riyadh Energy", "Jeddah Logistics"]),
            "facility": random.choice(["Jubail Plant 1", "Yanbu Refinery", "Riyadh Factory 3", "Jeddah Port Terminal"]),
            "city": random.choice(self.CITIES),
            "status": status or random.choice(self.PERMIT_STATUSES),
            "issued_date": issued.isoformat(),
            "expiry_date": expires.isoformat(),
            "conditions": random.sample(["Monitoring plan", "Quarterly reporting", "Emission limits", "Waste manifest", "Groundwater testing", "Noise barriers"], k=random.randint(2, 4)),
            "fees": round(random.uniform(1000, 50000), 2),
            "currency": "SAR",
        }

    @keyword("Generate Spill Incident")
    def generate_spill_incident(self, incident_type=None, severity=None, status=None):
        """Generates an environmental incident/spill report.

        Arguments:
        - ``incident_type`` (default ``None``): Optional incident type override; a realistic value is chosen when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``title``, ``incident_type``, ``severity``, ``status``, ``location``, ``reported_by``, ``occurred_at``, ``contained_at``, ``volume_liters``, ``affected_area_sqm``, ``environmental_impact``, ``corrective_actions``.

        Example:
        | ${result}= | Generate Spill Incident |
        """
        incident_type = incident_type or random.choice(self.INCIDENT_TYPES)
        severity = severity or random.choice(self.SEVERITIES)
        occurred = self._now() - timedelta(hours=random.randint(1, 240))
        contained = occurred + timedelta(hours=random.randint(1, 48)) if random.random() < 0.65 else None
        return {
            "incident_id": f"envinc_{secrets.token_hex(4)}",
            "title": f"{incident_type} reported",
            "incident_type": incident_type,
            "severity": severity,
            "status": status or random.choice(self.INCIDENT_STATUSES),
            "location": random.choice(self.CITIES),
            "reported_by": random.choice(["Inspector", "Facility Operator", "Citizen", "Sensor", "Emergency Services"]),
            "occurred_at": self._iso(occurred),
            "contained_at": self._iso(contained) if contained else None,
            "volume_liters": random.randint(10, 50000) if "Spill" in incident_type or "Leak" in incident_type else None,
            "affected_area_sqm": random.randint(5, 5000),
            "environmental_impact": random.choice(["low", "medium", "high"]),
            "corrective_actions": random.choice(["Cleanup underway", "Containment barriers deployed", "Soil remediation planned", "Monitoring water quality"]),
        }
