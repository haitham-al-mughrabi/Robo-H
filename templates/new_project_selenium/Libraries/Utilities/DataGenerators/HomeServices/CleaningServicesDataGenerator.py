import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CleaningServicesDataGenerator:
    """
    Robot Framework library for cleaning-services test data: cleaning jobs,
    teams, checklists, supply orders, quotes, recurring schedules and
    inspections.

    Examples:
    | ${job}= | Generate Cleaning Job | service_type="Deep Cleaning" |
    | ${team}= | Generate Cleaning Team | service_types=["Deep Cleaning"] |
    | ${quote}= | Generate Cleaning Quote | service_type="Office Cleaning" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICE_TYPES = ["Deep Cleaning", "Regular Home Cleaning", "Office Cleaning", "Move-In/Move-Out Cleaning", "Carpet Cleaning", "Window Cleaning", "Disinfection", "Post-Construction Cleaning", "Kitchen Deep Clean", "Water Tank Cleaning"]
    PROPERTY_TYPES = ["Apartment", "Villa", "Office", "Retail Store", "Clinic", "School", "Warehouse", "Hotel Room", "Restaurant"]
    FREQUENCIES = ["One-time", "Daily", "Weekly", "Bi-Weekly", "Monthly", "Quarterly"]
    TEAM_ROLES = ["Team Lead", "Cleaner", "Senior Cleaner", "Window Specialist", "Carpet Technician", "Supervisor", "Driver"]
    SUPPLIES = [
        ("Multi-surface cleaner", "Chemical", "liter", 25), ("Bleach", "Chemical", "liter", 18),
        ("Glass cleaner", "Chemical", "liter", 22), ("Degreaser", "Chemical", "liter", 35),
        ("Microfiber cloths", "Tools", "pack", 40), ("Mop heads", "Tools", "piece", 30),
        ("Vacuum bags", "Consumables", "pack", 45), ("Trash bags", "Consumables", "roll", 20),
        ("Disinfectant", "Chemical", "liter", 55), ("Gloves", "Safety", "box", 40),
        ("Steam cleaner", "Equipment", "piece", 1200), ("Scrub brush set", "Tools", "set", 65),
    ]
    CHECKLIST = {
        "Kitchen": ["Clean counters", "Wipe cabinets", "Clean sink", "Degrease stove", "Clean microwave", "Mop floor", "Empty trash"],
        "Bathroom": ["Clean toilet", "Clean sink", "Scrub shower/tub", "Clean mirror", "Disinfect surfaces", "Mop floor", "Replace towels"],
        "Living Room": ["Dust furniture", "Vacuum carpet/rugs", "Clean TV screen", "Clean windows", "Arrange cushions", "Mop floor"],
        "Bedroom": ["Dust surfaces", "Vacuum carpet", "Change linens", "Clean mirrors", "Mop floor"],
        "Office": ["Empty bins", "Wipe desks", "Clean monitors", "Vacuum carpet", "Disinfect handles", "Clean glass partitions"],
        "Windows": ["Clean interior glass", "Clean frames", "Clean tracks", "Remove spots"],
    }
    STATUSES = ["lead", "quoted", "scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled", "no_show"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CleaningServicesDataGenerator.FIRST_NAMES)} {random.choice(CleaningServicesDataGenerator.LAST_NAMES)}"

    @keyword("Get Cleaning Service Types")
    def get_cleaning_service_types(self):
        """Returns supported cleaning service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cleaning Service Types |
        """
        return list(self.SERVICE_TYPES)

    @keyword("Get Cleaning Team Roles")
    def get_cleaning_team_roles(self):
        """Returns supported cleaning team roles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cleaning Team Roles |
        """
        return list(self.TEAM_ROLES)

    @keyword("Generate Cleaning Job")
    def generate_cleaning_job(self, customer_name=None, service_type=None, property_type=None, area_sqm=None, city=None, days_ahead=None, status=None):
        """Generates a cleaning job with property details, duration, price, team and status.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``area_sqm`` (default ``None``): Optional area in square metres.
        - ``city`` (default ``None``): Optional city name override.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_number``, ``customer_name``, ``customer_phone``, ``service_type``, ``property_type``, ``area_sqm``, ``bedrooms``, ``bathrooms``, ``city``, ``address``, ``scheduled_date``, ``start_time``, ``estimated_duration_hours``, ``frequency``, ``extras``, ``price``, ``discount``, ``currency``, ``payment_method``, ``payment_status``, ``team_size``, ``team_lead``, ``supplies_included``, ``customer_supplies``, ``keys_handover``, ``pet_at_home``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Cleaning Job |
        """
        service_type = service_type or random.choice(self.SERVICE_TYPES)
        if service_type not in self.SERVICE_TYPES:
            raise ValueError(f"Unsupported service_type '{service_type}'")
        property_type = property_type or random.choice(self.PROPERTY_TYPES)
        area = float(area_sqm) if area_sqm is not None else round(random.uniform(40, 900), 1)
        city = city or random.choice(self.CITIES)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 1, 2, 3, 5, 7, 14]))
        start_time = random.choice(["08:00", "09:00", "10:00", "13:00", "15:00", "17:00"])
        hour = int(start_time.split(":")[0])
        base_rate = {"Deep Cleaning": 1.8, "Regular Home Cleaning": 0.8, "Office Cleaning": 0.7, "Move-In/Move-Out Cleaning": 2.0, "Carpet Cleaning": 1.2, "Window Cleaning": 0.9, "Disinfection": 1.0, "Post-Construction Cleaning": 2.4, "Kitchen Deep Clean": 1.5, "Water Tank Cleaning": 1.3}.get(service_type, 1.0)
        price = round(area * base_rate * random.uniform(1.2, 2.5) + random.uniform(50, 300), 2)
        duration = max(1, int(area / random.uniform(15, 40)))
        return {
            "job_id": f"clj_{secrets.token_hex(5)}",
            "job_number": f"CLN-{day.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "service_type": service_type,
            "property_type": property_type,
            "area_sqm": area,
            "bedrooms": random.randint(0, 6) if "Home" in service_type or property_type in ("Apartment", "Villa") else 0,
            "bathrooms": random.randint(1, 5) if property_type in ("Apartment", "Villa", "Hotel Room") else random.randint(0, 3),
            "city": city,
            "address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street', 'Corniche Road'])}, Building {random.randint(1000, 9999)}",
            "scheduled_date": day.isoformat(),
            "start_time": start_time,
            "estimated_duration_hours": duration,
            "frequency": random.choice(self.FREQUENCIES),
            "extras": random.sample(["Inside fridge", "Inside oven", "Balcony", "Garage", "Carpet shampoo", "Sofa cleaning", "Curtains", "Water tank"], k=random.randint(0, 3)),
            "price": price,
            "discount": round(price * random.choice([0.0, 0.0, 0.05, 0.1]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Cash", "Mada", "Apple Pay", "Bank Transfer", "Monthly Invoice"]),
            "payment_status": random.choice(["unpaid", "unpaid", "partial", "paid"]),
            "team_size": random.randint(1, 6),
            "team_lead": self._person(),
            "supplies_included": random.choice([True, True, False]),
            "customer_supplies": random.choice([False, False, True]),
            "keys_handover": random.choice(["Customer at site", "Security desk", "Lockbox", "Neighbor", "Smart lock code"]),
            "pet_at_home": random.choice([False, False, True]),
            "status": status or random.choice(self.STATUSES),
            "notes": random.choice(["", "Allergic to bleach", "Focus on kitchen", "Call before arrival", "Use eco-friendly products", "Steep stairs"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 300))),
        }

    @keyword("Generate Cleaning Team")
    def generate_cleaning_team(self, team_name=None, team_lead=None, members_count=None, service_types=None, city=None, status=None):
        """Generates a cleaning team with members, roles, equipment and rating.

        Arguments:
        - ``team_name`` (default ``None``): Optional team name override; a realistic value is chosen when omitted.
        - ``team_lead`` (default ``None``): Optional team lead value; the default or a generated value is used when omitted.
        - ``members_count`` (default ``None``): Optional number of members items; randomized when omitted.
        - ``service_types`` (default ``None``): Optional service types value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``team_id``, ``team_name``, ``team_lead``, ``members_count``, ``members``, ``service_types``, ``city``, ``vehicle``, ``equipment``, ``supplies_loaded``, ``rating``, ``jobs_completed``, ``on_time_percent``, ``shift``, ``availability``, ``daily_capacity``, ``status``, ``phone``.

        Example:
        | ${result}= | Generate Cleaning Team |
        """
        name = team_name or f"Team {random.choice(['Alpha', 'Bravo', 'Charlie', 'Delta', 'Echo', 'Falcon', 'Oasis'])} {random.randint(1, 20)}"
        count = int(members_count) if members_count is not None else random.randint(2, 6)
        lead = team_lead or self._person()
        members = [{"name": lead, "role": "Team Lead", "experience_years": random.randint(2, 15), "certified": random.choice([True, True, False])}]
        for _ in range(count - 1):
            members.append({"name": self._person(), "role": random.choice([r for r in self.TEAM_ROLES if r != "Team Lead"]), "experience_years": random.randint(0, 10), "certified": random.choice([True, False])})
        return {
            "team_id": f"clt_{secrets.token_hex(4)}",
            "team_name": name,
            "team_lead": lead,
            "members_count": len(members),
            "members": members,
            "service_types": list(service_types) if service_types else random.sample(self.SERVICE_TYPES, k=random.randint(2, 5)),
            "city": city or random.choice(self.CITIES),
            "vehicle": random.choice(["Van 1", "Van 2", "Pickup 1", "Team Car"]),
            "equipment": random.sample(["Wet/dry vacuum", "Steam cleaner", "Carpet extractor", "Window kit", "Pressure washer", "Mop & bucket set", "Ladder"], k=random.randint(2, 5)),
            "supplies_loaded": random.choice([True, True, False]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "jobs_completed": random.randint(5, 800),
            "on_time_percent": round(random.uniform(85, 100), 1),
            "shift": random.choice(["Morning", "Evening", "Rotating"]),
            "availability": random.choice(["available", "available", "busy", "on_leave", "off_duty"]),
            "daily_capacity": random.randint(2, 8),
            "status": status or random.choice(["active", "active", "active", "inactive", "training"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
        }

    @keyword("Generate Cleaning Checklist")
    def generate_cleaning_checklist(self, job=None, area=None, completion_percent=None, supervisor_name=None):
        """Generates a cleaning checklist for a job area with task completion and sign-off.

        Arguments:
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``area`` (default ``None``): Optional area value; the default or a generated value is used when omitted.
        - ``completion_percent`` (default ``None``): Optional completion percent value; the default or a generated value is used when omitted.
        - ``supervisor_name`` (default ``None``): Optional supervisor name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``checklist_id``, ``job_id``, ``job_number``, ``service_type``, ``area``, ``tasks``, ``tasks_count``, ``completed_count``, ``completion_percent``, ``photos_before``, ``photos_after``, ``supervisor_name``, ``inspected``, ``customer_approved``, ``status``, ``notes``, ``updated_at``.

        Example:
        | ${result}= | Generate Cleaning Checklist |
        """
        job = job or self.generate_cleaning_job()
        if area:
            areas = [area] if isinstance(area, str) else list(area)
            section_name = random.choice(list(self.CHECKLIST.keys()))
            tasks_source = [task for a in areas for task in self.CHECKLIST.get(a, [])]
            if not tasks_source:
                tasks_source = self.CHECKLIST[section_name]
        else:
            section_name = random.choice(list(self.CHECKLIST.keys()))
            tasks_source = self.CHECKLIST[section_name]
        tasks = []
        completed_count = 0
        for task in tasks_source:
            done = random.choice([True, True, True, False])
            if done:
                completed_count += 1
            tasks.append({"task": task, "done": done, "verified": done and random.choice([True, True, False]), "notes": random.choice(["", "", "Extra attention needed", "Done with eco product"])})
        calculated = round(completed_count * 100.0 / max(1, len(tasks)), 1)
        percent = float(completion_percent) if completion_percent is not None else calculated
        return {
            "checklist_id": f"clc_{secrets.token_hex(4)}",
            "job_id": job.get("job_id"),
            "job_number": job.get("job_number"),
            "service_type": job.get("service_type"),
            "area": area if isinstance(area, str) and area else section_name,
            "tasks": tasks,
            "tasks_count": len(tasks),
            "completed_count": completed_count,
            "completion_percent": percent,
            "photos_before": random.randint(0, 5),
            "photos_after": random.randint(0, 5),
            "supervisor_name": supervisor_name or self._person(),
            "inspected": random.choice([True, False]),
            "customer_approved": random.choice([True, True, False]),
            "status": "completed" if percent >= 100 else ("in_progress" if percent > 0 else "pending"),
            "notes": random.choice(["", "Re-clean stovetop", "Customer satisfied", "Missing supplies", "Need to return"]),
            "updated_at": self._iso(self._now()),
        }

    @keyword("Generate Cleaning Supplies Order")
    def generate_cleaning_supplies_order(self, supplier=None, items_count=None, delivery_days=None, status=None):
        """Generates a cleaning supplies purchase order with items, VAT and delivery.

        Arguments:
        - ``supplier`` (default ``None``): Optional supplier value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``delivery_days`` (default ``None``): Optional day offset/value for delivery days; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``po_number``, ``supplier``, ``supplier_phone``, ``items``, ``items_count``, ``subtotal``, ``delivery_fee``, ``vat``, ``total``, ``currency``, ``order_date``, ``expected_delivery_date``, ``delivery_location``, ``payment_terms``, ``payment_status``, ``eco_friendly``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cleaning Supplies Order |
        """
        supplier = supplier or random.choice(["Gulf Cleaning Supplies", "Saudi Hygiene Co.", "EcoClean Arabia", "Pro Facility Supplies", "Local Wholesaler"])
        count = int(items_count) if items_count is not None else random.randint(1, 5)
        lines = []
        subtotal = 0.0
        for name, category, unit, base_price in random.sample(self.SUPPLIES, k=min(count, len(self.SUPPLIES))):
            qty = random.randint(1, 30)
            price = round(base_price * random.uniform(0.85, 1.2), 2)
            line = round(qty * price, 2)
            subtotal += line
            lines.append({"item_name": name, "category": category, "quantity": qty, "unit": unit, "unit_price": price, "line_total": line})
        subtotal = round(subtotal, 2)
        delivery = random.choice([0.0, 0.0, 50.0, 100.0])
        vat = round((subtotal + delivery) * 0.15, 2)
        today = date.today()
        return {
            "order_id": f"cso_{secrets.token_hex(5)}",
            "po_number": f"CPO-{today.year}-{random.randint(10000, 99999)}",
            "supplier": supplier,
            "supplier_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "items": lines,
            "items_count": len(lines),
            "subtotal": subtotal,
            "delivery_fee": delivery,
            "vat": vat,
            "total": round(subtotal + delivery + vat, 2),
            "currency": "SAR",
            "order_date": today.isoformat(),
            "expected_delivery_date": (today + timedelta(days=int(delivery_days) if delivery_days is not None else random.choice([1, 2, 3, 5, 7]))).isoformat(),
            "delivery_location": random.choice(["Main Store", "Warehouse", "Team Base", "On-site"]),
            "payment_terms": random.choice(["Cash on delivery", "Net 15", "Net 30", "Paid upfront"]),
            "payment_status": random.choice(["paid", "paid", "pending", "partial"]),
            "eco_friendly": random.choice([True, False]),
            "status": status or random.choice(["draft", "ordered", "confirmed", "shipped", "delivered", "delivered", "cancelled"]),
            "notes": random.choice(["", "Deliver before 10 AM", "No bleach products", "Check expiry dates", "Use eco line"]),
        }

    @keyword("Generate Cleaning Quote")
    def generate_cleaning_quote(self, customer_name=None, service_type=None, area_sqm=None, property_type=None, discount_percent=None, validity_days=None):
        """Generates a cleaning quotation with line items, discount, VAT and validity.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``area_sqm`` (default ``None``): Optional area in square metres.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``validity_days`` (default ``None``): Optional day offset/value for validity days; derived from today when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``customer_name``, ``customer_phone``, ``service_type``, ``property_type``, ``area_sqm``, ``estimated_duration_hours``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``currency``, ``valid_until``, ``validity_days``, ``status``, ``prepared_by``, ``created_at``.

        Example:
        | ${result}= | Generate Cleaning Quote |
        """
        service_type = service_type or random.choice(self.SERVICE_TYPES)
        area = float(area_sqm) if area_sqm is not None else round(random.uniform(50, 600), 1)
        base = round(area * random.uniform(1.0, 2.4) + random.uniform(80, 400), 2)
        lines = [
            {"description": f"{service_type} - labor", "quantity": round(area, 1), "unit": "sqm", "unit_price": round(base / max(1.0, area), 2)},
            {"description": "Equipment and supplies", "quantity": 1, "unit": "job", "unit_price": round(random.uniform(50, 300), 2)},
        ]
        lines[0]["line_total"] = round(lines[0]["quantity"] * lines[0]["unit_price"], 2)
        lines[1]["line_total"] = round(lines[1]["quantity"] * lines[1]["unit_price"], 2)
        subtotal = round(sum(line["line_total"] for line in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 0, 5, 10, 15])
        discount = round(subtotal * discount_pct / 100.0, 2)
        after = round(subtotal - discount, 2)
        vat = round(after * 0.15, 2)
        validity = int(validity_days) if validity_days is not None else random.choice([3, 7, 14, 30])
        today = date.today()
        return {
            "quote_id": f"clq_{secrets.token_hex(4)}",
            "quote_number": f"CLQ-{today.year}-{random.randint(10000, 99999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "service_type": service_type,
            "property_type": property_type or random.choice(self.PROPERTY_TYPES),
            "area_sqm": area,
            "estimated_duration_hours": max(1, int(area / random.uniform(15, 40))),
            "lines": lines,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": round(after + vat, 2),
            "currency": "SAR",
            "valid_until": (today + timedelta(days=validity)).isoformat(),
            "validity_days": validity,
            "status": random.choice(["draft", "sent", "sent", "accepted", "accepted", "rejected", "expired"]),
            "prepared_by": self._person(),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Recurring Cleaning Schedule")
    def generate_recurring_cleaning_schedule(self, customer_name=None, frequency=None, service_type=None, days=None, start_days_from_now=None, status=None):
        """Generates a recurring cleaning schedule with visits, next date and per-visit price.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``frequency`` (default ``None``): Optional frequency value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``start_days_from_now`` (default ``None``): Optional day offset/value for start days from now; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``schedule_id``, ``schedule_number``, ``customer_name``, ``customer_phone``, ``service_type``, ``frequency``, ``days``, ``preferred_time``, ``start_date``, ``next_visit_date``, ``interval_days``, ``visits_per_month``, ``price_per_visit``, ``monthly_value``, ``currency``, ``assigned_team``, ``same_cleaner_preferred``, ``contract_months``, ``auto_renew``, ``skipped_visits``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Recurring Cleaning Schedule |
        """
        frequency = frequency or random.choice(self.FREQUENCIES[1:])
        if frequency not in self.FREQUENCIES:
            frequency = "Weekly"
        service_type = service_type or random.choice(self.SERVICE_TYPES)
        start = date.today() + timedelta(days=int(start_days_from_now) if start_days_from_now is not None else random.choice([1, 2, 3, 7]))
        interval_days = {"Daily": 1, "Weekly": 7, "Bi-Weekly": 14, "Monthly": 30, "Quarterly": 90, "One-time": 0}.get(frequency, 7)
        next_visit = start + timedelta(days=interval_days)
        visits_per_month = max(1, int(30 / interval_days)) if interval_days else 1
        price_per_visit = round(random.uniform(120, 900), 2)
        return {
            "schedule_id": f"clr_{secrets.token_hex(4)}",
            "schedule_number": f"REC-{random.randint(100000, 999999)}",
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "service_type": service_type,
            "frequency": frequency,
            "days": list(days) if days else random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Sat"], k=random.randint(1, 3)),
            "preferred_time": random.choice(["08:00", "09:00", "10:00", "13:00", "15:00"]),
            "start_date": start.isoformat(),
            "next_visit_date": next_visit.isoformat(),
            "interval_days": interval_days,
            "visits_per_month": visits_per_month,
            "price_per_visit": price_per_visit,
            "monthly_value": round(price_per_visit * visits_per_month, 2),
            "currency": "SAR",
            "assigned_team": f"Team {random.choice(['Alpha', 'Bravo', 'Charlie', 'Delta'])}",
            "same_cleaner_preferred": random.choice([True, False]),
            "contract_months": random.choice([3, 6, 12]),
            "auto_renew": random.choice([True, True, False]),
            "skipped_visits": random.randint(0, 3),
            "status": status or random.choice(["active", "active", "active", "paused", "cancelled", "expired"]),
            "notes": random.choice(["", "Skip public holidays", "Customer provides key", "Focus on bathrooms", "Bill monthly"]),
        }

    @keyword("Generate Cleaning Inspection")
    def generate_cleaning_inspection(self, job=None, inspector_name=None, score=None, status=None):
        """Generates a post-cleaning inspection with area scores, issues and rework flag.

        Arguments:
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``inspector_name`` (default ``None``): Optional inspector name override.
        - ``score`` (default ``None``): Optional score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_number``, ``job_id``, ``job_number``, ``customer_name``, ``service_type``, ``inspector_name``, ``inspection_date``, ``inspection_time``, ``areas``, ``areas_inspected``, ``overall_score``, ``passed``, ``issues``, ``photos_count``, ``customer_present``, ``customer_signature``, ``rework_required``, ``rework_deadline``, ``currency``, ``rework_cost``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cleaning Inspection |
        """
        job = job or self.generate_cleaning_job()
        overall = int(score) if score is not None else random.randint(65, 100)
        areas = {}
        for area in random.sample(list(self.CHECKLIST.keys()), k=min(len(list(self.CHECKLIST.keys())), random.randint(2, 4))):
            area_score = max(0, min(100, overall + random.randint(-15, 10)))
            areas[area] = {"score": area_score, "passed": area_score >= 80, "notes": random.choice(["", "Clean", "Minor dust", "Needs re-clean", "Excellent"])}
        issues = [f"{area}: {data['notes']}" for area, data in areas.items() if not data["passed"]] or [f"{area}: {data['notes']}" for area, data in areas.items() if data["notes"] not in ("", "Clean", "Excellent")][:2]
        return {
            "inspection_id": f"cli_{secrets.token_hex(4)}",
            "inspection_number": f"INS-{random.randint(100000, 999999)}",
            "job_id": job.get("job_id"),
            "job_number": job.get("job_number"),
            "customer_name": job.get("customer_name"),
            "service_type": job.get("service_type"),
            "inspector_name": inspector_name or self._person(),
            "inspection_date": date.today().isoformat(),
            "inspection_time": random.choice(["10:00", "12:00", "14:00", "16:00", "18:00"]),
            "areas": areas,
            "areas_inspected": len(areas),
            "overall_score": overall,
            "passed": overall >= 80,
            "issues": issues,
            "photos_count": random.randint(0, 12),
            "customer_present": random.choice([True, False]),
            "customer_signature": random.choice([True, True, False]),
            "rework_required": overall < 80 or bool(issues),
            "rework_deadline": (date.today() + timedelta(days=random.choice([1, 2, 3]))).isoformat() if (overall < 80 or bool(issues)) else None,
            "currency": "SAR",
            "rework_cost": round(random.uniform(0, 150), 2) if (overall < 80 or bool(issues)) else 0.0,
            "status": status or ("passed" if overall >= 80 and not issues else random.choice(["failed", "rework_requested", "passed_with_notes"])),
            "notes": random.choice(["", "Overall good", "Customer requested re-clean", "Team needs refresher", "Excellent work"]),
        }
