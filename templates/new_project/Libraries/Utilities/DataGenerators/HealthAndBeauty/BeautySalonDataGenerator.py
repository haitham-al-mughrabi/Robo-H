import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BeautySalonDataGenerator:
    """
    Robot Framework library for beauty salon/spa test data: services, stylists,
    client profiles, appointments, invoices, products and memberships.

    Examples:
    | ${service}= | Generate Salon Service | category="Hair" |
    | ${client}= | Generate Salon Client Profile |
    | ${appointment}= | Generate Salon Appointment | service=${service} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICES = [
        ("Haircut", "Hair"), ("Hair Coloring", "Hair"), ("Hair Treatment", "Hair"), ("Blow Dry", "Hair"),
        ("Classic Facial", "Skin"), ("Hydrating Facial", "Skin"), ("Deep Cleansing Facial", "Skin"),
        ("Manicure", "Nails"), ("Pedicure", "Nails"), ("Gel Nails", "Nails"),
        ("Threading", "Beauty"), ("Waxing", "Beauty"), ("Eyelash Extensions", "Beauty"),
        ("Bridal Makeup", "Makeup"), ("Evening Makeup", "Makeup"), ("Relaxation Massage", "Spa"), ("Hot Stone Massage", "Spa"),
    ]
    STYLIST_SPECIALTIES = ["Hair Cutting", "Color Specialist", "Bridal Styling", "Skincare", "Nail Art", "Makeup Artist", "Massage Therapist", "Threading & Waxing"]
    PRODUCT_BRANDS = ["L'Oreal", "Kerastase", "Olaplex", "Dermalogica", "The Ordinary", "OPI", "Essie", "MAC", "Bobbi Brown", "The Body Shop"]
    PRODUCT_CATEGORIES = ["Hair Care", "Skincare", "Nail Polish", "Makeup", "Tools", "Spa", "Fragrance", "Accessories"]
    MEMBERSHIP_TIERS = {"Bronze": (99, 5), "Silver": (199, 10), "Gold": (399, 15), "Platinum": (699, 20)}
    APPOINTMENT_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "in_progress", "completed", "no_show", "cancelled"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card", "Gift Card"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Mariam"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BeautySalonDataGenerator.FIRST_NAMES)} {random.choice(BeautySalonDataGenerator.LAST_NAMES)}"

    @keyword("Get Salon Services")
    def get_salon_services(self):
        """Returns supported salon services with category.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``name``, ``category``.

        Example:
        | ${values}= | Get Salon Services |
        """
        return [{"name": name, "category": category} for name, category in self.SERVICES]

    @keyword("Get Salon Membership Tiers")
    def get_salon_membership_tiers(self):
        """Returns available membership tiers with monthly fee and discount.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``tier``, ``monthly_fee``, ``discount_percent``.

        Example:
        | ${values}= | Get Salon Membership Tiers |
        """
        return [
            {"tier": tier, "monthly_fee": fee, "discount_percent": discount}
            for tier, (fee, discount) in self.MEMBERSHIP_TIERS.items()
        ]

    @keyword("Generate Salon Service")
    def generate_salon_service(self, name=None, category=None, duration_minutes=None, price=None):
        """Generates a salon service with duration, price, deposit and availability.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``price`` (default ``None``): Optional price override (SAR).

        Returns:
        Dictionary with keys: ``service_id``, ``service_code``, ``name``, ``category``, ``description``, ``duration_minutes``, ``price``, ``cost``, ``currency``, ``deposit_required``, ``deposit_amount``, ``gender``, ``requires_patch_test``, ``aftercare_required``, ``loyalty_points``, ``active``, ``popular``.

        Example:
        | ${result}= | Generate Salon Service |
        """
        if name:
            found = next((s for s in self.SERVICES if name.lower() in s[0].lower()), None)
            svc_name, svc_category = found or (name, category or "Beauty")
        elif category:
            pool = [s for s in self.SERVICES if s[1].lower() == str(category).lower()] or self.SERVICES
            svc_name, svc_category = random.choice(pool)
        else:
            svc_name, svc_category = random.choice(self.SERVICES)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([15, 30, 45, 60, 75, 90, 120, 180])
        svc_price = round(float(price), 2) if price is not None else round(random.uniform(30, 800), 2)
        return {
            "service_id": f"svc_{secrets.token_hex(4)}",
            "service_code": f"BS-{random.randint(1000, 9999)}",
            "name": svc_name,
            "category": svc_category,
            "description": f"Professional {svc_name.lower()} performed by a certified specialist",
            "duration_minutes": duration,
            "price": svc_price,
            "cost": round(svc_price * random.uniform(0.15, 0.35), 2),
            "currency": "SAR",
            "deposit_required": svc_price > 250 and random.choice([True, False]),
            "deposit_amount": round(svc_price * 0.25, 2) if svc_price > 250 else 0.0,
            "gender": random.choice(["Women", "Men", "Unisex"]),
            "requires_patch_test": svc_name in ("Hair Coloring", "Waxing") and random.choice([True, False]),
            "aftercare_required": svc_category in ("Hair", "Skin", "Nails") and random.choice([True, False]),
            "loyalty_points": int(svc_price // 10),
            "active": random.choice([True, True, True, False]),
            "popular": random.choice([False, False, True]),
        }

    @keyword("Generate Salon Stylist")
    def generate_salon_stylist(self, name=None, specialty=None, experience_years=None, status=None):
        """Generates a stylist profile with specialties, rating, commission and schedule.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``stylist_id``, ``name``, ``employee_number``, ``specialty``, ``specialties``, ``experience_years``, ``level``, ``rating``, ``reviews_count``, ``commission_percent``, ``hourly_rate``, ``phone``, ``email``, ``chair_number``, ``work_days``, ``shift_start``, ``shift_end``, ``certifications``, ``status``.

        Example:
        | ${result}= | Generate Salon Stylist |
        """
        specialty = specialty or random.choice(self.STYLIST_SPECIALTIES)
        if specialty not in self.STYLIST_SPECIALTIES:
            specialty = random.choice(self.STYLIST_SPECIALTIES)
        years = int(experience_years) if experience_years is not None else random.randint(1, 20)
        name = name or self._person()
        return {
            "stylist_id": f"sty_{secrets.token_hex(4)}",
            "name": name,
            "employee_number": f"STF-{random.randint(1000, 9999)}",
            "specialty": specialty,
            "specialties": random.sample(self.STYLIST_SPECIALTIES, k=random.randint(1, 3)),
            "experience_years": years,
            "level": random.choice(["Junior", "Senior", "Master", "Artistic Director"]),
            "rating": round(random.uniform(3.8, 5.0), 1),
            "reviews_count": random.randint(5, 800),
            "commission_percent": random.choice([15, 20, 25, 30, 35, 40]),
            "hourly_rate": round(random.uniform(0, 250), 2),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"stylist_{secrets.token_hex(3)}@example.sa",
            "chair_number": f"Chair {random.randint(1, 20)}",
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "shift_start": random.choice(["09:00", "10:00", "11:00", "12:00"]),
            "shift_end": random.choice(["18:00", "19:00", "20:00", "21:00", "22:00"]),
            "certifications": random.sample(["CIDESCO", "Wella Master", "L'Oreal Color Specialist", "Dermalogica Expert", "Bridal Makeup Certified", "CPR/First Aid"], k=random.randint(1, 3)),
            "status": status or random.choice(["active", "active", "active", "on_leave", "training", "inactive"]),
        }

    @keyword("Generate Salon Client Profile")
    def generate_salon_client_profile(self, name=None, gender=None, phone=None, city=None):
        """Generates a salon client profile with loyalty, preferences and visit history.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``gender`` (default ``None``): Optional gender override (``male`` or ``female``).
        - ``phone`` (default ``None``): Phone number value.
        - ``city`` (default ``None``): Optional city name override.

        Returns:
        Dictionary with keys: ``client_id``, ``full_name``, ``gender``, ``phone``, ``email``, ``city``, ``birthday``, ``loyalty_tier``, ``loyalty_points``, ``visits_count``, ``total_spent``, ``currency``, ``last_visit_date``, ``preferred_stylist``, ``preferred_services``, ``skin_type``, ``hair_type``, ``allergies``, ``patch_test_done``, ``marketing_consent``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Salon Client Profile |
        """
        gender = gender or random.choice(["female", "female", "male"])
        first = random.choice(self.FIRST_NAMES)
        last = random.choice(self.LAST_NAMES)
        name = name or f"{first} {last}"
        visits = random.randint(0, 80)
        tier = random.choice(["None", "Bronze", "Silver", "Gold", "Platinum"])
        return {
            "client_id": f"cli_{secrets.token_hex(4)}",
            "full_name": name,
            "gender": gender,
            "phone": phone or f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"client_{secrets.token_hex(3)}@example.sa",
            "city": city or random.choice(self.CITIES),
            "birthday": (date.today() - timedelta(days=random.randint(365 * 18, 365 * 60))).replace(month=random.randint(1, 12), day=random.randint(1, 28)).isoformat(),
            "loyalty_tier": tier,
            "loyalty_points": random.randint(0, 5000),
            "visits_count": visits,
            "total_spent": round(visits * random.uniform(80, 550), 2),
            "currency": "SAR",
            "last_visit_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat() if visits else None,
            "preferred_stylist": self._person(),
            "preferred_services": random.sample([s[0] for s in self.SERVICES], k=min(len([s[0] for s in self.SERVICES]), random.randint(1, 3))),
            "skin_type": random.choice(["normal", "dry", "oily", "combination", "sensitive"]),
            "hair_type": random.choice(["straight", "wavy", "curly", "coily"]),
            "allergies": random.sample(["Hair dye PPD", "Latex", "Fragrance", "Acetone", "Nuts/almonds in scrub", "None"], k=1),
            "patch_test_done": random.choice([True, False]),
            "marketing_consent": random.choice([True, True, False]),
            "status": random.choice(["active", "active", "active", "vip", "inactive", "blocked"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1500))),
        }

    @keyword("Generate Salon Appointment")
    def generate_salon_appointment(self, client=None, service=None, stylist=None, days_ahead=None, status=None, start_time=None):
        """Generates a salon appointment with date/time, duration, price and deposit.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``stylist`` (default ``None``): Optional stylist value; the default or a generated value is used when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).

        Returns:
        Dictionary with keys: ``appointment_id``, ``booking_reference``, ``client_id``, ``client_name``, ``client_phone``, ``service_id``, ``service_name``, ``stylist_id``, ``stylist_name``, ``appointment_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``price``, ``deposit_paid``, ``balance_due``, ``currency``, ``status``, ``reminder_sent``, ``patch_test_completed``, ``add_ons``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Salon Appointment |
        """
        client = client or self.generate_salon_client_profile()
        service = service or self.generate_salon_service()
        stylist = stylist or self.generate_salon_stylist(specialty=service.get("category"))
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 1, 2, 3, 5, 7, 14]))
        start = start_time or random.choice(["09:00", "10:00", "10:30", "11:00", "13:00", "15:00", "16:30", "18:00", "19:00"])
        hour, minute = [int(part) for part in str(start).split(":")[:2]]
        start_dt = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = int(service.get("duration_minutes", 60))
        price = float(service.get("price", 200))
        deposit = round(price * 0.25, 2) if service.get("deposit_required") else 0.0
        return {
            "appointment_id": f"apt_{secrets.token_hex(4)}",
            "booking_reference": f"SAL-{random.randint(100000, 999999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("full_name"),
            "client_phone": client.get("phone"),
            "service_id": service.get("service_id"),
            "service_name": service.get("name"),
            "stylist_id": stylist.get("stylist_id"),
            "stylist_name": stylist.get("name"),
            "appointment_date": day.isoformat(),
            "start_time": f"{hour:02d}:{minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "price": price,
            "deposit_paid": deposit,
            "balance_due": round(price - deposit, 2),
            "currency": "SAR",
            "status": status or random.choice(self.APPOINTMENT_STATUSES),
            "reminder_sent": random.choice([True, False]),
            "patch_test_completed": service.get("requires_patch_test") and random.choice([True, False]) or not service.get("requires_patch_test"),
            "add_ons": random.sample(["Hair massage", "Scalp treatment", "Eyebrow shaping", "Nail art", "Hot towel", "Hand mask"], k=random.randint(0, 2)),
            "notes": random.choice(["", "Prefers same stylist", "Sensitive scalp", "Running 10 minutes late", "Bridal trial"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 240))),
        }

    @keyword("Generate Salon Invoice")
    def generate_salon_invoice(self, appointment=None, client=None, discount_percent=None, tip=None):
        """Generates a salon invoice with service lines, discount, VAT, tip and total.

        Arguments:
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``tip`` (default ``None``): Optional tip value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``appointment_id``, ``client_name``, ``client_phone``, ``stylist_name``, ``service_name``, ``lines``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``tip``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``loyalty_points_earned``, ``issue_date``, ``status``, ``notes``, ``description``, ``amount``.

        Example:
        | ${result}= | Generate Salon Invoice |
        """
        appointment = appointment or self.generate_salon_appointment()
        client = client or {"client_name": appointment.get("client_name"), "phone": appointment.get("client_phone")}
        base_price = float(appointment.get("price", 200))
        addons = [{"name": addon, "price": round(random.uniform(20, 120), 2)} for addon in appointment.get("add_ons", [])]
        subtotal = round(base_price + sum(item["price"] for item in addons), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 0, 5, 10, 15, 20])
        discount = round(subtotal * discount_pct / 100.0, 2)
        after = round(subtotal - discount, 2)
        vat = round(after * 0.15, 2)
        tip_value = round(float(tip), 2) if tip is not None else round(random.choice([0, 0, 10, 20, 30, 50]), 2)
        return {
            "invoice_id": f"sinv_{secrets.token_hex(5)}",
            "invoice_number": f"INV-{date.today().year}-{random.randint(100000, 999999)}",
            "appointment_id": appointment.get("appointment_id"),
            "client_name": client.get("client_name", appointment.get("client_name")),
            "client_phone": client.get("phone", appointment.get("client_phone")),
            "stylist_name": appointment.get("stylist_name"),
            "service_name": appointment.get("service_name"),
            "lines": [{"description": appointment.get("service_name"), "amount": base_price}] + addons,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "tip": tip_value,
            "total": round(after + vat + tip_value, 2),
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "partial"]),
            "loyalty_points_earned": int(after // 10),
            "issue_date": date.today().isoformat(),
            "status": random.choice(["issued", "issued", "paid", "paid", "void", "refunded"]),
            "notes": random.choice(["", "Tip included", "Gift card applied", "Member discount applied"]),
        }

    @keyword("Generate Salon Product")
    def generate_salon_product(self, name=None, category=None, brand=None):
        """Generates a salon retail/back-bar product with price, stock and expiry.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``brand`` (default ``None``): Optional brand override.

        Returns:
        Dictionary with keys: ``product_id``, ``sku``, ``name``, ``brand``, ``category``, ``size_ml``, ``price``, ``cost``, ``currency``, ``stock_quantity``, ``reorder_level``, ``reorder_needed``, ``is_retail``, ``is_backbar``, ``expiry_date``, ``batch_number``, ``supplier``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Salon Product |
        """
        category = category or random.choice(self.PRODUCT_CATEGORIES)
        if category not in self.PRODUCT_CATEGORIES:
            category = random.choice(self.PRODUCT_CATEGORIES)
        brand = brand or random.choice(self.PRODUCT_BRANDS)
        product_name = name or f"{brand} {random.choice(['Repair', 'Hydra', 'Glow', 'Volume', 'Color Lock', 'Pure', 'Silk', 'Nourish'])} {category}"
        price = round(random.uniform(25, 450), 2)
        qty = random.randint(0, 120)
        reorder = random.choice([5, 10, 15, 20])
        return {
            "product_id": f"prd_{secrets.token_hex(4)}",
            "sku": f"BP-{random.randint(10000, 99999)}",
            "name": product_name,
            "brand": brand,
            "category": category,
            "size_ml": random.choice([30, 50, 100, 150, 200, 250, 500, 1000]),
            "price": price,
            "cost": round(price * random.uniform(0.35, 0.6), 2),
            "currency": "SAR",
            "stock_quantity": qty,
            "reorder_level": reorder,
            "reorder_needed": qty <= reorder,
            "is_retail": random.choice([True, True, False]),
            "is_backbar": random.choice([True, False]),
            "expiry_date": (date.today() + timedelta(days=random.randint(30, 900))).isoformat(),
            "batch_number": f"LOT-{random.randint(10000, 99999)}",
            "supplier": random.choice(["Beauty Distribution KSA", "Gulf Salon Supplies", "Official Brand Agent", "International Cosmetics"]),
            "status": "out_of_stock" if qty == 0 else random.choice(["active", "active", "active", "low_stock", "discontinued"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 400))),
        }

    @keyword("Generate Salon Membership")
    def generate_salon_membership(self, client=None, tier=None, start_days_ago=None):
        """Generates a salon membership with fee, discount, allowances and renewal.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``start_days_ago`` (default ``None``): Optional number of days before today when the record started.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``client_id``, ``client_name``, ``tier``, ``monthly_fee``, ``annual_fee``, ``discount_percent``, ``services_included``, ``free_services_per_month``, ``points_multiplier``, ``start_date``, ``end_date``, ``days_until_expiry``, ``auto_renew``, ``currency``, ``payment_method``, ``status``, ``created_at``, ``Bronze``, ``Silver``, ``Gold``, ``Platinum``.

        Example:
        | ${result}= | Generate Salon Membership |
        """
        client = client or self.generate_salon_client_profile()
        tier = tier or random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Silver"
        fee, discount = self.MEMBERSHIP_TIERS[tier]
        start = date.today() - timedelta(days=int(start_days_ago) if start_days_ago is not None else random.randint(0, 300))
        end = start + timedelta(days=365)
        days_left = (end - date.today()).days
        return {
            "membership_id": f"mem_{secrets.token_hex(4)}",
            "membership_number": f"MEM-{random.randint(100000, 999999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("full_name"),
            "tier": tier,
            "monthly_fee": float(fee),
            "annual_fee": round(float(fee) * 12 * 0.9, 2),
            "discount_percent": discount,
            "services_included": random.sample([s[0] for s in self.SERVICES], k=min(len([s[0] for s in self.SERVICES]), min(3, random.randint(1, 3)))),
            "free_services_per_month": random.choice([0, 1, 1, 2, 3]),
            "points_multiplier": {"Bronze": 1.0, "Silver": 1.25, "Gold": 1.5, "Platinum": 2.0}.get(tier, 1.0),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_until_expiry": days_left,
            "auto_renew": random.choice([True, True, False]),
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "status": "active" if days_left > 0 else random.choice(["expired", "cancelled", "frozen"]),
            "created_at": self._iso(self._now() - timedelta(days=max(0, (date.today() - start).days))),
        }

    @keyword("Generate Salon Shift Schedule")
    def generate_salon_shift_schedule(self, stylist=None, shift_date=None, shift=None):
        """Generates a stylist shift with hours, chair, bookings and status.

        Arguments:
        - ``stylist`` (default ``None``): Optional stylist value; the default or a generated value is used when omitted.
        - ``shift_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``shift`` (default ``None``): Optional shift value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shift_id``, ``shift_date``, ``day_of_week``, ``stylist_id``, ``stylist_name``, ``chair_number``, ``shift``, ``start_time``, ``end_time``, ``break_minutes``, ``scheduled_appointments``, ``expected_revenue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Salon Shift Schedule |
        """
        stylist = stylist or self.generate_salon_stylist()
        day = date.fromisoformat(str(shift_date)[:10]) if shift_date else date.today() + timedelta(days=random.randint(0, 14))
        shift = shift or random.choice(["Morning", "Evening", "Full Day"])
        hours = {"Morning": (9, 17), "Evening": (14, 22), "Full Day": (10, 21)}.get(shift, (9, 17))
        return {
            "shift_id": f"ssh_{secrets.token_hex(4)}",
            "shift_date": day.isoformat(),
            "day_of_week": day.strftime("%A"),
            "stylist_id": stylist.get("stylist_id"),
            "stylist_name": stylist.get("name"),
            "chair_number": stylist.get("chair_number"),
            "shift": shift,
            "start_time": f"{hours[0]:02d}:00",
            "end_time": f"{hours[1]:02d}:00",
            "break_minutes": random.choice([30, 45, 60]),
            "scheduled_appointments": random.randint(0, 10),
            "expected_revenue": round(random.uniform(0, 3500), 2),
            "currency": "SAR",
            "status": random.choice(["scheduled", "scheduled", "confirmed", "completed", "absent", "day_off"]),
            "notes": random.choice(["", "Available for walk-ins", "Back-to-back bookings", "Training in morning"]),
        }
