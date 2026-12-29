import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MakerspaceDataGenerator:
    """
    Robot Framework library for makerspace/hackerspace test data: spaces, members,
    machines, machine bookings, projects, workshops, maintenance, memberships and
    invoices.

    All keywords are dynamic and accept optional explicit values plus an
    ``overrides`` dictionary to customize any generated field.

    Examples:
    | ${space}= | Generate Makerspace | city=Riyadh |
    | ${machine}= | Generate Makerspace Machine | machine_type="Laser Cutter" |
    | ${booking}= | Generate Makerspace Machine Booking | hours=3 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MACHINE_TYPES = ["3D Printer", "Laser Cutter", "CNC Router", "Vinyl Cutter", "Electronics Bench", "Sewing Machine", "Woodshop", "Metal Lathe", "Soldering Station", "Vacuum Former", "Embroidery Machine", "Resin Printer", "Laser Engraver", "Drill Press"]
    MEMBERSHIP_PLANS = {"Day Pass": 75.0, "Student": 149.0, "Standard": 299.0, "Family": 399.0, "Pro": 599.0}
    PROJECT_TYPES = ["Robot", "Furniture", "PCB", "Cosplay Prop", "Signage", "Apparel", "Home Automation", "3D Model", "Electronics Kit", "Art Installation"]
    WORKSHOP_CATEGORIES = ["3D Printing", "Laser Cutting", "Electronics", "Woodworking", "CNC", "Sewing", "Robotics", "CAD Design", "Safety Certification"]
    MACHINE_STATUSES = ["available", "available", "in_use", "reserved", "maintenance", "offline"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SPACE_NAMES = ["Fab Lab Riyadh", "The Workshop", "Maker Hub", "Build Space", "Proto Lab", "Maker District", "Hack Lab", "Create Space"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(MakerspaceDataGenerator.FIRST_NAMES)} {random.choice(MakerspaceDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Makerspace Machine Types")
    def get_makerspace_machine_types(self):
        """Returns supported makerspace machine types.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Makerspace Machine Types |
        """
        return list(self.MACHINE_TYPES)

    @keyword("Get Makerspace Membership Plans")
    def get_makerspace_membership_plans(self):
        """Returns supported makerspace membership plan names.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Makerspace Membership Plans |
        """
        return list(self.MEMBERSHIP_PLANS.keys())

    @keyword("Get Makerspace Workshop Categories")
    def get_makerspace_workshop_categories(self):
        """Returns supported makerspace workshop categories.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Makerspace Workshop Categories |
        """
        return list(self.WORKSHOP_CATEGORIES)

    @keyword("Generate Makerspace")
    def generate_makerspace(self, name=None, city=None, status=None, overrides=None):
        """Generates a makerspace with machine inventory, plans, hours and capacity.
        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``makerspace_id``, ``makerspace_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``machines_count``, ``machine_types``, ``floor_area_sqm``, ``private_studio_rooms``, ``event_space``, ``members_count``, ``membership_plans``, ``day_pass_price``, ``standard_plan_monthly``, ``student_discount_percent``, ``materials_shop``, ``safety_certification_required``, ``workshops_per_month``, ``expert_staff_count``, ``opening_hours``, ``parking_spaces``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Makerspace |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SPACE_NAMES)} {city}"
        machines = random.randint(8, 40)
        record = {
            "makerspace_id": f"mks_{secrets.token_hex(4)}",
            "makerspace_code": f"MKS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@makerspace.example.sa",
            "website": f"https://www.makerspace_{secrets.token_hex(2)}.example.sa",
            "machines_count": machines,
            "machine_types": random.sample(self.MACHINE_TYPES, k=random.randint(5, 10)),
            "floor_area_sqm": random.randint(250, 2000),
            "private_studio_rooms": random.randint(0, 5),
            "event_space": random.choice([True, True, False]),
            "members_count": random.randint(20, 600),
            "membership_plans": list(self.MEMBERSHIP_PLANS.keys()),
            "day_pass_price": self.MEMBERSHIP_PLANS["Day Pass"],
            "standard_plan_monthly": self.MEMBERSHIP_PLANS["Standard"],
            "student_discount_percent": 20,
            "materials_shop": random.choice([True, True, False]),
            "safety_certification_required": True,
            "workshops_per_month": random.randint(2, 18),
            "expert_staff_count": random.randint(2, 15),
            "opening_hours": random.choice(["09:00-22:00", "10:00-23:00", "08:00-20:00", "24/7 Members"]),
            "parking_spaces": random.randint(10, 120),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(5, 1500),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Open house every Friday", "Safety orientation required", "Team offsites available", "Student discounts available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Makerspace Member")
    def generate_makerspace_member(self, makerspace=None, name=None, plan=None, status=None, overrides=None):
        """Generates a maker member profile with plan, skills and certifications.
        Arguments:
        - ``makerspace`` (default ``None``): Optional makerspace value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``member_id``, ``member_code``, ``makerspace_id``, ``makerspace_name``, ``name``, ``email``, ``phone``, ``plan``, ``monthly_fee``, ``skills``, ``certifications``, ``projects_count``, ``hours_logged``, ``joined_date``, ``storage_locker``, ``keyholder``, ``makerspace``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Makerspace Member |
        """
        makerspace = makerspace or self.generate_makerspace()
        name = name or self._person()
        plan = plan if plan in self.MEMBERSHIP_PLANS else random.choice(list(self.MEMBERSHIP_PLANS.keys()))
        record = {
            "member_id": f"mkm_{secrets.token_hex(4)}",
            "member_code": f"MK-{random.randint(100000, 999999)}",
            "makerspace_id": makerspace.get("makerspace_id"),
            "makerspace_name": makerspace.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@maker.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "plan": plan,
            "monthly_fee": self.MEMBERSHIP_PLANS[plan],
            "skills": random.sample(self.WORKSHOP_CATEGORIES, k=random.randint(1, 4)),
            "certifications": random.sample(self.MACHINE_TYPES, k=random.randint(1, 4)),
            "projects_count": random.randint(0, 60),
            "hours_logged": random.randint(0, 1500),
            "joined_date": (self._now().date() - timedelta(days=random.randint(1, 900))).isoformat(),
            "storage_locker": random.choice([True, True, False]),
            "keyholder": plan == "Pro",
            "makerspace": makerspace,
            "status": status or random.choice(["active", "active", "active", "on_hold", "expired", "cancelled"]),
            "notes": random.choice(["", "Experienced with CNC", "Weekend maker", "Mentors new members"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Makerspace Machine")
    def generate_makerspace_machine(self, makerspace=None, machine_type=None, status=None, overrides=None):
        """Generates a makerspace machine with specs, hourly rate, certification and availability.
        Arguments:
        - ``makerspace`` (default ``None``): Optional makerspace value; the default or a generated value is used when omitted.
        - ``machine_type`` (default ``None``): Optional machine type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``machine_id``, ``machine_code``, ``makerspace_id``, ``makerspace_name``, ``name``, ``machine_type``, ``manufacturer``, ``model``, ``serial_number``, ``location``, ``hourly_rate``, ``materials_fee_per_hour``, ``requires_certification``, ``reservation_required``, ``max_booking_hours``, ``condition``, ``last_maintenance_date``, ``next_maintenance_date``, ``hours_operated``, ``makerspace``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Makerspace Machine |
        """
        makerspace = makerspace or self.generate_makerspace()
        machine_type = machine_type or random.choice(self.MACHINE_TYPES)
        hourly_rate = round(random.uniform(25, 180), 2)
        record = {
            "machine_id": f"mkn_{secrets.token_hex(4)}",
            "machine_code": f"MCH-{random.randint(1000, 9999)}",
            "makerspace_id": makerspace.get("makerspace_id"),
            "makerspace_name": makerspace.get("name"),
            "name": f"{machine_type} #{random.randint(1, 8)}",
            "machine_type": machine_type,
            "manufacturer": random.choice(["Bambu Lab", "Prusa", "Epilog", "Universal Laser", "Trotec", "ShopBot", "Tormach", "Singer", "Roland"]),
            "model": f"{machine_type[:3].upper()}-{random.randint(100, 999)}",
            "serial_number": f"SN-{secrets.token_hex(4).upper()}",
            "location": random.choice(["Fabrication Lab", "Woodshop", "Electronics Room", "Textile Studio", "CNC Bay", "Print Farm"]),
            "hourly_rate": hourly_rate,
            "materials_fee_per_hour": round(hourly_rate * random.uniform(0.1, 0.4), 2),
            "requires_certification": random.choice([True, True, True, False]),
            "reservation_required": random.choice([True, True, False]),
            "max_booking_hours": random.choice([2, 4, 6, 8]),
            "condition": random.choice(["Excellent", "Good", "Good", "Needs service"]),
            "last_maintenance_date": (self._now().date() - timedelta(days=random.randint(1, 120))).isoformat(),
            "next_maintenance_date": (self._now().date() + timedelta(days=random.randint(1, 90))).isoformat(),
            "hours_operated": random.randint(10, 5000),
            "makerspace": makerspace,
            "status": status or random.choice(self.MACHINE_STATUSES),
            "notes": random.choice(["", "Bring own materials", "Induction required", "Quiet hours after 20:00", "New nozzle installed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Makerspace Machine Booking")
    def generate_makerspace_machine_booking(self, makerspace=None, member=None, machine=None, hours=None, days_from_now=None, status=None, overrides=None):
        """Generates a machine booking with time slot, rate, materials and reconciled total.
        Arguments:
        - ``makerspace`` (default ``None``): Optional makerspace value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``machine`` (default ``None``): Optional machine value; the default or a generated value is used when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``makerspace_id``, ``makerspace_name``, ``member_id``, ``member_name``, ``machine_id``, ``machine_name``, ``machine_type``, ``booking_date``, ``start_at``, ``end_at``, ``duration_hours``, ``hourly_rate``, ``materials_fee_per_hour``, ``subtotal``, ``member_discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``currency``, ``materials_bringing``, ``safety_checked``, ``makerspace``, ``member``, ``machine``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Makerspace Machine Booking |
        """
        makerspace = makerspace or self.generate_makerspace()
        member = member or self.generate_makerspace_member(makerspace=makerspace)
        machine = machine or self.generate_makerspace_machine(makerspace=makerspace)
        duration = float(hours) if hours is not None else random.choice([1, 2, 3, 4, 6])
        day = self._date_from_days(days_from_now)
        start_hour = random.randint(9, 20)
        start = datetime(day.year, day.month, day.day, start_hour, random.choice([0, 30]), tzinfo=timezone.utc)
        rate = float(machine.get("hourly_rate", 60.0))
        materials_rate = float(machine.get("materials_fee_per_hour", 0.0) or 0.0)
        subtotal = round((rate + materials_rate) * duration, 2)
        plan = member.get("plan")
        discount_pct = {"Pro": 25, "Family": 15, "Student": 20, "Standard": 10}.get(plan, 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "booking_id": f"mkb_{secrets.token_hex(4)}",
            "booking_reference": f"MKB-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "makerspace_id": makerspace.get("makerspace_id"),
            "makerspace_name": makerspace.get("name"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "machine_id": machine.get("machine_id"),
            "machine_name": machine.get("name"),
            "machine_type": machine.get("machine_type"),
            "booking_date": day.isoformat(),
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(hours=duration)),
            "duration_hours": duration,
            "hourly_rate": rate,
            "materials_fee_per_hour": materials_rate,
            "subtotal": subtotal,
            "member_discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": makerspace.get("currency", "SAR"),
            "materials_bringing": random.choice(["PLA filament", "Plywood 6mm", "Acrylic sheet", "Electronics kit", "Fabric", "Own materials"]),
            "safety_checked": True,
            "makerspace": makerspace,
            "member": member,
            "machine": machine,
            "status": status or random.choice(["pending", "confirmed", "confirmed", "in_progress", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Needs extension cord", "Bring own filament", "Assistant requested", "First time using machine"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Makerspace Project")
    def generate_makerspace_project(self, makerspace=None, member=None, project_type=None, budget=None, status=None, overrides=None):
        """Generates a maker project with stage, budget, materials and target deadline.
        Arguments:
        - ``makerspace`` (default ``None``): Optional makerspace value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``project_type`` (default ``None``): Optional project type override; a realistic value is chosen when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``project_id``, ``project_code``, ``makerspace_id``, ``member_id``, ``member_name``, ``title``, ``project_type``, ``description``, ``stage``, ``budget``, ``amount_spent``, ``remaining_budget``, ``materials``, ``machines_used``, ``files_count``, ``start_date``, ``deadline``, ``collaborators``, ``public_showcase``, ``currency``, ``makerspace``, ``member``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Makerspace Project |
        """
        makerspace = makerspace or self.generate_makerspace()
        member = member or self.generate_makerspace_member(makerspace=makerspace)
        project_type = project_type or random.choice(self.PROJECT_TYPES)
        total_budget = round(float(budget) if budget is not None else random.uniform(100, 3000), 2)
        spent = round(total_budget * random.uniform(0.0, 1.0), 2) if status != "completed" else total_budget
        start = self._now().date()
        record = {
            "project_id": f"mkp_{secrets.token_hex(4)}",
            "project_code": f"PRJ-{random.randint(10000, 99999)}",
            "makerspace_id": makerspace.get("makerspace_id"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "title": f"{project_type} - {random.choice(['Prototype', 'V1', 'Custom Build', 'Gift', 'Studio Piece', 'Client Order'])}",
            "project_type": project_type,
            "description": random.choice(["A custom build using available machines", "A prototype for a local startup", "A personal weekend build", "A workshop showcase project", "A small-batch product run"]),
            "stage": random.choice(["Concept", "Design", "Prototyping", "Fabrication", "Assembly", "Testing", "Completed"]),
            "budget": total_budget,
            "amount_spent": spent,
            "remaining_budget": round(total_budget - spent, 2),
            "materials": random.sample(["PLA", "ABS", "Plywood", "Acrylic", "Aluminum", "Copper wire", "Fabric", "Resin", "Hardware kit"], k=random.randint(2, 5)),
            "machines_used": random.sample(self.MACHINE_TYPES, k=random.randint(1, 4)),
            "files_count": random.randint(1, 25),
            "start_date": start.isoformat(),
            "deadline": (start + timedelta(days=random.randint(7, 90))).isoformat(),
            "collaborators": random.randint(1, 4),
            "public_showcase": random.choice([True, False]),
            "currency": makerspace.get("currency", "SAR"),
            "makerspace": makerspace,
            "member": member,
            "status": status or random.choice(["planning", "active", "active", "on_hold", "completed", "cancelled"]),
            "notes": random.choice(["", "Needs laser cutter access", "Waiting for parts", "Present at open house", "Client sign-off pending"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Makerspace Workshop")
    def generate_makerspace_workshop(self, makerspace=None, title=None, category=None, instructor=None, seats=None, start_date=None, status=None, overrides=None):
        """Generates a makerspace workshop with schedule, seats, fees and materials.
        Arguments:
        - ``makerspace`` (default ``None``): Optional makerspace value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``category`` (default ``None``): Category value override.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``seats`` (default ``None``): Optional seats value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``workshop_id``, ``workshop_code``, ``makerspace_id``, ``makerspace_name``, ``title``, ``category``, ``level``, ``instructor_name``, ``date``, ``start_time``, ``duration_hours``, ``seats``, ``enrolled_count``, ``seats_available``, ``fee``, ``materials_fee``, ``total_fee``, ``materials_included``, ``certificate_issued``, ``min_age``, ``language``, ``makerspace``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Makerspace Workshop |
        """
        makerspace = makerspace or self.generate_makerspace()
        category = category or random.choice(self.WORKSHOP_CATEGORIES)
        title = title or f"{category} Workshop: {random.choice(['Level 1', 'Intro', 'Build Night', 'Weekend Bootcamp', 'Safety + Practice'])}"
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        cap = int(seats) if seats is not None else random.randint(6, 24)
        fee = round(random.uniform(80, 450), 2)
        materials = round(random.uniform(20, 150), 2)
        enrolled = random.randint(0, cap)
        total_fee = round(fee + materials, 2)
        record = {
            "workshop_id": f"mkw_{secrets.token_hex(4)}",
            "workshop_code": f"WS-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "makerspace_id": makerspace.get("makerspace_id"),
            "makerspace_name": makerspace.get("name"),
            "title": title,
            "category": category,
            "level": random.choice(["Beginner", "Beginner", "Intermediate", "Advanced"]),
            "instructor_name": instructor or self._person(),
            "date": day.isoformat(),
            "start_time": random.choice(["10:00", "12:00", "14:00", "16:00", "18:00"]),
            "duration_hours": random.choice([2, 3, 4, 6]),
            "seats": cap,
            "enrolled_count": enrolled,
            "seats_available": cap - enrolled,
            "fee": fee,
            "materials_fee": materials,
            "total_fee": total_fee,
            "materials_included": True,
            "certificate_issued": random.choice([True, False]),
            "min_age": random.choice([10, 12, 14, 16, 18]),
            "language": random.choice(["Arabic", "English", "Bilingual"]),
            "makerspace": makerspace,
            "currency": makerspace.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "full", "completed", "cancelled"]),
            "notes": random.choice(["", "Bring laptop", "Safety waiver required", "Tools provided", "Beginner friendly"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Makerspace Equipment Maintenance")
    def generate_makerspace_equipment_maintenance(self, makerspace=None, machine=None, technician=None, start_date=None, status=None, overrides=None):
        """Generates a maintenance ticket for makerspace equipment with cost and downtime.
        Arguments:
        - ``makerspace`` (default ``None``): Optional makerspace value; the default or a generated value is used when omitted.
        - ``machine`` (default ``None``): Optional machine value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``ticket_code``, ``makerspace_id``, ``machine_id``, ``machine_name``, ``machine_type``, ``technician_name``, ``date``, ``maintenance_type``, ``issue_description``, ``downtime_hours``, ``labor_cost``, ``parts_cost``, ``total_cost``, ``next_maintenance_date``, ``machine_available``, ``makerspace``, ``machine``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Makerspace Equipment Maintenance |
        """
        makerspace = makerspace or self.generate_makerspace()
        machine = machine or self.generate_makerspace_machine(makerspace=makerspace)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        hours = random.randint(1, 10)
        labor = round(hours * random.uniform(100, 300), 2)
        parts = round(random.uniform(0, 2500), 2)
        record = {
            "maintenance_id": f"mkm_{secrets.token_hex(4)}",
            "ticket_code": f"MNT-{random.randint(10000, 99999)}",
            "makerspace_id": makerspace.get("makerspace_id"),
            "machine_id": machine.get("machine_id"),
            "machine_name": machine.get("name"),
            "machine_type": machine.get("machine_type"),
            "technician_name": technician or self._person(),
            "date": day.isoformat(),
            "maintenance_type": random.choice(["Preventive", "Calibration", "Repair", "Cleaning", "Nozzle replacement", "Firmware update", "Inspection"]),
            "issue_description": random.choice(["Heating error", "Stepper motor noise", "Laser alignment", "Lens cleaning", "Belt tension", "Firmware fault", "Calibration drift"]),
            "downtime_hours": hours,
            "labor_cost": labor,
            "parts_cost": parts,
            "total_cost": round(labor + parts, 2),
            "next_maintenance_date": (day + timedelta(days=random.choice([30, 60, 90, 180]))).isoformat(),
            "machine_available": random.choice([True, False]),
            "makerspace": makerspace,
            "machine": machine,
            "status": status or random.choice(["open", "scheduled", "in_progress", "completed", "completed", "on_hold"]),
            "notes": random.choice(["", "Order replacement part", "Test before re-opening", "Manufacturer guidance required"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Makerspace Membership")
    def generate_makerspace_membership(self, makerspace=None, member=None, plan=None, months=None, status=None, overrides=None):
        """Generates a makerspace membership with plan, fees and validity dates.
        Arguments:
        - ``makerspace`` (default ``None``): Optional makerspace value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``makerspace_id``, ``makerspace_name``, ``member_id``, ``member_name``, ``plan``, ``months``, ``monthly_fee``, ``total_fee``, ``discount_percent``, ``start_date``, ``end_date``, ``includes_storage``, ``includes_guest_passes``, ``auto_renew``, ``currency``, ``makerspace``, ``member``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Makerspace Membership |
        """
        makerspace = makerspace or self.generate_makerspace()
        member = member or self.generate_makerspace_member(makerspace=makerspace)
        plan = plan if plan in self.MEMBERSHIP_PLANS else member.get("plan", "Standard")
        duration = int(months) if months is not None else random.choice([1, 3, 6, 12])
        monthly = self.MEMBERSHIP_PLANS.get(plan, 299.0)
        start = self._now().date()
        record = {
            "membership_id": f"mkmem_{secrets.token_hex(4)}",
            "membership_number": f"MEM-{random.randint(100000, 999999)}",
            "makerspace_id": makerspace.get("makerspace_id"),
            "makerspace_name": makerspace.get("name"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "plan": plan,
            "months": duration,
            "monthly_fee": monthly,
            "total_fee": round(monthly * duration, 2),
            "discount_percent": {"Student": 20, "Family": 15, "Standard": 10, "Pro": 25, "Day Pass": 0}.get(plan, 0),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration * 30)).isoformat(),
            "includes_storage": plan != "Day Pass",
            "includes_guest_passes": 2 if plan in ("Family", "Pro") else 0,
            "auto_renew": random.choice([True, True, False]),
            "currency": makerspace.get("currency", "SAR"),
            "makerspace": makerspace,
            "member": member,
            "status": status or random.choice(["active", "active", "active", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Includes safety orientation", "Tools certified", "Locker assigned"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Makerspace Invoice")
    def generate_makerspace_invoice(self, makerspace=None, booking=None, workshop=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled makerspace invoice from bookings, workshops or memberships.
        Arguments:
        - ``makerspace`` (default ``None``): Optional makerspace value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``workshop`` (default ``None``): Optional workshop value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``makerspace_id``, ``makerspace_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``makerspace``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Makerspace Invoice |
        """
        makerspace = makerspace or self.generate_makerspace()
        items = []
        if booking:
            items.append({"description": f"{booking.get('machine_name', 'Machine')} booking ({booking.get('duration_hours', 1)}h)", "quantity": 1, "unit_price": float(booking.get("subtotal", 0.0))})
        if workshop:
            items.append({"description": f"Workshop: {workshop.get('title', '')}", "quantity": 1, "unit_price": float(workshop.get("total_fee", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('plan', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("total_fee", 0.0))})
        if not items:
            items.append({"description": "Makerspace day pass", "quantity": 1, "unit_price": float(makerspace.get("day_pass_price", 75.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"mki_{secrets.token_hex(4)}",
            "invoice_number": f"INV-MKS-{random.randint(100000, 999999)}",
            "makerspace_id": makerspace.get("makerspace_id"),
            "makerspace_name": makerspace.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": makerspace.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "makerspace": makerspace,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Materials included", "VAT 15%", "Member discount applied"]),
        }
        return self._merge_overrides(record, overrides)
