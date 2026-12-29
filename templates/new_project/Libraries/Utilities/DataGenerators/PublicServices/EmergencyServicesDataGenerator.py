import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class EmergencyServicesDataGenerator:
    """
    Robot Framework library for emergency-services test data: emergency calls,
    dispatch units, incidents, hospital handovers and response timelines.

    Examples:
    | ${call}= | Generate Emergency Call |
    | ${dispatch}= | Generate Dispatch Unit | call=${call} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    AGENCIES = ["Police", "Fire", "Ambulance", "Civil Defense", "Coast Guard", "Red Crescent"]
    CALL_TYPES = ["Medical Emergency", "Fire", "Traffic Accident", "Crime", "Gas Leak", "Rescue", "Flood", "Other"]
    PRIORITIES = ["P1", "P2", "P3", "P4"]
    CALL_STATUSES = ["new", "dispatched", "en_route", "on_scene", "transporting", "closed", "cancelled", "false_alarm"]
    UNIT_TYPES = ["Patrol Car", "Fire Engine", "Ambulance", "Rescue Unit", "Hazmat", "Helicopter"]
    UNIT_STATUSES = ["available", "available", "dispatched", "on_scene", "transporting", "maintenance", "offline"]
    HOSPITALS = ["King Saud Medical City", "King Fahad Hospital", "Al Noor Specialist Hospital", "National Guard Hospital", "Riyadh Central Hospital"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Industrial Area"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Emergency Agencies")
    def get_emergency_agencies(self):
        """Returns supported emergency agencies.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Emergency Agencies |
        """
        return list(self.AGENCIES)

    @keyword("Get Call Types")
    def get_call_types(self):
        """Returns supported emergency call types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Call Types |
        """
        return list(self.CALL_TYPES)

    @keyword("Generate Emergency Call")
    def generate_emergency_call(self, call_type=None, priority=None, status=None):
        """Generates an emergency call/incident record with location.

        Arguments:
        - ``call_type`` (default ``None``): Optional call type override; a realistic value is chosen when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``call_id``, ``call_number``, ``call_type``, ``agency``, ``priority``, ``status``, ``caller_number``, ``city``, ``district``, ``address``, ``location``, ``received_at``, ``dispatched_at``, ``callback_received``, ``notes``, ``lat``, ``lon``.

        Example:
        | ${result}= | Generate Emergency Call |
        """
        call_type = call_type or random.choice(self.CALL_TYPES)
        if call_type not in self.CALL_TYPES:
            raise ValueError(f"Unsupported call_type '{call_type}'")
        agency = {
            "Medical Emergency": "Ambulance", "Fire": "Fire", "Gas Leak": "Fire",
            "Traffic Accident": "Police", "Crime": "Police", "Rescue": "Civil Defense",
            "Flood": "Civil Defense", "Other": random.choice(self.AGENCIES),
        }.get(call_type, random.choice(self.AGENCIES))
        received = self._now() - timedelta(minutes=random.randint(1, 300))
        priority = priority or random.choice(self.PRIORITIES)
        return {
            "call_id": f"emg_{secrets.token_hex(5)}",
            "call_number": f"E-{random.randint(100000, 999999)}",
            "call_type": call_type,
            "agency": agency,
            "priority": priority,
            "status": status or random.choice(self.CALL_STATUSES),
            "caller_number": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "city": random.choice(self.CITIES),
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Rd', 'Al Olaya St', 'Tahlia St'])} {random.randint(1, 999)}",
            "location": {"lat": round(random.uniform(24.5, 25.0), 5), "lon": round(random.uniform(46.5, 47.0), 5)},
            "received_at": self._iso(received),
            "dispatched_at": self._iso(received + timedelta(minutes=random.randint(1, 3))),
            "callback_received": random.choice([True, True, True, False]),
            "notes": random.choice(["Caller calm", "Smoke visible", "Multiple casualties reported", "No answer on callback", "Traffic delay"]),
        }

    @keyword("Generate Dispatch Unit")
    def generate_dispatch_unit(self, call=None, unit_type=None, status=None):
        """Generates an emergency unit/dispatch record.

        Arguments:
        - ``call`` (default ``None``): Optional call value; the default or a generated value is used when omitted.
        - ``unit_type`` (default ``None``): Optional storage unit type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``dispatch_id``, ``call_id``, ``call_number``, ``unit_id``, ``unit_type``, ``agency``, ``status``, ``crew_members``, ``dispatched_at``, ``en_route_at``, ``on_scene_at``, ``odometer_km``, ``equipment``.

        Example:
        | ${result}= | Generate Dispatch Unit |
        """
        call = call or self.generate_emergency_call()
        unit_type = unit_type or random.choice(self.UNIT_TYPES)
        return {
            "dispatch_id": f"dsp_{secrets.token_hex(5)}",
            "call_id": call.get("call_id"),
            "call_number": call.get("call_number"),
            "unit_id": f"UNIT-{random.choice(['POL', 'FIR', 'AMB', 'RES', 'HAZ'])}-{random.randint(10, 99)}",
            "unit_type": unit_type,
            "agency": call.get("agency"),
            "status": status or random.choice(self.UNIT_STATUSES),
            "crew_members": random.randint(2, 6),
            "dispatched_at": self._iso(self._now() - timedelta(minutes=random.randint(1, 20))),
            "en_route_at": self._iso(self._now() - timedelta(minutes=random.randint(1, 15))),
            "on_scene_at": self._iso(self._now() - timedelta(minutes=random.randint(0, 10))),
            "odometer_km": random.randint(5000, 350000),
            "equipment": random.sample(["Defibrillator", "Oxygen", "Stretcher", "Fire Hose", "Extrication Kit", "Radio"], k=random.randint(1, 4)),
        }

    @keyword("Generate Incident Timeline")
    def generate_incident_timeline(self, call=None, dispatch=None):
        """Generates response milestones with consistent durations.

        Arguments:
        - ``call`` (default ``None``): Optional call value; the default or a generated value is used when omitted.
        - ``dispatch`` (default ``None``): Optional dispatch value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``timeline_id``, ``call_id``, ``dispatch_id``, ``received_at``, ``acknowledged_at``, ``dispatched_at``, ``on_scene_at``, ``cleared_at``, ``response_minutes``, ``total_duration_minutes``, ``sla_met``.

        Example:
        | ${result}= | Generate Incident Timeline |
        """
        call = call or self.generate_emergency_call()
        dispatch = dispatch or self.generate_dispatch_unit(call)
        received = self._now() - timedelta(minutes=random.randint(20, 180))
        ack = received + timedelta(seconds=random.randint(10, 90))
        dispatch_time = ack + timedelta(seconds=random.randint(30, 180))
        arrival = dispatch_time + timedelta(minutes=random.randint(4, 25))
        clear = arrival + timedelta(minutes=random.randint(10, 90))
        return {
            "timeline_id": f"tl_{secrets.token_hex(4)}",
            "call_id": call.get("call_id"),
            "dispatch_id": dispatch.get("dispatch_id"),
            "received_at": self._iso(received),
            "acknowledged_at": self._iso(ack),
            "dispatched_at": self._iso(dispatch_time),
            "on_scene_at": self._iso(arrival),
            "cleared_at": self._iso(clear),
            "response_minutes": int((arrival - received).total_seconds() / 60),
            "total_duration_minutes": int((clear - received).total_seconds() / 60),
            "sla_met": int((arrival - received).total_seconds() / 60) <= 12,
        }

    @keyword("Generate Hospital Handover")
    def generate_hospital_handover(self, call=None, dispatch=None):
        """Generates a pre-hospital to hospital handover record.

        Arguments:
        - ``call`` (default ``None``): Optional call value; the default or a generated value is used when omitted.
        - ``dispatch`` (default ``None``): Optional dispatch value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``handover_id``, ``call_id``, ``dispatch_id``, ``hospital``, ``patient_age``, ``patient_gender``, ``triage_level``, ``chief_complaint``, ``vitals``, ``arrived_hospital_at``, ``handover_delay_minutes``, ``status``, ``heart_rate_bpm``, ``blood_pressure``, ``spo2_percent``, ``temperature_c``.

        Example:
        | ${result}= | Generate Hospital Handover |
        """
        call = call or self.generate_emergency_call(call_type="Medical Emergency")
        dispatch = dispatch or self.generate_dispatch_unit(call, unit_type="Ambulance")
        return {
            "handover_id": f"hnd_{secrets.token_hex(4)}",
            "call_id": call.get("call_id"),
            "dispatch_id": dispatch.get("dispatch_id"),
            "hospital": random.choice(self.HOSPITALS),
            "patient_age": random.randint(1, 95),
            "patient_gender": random.choice(["male", "female"]),
            "triage_level": random.choice(["Red", "Yellow", "Green", "Black"]),
            "chief_complaint": random.choice(["Chest pain", "Difficulty breathing", "Trauma", "Stroke symptoms", "Fever", "Seizure"]),
            "vitals": {
                "heart_rate_bpm": random.randint(50, 160),
                "blood_pressure": f"{random.randint(80, 160)}/{random.randint(50, 100)}",
                "spo2_percent": random.randint(85, 100),
                "temperature_c": round(random.uniform(36.0, 40.0), 1),
            },
            "arrived_hospital_at": self._iso(self._now()),
            "handover_delay_minutes": random.randint(0, 25),
            "status": random.choice(["handed_over", "handed_over", "waiting", "declined"]),
        }

    @keyword("Generate Station Resource")
    def generate_station_resource(self, city=None, agency=None):
        """Generates an emergency station/unit availability snapshot.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``agency`` (default ``None``): Optional agency value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``station_id``, ``name``, ``city``, ``agency``, ``units_total``, ``units_available``, ``units_busy``, ``crew_on_duty``, ``average_response_minutes``, ``status``, ``updated_at``.

        Example:
        | ${result}= | Generate Station Resource |
        """
        city = city or random.choice(self.CITIES)
        agency = agency or random.choice(self.AGENCIES)
        units_total = random.randint(2, 40)
        available = random.randint(0, units_total)
        return {
            "station_id": f"stn_{secrets.token_hex(4)}",
            "name": f"{city} {agency} Station {random.randint(1, 20)}",
            "city": city,
            "agency": agency,
            "units_total": units_total,
            "units_available": available,
            "units_busy": units_total - available,
            "crew_on_duty": random.randint(2, units_total * 3),
            "average_response_minutes": round(random.uniform(4, 18), 1),
            "status": random.choice(["operational", "operational", "degraded", "offline"]),
            "updated_at": self._iso(self._now()),
        }
