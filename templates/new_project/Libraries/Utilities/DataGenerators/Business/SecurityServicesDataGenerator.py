import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SecurityServicesDataGenerator:
    """
    Robot Framework library for security-services test data: firms, clients,
    guards, sites, shifts, patrols, incidents, alarm events, contracts and
    invoices.

    Generators are dynamic and accept explicit optional values plus an
    ``overrides`` dictionary to customize any returned field.

    Examples:
    | ${firm}= | Generate Security Firm | city=Riyadh |
    | ${site}= | Generate Security Site | site_name="Head Office" |
    | ${incident}= | Generate Security Guard Incident | incident_type=Theft |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICE_TYPES = ["Manned Guarding", "Mobile Patrol", "CCTV Monitoring", "Alarm Response", "Event Security", "VIP Protection", "Access Control", "Cash in Transit", "Fire Watch", "K9 Security"]
    LICENSE_TYPES = ["Security Guard License", "Supervisor License", "CCTV Operator License", "Firearm License", "First Aid Certificate", "Crowd Control License"]
    SHIFT_TYPES = ["Day", "Night", "Morning", "Evening", "Rotating", "24 Hour", "Weekend", "Holiday"]
    INCIDENT_TYPES = ["Theft", "Trespassing", "Vandalism", "Suspicious Person", "Fire Alarm", "Injury", "Access Breach", "Disturbance", "Vehicle Incident", "Alarm Activation"]
    RISK_LEVELS = ["Low", "Medium", "High", "Critical"]
    ALARM_TYPES = ["Intrusion", "Fire", "Panic Button", "Door Forced", "Motion Detector", "Glass Break", "CCTV Offline"]
    CLIENT_INDUSTRIES = ["Banking", "Retail", "Logistics", "Construction", "Hospitality", "Healthcare", "Government", "Education", "Energy", "Residential"]
    SITE_TYPES = ["Head Office", "Retail Store", "Warehouse", "Construction Site", "Hospital", "Mall", "Residential Compound", "Data Center", "Factory", "Event Venue"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    FIRM_NAMES = ["Shield Security", "Falcon Guarding", "SafeSite Security", "Royal Shield", "Sentinel Services", "Riyadh Security Co", "Guardian Group", "Secure Vision"]
    CLIENT_NAMES = ["National Bank", "Al Noor Retail", "Desert Logistics", "Gulf Construction", "City Hospital", "Royal Mall", "Oasis Energy", "Metro Schools"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SecurityServicesDataGenerator.FIRST_NAMES)} {random.choice(SecurityServicesDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 14)))

    @keyword("Get Security Service Types")
    def get_security_service_types(self):
        """Returns supported security service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Security Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Get Security Incident Types")
    def get_security_incident_types(self):
        """Returns supported security incident types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Security Incident Types |
        """
        return list(self.INCIDENT_TYPES)

    @keyword("Generate Security Firm")
    def generate_security_firm(self, name=None, city=None, status=None, overrides=None):
        """Generates a security services firm with licenses, staff, vehicles and coverage.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``firm_id``, ``firm_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``security_license_number``, ``license_expiry``, ``service_types``, ``guards_count``, ``supervisors_count``, ``vehicles_count``, ``control_room_24_7``, ``alarm_response``, ``k9_units``, ``clients_count``, ``coverage_radius_km``, ``uniform_color``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Firm |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.FIRM_NAMES)} {city}"
        record = {
            "firm_id": f"ssf_{secrets.token_hex(4)}",
            "firm_code": f"SSF-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "operations_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"ops_{secrets.token_hex(3)}@securityfirm.example.sa",
            "website": f"https://www.security_{secrets.token_hex(2)}.example.sa",
            "security_license_number": f"SEC-{random.randint(100000, 999999)}",
            "license_expiry": (self._now().date() + timedelta(days=random.randint(30, 365))).isoformat(),
            "service_types": random.sample(self.SERVICE_TYPES, k=random.randint(3, 7)),
            "guards_count": random.randint(20, 800),
            "supervisors_count": random.randint(3, 60),
            "vehicles_count": random.randint(2, 80),
            "control_room_24_7": random.choice([True, True, False]),
            "alarm_response": random.choice([True, True, False]),
            "k9_units": random.choice([True, False]),
            "clients_count": random.randint(3, 120),
            "coverage_radius_km": random.choice([25, 50, 100, 250, 500]),
            "uniform_color": random.choice(["Navy/Black", "Black/Red", "Dark Grey", "Sand/Black"]),
            "staff_count": random.randint(15, 120),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(5, 800),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "busy", "under_review", "suspended", "closed"]),
            "notes": random.choice(["", "24/7 control room", "Armed guards available", "Event security specialist", "Rapid response team"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Security Client")
    def generate_security_client(self, firm=None, company_name=None, industry=None, status=None, overrides=None):
        """Generates a security client company with industry, contact and billing details.

        Arguments:
        - ``firm`` (default ``None``): Optional firm value; the default or a generated value is used when omitted.
        - ``company_name`` (default ``None``): Optional company name override.
        - ``industry`` (default ``None``): Optional industry value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``client_id``, ``client_code``, ``firm_id``, ``firm_name``, ``company_name``, ``industry``, ``contact_name``, ``contact_title``, ``contact_phone``, ``contact_email``, ``city``, ``address``, ``sites_count``, ``service_types``, ``monthly_budget``, ``contract_start``, ``contract_end``, ``payment_terms_days``, ``firm``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Client |
        """
        firm = firm or self.generate_security_firm()
        company = company_name or f"{random.choice(self.CLIENT_NAMES)} {random.randint(10, 99)}"
        industry = industry or random.choice(self.CLIENT_INDUSTRIES)
        record = {
            "client_id": f"ssc_{secrets.token_hex(4)}",
            "client_code": f"CLI-{random.randint(100000, 999999)}",
            "firm_id": firm.get("firm_id"),
            "firm_name": firm.get("name"),
            "company_name": company,
            "industry": industry,
            "contact_name": self._person(),
            "contact_title": random.choice(["Security Manager", "Facilities Manager", "Operations Director", "CEO", "Admin Manager"]),
            "contact_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "contact_email": f"security_{secrets.token_hex(3)}@client.example.sa",
            "city": random.choice(self.CITIES),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}",
            "sites_count": random.randint(1, 25),
            "service_types": random.sample(self.SERVICE_TYPES, k=random.randint(1, 4)),
            "monthly_budget": round(random.uniform(15000, 500000), 2),
            "contract_start": (self._now().date() - timedelta(days=random.randint(30, 800))).isoformat(),
            "contract_end": (self._now().date() + timedelta(days=random.randint(30, 365))).isoformat(),
            "payment_terms_days": random.choice([15, 30, 45, 60]),
            "firm": firm,
            "currency": firm.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "prospect", "on_hold", "terminated"]),
            "notes": random.choice(["", "Multi-site contract", "Requires monthly reporting", "High-visibility site", "Key account"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Security Guard")
    def generate_security_guard(self, firm=None, name=None, license_type=None, status=None, overrides=None):
        """Generates a security guard profile with license, training, shift and site assignment.

        Arguments:
        - ``firm`` (default ``None``): Optional firm value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``license_type`` (default ``None``): Optional license type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``guard_id``, ``guard_code``, ``firm_id``, ``firm_name``, ``name``, ``national_id_masked``, ``phone``, ``email``, ``license_type``, ``license_number``, ``license_expiry``, ``training_completed``, ``experience_years``, ``height_cm``, ``languages``, ``armed``, ``current_site``, ``shift_preference``, ``monthly_salary``, ``rating``, ``firm``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Guard |
        """
        firm = firm or self.generate_security_firm()
        name = name or self._person()
        license_type = license_type or random.choice(self.LICENSE_TYPES)
        record = {
            "guard_id": f"ssg_{secrets.token_hex(4)}",
            "guard_code": f"GRD-{random.randint(100000, 999999)}",
            "firm_id": firm.get("firm_id"),
            "firm_name": firm.get("name"),
            "name": name,
            "national_id_masked": f"1{random.randint(10000000, 99999999)}",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@guard.example.sa",
            "license_type": license_type,
            "license_number": f"LIC-{random.randint(100000, 999999)}",
            "license_expiry": (self._now().date() + timedelta(days=random.randint(30, 500))).isoformat(),
            "training_completed": random.sample(["First Aid", "Fire Safety", "Crowd Control", "CCTV Monitoring", "Customer Service", "Conflict Resolution", "Emergency Response"], k=random.randint(2, 5)),
            "experience_years": random.randint(0, 20),
            "height_cm": random.randint(160, 195),
            "languages": random.sample(["Arabic", "English", "Urdu", "Hindi", "Tagalog"], k=random.randint(1, 3)),
            "armed": random.choice([False, False, True]),
            "current_site": random.choice([None, "Head Office", "Retail Store", "Warehouse", "Hospital", "Mall"]),
            "shift_preference": random.choice(self.SHIFT_TYPES),
            "monthly_salary": round(random.uniform(3500, 7500), 2),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "firm": firm,
            "currency": firm.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_duty", "on_leave", "training", "suspended", "inactive"]),
            "notes": random.choice(["", "Bilingual", "Supervisor candidate", "Night shift preferred", "First aid certified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Security Site")
    def generate_security_site(self, firm=None, client=None, site_name=None, site_type=None, status=None, overrides=None):
        """Generates a guarded security site with access points, risk level and staffing requirements.

        Arguments:
        - ``firm`` (default ``None``): Optional firm value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``site_name`` (default ``None``): Optional site name override; a realistic value is chosen when omitted.
        - ``site_type`` (default ``None``): Optional site type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``site_id``, ``site_code``, ``firm_id``, ``client_id``, ``client_name``, ``site_name``, ``site_type``, ``city``, ``address``, ``risk_level``, ``guards_required``, ``guards_assigned``, ``shift_count``, ``site_area_sqm``, ``access_points``, ``cctv_cameras``, ``alarm_system``, ``access_control_system``, ``checkpoints``, ``patrol_route``, ``vehicle_patrol``, ``k9_required``, ``site_instructions``, ``firm``, ``client``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Site |
        """
        firm = firm or self.generate_security_firm()
        client = client or self.generate_security_client(firm=firm)
        site_type = site_type or random.choice(self.SITE_TYPES)
        site_name = site_name or f"{client.get('company_name', 'Client')} - {site_type}"
        risk = random.choice(["Low", "Medium", "Medium", "High", "Critical"])
        guards_required = random.randint(1, 20) if risk in ("Low", "Medium") else random.randint(4, 40)
        record = {
            "site_id": f"sss_{secrets.token_hex(4)}",
            "site_code": f"SITE-{random.randint(10000, 99999)}",
            "firm_id": firm.get("firm_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("company_name"),
            "site_name": site_name,
            "site_type": site_type,
            "city": client.get("city", random.choice(self.CITIES)),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}",
            "risk_level": risk,
            "guards_required": guards_required,
            "guards_assigned": random.randint(0, guards_required),
            "shift_count": random.choice([1, 2, 3, 4]),
            "site_area_sqm": random.randint(300, 50000),
            "access_points": random.randint(1, 30),
            "cctv_cameras": random.randint(4, 180),
            "alarm_system": random.choice([True, True, False]),
            "access_control_system": random.choice([True, True, False]),
            "checkpoints": random.randint(2, 24),
            "patrol_route": f"Route {random.choice('ABCDEFGH')}",
            "vehicle_patrol": random.choice([True, True, False]),
            "k9_required": random.choice([False, False, True]),
            "site_instructions": random.choice(["No visitors after 22:00", "ID checks at all gates", "Escort visitors", "Report all alarms immediately"]),
            "firm": firm,
            "client": client,
            "status": status or random.choice(["active", "active", "active", "under_assessment", "on_hold", "closed"]),
            "notes": random.choice(["", "High-value site", "24/7 coverage", "Weekend event site", "Requires armed guard"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Security Shift")
    def generate_security_shift(self, firm=None, guard=None, site=None, shift_type=None, start_date=None, status=None, overrides=None):
        """Generates a guard shift with schedule, hours, patrols, overtime and total pay.

        Arguments:
        - ``firm`` (default ``None``): Optional firm value; the default or a generated value is used when omitted.
        - ``guard`` (default ``None``): Optional guard value; the default or a generated value is used when omitted.
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``shift_type`` (default ``None``): Optional shift type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``shift_id``, ``shift_code``, ``firm_id``, ``guard_id``, ``guard_name``, ``site_id``, ``site_name``, ``shift_type``, ``date``, ``start_at``, ``end_at``, ``hours``, ``hourly_rate``, ``regular_pay``, ``overtime_hours``, ``overtime_pay``, ``total_pay``, ``check_in_at``, ``check_out_at``, ``late_minutes``, ``relief_requested``, ``firm``, ``guard``, ``site``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Shift |
        """
        firm = firm or self.generate_security_firm()
        guard = guard or self.generate_security_guard(firm=firm)
        site = site or self.generate_security_site(firm=firm)
        shift_type = shift_type or random.choice(self.SHIFT_TYPES)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        hours = 12.0 if shift_type in ("Day", "Night", "24 Hour") else random.choice([6, 8, 10, 12])
        if shift_type == "24 Hour":
            hours = 24.0
        start_hour = random.choice([6, 7, 8, 14, 18, 22])
        start = datetime(day.year, day.month, day.day, start_hour, 0, tzinfo=timezone.utc)
        hourly = round(random.uniform(20, 45), 2)
        overtime = max(0.0, hours - 8.0)
        overtime_pay = round(overtime * hourly * 1.5, 2)
        regular_pay = round(min(hours, 8.0) * hourly, 2)
        total_pay = round(regular_pay + overtime_pay, 2)
        record = {
            "shift_id": f"ssh_{secrets.token_hex(4)}",
            "shift_code": f"SH-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "firm_id": firm.get("firm_id"),
            "guard_id": guard.get("guard_id"),
            "guard_name": guard.get("name"),
            "site_id": site.get("site_id"),
            "site_name": site.get("site_name"),
            "shift_type": shift_type,
            "date": day.isoformat(),
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(hours=hours)),
            "hours": hours,
            "hourly_rate": hourly,
            "regular_pay": regular_pay,
            "overtime_hours": overtime,
            "overtime_pay": overtime_pay,
            "total_pay": total_pay,
            "check_in_at": self._iso(start + timedelta(minutes=random.randint(-5, 20))) if (status or "") in ("in_progress", "completed", "late") else None,
            "check_out_at": self._iso(start + timedelta(hours=hours, minutes=random.randint(-10, 30))) if (status or "") == "completed" else None,
            "late_minutes": random.randint(0, 25) if (status or "") == "late" else 0,
            "relief_requested": random.choice([True, False]),
            "firm": firm,
            "guard": guard,
            "site": site,
            "currency": firm.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "late", "absent", "cancelled"]),
            "notes": random.choice(["", "Gate duty", "Patrol route B", "Overtime approved", "Relief guard arranged"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Security Patrol")
    def generate_security_patrol(self, firm=None, guard=None, site=None, shift=None, start_time=None, route=None, status=None, overrides=None):
        """Generates a patrol record with route, checkpoints, duration and incidents.

        Arguments:
        - ``firm`` (default ``None``): Optional firm value; the default or a generated value is used when omitted.
        - ``guard`` (default ``None``): Optional guard value; the default or a generated value is used when omitted.
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``shift`` (default ``None``): Optional shift value; the default or a generated value is used when omitted.
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``patrol_id``, ``patrol_code``, ``firm_id``, ``guard_id``, ``guard_name``, ``site_id``, ``site_name``, ``shift_id``, ``route``, ``patrol_type``, ``start_at``, ``end_at``, ``duration_minutes``, ``checkpoints_total``, ``checkpoints_scanned``, ``missing_checkpoints``, ``incidents_found``, ``gps_tracked``, ``nfc_scans``, ``photo_evidence``, ``firm``, ``guard``, ``site``, ``shift``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Patrol |
        """
        firm = firm or self.generate_security_firm()
        guard = guard or self.generate_security_guard(firm=firm)
        site = site or self.generate_security_site(firm=firm)
        shift = shift or self.generate_security_shift(firm=firm, guard=guard, site=site)
        checkpoints = int(site.get("checkpoints", 6) or 6)
        day = date.fromisoformat(str(shift.get("date"))) if shift.get("date") else self._date_from_days(None)
        hour, minute = (int(x) for x in str(start_time or random.choice(["08:00", "10:00", "14:00", "20:00", "00:00"])).split(":")[:2])
        started = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        route = route or f"Route {random.choice('ABCDEFGH')}"
        scanned = random.randint(0, checkpoints)
        duration = random.randint(15, 120)
        record = {
            "patrol_id": f"ssp_{secrets.token_hex(4)}",
            "patrol_code": f"PAT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "firm_id": firm.get("firm_id"),
            "guard_id": guard.get("guard_id"),
            "guard_name": guard.get("name"),
            "site_id": site.get("site_id"),
            "site_name": site.get("site_name"),
            "shift_id": shift.get("shift_id"),
            "route": route,
            "patrol_type": random.choice(["Foot Patrol", "Vehicle Patrol", "Perimeter Check", "Internal Check", "Alarm Response"]),
            "start_at": self._iso(started),
            "end_at": self._iso(started + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "checkpoints_total": checkpoints,
            "checkpoints_scanned": scanned,
            "missing_checkpoints": max(0, checkpoints - scanned),
            "incidents_found": random.randint(0, 3),
            "gps_tracked": random.choice([True, True, False]),
            "nfc_scans": random.choice([True, True, False]),
            "photo_evidence": random.randint(0, 8),
            "firm": firm,
            "guard": guard,
            "site": site,
            "shift": shift,
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "partial", "missed", "cancelled"]),
            "notes": random.choice(["", "All checkpoints clear", "One checkpoint blocked", "Suspicious vehicle logged", "Patrol completed early"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Security Guard Incident")
    def generate_security_guard_incident(self, firm=None, site=None, guard=None, incident_type=None, days_from_now=None, status=None, overrides=None):
        """Generates a security incident report with severity, timeline, report and follow-up.

        Arguments:
        - ``firm`` (default ``None``): Optional firm value; the default or a generated value is used when omitted.
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``guard`` (default ``None``): Optional guard value; the default or a generated value is used when omitted.
        - ``incident_type`` (default ``None``): Optional incident type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``incident_id``, ``incident_code``, ``firm_id``, ``site_id``, ``site_name``, ``guard_id``, ``guard_name``, ``incident_type``, ``severity``, ``occurred_at``, ``reported_at``, ``reported_by``, ``location_detail``, ``description``, ``injuries``, ``police_notified``, ``ambulance_called``, ``cctv_reviewed``, ``witnesses``, ``actions_taken``, ``evidence_files``, ``follow_up_required``, ``firm``, ``site``, ``guard``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Guard Incident |
        """
        firm = firm or self.generate_security_firm()
        site = site or self.generate_security_site(firm=firm)
        guard = guard or self.generate_security_guard(firm=firm)
        incident_type = incident_type or random.choice(self.INCIDENT_TYPES)
        day = self._date_from_days(days_from_now)
        occurred = datetime(day.year, day.month, day.day, random.randint(0, 23), random.randint(0, 59), tzinfo=timezone.utc)
        severity = random.choice(["Low", "Medium", "Medium", "High", "Critical"])
        record = {
            "incident_id": f"ssi_{secrets.token_hex(4)}",
            "incident_code": f"INC-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "firm_id": firm.get("firm_id"),
            "site_id": site.get("site_id"),
            "site_name": site.get("site_name"),
            "guard_id": guard.get("guard_id"),
            "guard_name": guard.get("name"),
            "incident_type": incident_type,
            "severity": severity,
            "occurred_at": self._iso(occurred),
            "reported_at": self._iso(occurred + timedelta(minutes=random.randint(1, 45))),
            "reported_by": guard.get("name") or self._person(),
            "location_detail": random.choice(["Main gate", "Parking lot", "Lobby", "Warehouse dock", "Stairwell", "Perimeter fence", "Reception"]),
            "description": random.choice(["Unauthorized person found in restricted area", "Alarm triggered at service door", "Minor altercation at main entrance", "Vehicle parked in fire lane", "Door found unlocked", "Item reported missing from storage"]),
            "injuries": random.choice([0, 0, 0, 1]),
            "police_notified": severity in ("High", "Critical") and random.choice([True, True, False]),
            "ambulance_called": False,
            "cctv_reviewed": random.choice([True, True, False]),
            "witnesses": random.randint(0, 4),
            "actions_taken": random.sample(["Area secured", "Suspect escorted out", "Property preserved", "Incident report filed", "Management notified", "CCTV footage downloaded"], k=random.randint(2, 4)),
            "evidence_files": random.randint(0, 6),
            "follow_up_required": severity in ("High", "Critical") or random.choice([False, True]),
            "firm": firm,
            "site": site,
            "guard": guard,
            "status": status or random.choice(["open", "open", "under_review", "resolved", "resolved", "closed"]),
            "notes": random.choice(["", "Awaiting client report", "CCTV checked", "Police case number attached", "No further action required"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Alarm Event")
    def generate_alarm_event(self, firm=None, site=None, alarm_type=None, response_minutes=None, status=None, overrides=None):
        """Generates an alarm event with trigger, response timing, guard dispatch and resolution.

        Arguments:
        - ``firm`` (default ``None``): Optional firm value; the default or a generated value is used when omitted.
        - ``site`` (default ``None``): Optional site value; the default or a generated value is used when omitted.
        - ``alarm_type`` (default ``None``): Optional alarm type override; a realistic value is chosen when omitted.
        - ``response_minutes`` (default ``None``): Optional duration/value for response minutes; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``alarm_id``, ``alarm_code``, ``firm_id``, ``site_id``, ``site_name``, ``alarm_type``, ``zone``, ``triggered_at``, ``received_at``, ``dispatched_at``, ``arrived_at``, ``response_minutes``, ``response_within_sla``, ``guard_dispatched``, ``false_alarm``, ``police_notified``, ``resolved``, ``firm``, ``site``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Alarm Event |
        """
        firm = firm or self.generate_security_firm()
        site = site or self.generate_security_site(firm=firm)
        alarm_type = alarm_type or random.choice(self.ALARM_TYPES)
        response = int(response_minutes) if response_minutes is not None else random.randint(1, 25)
        triggered = self._now() - timedelta(minutes=random.randint(10, 240))
        record = {
            "alarm_id": f"ssa_{secrets.token_hex(4)}",
            "alarm_code": f"ALM-{random.randint(100000, 999999)}",
            "firm_id": firm.get("firm_id"),
            "site_id": site.get("site_id"),
            "site_name": site.get("site_name"),
            "alarm_type": alarm_type,
            "zone": random.choice(["Main Gate", "Reception", "Warehouse", "Parking", "Perimeter", "Server Room", "Office Floor"]),
            "triggered_at": self._iso(triggered),
            "received_at": self._iso(triggered + timedelta(seconds=random.randint(1, 30))),
            "dispatched_at": self._iso(triggered + timedelta(minutes=random.randint(1, 3))),
            "arrived_at": self._iso(triggered + timedelta(minutes=response)),
            "response_minutes": response,
            "response_within_sla": response <= 15,
            "guard_dispatched": random.choice([True, True, False]),
            "false_alarm": random.choice([False, False, True]),
            "police_notified": alarm_type == "Panic Button" or random.choice([False, False, True]),
            "resolved": random.choice([True, True, False]),
            "firm": firm,
            "site": site,
            "status": status or random.choice(["new", "acknowledged", "dispatched", "resolved", "resolved", "false_alarm", "cancelled"]),
            "notes": random.choice(["", "Door sensor triggered", "Power fluctuation", "CCTV confirmed intrusion", "Guard arrived on site"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Security Contract")
    def generate_security_contract(self, firm=None, client=None, service_type=None, guards=None, months=None, status=None, overrides=None):
        """Generates a security services contract with staffing, rates, SLA and total value.

        Arguments:
        - ``firm`` (default ``None``): Optional firm value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``guards`` (default ``None``): Optional guards value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``contract_id``, ``contract_number``, ``firm_id``, ``firm_name``, ``client_id``, ``client_name``, ``service_type``, ``guards``, ``patrol_vehicles``, ``hours_per_day``, ``days_per_week``, ``months``, ``monthly_rate``, ``total_value``, ``start_date``, ``end_date``, ``sla_response_minutes``, ``penalty_clause``, ``uniform_required``, ``supervision_visits_per_month``, ``payment_terms_days``, ``firm``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Contract |
        """
        firm = firm or self.generate_security_firm()
        client = client or self.generate_security_client(firm=firm)
        service_type = service_type or random.choice(self.SERVICE_TYPES)
        guard_count = int(guards) if guards is not None else random.randint(1, 25)
        duration = int(months) if months is not None else random.choice([6, 12, 24, 36])
        monthly_rate = round(guard_count * random.uniform(3500, 6500), 2)
        total = round(monthly_rate * duration, 2)
        start = self._now().date()
        record = {
            "contract_id": f"ssk_{secrets.token_hex(4)}",
            "contract_number": f"SEC-C-{random.randint(100000, 999999)}",
            "firm_id": firm.get("firm_id"),
            "firm_name": firm.get("name"),
            "client_id": client.get("client_id"),
            "client_name": client.get("company_name"),
            "service_type": service_type,
            "guards": guard_count,
            "patrol_vehicles": random.randint(0, max(1, guard_count // 5)),
            "hours_per_day": random.choice([8, 12, 24]),
            "days_per_week": random.choice([5, 6, 7]),
            "months": duration,
            "monthly_rate": monthly_rate,
            "total_value": total,
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration * 30)).isoformat(),
            "sla_response_minutes": random.choice([5, 10, 15, 30]),
            "penalty_clause": random.choice([True, True, False]),
            "uniform_required": service_type in ("Manned Guarding", "Event Security", "VIP Protection"),
            "supervision_visits_per_month": random.choice([1, 2, 4, 8]),
            "payment_terms_days": int(client.get("payment_terms_days", 30)),
            "firm": firm,
            "client": client,
            "currency": firm.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "active", "expiring", "expired", "terminated"]),
            "notes": random.choice(["", "Renewal expected", "Additional site may be added", "SLA review next quarter", "Monthly reporting required"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Security Services Invoice")
    def generate_security_services_invoice(self, firm=None, contract=None, incident=None, extra_hours=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled security services invoice for a contract and extra hours.

        Arguments:
        - ``firm`` (default ``None``): Optional firm value; the default or a generated value is used when omitted.
        - ``contract`` (default ``None``): Optional contract value; the default or a generated value is used when omitted.
        - ``incident`` (default ``None``): Optional incident value; the default or a generated value is used when omitted.
        - ``extra_hours`` (default ``None``): Optional duration/value for extra hours; generated when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``firm_id``, ``firm_name``, ``contract_id``, ``contract_number``, ``client_name``, ``service_type``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``firm``, ``contract``, ``incident``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Services Invoice |
        """
        firm = firm or self.generate_security_firm()
        contract = contract or self.generate_security_contract(firm=firm)
        items = [
            {"description": f"{contract.get('service_type', 'Security services')} - {contract.get('guards', 1)} guard(s)", "quantity": 1, "unit_price": float(contract.get("monthly_rate", 0.0))},
        ]
        if extra_hours is not None:
            rate = round(random.uniform(50, 140), 2)
            items.append({"description": f"Extra guard hours ({int(extra_hours)}h)", "quantity": int(extra_hours), "unit_price": rate})
        if incident:
            items.append({"description": f"Incident response {incident.get('incident_code', '')}", "quantity": 1, "unit_price": round(random.uniform(50, 300), 2)})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"ssfi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SEC-{random.randint(100000, 999999)}",
            "firm_id": firm.get("firm_id"),
            "firm_name": firm.get("name"),
            "contract_id": contract.get("contract_id"),
            "contract_number": contract.get("contract_number"),
            "client_name": contract.get("client_name"),
            "service_type": contract.get("service_type"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": firm.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=int(contract.get("payment_terms_days", 30) or 30))).isoformat(),
            "payment_method": random.choice(["Bank Transfer", "Card", "Credit Terms"]),
            "firm": firm,
            "contract": contract,
            "incident": incident,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Monthly security services", "VAT 15%", "Extra hours included"]),
        }
        return self._merge_overrides(record, overrides)
