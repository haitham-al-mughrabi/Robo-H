import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AviationMaintenanceDataGenerator:
    """
    Robot Framework library for aircraft maintenance/CAMO test data: aircraft,
    maintenance checks, work orders, defects, parts, component lifing and
    compliance ADs.

    Examples:
    | ${aircraft}= | Generate Aircraft | aircraft_type="A320" |
    | ${check}= | Generate Maintenance Check | aircraft=${aircraft} |
    | ${defect}= | Generate Aircraft Defect | aircraft=${aircraft} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    AIRCRAFT_TYPES = ["A320neo", "A321neo", "A330-300", "A350-900", "A380", "B737-800", "B737 MAX 8", "B777-300ER", "B787-9", "B787-10", "E190", "ATR 72-600", "Cessna 172", "Gulfstream G650", "Cargo B777F"]
    OPERATORS = ["Saudia", "flyadeal", "Flynas", "Riyadh Air", "Saudi Aramco Aviation", "Gulf Air", "Emirates", "Qatar Airways", "Private Operator", "Cargo Airline"]
    ATA_CHAPTERS = ["05 Time Limits", "21 Air Conditioning", "24 Electrical Power", "26 Fire Protection", "27 Flight Controls", "28 Fuel", "29 Hydraulic Power", "32 Landing Gear", "33 Lights", "34 Navigation", "36 Pneumatic", "49 APU", "52 Doors", "56 Windows", "71 Power Plant", "72 Engine", "73 Engine Fuel", "76 Engine Controls", "79 Engine Oil", "80 Starting"]
    CHECK_TYPES = ["Line Check", "A-Check", "B-Check", "C-Check", "D-Check", "Weekly Check", "Transit Check", "Daily Check", "Engine Shop Visit", "Landing Gear Overhaul", "Structural Inspection"]
    DEFECTS = ["Hydraulic leak", "APU fail to start", "Tire worn beyond limit", "Brake wear pin extended", "FADEC fault", "Cabin pressure controller fault", "Navigation light inoperative", "Weather radar fault", "Fuel pump low pressure", "Crack in flap track fairing", "Corrosion found during inspection", "Windscreen delamination", "Smoke detector fault", "Emergency slide pressure low", "Autopilot disconnect"]
    WORK_AREAS = ["Line Maintenance", "Base Maintenance Hangar", "Engine Shop", "Component Shop", "Stores", "Ramp", "Avionics Lab", "Paint Shop"]
    STATUSES = ["scheduled", "planned", "ready_for_input", "in_work", "in_work", "awaiting_parts", "inspection", "released", "released", "deferred", "cancelled"]
    DEFECT_STATUSES = ["open", "open", "deferred", "under_investigation", "rectified", "rectified", "closed", "cancelled"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    REGISTRATIONS = ["HZ-", "HZA-", "7T-", "TC-", "A6-", "N"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(AviationMaintenanceDataGenerator.FIRST_NAMES)} {random.choice(AviationMaintenanceDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _registration():
        prefix = random.choice(AviationMaintenanceDataGenerator.REGISTRATIONS)
        if prefix.endswith("-"):
            suffix = "".join(random.choices("ABCDEFGHJKLMNPQRSTUVWXYZ", k=4))
            return prefix + suffix
        return "N" + str(random.randint(100, 999)) + "".join(random.choices("ABCDEFGHJKLMNPQRSTUVWXYZ", k=2))

    @keyword("Get Aircraft Types")
    def get_aircraft_types(self):
        """Returns supported aircraft types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Aircraft Types |
        """
        return list(self.AIRCRAFT_TYPES)

    @keyword("Get Maintenance Check Types")
    def get_maintenance_check_types(self):
        """Returns supported maintenance check types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Maintenance Check Types |
        """
        return list(self.CHECK_TYPES)

    @keyword("Generate Aircraft")
    def generate_aircraft(self, registration=None, aircraft_type=None, operator=None, serial_number=None, status=None):
        """Generates an aircraft with registration, hours, cycles, base and status.

        Arguments:
        - ``registration`` (default ``None``): Optional registration value; the default or a generated value is used when omitted.
        - ``aircraft_type`` (default ``None``): Optional aircraft type override; a realistic value is chosen when omitted.
        - ``operator`` (default ``None``): Optional operator value; the default or a generated value is used when omitted.
        - ``serial_number`` (default ``None``): Optional serial number value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``aircraft_id``, ``registration``, ``aircraft_type``, ``manufacturer``, ``serial_number``, ``operator``, ``fleet_number``, ``year_built``, ``delivery_date``, ``base_airport``, ``home_base``, ``total_flight_hours``, ``total_cycles``, ``hours_since_last_check``, ``cycles_since_last_check``, ``engine_model``, ``engine_count``, ``apu_model``, ``seat_capacity``, ``maximum_takeoff_weight_kg``, ``etops_minutes``, ``rvsm_certified``, ``cat_iii_capable``, ``adsb_out``, ``configuration``, ``livery``, ``insurance_expiry``, ``certificate_of_airworthiness_expiry``, ``next_heavy_check``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Aircraft |
        """
        aircraft_type = aircraft_type or random.choice(self.AIRCRAFT_TYPES)
        if aircraft_type not in self.AIRCRAFT_TYPES:
            raise ValueError(f"Unsupported aircraft_type '{aircraft_type}'")
        operator = operator or random.choice(self.OPERATORS)
        reg = registration or self._registration()
        serial = serial_number or f"{random.randint(1000, 99999)}"
        built_year = random.randint(2005, 2025)
        flight_hours = round(random.uniform(500, 65000), 1)
        cycles = int(flight_hours * random.uniform(0.4, 1.2))
        return {
            "aircraft_id": f"ac_{secrets.token_hex(4)}",
            "registration": reg,
            "aircraft_type": aircraft_type,
            "manufacturer": "Airbus" if aircraft_type.startswith("A") else ("Boeing" if aircraft_type.startswith("B") else ("Embraer" if aircraft_type == "E190" else ("ATR" if aircraft_type.startswith("ATR") else ("Cessna" if "Cessna" in aircraft_type else "Gulfstream")))),
            "serial_number": serial,
            "operator": operator,
            "fleet_number": f"FN-{random.randint(100, 999)}",
            "year_built": built_year,
            "delivery_date": (date.today() - timedelta(days=random.randint(30, 7000))).isoformat(),
            "base_airport": random.choice(["RUH", "JED", "DMM", "MED", "TUU", "XXX", "DXB", "DOH", "CAI"]),
            "home_base": random.choice(["RUH", "JED", "DMM", "MED", "DXB"]),
            "total_flight_hours": flight_hours,
            "total_cycles": cycles,
            "hours_since_last_check": round(random.uniform(0, 600), 1),
            "cycles_since_last_check": random.randint(0, 500),
            "engine_model": random.choice(["CFM LEAP-1A", "CFM56-7B", "PW1100G", "Trent XWB", "GE90-115B", "GEnx-1B", "PW150A", "PT6A-114A", "CF34-10E"]),
            "engine_count": 2 if aircraft_type not in ("Cessna 172", "ATR 72-600", "E190") else (1 if aircraft_type == "Cessna 172" else 2),
            "apu_model": random.choice(["APS3200", "APS5000", "GTCP131-9B", "GTCP331-500", "GTCP36-150", "None"]),
            "seat_capacity": random.randint(4, 850),
            "maximum_takeoff_weight_kg": random.randint(1000, 575000),
            "etops_minutes": random.choice([60, 120, 180, 240, 330, None]),
            "rvsm_certified": random.choice([True, True, True, False]),
            "cat_iii_capable": random.choice([True, False]),
            "adsb_out": random.choice([True, True, True, False]),
            "configuration": random.choice(["Passenger", "Passenger", "Cargo", "VIP", "Combi"]),
            "livery": random.choice(["Standard", "Special", "Retro", "Alliance", "Basic"]),
            "insurance_expiry": (date.today() + timedelta(days=random.randint(-30, 365))).isoformat(),
            "certificate_of_airworthiness_expiry": (date.today() + timedelta(days=random.randint(-30, 730))).isoformat(),
            "next_heavy_check": (date.today() + timedelta(days=random.randint(1, 365))).isoformat(),
            "status": status or random.choice(["in_service", "in_service", "in_service", "in_maintenance", "stored", "retired", "leased_out", "grounded"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Maintenance Check")
    def generate_maintenance_check(self, aircraft=None, check_type=None, check_date=None, days_from_now=None, status=None, hangar=None):
        """Generates a maintenance check with schedule, man-hours, findings, certifying staff and release.

        Arguments:
        - ``aircraft`` (default ``None``): Optional aircraft value; the default or a generated value is used when omitted.
        - ``check_type`` (default ``None``): Optional check type override; a realistic value is chosen when omitted.
        - ``check_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``hangar`` (default ``None``): Optional hangar value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``check_id``, ``check_number``, ``aircraft_id``, ``registration``, ``aircraft_type``, ``operator``, ``check_type``, ``ata_chapter``, ``scheduled_date``, ``start_date``, ``completion_date``, ``duration_hours``, ``manpower_required``, ``man_hours_planned``, ``man_hours_actual``, ``hangar``, ``mro_provider``, ``certifying_staff``, ``license_number``, ``findings``, ``defects_raised``, ``parts_required``, ``parts_available``, ``first_time_fix``, ``deferred_items``, ``critical_defect``, ``release_date``, ``release_signature``, ``airworthiness_release``, ``cost``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Maintenance Check |
        """
        aircraft = aircraft or self.generate_aircraft()
        check_type = check_type or random.choice(self.CHECK_TYPES)
        if check_type not in self.CHECK_TYPES:
            check_type = "Line Check"
        day = date.fromisoformat(str(check_date)[:10]) if check_date else date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-20, -7, 0, 1, 2, 3, 5, 7, 14]))
        base_duration = {"Line Check": 2, "Transit Check": 1, "Daily Check": 4, "Weekly Check": 8, "A-Check": 48, "B-Check": 120, "C-Check": 480, "D-Check": 3000, "Engine Shop Visit": 720, "Landing Gear Overhaul": 360, "Structural Inspection": 240}.get(check_type, 24)
        duration_hours = int(base_duration * random.uniform(0.85, 1.25))
        manpower = max(1, int(duration_hours / random.uniform(2, 12)))
        findings = random.randint(0, 20) if "Check" in check_type and check_type not in ("Line Check", "Transit Check") else random.randint(0, 3)
        released = status in ("released",) or (day < date.today() and status != "deferred")
        return {
            "check_id": f"mchk_{secrets.token_hex(4)}",
            "check_number": f"MCHK-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "aircraft_id": aircraft.get("aircraft_id"),
            "registration": aircraft.get("registration"),
            "aircraft_type": aircraft.get("aircraft_type"),
            "operator": aircraft.get("operator"),
            "check_type": check_type,
            "ata_chapter": random.choice(self.ATA_CHAPTERS),
            "scheduled_date": day.isoformat(),
            "start_date": day.isoformat() if released or status == "in_work" else None,
            "completion_date": (day + timedelta(days=max(0, duration_hours // 12))).isoformat() if released else None,
            "duration_hours": duration_hours,
            "manpower_required": manpower,
            "man_hours_planned": round(duration_hours * manpower * random.uniform(0.7, 1.1), 1),
            "man_hours_actual": round(duration_hours * manpower * random.uniform(0.8, 1.3), 1) if released else None,
            "hangar": hangar or random.choice(["Hangar 1", "Hangar 2", "Hangar 3", "Line Apron", "Engine Shop", "Component Shop", "Off-site MRO"]),
            "mro_provider": random.choice(["In-house", "Saudia Technic", "Etihad Engineering", "Lufthansa Technik", "Air France KLM MRO", "ST Engineering", "Local MRO"]),
            "certifying_staff": self._person(),
            "license_number": f"AML-{random.randint(100000, 999999)}",
            "findings": findings,
            "defects_raised": random.randint(0, 5),
            "parts_required": random.sample(["Brake unit", "Tire", "Hydraulic pump", "APU starter", "Filter kit", "Avionics LRU", "Seals", "Engine igniter", "None"], k=random.randint(0, 3)),
            "parts_available": random.choice([True, True, False]) if findings else True,
            "first_time_fix": random.choice([True, True, False]) if released else None,
            "deferred_items": random.randint(0, 3) if released else 0,
            "critical_defect": random.choice([False, False, False, True]),
            "release_date": (day + timedelta(days=max(0, duration_hours // 12))).isoformat() if released else None,
            "release_signature": self._person() if released else None,
            "airworthiness_release": released,
            "cost": round(duration_hours * manpower * random.uniform(45, 180) + findings * random.uniform(500, 8000), 2),
            "currency": "SAR",
            "status": status or ("released" if released else random.choice(["scheduled", "planned", "in_work", "awaiting_parts", "inspection", "released", "deferred", "cancelled"])),
            "notes": random.choice(["", "Aircraft on ground (AOG)", "Routine scheduled check", "Parts delivery delayed", "Requires NDT inspection", "Return to service approved"]),
        }

    @keyword("Generate Aircraft Defect")
    def generate_aircraft_defect(self, aircraft=None, title=None, severity=None, status=None):
        """Generates an aircraft defect with description, ATA chapter, MEL reference and rectification.

        Arguments:
        - ``aircraft`` (default ``None``): Optional aircraft value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``defect_id``, ``defect_number``, ``aircraft_id``, ``registration``, ``aircraft_type``, ``operator``, ``title``, ``description``, ``ata_chapter``, ``severity``, ``aircraft_on_ground``, ``flight_phase``, ``reported_at``, ``reported_by``, ``station``, ``logged_in_tech_log``, ``mel_reference``, ``mel_category``, ``mel_days_allowed``, ``deferred_days_used``, ``remainder_item``, ``rectified``, ``rectification``, ``rectified_at``, ``rectified_by``, ``parts_used``, ``work_order_id``, ``repeat_defect``, ``safety_impact``, ``status``, ``currency``, ``repair_cost``, ``notes``.

        Example:
        | ${result}= | Generate Aircraft Defect |
        """
        aircraft = aircraft or self.generate_aircraft()
        title = title or random.choice(self.DEFECTS)
        severity = severity or random.choice(["minor", "minor", "minor", "major", "critical"])
        reported = self._now() - timedelta(hours=random.randint(1, 200))
        rectified = random.choice([True, True, False]) if status is None else status == "rectified"
        mel = random.choice(["MEL 21-31-01", "MEL 27-31-01", "MEL 29-11-01", "MEL 32-41-01", "MEL 34-21-01", "MEL 36-11-01", "MEL 49-12-01", "MEL 52-11-01", "MEL 80-11-01", "No MEL"]) if severity != "critical" else "No MEL"
        return {
            "defect_id": f"def_{secrets.token_hex(4)}",
            "defect_number": f"DF-{reported.year}-{random.randint(10000, 99999)}",
            "aircraft_id": aircraft.get("aircraft_id"),
            "registration": aircraft.get("registration"),
            "aircraft_type": aircraft.get("aircraft_type"),
            "operator": aircraft.get("operator"),
            "title": title,
            "description": f"{title} reported by {random.choice(['Flight Crew', 'Cabin Crew', 'Line Engineer', 'Maintenance', 'Passenger', 'Did not occur in flight'])}.",
            "ata_chapter": random.choice(self.ATA_CHAPTERS),
            "severity": severity,
            "aircraft_on_ground": severity == "critical" or random.choice([False, False, True]),
            "flight_phase": random.choice(["Pre-flight", "Takeoff", "Climb", "Cruise", "Descent", "Landing", "Parked", "Maintenance"]),
            "reported_at": self._iso(reported),
            "reported_by": self._person(),
            "station": random.choice(["RUH", "JED", "DMM", "MED", "DXB", "DOH", "CAI", "TUU", "Other"]),
            "logged_in_tech_log": random.choice([True, True, False]),
            "mel_reference": mel,
            "mel_category": random.choice(["A", "B", "C", "D", "No MEL"]) if mel != "No MEL" else "No MEL",
            "mel_days_allowed": random.choice([1, 2, 3, 10, 120]) if mel != "No MEL" else 0,
            "deferred_days_used": random.randint(0, 3) if mel != "No MEL" else 0,
            "remainder_item": mel != "No MEL",
            "rectified": rectified,
            "rectification": random.choice(["Replaced component", "Adjusted/re-tested", "Cleaned and inspected", "Repaired per SRM", "Deferred to next check", "No fault found"]) if rectified else None,
            "rectified_at": self._iso(reported + timedelta(hours=random.randint(1, 48))) if rectified else None,
            "rectified_by": self._person() if rectified else None,
            "parts_used": random.sample(["Seal kit", "Pump", "Tire", "Sensor", "LRU", "Igniter", "Battery", "None"], k=random.randint(0, 2)),
            "work_order_id": f"mwo_{secrets.token_hex(4)}" if rectified else None,
            "repeat_defect": random.choice([False, False, False, True]),
            "safety_impact": severity in ("major", "critical"),
            "status": status or ("rectified" if rectified else random.choice(["open", "open", "deferred", "under_investigation", "closed", "cancelled"])),
            "currency": "SAR",
            "repair_cost": round(random.uniform(0, 150000), 2) if rectified else 0.0,
            "notes": random.choice(["", "Crew reported multiple times", "MEL applied", "Replacement part required", "Monitor on next flight"]),
        }

    @keyword("Generate Aviation Work Order")
    def generate_aviation_work_order(self, aircraft=None, check=None, work_area=None, priority=None, status=None):
        """Generates a maintenance work order with tasks, material, labour, cost and status.

        Arguments:
        - ``aircraft`` (default ``None``): Optional aircraft value; the default or a generated value is used when omitted.
        - ``check`` (default ``None``): Optional check value; the default or a generated value is used when omitted.
        - ``work_area`` (default ``None``): Optional work area value; the default or a generated value is used when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``work_order_id``, ``work_order_number``, ``aircraft_id``, ``registration``, ``aircraft_type``, ``operator``, ``check_id``, ``work_area``, ``priority``, ``tasks``, ``tasks_count``, ``ata_chapter``, ``description``, ``raised_at``, ``planned_start``, ``estimated_hours``, ``actual_hours``, ``assigned_technician``, ``certifying_staff``, ``related_defect``, ``materials``, ``material_cost``, ``labour_rate``, ``labour_cost``, ``external_service_cost``, ``total_cost``, ``currency``, ``hangar``, ``parts_ordered``, ``parts_received``, ``inspection_required``, ``inspection_passed``, ``released_to_service``, ``released_at``, ``status``, ``notes``, ``part_number``, ``quantity``, ``unit_cost``.

        Example:
        | ${result}= | Generate Aviation Work Order |
        """
        aircraft = aircraft or self.generate_aircraft()
        check = check or None
        work_area = work_area or random.choice(self.WORK_AREAS)
        priority = priority or random.choice(["routine", "routine", "routine", "high", "AOG"])
        if check:
            aircraft = {"aircraft_id": check.get("aircraft_id"), "registration": check.get("registration"), "aircraft_type": check.get("aircraft_type"), "operator": check.get("operator")}
        tasks = random.sample(["Visual inspection", "Functional test", "Component replacement", "Servicing", "NDT inspection", "Damage assessment", "Operational check", "Rigging/adjustment", "Corrosion treatment", "Lubrication", "Software update", "Engine borescope"], k=random.randint(1, 5))
        duration = random.randint(1, 40)
        labour_rate = round(random.uniform(180, 650), 2)
        labour_cost = round(duration * labour_rate, 2)
        material_cost = round(random.uniform(0, 120000), 2)
        released = status in ("released", None) and priority != "AOG" and random.choice([True, False, True])
        return {
            "work_order_id": f"amwo_{secrets.token_hex(5)}",
            "work_order_number": f"AWO-{date.today().year}-{random.randint(10000, 99999)}",
            "aircraft_id": aircraft.get("aircraft_id"),
            "registration": aircraft.get("registration"),
            "aircraft_type": aircraft.get("aircraft_type"),
            "operator": aircraft.get("operator"),
            "check_id": (check or {}).get("check_id"),
            "work_area": work_area,
            "priority": priority,
            "tasks": tasks,
            "tasks_count": len(tasks),
            "ata_chapter": random.choice(self.ATA_CHAPTERS),
            "description": ", ".join(tasks),
            "raised_at": self._iso(self._now() - timedelta(hours=random.randint(1, 120))),
            "planned_start": (date.today() + timedelta(days=random.choice([0, 0, 1, 2]))).isoformat(),
            "estimated_hours": duration,
            "actual_hours": round(duration * random.uniform(0.8, 1.4), 1) if released else None,
            "assigned_technician": self._person(),
            "certifying_staff": self._person() if released else None,
            "related_defect": random.choice([None, f"DF-{random.randint(10000, 99999)}"]),
            "materials": [{"part_number": f"P/N-{random.randint(1000, 99999)}", "description": item, "quantity": random.randint(1, 4), "unit_cost": round(random.uniform(50, 15000), 2)} for item in random.sample(["Brake pads", "Seal kit", "Hydraulic hose", "Filter", "LRU", "Tire", "Battery", "Igniter"], k=random.randint(0, 3))],
            "material_cost": material_cost,
            "labour_rate": labour_rate,
            "labour_cost": labour_cost,
            "external_service_cost": round(random.uniform(0, 25000), 2),
            "total_cost": round(labour_cost + material_cost + random.uniform(0, 25000), 2),
            "currency": "SAR",
            "hangar": random.choice(["Hangar 1", "Hangar 2", "Line Apron", "Engine Shop", "Avionics Lab", "Ramp"]),
            "parts_ordered": random.choice([False, False, True]),
            "parts_received": random.choice([True, True, False]) if random.random() < 0.7 else False,
            "inspection_required": random.choice([True, True, False]),
            "inspection_passed": random.choice([True, None]),
            "released_to_service": released,
            "released_at": self._iso(self._now() - timedelta(hours=random.randint(0, 20))) if released else None,
            "status": status or ("released" if released else random.choice(["planned", "in_work", "in_work", "awaiting_parts", "inspection", "released", "deferred", "cancelled"])),
            "notes": random.choice(["", "AOG - expedite parts", "Technician assigned", "Requires NDT follow-up", "Release to service after inspection"]),
        }

    @keyword("Generate Aircraft Part")
    def generate_aircraft_part(self, part_number=None, description=None, aircraft_type=None, quantity=None, status=None):
        """Generates an aircraft rotable/consumable part with stock, certification, shelf life and price.

        Arguments:
        - ``part_number`` (default ``None``): Optional part number value; the default or a generated value is used when omitted.
        - ``description`` (default ``None``): Optional description text override.
        - ``aircraft_type`` (default ``None``): Optional aircraft type override; a realistic value is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``part_id``, ``part_number``, ``serial_number``, ``description``, ``category``, ``condition``, ``aircraft_types``, ``manufacturer``, ``ata_chapter``, ``quantity``, ``unit_of_measure``, ``reorder_level``, ``reorder_needed``, ``unit_cost``, ``total_value``, ``currency``, ``store``, ``bin_location``, ``certification``, ``certificate_number``, ``dual_release``, ``shelf_life_hours``, ``shelf_life_expiry``, ``limited_life_part``, ``shelf_life_remaining_hours``, ``repair_shop``, ``exchange``, ``owner``, ``status``.

        Example:
        | ${result}= | Generate Aircraft Part |
        """
        part_number = part_number or f"P/N-{random.randint(100000, 999999)}"
        description = description or random.choice(["Brake unit", "Main wheel", "Nose wheel", "Hydraulic pump", "APU starter motor", "Engine fuel nozzle", "Air conditioning pack valve", "Navigation light", "Weather radar transceiver", "Cabin pressure controller", "Emergency slide", "Fire extinguisher bottle", "Tire", "Battery", "Filter element"])
        aircraft_type = aircraft_type or random.choice(self.AIRCRAFT_TYPES)
        qty = int(quantity) if quantity is not None else random.randint(0, 20)
        rotsble = random.choice([True, True, False])
        return {
            "part_id": f"apt_{secrets.token_hex(4)}",
            "part_number": part_number,
            "serial_number": f"SN-{secrets.token_hex(4).upper()}" if rotsble else None,
            "description": description,
            "category": "Rotable" if rotsble else random.choice(["Consumable", "Expendable", "Tools", "GSE"]),
            "condition": random.choice(["NEW", "NEW", "OVERHAULED", "SERVICEABLE", "UNSERVICEABLE", "INSPECTION"]),
            "aircraft_types": random.sample(self.AIRCRAFT_TYPES, k=random.randint(1, 4)),
            "manufacturer": random.choice(["Honeywell", "Collins Aerospace", "Safran", "GE Aviation", "Pratt & Whitney", "Parker Hannifin", "Liebherr", "Michelin", "Local Supplier"]),
            "ata_chapter": random.choice(self.ATA_CHAPTERS),
            "quantity": qty,
            "unit_of_measure": "EA",
            "reorder_level": random.choice([1, 2, 3, 5, 10]),
            "reorder_needed": qty <= 2,
            "unit_cost": round(random.uniform(20, 95000), 2),
            "total_value": round(qty * random.uniform(20, 95000), 2),
            "currency": "SAR",
            "store": random.choice(["Main Store A", "Main Store B", "Hangar Store", "Rotables Store", "Engine Shop Store", "Line Store", "Quarantine Store"]),
            "bin_location": f"A{random.randint(1, 20)}-B{random.randint(1, 20)}",
            "certification": random.choice(["8130-3", "EASA Form 1", "CoC", "Release to Service", "None"]),
            "certificate_number": f"CERT-{random.randint(100000, 999999)}" if rotsble else None,
            "dual_release": random.choice([True, False]) if rotsble else False,
            "shelf_life_hours": random.choice([0, 0, 5000, 10000, 20000]) if rotsble else random.choice([0, 0, 8760, 17520, 26280]),
            "shelf_life_expiry": (date.today() + timedelta(days=random.randint(30, 1500))).isoformat(),
            "limited_life_part": rotsble and random.choice([True, False]),
            "shelf_life_remaining_hours": random.choice([None, 2500, 5000, 12000]) if rotsble else None,
            "repair_shop": random.choice(["In-house Component Shop", "Safran Landing Systems", "Honeywell Repair", "Collins Aerospace", "Partner MRO", "None"]),
            "exchange": random.choice([True, False]) if rotsble else None,
            "owner": random.choice(["Airline Owned", "Leased", "Pooled", "Consignment", "Customer Supplied"]),
            "status": status or ("out_of_stock" if qty == 0 else random.choice(["in_stock", "in_stock", "in_stock", "reserved", "installed", "in_repair", "quarantined", "expired"])),
        }

    @keyword("Generate Airworthiness Directive")
    def generate_airworthiness_directive(self, directive_reference=None, aircraft_type=None, subject=None, compliance_due_days=None, status=None):
        """Generates an AD/SB compliance record with reference, requirement, due date and status.

        Arguments:
        - ``directive_reference`` (default ``None``): Optional directive reference value; the default or a generated value is used when omitted.
        - ``aircraft_type`` (default ``None``): Optional aircraft type override; a realistic value is chosen when omitted.
        - ``subject`` (default ``None``): Optional subject value; the default or a generated value is used when omitted.
        - ``compliance_due_days`` (default ``None``): Optional day offset/value for compliance due days; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``directive_id``, ``directive_reference``, ``directive_type``, ``authority``, ``subject``, ``aircraft_types_affected``, ``aircraft_type``, ``ata_chapter``, ``issue_date``, ``effective_date``, ``compliance_method``, ``compliance_threshold_hours``, ``compliance_threshold_cycles``, ``compliance_window_days``, ``compliance_due_date``, ``days_remaining``, ``repetitive``, ``repetitive_interval_hours``, ``terminating_action``, ``estimated_man_hours``, ``estimated_cost_per_aircraft``, ``currency``, ``affecting_aircraft_count``, ``compliant_count``, ``non_compliant_count``, ``last_compliance_date``, ``next_compliance_due``, ``compliance_record``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Airworthiness Directive |
        """
        aircraft_type = aircraft_type or random.choice(self.AIRCRAFT_TYPES)
        directive_reference = directive_reference or f"{random.choice(['EASA', 'FAA', 'GACA', 'AD', 'SB'])}-{date.today().year}-{random.randint(1000, 9999)}"
        authority = "FAA" if directive_reference.startswith("FAA") else ("EASA" if directive_reference.startswith("EASA") else ("GACA" if directive_reference.startswith("GACA") else random.choice(["FAA", "EASA", "GACA"])))
        issued = date.today() - timedelta(days=random.randint(10, 240))
        due_days = int(compliance_due_days) if compliance_due_days is not None else random.choice([30, 60, 90, 180, 365, 730])
        due_date = date.today() + timedelta(days=due_days)
        threshold_hours = random.choice([500, 1000, 2000, 4000, 8000])
        threshold_cycles = random.choice([500, 1000, 2000, 4000, 8000])
        compliant = random.choice([True, True, False])
        return {
            "directive_id": f"ad_{secrets.token_hex(4)}",
            "directive_reference": directive_reference,
            "directive_type": random.choice(["Airworthiness Directive", "Service Bulletin", "Service Information Letter", "Alert SB", "Continued Airworthiness"]),
            "authority": authority,
            "subject": subject or random.choice(["Engine fan blade inspection", "Wing rib inspection", "Landing gear pin inspection", "Life-limited part replacement", "APU fire protection modification", "Cabin door gust lock inspection", "ATA 27 cable replacement", "Fuel pump inspection", "Fuselage frame inspection", "Software upgrade"]),
            "aircraft_types_affected": random.sample(self.AIRCRAFT_TYPES, k=random.randint(1, 3)),
            "aircraft_type": aircraft_type,
            "ata_chapter": random.choice(self.ATA_CHAPTERS),
            "issue_date": issued.isoformat(),
            "effective_date": (issued + timedelta(days=random.randint(5, 30))).isoformat(),
            "compliance_method": random.choice(["Inspection", "Modification/Retrofit", "Part Replacement", "Software Update", "Operational Limitation", "One-time Inspection"]),
            "compliance_threshold_hours": threshold_hours,
            "compliance_threshold_cycles": threshold_cycles,
            "compliance_window_days": due_days,
            "compliance_due_date": due_date.isoformat(),
            "days_remaining": due_days,
            "repetitive": random.choice([True, False]),
            "repetitive_interval_hours": random.choice([500, 1000, 2000]) if random.random() < 0.3 else None,
            "terminating_action": random.choice(["Modification at next C-check", "Replacement with new P/N", "Repeat inspection", "None"]),
            "estimated_man_hours": round(random.uniform(1, 120), 1),
            "estimated_cost_per_aircraft": round(random.uniform(200, 120000), 2),
            "currency": "SAR",
            "affecting_aircraft_count": random.randint(1, 80),
            "compliant_count": random.randint(0, 80),
            "non_compliant_count": random.randint(0, 20),
            "last_compliance_date": (date.today() - timedelta(days=random.randint(1, 90))).isoformat() if compliant else None,
            "next_compliance_due": (date.today() + timedelta(days=random.choice([30, 90, 180, 365]))).isoformat(),
            "compliance_record": f"CR-{random.randint(100000, 999999)}" if compliant else None,
            "status": status or ("compliant" if compliant else random.choice(["open", "open", "in_progress", "due_soon", "overdue", "deferred", "not_applicable"])),
            "notes": random.choice(["", "Applicable to specific serial numbers", "Kit on order", "Completed during C-check", "Awaiting engineering instruction"]),
        }
