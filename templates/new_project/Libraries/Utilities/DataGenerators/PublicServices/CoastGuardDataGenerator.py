import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CoastGuardDataGenerator:
    """
    Robot Framework library for coast-guard test data: units, officers, vessels,
    missions, rescues, inspections, training, equipment, permits and invoices.

    Generators are dynamic, derive response, risk and fee totals from unit and
    vessel records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${unit}= | Generate Coast Guard Unit | city=Jeddah |
    | ${vessel}= | Generate Coast Guard Vessel | vessel_type=Patrol Boat |
    | ${mission}= | Generate Coast Guard Mission | hours=6 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    UNIT_TYPES = ["Coastal Station", "Marine Unit", "Air Station", "Rescue Coordination Center", "Port Security Unit", "Dive Team", "Communications Center", "Border Patrol Unit"]
    VESSEL_TYPES = ["Patrol Boat", "Rescue Boat", "Cutter", "Rigid Inflatable Boat", "Helicopter", "Fixed-wing Aircraft", "Drone", "Lifeboat", "Hovercraft"]
    MISSION_TYPES = ["Search and Rescue", "Maritime Patrol", "Port Security", "Vessel Inspection", "Drug Interdiction", "Environmental Response", "Cable Protection", "Medical Evacuation", "Training Mission"]
    INSPECTION_AREAS = ["Hull", "Navigation lights", "Life jackets", "Fire extinguishers", "Radio", "Engine room", "Fuel system", "Safety equipment", "Documentation"]
    CITIES = ["Jeddah", "Dammam", "Khobar", "Jubail", "Yanbu", "Dubai", "Ras Al Khair", "AlUla", "Tabuk"]
    REGIONS = ["Red Sea", "Persian Gulf", "Gulf of Aqaba", "Western Coast", "Eastern Coast", "Northern Waters", "Southern Red Sea", "Port Zone"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    RANKS = ["Seaman", "Petty Officer", "Chief Petty Officer", "Ensign", "Lieutenant", "Lieutenant Commander", "Commander", "Captain"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CoastGuardDataGenerator.FIRST_NAMES)} {random.choice(CoastGuardDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Coast Guard Unit Types")
    def get_coast_guard_unit_types(self):
        """Returns supported coast-guard unit types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Coast Guard Unit Types |
        """
        return list(self.UNIT_TYPES)

    @keyword("Get Coast Guard Vessel Types")
    def get_coast_guard_vessel_types(self):
        """Returns supported coast-guard vessel and aircraft types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Coast Guard Vessel Types |
        """
        return list(self.VESSEL_TYPES)

    @keyword("Generate Coast Guard Unit")
    def generate_coast_guard_unit(self, name=None, city=None, unit_type=None, status=None, overrides=None):
        """Generates a coast-guard unit with personnel, vessels, coverage, readiness and contact details.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``unit_type`` (default ``None``): Optional storage unit type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``unit_id``, ``unit_code``, ``name``, ``unit_type``, ``commander_name``, ``operations_officer``, ``city``, ``region``, ``address``, ``phone``, ``emergency_channel``, ``email``, ``personnel_count``, ``officers_count``, ``vessels_count``, ``aircraft_count``, ``coverage_area_sq_km``, ``average_response_minutes``, ``radar_system``, ``radio_room``, ``dive_team``, ``medical_staff``, ``search_and_rescue``, ``port_security``, ``environmental_response``, ``patrol_hours``, ``annual_budget_sar``, ``readiness_level``, ``rating``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coast Guard Unit |
        """
        city = city or random.choice(self.CITIES)
        unit_type = unit_type or random.choice(self.UNIT_TYPES)
        name = name or f"{city} Coast Guard {unit_type}"
        record = {
            "unit_id": f"cgu_{secrets.token_hex(4)}",
            "unit_code": f"CGU-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "unit_type": unit_type,
            "commander_name": self._person(),
            "operations_officer": self._person(),
            "city": city,
            "region": random.choice(self.REGIONS),
            "address": f"{random.choice(['Port Road', 'Corniche Road', 'Marine Drive', 'Harbor Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "emergency_channel": "VHF Ch 16",
            "email": f"ops_{secrets.token_hex(3)}@coastguard.example.sa",
            "personnel_count": random.randint(20, 500),
            "officers_count": random.randint(4, 80),
            "vessels_count": random.randint(1, 25),
            "aircraft_count": random.randint(0, 8) if unit_type in ("Air Station", "Rescue Coordination Center") else 0,
            "coverage_area_sq_km": round(random.uniform(500, 45000), 1),
            "average_response_minutes": round(random.uniform(8, 45), 1),
            "radar_system": random.choice([True, True, False]),
            "radio_room": True,
            "dive_team": random.choice([True, False]),
            "medical_staff": random.choice([True, True, False]),
            "search_and_rescue": True,
            "port_security": random.choice([True, True, False]),
            "environmental_response": random.choice([True, True, False]),
            "patrol_hours": "24/7",
            "annual_budget_sar": round(random.uniform(5000000, 90000000), 2),
            "readiness_level": random.choice(["Normal", "Normal", "High", "Maximum", "Standby"]),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "currency": "SAR",
            "status": status or random.choice(["operational", "operational", "operational", "on_alert", "training", "maintenance", "standby"]),
            "notes": random.choice(["", "Rapid response unit", "Port security lead", "Dive rescue capable", "Air support available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Coast Guard Officer")
    def generate_coast_guard_officer(self, unit=None, name=None, rank=None, status=None, overrides=None):
        """Generates a coast-guard officer with rank, specialty, certifications, sea time and contact details.

        Arguments:
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``rank`` (default ``None``): Optional rank value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``officer_id``, ``service_number``, ``unit_id``, ``unit_name``, ``name``, ``rank``, ``specialty``, ``phone``, ``email``, ``certifications``, ``experience_years``, ``sea_hours``, ``missions_completed``, ``rescue_dives``, ``languages``, ``shift``, ``rating``, ``unit``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coast Guard Officer |
        """
        unit = unit or self.generate_coast_guard_unit()
        name = name or self._person()
        record = {
            "officer_id": f"cgo_{secrets.token_hex(4)}",
            "service_number": f"CG-{random.randint(100000, 999999)}",
            "unit_id": unit.get("unit_id"),
            "unit_name": unit.get("name"),
            "name": name,
            "rank": rank or random.choice(self.RANKS),
            "specialty": random.choice(["Navigation", "Marine Engineering", "Search and Rescue", "Port Security", "Diving", "Communications", "Aviation", "Law Enforcement", "Medical"]),
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@coastguard.example.sa",
            "certifications": random.sample(["STCW", "Marine Safety", "Advanced First Aid", "Dive Master", "Fire Fighting", "Helicopter Operations", "Rescue Swimmer", "Vessel Boarding"], k=random.randint(2, 5)),
            "experience_years": random.randint(1, 30),
            "sea_hours": random.randint(200, 18000),
            "missions_completed": random.randint(10, 1500),
            "rescue_dives": random.randint(0, 500),
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 3)),
            "shift": random.choice(["Morning", "Evening", "Night", "Rotating", "On-call"]),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "unit": unit,
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Senior boarding officer", "Dive team lead", "Rescue swimmer", "Night operations"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Coast Guard Vessel")
    def generate_coast_guard_vessel(self, unit=None, vessel_type=None, name=None, year=None, status=None, overrides=None):
        """Generates a vessel/aircraft with type, crew, speed, fuel, maintenance and readiness.

        Arguments:
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``vessel_type`` (default ``None``): Optional vessel type override; must be one of ``Get Fishing Vessel Types``.
        - ``name`` (default ``None``): Optional display name override.
        - ``year`` (default ``None``): Optional vehicle model year.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``vessel_id``, ``vessel_code``, ``unit_id``, ``unit_name``, ``name``, ``vessel_type``, ``is_aircraft``, ``manufacturer``, ``model``, ``year``, ``age_years``, ``max_speed_knots``, ``cruise_speed_knots``, ``length_m``, ``crew_required``, ``passengers_capacity``, ``range_nm``, ``fuel_capacity_liters``, ``fuel_type``, ``equipment``, ``operating_hours``, ``last_service_date``, ``next_service_date``, ``last_inspection_date``, ``unit``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coast Guard Vessel |
        """
        unit = unit or self.generate_coast_guard_unit()
        vessel_type = vessel_type or random.choice(self.VESSEL_TYPES)
        name = name or f"{unit.get('city', 'Coastal')} {vessel_type} {random.randint(1, 99)}"
        built = int(year) if year is not None else random.randint(2008, 2026)
        last_service = self._now().date() - timedelta(days=random.randint(5, 120))
        is_air = vessel_type in ("Helicopter", "Fixed-wing Aircraft", "Drone")
        record = {
            "vessel_id": f"cgv_{secrets.token_hex(4)}",
            "vessel_code": f"CG-{random.randint(100, 999)}",
            "unit_id": unit.get("unit_id"),
            "unit_name": unit.get("name"),
            "name": name,
            "vessel_type": vessel_type,
            "is_aircraft": is_air,
            "manufacturer": random.choice(["Austal", "Safehaven Marine", "Metal Shark", "RB Sakers", "Airbus", "Sikorsky", "Bell", "Triton"]),
            "model": f"{vessel_type[:3].upper()}-{random.randint(100, 999)}",
            "year": built,
            "age_years": max(0, self._now().year - built),
            "max_speed_knots": round(random.uniform(25, 45), 1) if not is_air else round(random.uniform(120, 250), 1),
            "cruise_speed_knots": round(random.uniform(18, 32), 1) if not is_air else round(random.uniform(110, 210), 1),
            "length_m": round(random.uniform(7, 65), 1) if not is_air else None,
            "crew_required": random.randint(2, 8) if not is_air else random.randint(1, 6),
            "passengers_capacity": random.randint(4, 40) if not is_air else random.randint(0, 12),
            "range_nm": random.randint(150, 5500),
            "fuel_capacity_liters": random.randint(500, 85000) if not is_air else random.randint(800, 12000),
            "fuel_type": random.choice(["Diesel", "Marine Diesel", "Aviation Fuel", "Battery", "Hybrid"]),
            "equipment": random.sample(["Radar", "Sonar", "Night vision", "Rescue winch", "Fire monitor", "Medical bay", "Diving gear", "Thermal camera"], k=random.randint(4, 7)),
            "operating_hours": random.randint(100, 15000),
            "last_service_date": last_service.isoformat(),
            "next_service_date": (last_service + timedelta(days=random.choice([30, 60, 90, 180]))).isoformat(),
            "last_inspection_date": self._date_from_days(-random.randint(1, 90)).isoformat(),
            "unit": unit,
            "status": status or random.choice(["available", "available", "available", "on_mission", "standby", "maintenance", "out_of_service"]),
            "notes": random.choice(["", "Night-capable", "Rapid response", "New radar", "Needs fuel check"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Coast Guard Mission")
    def generate_coast_guard_mission(self, unit=None, vessel=None, mission_type=None, mission_date=None, hours=None, status=None, overrides=None):
        """Generates a mission with schedule, hours, distance, people rescued, outcome and risk.

        Arguments:
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``vessel`` (default ``None``): Optional vessel dictionary used to link IDs and ports.
        - ``mission_type`` (default ``None``): Optional mission type override; a realistic value is chosen when omitted.
        - ``mission_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``mission_id``, ``mission_code``, ``unit_id``, ``unit_name``, ``vessel_id``, ``vessel_name``, ``vessel_type``, ``mission_type``, ``date``, ``start_time``, ``hours``, ``distance_nm``, ``region``, ``coordinates``, ``crew_count``, ``people_rescued``, ``vessels_assisted``, ``persons_detained``, ``weather``, ``sea_state``, ``fuel_used_liters``, ``risk_level``, ``outcome``, ``report_filed``, ``unit``, ``vessel``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coast Guard Mission |
        """
        unit = unit or self.generate_coast_guard_unit()
        vessel = vessel or self.generate_coast_guard_vessel(unit=unit)
        mission_type = mission_type or random.choice(self.MISSION_TYPES)
        day = date.fromisoformat(str(mission_date)) if mission_date else self._date_from_days(-random.randint(0, 40))
        duration = float(hours) if hours is not None else round(random.uniform(1.0, 24.0), 1)
        speed = float(vessel.get("cruise_speed_knots", 25.0) or 25.0)
        distance = round(duration * speed, 1)
        record = {
            "mission_id": f"cgm_{secrets.token_hex(4)}",
            "mission_code": f"MSN-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "unit_id": unit.get("unit_id"),
            "unit_name": unit.get("name"),
            "vessel_id": vessel.get("vessel_id"),
            "vessel_name": vessel.get("name"),
            "vessel_type": vessel.get("vessel_type"),
            "mission_type": mission_type,
            "date": day.isoformat(),
            "start_time": f"{random.randint(0, 23):02d}:{random.choice(['00', '15', '30', '45'])}",
            "hours": duration,
            "distance_nm": distance,
            "region": unit.get("region"),
            "coordinates": f"{round(random.uniform(16, 32), 4)}N, {round(random.uniform(35, 56), 4)}E",
            "crew_count": int(vessel.get("crew_required", 4) or 4),
            "people_rescued": random.randint(0, 30) if mission_type in ("Search and Rescue", "Medical Evacuation") else 0,
            "vessels_assisted": random.randint(0, 8),
            "persons_detained": random.randint(0, 25) if mission_type in ("Drug Interdiction", "Law Enforcement", "Port Security") else 0,
            "weather": random.choice(["Calm", "Calm", "Rough", "Windy", "Fog", "Night clear"]),
            "sea_state": random.choice(["Calm", "Slight", "Moderate", "Rough"]),
            "fuel_used_liters": round(duration * random.uniform(30, 400), 1),
            "risk_level": random.choice(["Low", "Low", "Moderate", "High", "Extreme"]),
            "outcome": random.choice(["Completed successfully", "Completed successfully", "Assisted", "Standby", "Aborted", "Ongoing"]),
            "report_filed": random.choice([True, True, False]),
            "unit": unit,
            "vessel": vessel,
            "status": status or random.choice(["scheduled", "dispatched", "in_progress", "completed", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Coordinated with port authority", "Night operation", "Medical evacuation", "Joint agency mission"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Coast Guard Rescue")
    def generate_coast_guard_rescue(self, unit=None, vessel=None, rescue_date=None, status=None, overrides=None):
        """Generates a rescue operation with persons rescued, vessels assisted, duration and outcome.

        Arguments:
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``vessel`` (default ``None``): Optional vessel dictionary used to link IDs and ports.
        - ``rescue_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``rescue_id``, ``rescue_code``, ``unit_id``, ``unit_name``, ``vessel_id``, ``vessel_name``, ``date``, ``reported_time``, ``location``, ``cause``, ``persons_rescued``, ``vessels_assisted``, ``casualties``, ``injuries``, ``duration_hours``, ``response_minutes``, ``helicopter_support``, ``medical_evacuation``, ``outcome``, ``media_reported``, ``unit``, ``vessel``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coast Guard Rescue |
        """
        unit = unit or self.generate_coast_guard_unit()
        vessel = vessel or self.generate_coast_guard_vessel(unit=unit)
        day = date.fromisoformat(str(rescue_date)) if rescue_date else self._date_from_days(-random.randint(0, 25))
        duration = round(random.uniform(0.5, 12.0), 1)
        rescued = random.randint(1, 25)
        record = {
            "rescue_id": f"cgr_{secrets.token_hex(4)}",
            "rescue_code": f"RES-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "unit_id": unit.get("unit_id"),
            "unit_name": unit.get("name"),
            "vessel_id": vessel.get("vessel_id"),
            "vessel_name": vessel.get("name"),
            "date": day.isoformat(),
            "reported_time": f"{random.randint(0, 23):02d}:{random.choice(['00', '15', '30', '45'])}",
            "location": random.choice(["Open sea", "Near shore", "Coral reef", "Harbor entrance", "Island", "Sandbank", "Shipping lane"]),
            "cause": random.choice(["Engine failure", "Fishing boat capsized", "Swimmer distress", "Medical emergency", "Fuel shortage", "Collision", "Bad weather", "Flooding"]),
            "persons_rescued": rescued,
            "vessels_assisted": random.randint(1, 5),
            "casualties": random.randint(0, min(2, rescued)),
            "injuries": random.randint(0, min(5, rescued)),
            "duration_hours": duration,
            "response_minutes": random.randint(5, 40),
            "helicopter_support": random.choice([True, False]),
            "medical_evacuation": random.choice([True, False]),
            "outcome": random.choice(["All safe", "All safe", "Transferred to hospital", "Vessel towed", "Search suspended", "Ongoing"]),
            "media_reported": random.choice([True, False]),
            "unit": unit,
            "vessel": vessel,
            "status": status or random.choice(["reported", "active", "active", "resolved", "resolved", "closed"]),
            "notes": random.choice(["", "Life jackets worn", "Hypothermia treatment", "Tow completed", "Coast radio praised crew"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Coast Guard Inspection")
    def generate_coast_guard_inspection(self, unit=None, vessel=None, inspection_date=None, status=None, overrides=None):
        """Generates a vessel inspection with score, findings, result and next inspection date.

        Arguments:
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``vessel`` (default ``None``): Optional vessel dictionary used to link IDs and ports.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``unit_id``, ``vessel_id``, ``vessel_name``, ``inspector_name``, ``date``, ``inspection_type``, ``areas_checked``, ``findings_count``, ``findings``, ``critical_findings``, ``score``, ``result``, ``corrective_actions``, ``certificate_issued``, ``next_inspection_date``, ``vessel_cleared``, ``unit``, ``vessel``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coast Guard Inspection |
        """
        unit = unit or self.generate_coast_guard_unit()
        vessel = vessel or self.generate_coast_guard_vessel(unit=unit)
        day = date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0)
        findings = random.randint(0, 6)
        score = max(0, 100 - findings * random.randint(5, 12))
        record = {
            "inspection_id": f"cgi_{secrets.token_hex(4)}",
            "inspection_code": f"CINSP-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "unit_id": unit.get("unit_id"),
            "vessel_id": vessel.get("vessel_id"),
            "vessel_name": vessel.get("name"),
            "inspector_name": self._person(),
            "date": day.isoformat(),
            "inspection_type": random.choice(["Annual", "Quarterly", "Pre-deployment", "Post-mission", "Safety", "Compliance"]),
            "areas_checked": random.sample(self.INSPECTION_AREAS, k=random.randint(5, 9)),
            "findings_count": findings,
            "findings": random.sample(["Expired flare", "Loose railing", "Navigation light out", "Fire extinguisher overdue", "Radio issue", "Hull corrosion", "Missing documentation", "Engine leak"], k=min(findings, 8)),
            "critical_findings": random.randint(0, min(2, findings)),
            "score": score,
            "result": "pass" if score >= 80 else ("conditional" if score >= 60 else "fail"),
            "corrective_actions": 0 if findings == 0 else random.randint(1, findings),
            "certificate_issued": score >= 80,
            "next_inspection_date": (day + timedelta(days=random.choice([180, 365]))).isoformat(),
            "vessel_cleared": score >= 60,
            "unit": unit,
            "vessel": vessel,
            "status": status or random.choice(["scheduled", "completed", "completed", "passed", "failed", "overdue"]),
            "notes": random.choice(["", "Cleared for duty", "Repairs needed", "Re-inspection required", "Certificate issued"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Coast Guard Training")
    def generate_coast_guard_training(self, unit=None, instructor=None, topic=None, start_date=None, hours=None, attendees=None, status=None, overrides=None):
        """Generates a training session with topic, instructor, hours, attendees, pass rate and status.

        Arguments:
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``topic`` (default ``None``): Optional topic value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``training_id``, ``training_code``, ``unit_id``, ``unit_name``, ``instructor_id``, ``instructor_name``, ``topic``, ``date``, ``start_time``, ``duration_hours``, ``location``, ``attendees``, ``passed``, ``failed``, ``pass_rate_percent``, ``certification_issued``, ``practical_assessment``, ``equipment_used``, ``unit``, ``instructor``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coast Guard Training |
        """
        unit = unit or self.generate_coast_guard_unit()
        instructor = instructor or self.generate_coast_guard_officer(unit=unit)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = float(hours) if hours is not None else random.choice([2, 4, 6, 8])
        count = int(attendees) if attendees is not None else random.randint(5, 80)
        passed = random.randint(max(0, count - max(1, count // 10)), count)
        record = {
            "training_id": f"cgt_{secrets.token_hex(4)}",
            "training_code": f"CGTR-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "unit_id": unit.get("unit_id"),
            "unit_name": unit.get("name"),
            "instructor_id": instructor.get("officer_id"),
            "instructor_name": instructor.get("name"),
            "topic": topic or random.choice(["Search and Rescue", "Vessel Boarding", "Dive Rescue", "Fire Fighting", "First Aid", "Navigation", "Radio Communications", "Environmental Response", "Helicopter Operations"]),
            "date": day.isoformat(),
            "start_time": random.choice(["06:00", "08:00", "09:00", "13:00", "16:00"]),
            "duration_hours": duration,
            "location": random.choice(["Training Center", "Harbor", "Open Water", "Simulator", "Classroom", "Air Base"]),
            "attendees": count,
            "passed": passed,
            "failed": count - passed,
            "pass_rate_percent": round(passed / max(1, count) * 100.0, 1),
            "certification_issued": random.choice([True, True, False]),
            "practical_assessment": random.choice([True, True, False]),
            "equipment_used": random.sample(["Boats", "Diving suits", "Radio", "Fire hoses", "Mannequin", "Radar", "Helicopter winch"], k=random.randint(2, 5)),
            "unit": unit,
            "instructor": instructor,
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Practical assessment included", "Mandatory refresher", "Joint training", "Night drill"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Coast Guard Equipment")
    def generate_coast_guard_equipment(self, unit=None, category=None, name=None, quantity=None, status=None, overrides=None):
        """Generates coast-guard equipment with category, quantity, condition, checks and replacement cost.

        Arguments:
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``category`` (default ``None``): Category value override.
        - ``name`` (default ``None``): Optional display name override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``equipment_id``, ``equipment_code``, ``unit_id``, ``unit_name``, ``name``, ``category``, ``quantity``, ``issued_quantity``, ``condition``, ``brand``, ``last_check_date``, ``next_check_date``, ``check_passed``, ``unit_replacement_cost``, ``total_replacement_cost``, ``storage_location``, ``unit``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coast Guard Equipment |
        """
        unit = unit or self.generate_coast_guard_unit()
        category = category or random.choice(["Rescue", "Diving", "Communication", "Medical", "Navigation", "Firefighting", "Personal Protective", "Hazmat"])
        name = name or f"{category} {random.choice(['Kit', 'Set', 'Unit', 'Pack'])} {random.randint(1, 99)}"
        qty = int(quantity) if quantity is not None else random.randint(1, 100)
        last = self._now().date() - timedelta(days=random.randint(1, 180))
        cost = round(random.uniform(80, 25000), 2)
        record = {
            "equipment_id": f"cge_{secrets.token_hex(4)}",
            "equipment_code": f"CGEQ-{random.randint(1000, 9999)}",
            "unit_id": unit.get("unit_id"),
            "unit_name": unit.get("name"),
            "name": name,
            "category": category,
            "quantity": qty,
            "issued_quantity": random.randint(0, qty),
            "condition": random.choice(["New", "Excellent", "Good", "Good", "Fair", "Needs repair"]),
            "brand": random.choice(["Mustang Survival", "Petzl", "Garmin", "Motorola", "Dräger", "Zoll", "Custom"]),
            "last_check_date": last.isoformat(),
            "next_check_date": (last + timedelta(days=random.choice([30, 90, 180]))).isoformat(),
            "check_passed": random.choice([True, True, False]),
            "unit_replacement_cost": cost,
            "total_replacement_cost": round(cost * qty, 2),
            "storage_location": random.choice(["Equipment Room", "Vessel Locker", "Warehouse", "Dive Locker", "Medical Bay"]),
            "unit": unit,
            "currency": unit.get("currency", "SAR"),
            "status": status or random.choice(["ready", "ready", "issued", "maintenance", "needs_inspection", "retired"]),
            "notes": random.choice(["", "Checked monthly", "Replacement ordered", "Ready for duty", "In use on vessel"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Coast Guard Permit")
    def generate_coast_guard_permit(self, unit=None, permit_type=None, holder_name=None, issue_date=None, status=None, overrides=None):
        """Generates a maritime permit with type, holder, authority, validity, fees, VAT and total.

        Arguments:
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``permit_type`` (default ``None``): Optional permit type override; a realistic value is chosen when omitted.
        - ``holder_name`` (default ``None``): Optional license holder name override.
        - ``issue_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``unit_id``, ``unit_name``, ``permit_type``, ``holder_name``, ``organization``, ``region``, ``issue_date``, ``expiry_date``, ``duration_days``, ``permit_fee``, ``vat_amount``, ``total``, ``inspection_required``, ``inspection_passed``, ``conditions``, ``unit``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coast Guard Permit |
        """
        unit = unit or self.generate_coast_guard_unit()
        holder_name = holder_name or self._person()
        permit_type = permit_type or random.choice(["Vessel Registration", "Maritime Event Permit", "Fishing License", "Port Entry Permit", "Film Permit", "Boat Safety Certificate", "Jet Ski Permit", "Research Permit"])
        day = date.fromisoformat(str(issue_date)) if issue_date else self._date_from_days(0)
        duration = random.choice([30, 90, 180, 365, 730])
        fee = round(random.uniform(100, 3500), 2)
        vat = round(fee * 0.15, 2)
        record = {
            "permit_id": f"cgpm_{secrets.token_hex(4)}",
            "permit_number": f"CGP-{random.randint(100000, 999999)}",
            "unit_id": unit.get("unit_id"),
            "unit_name": unit.get("name"),
            "permit_type": permit_type,
            "holder_name": holder_name,
            "organization": random.choice(["Marine Tours Co", "Fishing Fleet", "Sailing Club", "Film Production", "Research Institute", "Personal", "Port Operator"]),
            "region": unit.get("region"),
            "issue_date": day.isoformat(),
            "expiry_date": (day + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "permit_fee": fee,
            "vat_amount": vat,
            "total": round(fee + vat, 2),
            "inspection_required": random.choice([True, True, False]),
            "inspection_passed": random.choice([True, True, False]),
            "conditions": random.sample(["Life jackets required", "Daylight only", "Radio check-in", "No anchoring", "Speed limit 5 knots", "Licensed captain"], k=random.randint(2, 4)),
            "unit": unit,
            "currency": unit.get("currency", "SAR"),
            "status": status or random.choice(["applied", "under_review", "approved", "active", "active", "expired", "rejected"]),
            "notes": random.choice(["", "Permit card issued", "Inspection booked", "Conditions attached", "Renewal reminder sent"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Coast Guard Invoice")
    def generate_coast_guard_invoice(self, unit=None, permit=None, training=None, inspection_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled coast-guard invoice from permits, training and inspection fees.

        Arguments:
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``permit`` (default ``None``): Optional permit record to link or reuse.
        - ``training`` (default ``None``): Optional training value; the default or a generated value is used when omitted.
        - ``inspection_fee`` (default ``None``): Optional inspection fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``unit_id``, ``unit_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``unit``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Coast Guard Invoice |
        """
        unit = unit or self.generate_coast_guard_unit()
        items = []
        if permit:
            items.append({"description": f"{permit.get('permit_type', 'Maritime permit')}", "quantity": 1, "unit_price": float(permit.get("permit_fee", 0.0))})
        if training:
            items.append({"description": f"{training.get('topic', 'Training')} x {training.get('attendees', 1)}", "quantity": 1, "unit_price": float(training.get("duration_hours", 1)) * 100.0})
        if inspection_fee is not None:
            items.append({"description": "Vessel inspection fee", "quantity": 1, "unit_price": float(inspection_fee)})
        if not items:
            items.append({"description": "Maritime service fee", "quantity": 1, "unit_price": 500.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"cgi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-CGU-{random.randint(100000, 999999)}",
            "unit_id": unit.get("unit_id"),
            "unit_name": unit.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": unit.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=14)).isoformat(),
            "payment_method": random.choice(["Card", "Bank Transfer", "Cash", "Government Account"]),
            "unit": unit,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Permit included", "Training invoice", "Vessel inspection fee"]),
        }
        return self._merge_overrides(record, overrides)
