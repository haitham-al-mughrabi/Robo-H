import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BarbershopDataGenerator:
    """
    Robot Framework library for barbershop test data: shops, barbers, chairs,
    customers, appointments, haircut records, memberships and product sales.

    Examples:
    | ${shop}= | Generate Barbershop | city=Riyadh |
    | ${barber}= | Generate Barber | shop=${shop} |
    | ${appointment}= | Generate Barber Appointment | customer=${customer} | barber=${barber} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICES = ["Classic Haircut", "Skin Fade", "Beard Trim", "Beard Shape Up", "Hot Towel Shave", "Kids Haircut", "Hair Wash & Style", "Head Shave", "Line Up", "Hair Coloring", "Keratin Treatment", "Facial", "Ear Waxing", "Full Grooming Package"]
    HAIR_STYLES = ["Crew Cut", "Buzz Cut", "Side Part", "Pompadour", "Quiff", "Mohawk", "Undercut", "French Crop", "Fade", "Taper", "Slick Back", "Curly Top", "Shaved", "Textured Crop"]
    HAIR_TYPES = ["Straight", "Wavy", "Curly", "Coily", "Thin", "Thick", "Balding", "Grey"]
    SKIN_TYPES = ["Normal", "Dry", "Oily", "Sensitive", "Acne-prone"]
    CHAIR_TYPES = ["Standard Barber Chair", "Premium Leather Chair", "Kids Chair", "VIP Chair", "Reclining Shave Chair"]
    MEMBERSHIP_TIERS = ["Basic", "Premium", "VIP", "Student", "Family", "Unlimited Cuts", "Beard Club"]
    APPOINTMENT_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "in_service", "completed", "completed", "completed", "cancelled", "no_show", "rescheduled"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SHOP_NAMES = ["Sharp & Co.", "The Gentleman's Cut", "Riyadh Barber Lounge", "Fade Masters", "Classic Cuts", "Urban Barber", "Kingsman Barbershop", "Fresh Look Barbers"]
    PRODUCTS = ["Matte Hair Clay", "Pomade", "Beard Oil", "Beard Balm", "Shampoo", "Conditioner", "Hair Tonic", "Styling Wax", "Sea Salt Spray", "Shaving Cream", "Aftershave", "Beard Comb", "Trimmer", "Face Wash"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BarbershopDataGenerator.FIRST_NAMES)} {random.choice(BarbershopDataGenerator.LAST_NAMES)}"

    @keyword("Get Barbershop Services")
    def get_barbershop_services(self):
        """Returns supported barbershop services.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Barbershop Services |
        """
        return list(self.SERVICES)

    @keyword("Get Haircut Styles")
    def get_haircut_styles(self):
        """Returns supported haircut styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Haircut Styles |
        """
        return list(self.HAIR_STYLES)

    @keyword("Generate Barbershop")
    def generate_barbershop(self, name=None, city=None, status=None):
        """Generates a barbershop with chairs, barbers, services, prices, amenities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shop_id``, ``shop_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``opened_year``, ``shop_area_sqm``, ``chairs_count``, ``barbers_count``, ``services``, ``haircut_price``, ``beard_trim_price``, ``kids_haircut_price``, ``facial_price``, ``hair_color_price``, ``average_ticket``, ``currency``, ``walk_ins_welcome``, ``online_booking``, ``booking_system``, ``loyalty_program``, ``membership_available``, ``waiting_time_minutes``, ``ladies_section``, ``kids_chair``, ``private_booth``, ``tv_area``, ``coffee_tea``, ``product_shelf``, ``card_accepted``, ``wheelchair_accessible``, ``parking_spaces``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Barbershop |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SHOP_NAMES)} {city}"
        chairs = random.randint(2, 14)
        return {
            "shop_id": f"bshp_{secrets.token_hex(4)}",
            "shop_code": f"BS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@barbershop.example.sa",
            "opened_year": random.randint(2008, 2024),
            "shop_area_sqm": round(random.uniform(25, 300), 1),
            "chairs_count": chairs,
            "barbers_count": random.randint(1, max(2, chairs)),
            "services": random.sample(self.SERVICES, k=random.randint(5, 10)),
            "haircut_price": round(random.uniform(35, 120), 2),
            "beard_trim_price": round(random.uniform(25, 80), 2),
            "kids_haircut_price": round(random.uniform(25, 70), 2),
            "facial_price": round(random.uniform(80, 250), 2),
            "hair_color_price": round(random.uniform(100, 400), 2),
            "average_ticket": round(random.uniform(55, 220), 2),
            "currency": "SAR",
            "walk_ins_welcome": random.choice([True, True, False]),
            "online_booking": random.choice([True, True, False]),
            "booking_system": random.choice(["Website", "WhatsApp", "Mobile App", "Phone", "Walk-in", "Instagram"]),
            "loyalty_program": random.choice([True, True, False]),
            "membership_available": random.choice([True, True, False]),
            "waiting_time_minutes": random.choice([0, 5, 10, 15, 20, 30, 45]),
            "ladies_section": random.choice([False, False, False, True]),
            "kids_chair": random.choice([True, True, False]),
            "private_booth": random.choice([False, False, True]),
            "tv_area": random.choice([True, True, False]),
            "coffee_tea": random.choice([True, True, False]),
            "product_shelf": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "parking_spaces": random.randint(0, 60),
            "opening_hours": random.choice(["09:00-23:00", "10:00-00:00", "09:00-22:00", "11:00-01:00", "24/7"]),
            "staff_count": random.randint(2, 25),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 3000),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Known for skin fades", "Popular after work", "Walk-ins usually available", "New barbers joining", "Luxury shave experience"]),
        }

    @keyword("Generate Barber")
    def generate_barber(self, shop=None, name=None, specialty=None, status=None):
        """Generates a barber with specialties, certifications, chair, schedule, rates and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``barber_id``, ``barber_code``, ``name``, ``gender``, ``shop_id``, ``shop_name``, ``city``, ``phone``, ``email``, ``specialty``, ``specialties``, ``experience_years``, ``certifications``, ``languages``, ``chair_number``, ``chair_type``, ``skills``, ``hourly_rate``, ``commission_percent``, ``service_rental_percent``, ``appointments_per_day``, ``clients_per_month``, ``clients_served_total``, ``walk_in_ratio_percent``, ``repeat_client_percent``, ``work_days``, ``shift``, ``loyalty_following``, ``rating``, ``reviews_count``, ``instagram_handle``, ``own_tools``, ``ownership``, ``availability``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Barber |
        """
        shop = shop or self.generate_barbershop()
        name = name or self._person()
        specialty = specialty or random.choice(self.SERVICES)
        if specialty not in self.SERVICES:
            specialty = "Skin Fade"
        return {
            "barber_id": f"bbr_{secrets.token_hex(4)}",
            "barber_code": f"BRB-{random.randint(100, 999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"barber_{secrets.token_hex(3)}@barbershop.example.sa",
            "specialty": specialty,
            "specialties": list(dict.fromkeys([specialty] + random.sample(self.SERVICES, k=random.randint(1, 3)))),
            "experience_years": random.randint(1, 25),
            "certifications": random.sample(["Licensed Barber", "Master Barber", "Beard Specialist", "Color Specialist", "First Aid & CPR", "Hygiene Certificate", "Fade Specialist"], k=random.randint(1, 4)),
            "languages": random.sample(["Arabic", "English", "Urdu", "Egyptian Arabic", "Tagalog"], k=random.randint(1, 2)),
            "chair_number": random.randint(1, max(1, int(shop.get("chairs_count", 6)))),
            "chair_type": random.choice(self.CHAIR_TYPES),
            "skills": random.sample(["Fade", "Beard Trim", "Razor Shave", "Hair Color", "Curl Cutting", "Kids Haircut", "Line Up", "Scissors Cut", "Hot Towel Shave", "Hair Wash"], k=random.randint(3, 6)),
            "hourly_rate": round(random.uniform(60, 250), 2),
            "commission_percent": random.choice([35, 40, 45, 50, 55]),
            "service_rental_percent": random.choice([0, 0, 20, 30, 40]),
            "appointments_per_day": random.randint(4, 20),
            "clients_per_month": random.randint(30, 500),
            "clients_served_total": random.randint(50, 8000),
            "walk_in_ratio_percent": round(random.uniform(10, 60), 1),
            "repeat_client_percent": round(random.uniform(40, 90), 1),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Full Day", "Split"]),
            "loyalty_following": random.randint(0, 1500),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 900),
            "instagram_handle": f"@{name.split()[0].lower()}cuts{random.randint(1, 99)}",
            "own_tools": random.choice([True, True, False]),
            "ownership": random.choice(["Employee", "Chair Renter", "Partner", "Owner"]),
            "availability": random.choice(["available", "available", "busy", "on_leave", "training", "inactive"]),
            "status": status or random.choice(["active", "active", "active", "active", "on_leave", "inactive"]),
            "notes": random.choice(["", "Top fade specialist", "Great with curls", "Requested by many", "Fast service", "Trains apprentices"]),
        }

    @keyword("Generate Barbershop Chair")
    def generate_barbershop_chair(self, shop=None, chair_type=None, status=None):
        """Generates a barbershop chair/station with equipment, occupancy, schedule, revenue and status.

        Arguments:
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``chair_type`` (default ``None``): Optional chair type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``chair_id``, ``chair_code``, ``chair_number``, ``chair_type``, ``shop_id``, ``shop_name``, ``city``, ``location_zone``, ``assigned_barber_id``, ``assigned_barber_name``, ``lease_start_date``, ``lease_type``, ``lease_monthly_amount``, ``station_status``, ``mirror``, ``lighting``, ``power_outlets``, ``tools``, ``sterilizer``, ``tool_sanitizer_uv``, ``average_services_day``, ``revenue_month``, ``currency``, ``booking_slots_per_day``, ``slot_length_minutes``, ``maintenance_required``, ``maintenance_notes``, ``last_cleaned_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Barbershop Chair |
        """
        shop = shop or self.generate_barbershop()
        chair_type = chair_type or random.choice(self.CHAIR_TYPES)
        if chair_type not in self.CHAIR_TYPES:
            chair_type = "Standard Barber Chair"
        chair_no = random.randint(1, int(shop.get("chairs_count", 6)))
        assigned = random.choice([True, True, False])
        return {
            "chair_id": f"bch_{secrets.token_hex(4)}",
            "chair_code": f"CH-{chair_no:02d}",
            "chair_number": chair_no,
            "chair_type": chair_type,
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "location_zone": random.choice(["Main Floor", "Window Side", "Back Corner", "VIP Room", "Kids Zone", "Private Booth"]),
            "assigned_barber_id": f"bbr_{secrets.token_hex(3)}" if assigned else None,
            "assigned_barber_name": self._person() if assigned else None,
            "lease_start_date": (date.today() - timedelta(days=random.randint(10, 500))).isoformat() if assigned else None,
            "lease_type": random.choice(["Employee", "Chair Rental", "Commission", "Owner"]) if assigned else None,
            "lease_monthly_amount": round(random.uniform(0, 4500), 2) if assigned else 0.0,
            "station_status": random.choice(["occupied", "occupied", "vacant", "vacant", "reserved", "maintenance"]),
            "mirror": True,
            "lighting": random.choice(["LED", "Warm", "Adjustable", "Ring Light"]),
            "power_outlets": random.randint(2, 6),
            "tools": random.sample(["Clippers", "Trimmer", "Foil shaver", "Straight razor", "Scissors", "Comb set", "Blow dryer", "Hair steamer", "Neck duster brush", "Spray bottle"], k=random.randint(4, 8)),
            "sterilizer": random.choice([True, True, False]),
            "tool_sanitizer_uv": random.choice([True, False]),
            "average_services_day": random.randint(3, 18),
            "revenue_month": round(random.uniform(2000, 45000), 2),
            "currency": "SAR",
            "booking_slots_per_day": random.randint(8, 20),
            "slot_length_minutes": random.choice([20, 30, 45, 60]),
            "maintenance_required": random.choice([False, False, False, True]),
            "maintenance_notes": random.choice([None, None, None, "Hydraulic pump weak", "Leather tear", "Footrest loose", "Light flickering"]),
            "last_cleaned_at": self._iso(self._now() - timedelta(hours=random.randint(0, 8))),
            "status": status or random.choice(["available", "occupied", "reserved", "out_of_service", "maintenance"]),
            "notes": random.choice(["", "Premium chair", "Near window", "Good for beard work", "Kids chair", "Barber requested this chair"]),
        }

    @keyword("Generate Barbershop Customer")
    def generate_barbershop_customer(self, name=None, city=None, status=None):
        """Generates a barbershop customer with preferences, hair profile, history, loyalty and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``preferred_style``, ``preferred_barber``, ``hair_type``, ``hair_color``, ``beard_style``, ``skin_type``, ``sensitive_skin``, ``preferred_fade``, ``haircut_frequency_days``, ``last_visit_date``, ``visits_count``, ``favorite_service``, ``favorite_product``, ``prefers_same_barber``, ``preferred_time``, ``preferred_contact``, ``loyalty_points``, ``has_membership``, ``membership_tier``, ``referral_source``, ``allergies``, ``total_spend``, ``currency``, ``created_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Barbershop Customer |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        age = random.randint(6, 78)
        return {
            "customer_id": f"bcus_{secrets.token_hex(4)}",
            "customer_number": f"BC-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "male", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 364))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"customer_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "preferred_style": random.choice(self.HAIR_STYLES),
            "preferred_barber": self._person(),
            "hair_type": random.choice(self.HAIR_TYPES),
            "hair_color": random.choice(["Black", "Dark Brown", "Brown", "Blonde", "Grey", "Red", "Auburn"]),
            "beard_style": random.choice(["Clean shaven", "Stubble", "Short beard", "Full beard", "Goatee", "Long beard", "Handlebar mustache"]),
            "skin_type": random.choice(self.SKIN_TYPES),
            "sensitive_skin": random.choice([False, False, False, True]),
            "preferred_fade": random.choice(["Low Fade", "Mid Fade", "High Fade", "Skin Fade", "Bald Fade", "Taper Fade", "None"]),
            "haircut_frequency_days": random.choice([14, 21, 30, 45]),
            "last_visit_date": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "visits_count": random.randint(1, 120),
            "favorite_service": random.choice(self.SERVICES),
            "favorite_product": random.choice(self.PRODUCTS),
            "prefers_same_barber": random.choice([True, True, False]),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Weekend"]),
            "preferred_contact": random.choice(["WhatsApp", "Phone", "SMS"]),
            "loyalty_points": random.randint(0, 2000),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Google", "Family", "Barber referral"]),
            "allergies": random.choice(["None", "None", "Nickel", "Fragrance", "Strong alcohol"]),
            "total_spend": round(random.uniform(0, 20000), 2),
            "currency": "SAR",
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
            "status": status or random.choice(["active", "active", "active", "new", "vip", "inactive"]),
            "notes": random.choice(["", "Prefers skin fade", "No beard trim", "Brings child too", "Likes quiet service", "Always evening slots"]),
        }

    @keyword("Generate Barber Appointment")
    def generate_barber_appointment(self, customer=None, barber=None, shop=None, days_from_now=None, status=None):
        """Generates a barber appointment with schedule, chair, services, price, payment and status.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``barber`` (default ``None``): Optional barber value; the default or a generated value is used when omitted.
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``booking_reference``, ``shop_id``, ``shop_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``barber_id``, ``barber_name``, ``barber_specialty``, ``chair_number``, ``appointment_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``services``, ``lines``, ``beard_included``, ``hair_wash_included``, ``haircut_style``, ``fade_type``, ``barber_notes``, ``booking_channel``, ``walk_in``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``wait_minutes``, ``customer_rating``, ``tip_amount``, ``checked_in``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Barber Appointment |
        """
        customer = customer or self.generate_barbershop_customer()
        shop = shop or self.generate_barbershop(city=customer.get("city"))
        barber = barber or self.generate_barber(shop)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, -2, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21])
        services = random.sample(self.SERVICES, k=random.randint(1, 3))
        base = round(float(shop.get("haircut_price", 60)) * random.uniform(0.9, 1.3), 2)
        addons_total = 0.0
        lines = []
        for service in services:
            price = base if service in ("Classic Haircut", "Skin Fade", "Kids Haircut", "Line Up") else round(random.uniform(35, 220), 2)
            lines.append({"service": service, "price": price})
            addons_total += price
        subtotal = round(addons_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        duration = random.choice([20, 30, 40, 45, 60, 75, 90])
        start_dt = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30]), tzinfo=timezone.utc)
        barber_name = barber.get("name") if isinstance(barber, dict) else str(barber)
        return {
            "appointment_id": f"bapp_{secrets.token_hex(5)}",
            "booking_reference": f"BK-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "barber_id": barber.get("barber_id") if isinstance(barber, dict) else None,
            "barber_name": barber_name,
            "barber_specialty": barber.get("specialty") if isinstance(barber, dict) else None,
            "chair_number": barber.get("chair_number", random.randint(1, 8)) if isinstance(barber, dict) else random.randint(1, 8),
            "appointment_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start_dt.minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "services": services,
            "lines": lines,
            "beard_included": any("Beard" in s for s in services),
            "hair_wash_included": random.choice([True, False]),
            "haircut_style": customer.get("preferred_style", random.choice(self.HAIR_STYLES)),
            "fade_type": random.choice(["Low Fade", "Mid Fade", "High Fade", "Skin Fade", "Bald Fade", "Taper Fade", "None"]),
            "barber_notes": random.choice(["", "Fade to skin on sides", "Keep length on top", "Trim beard short", "No razor on neck", "Kids haircut"]),
            "booking_channel": random.choice(["Walk-in", "Phone", "Website", "WhatsApp", "Instagram", "Mobile App"]),
            "walk_in": random.choice([False, False, True]),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "refunded"]),
            "wait_minutes": random.choice([0, 0, 0, 5, 10, 15, 25]),
            "customer_rating": random.randint(3, 5) if random.choice([True, False]) else None,
            "tip_amount": round(random.uniform(0, 40), 2) if random.choice([False, False, True]) else 0.0,
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "status": status or random.choice(self.APPOINTMENT_STATUSES),
            "notes": random.choice(["", "First visit", "Regular customer", "Prefers same barber", "Bring child too", "Needs quick service"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Haircut Record")
    def generate_haircut_record(self, appointment=None, customer=None, barber=None, status=None):
        """Generates a completed haircut record with style, techniques, products, satisfaction and status.

        Arguments:
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``barber`` (default ``None``): Optional barber value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``haircut_id``, ``record_number``, ``appointment_id``, ``booking_reference``, ``customer_id``, ``customer_name``, ``barber_id``, ``barber_name``, ``shop_name``, ``haircut_date``, ``start_time``, ``duration_minutes``, ``style_delivered``, ``fade_type``, ``top_length_mm``, ``sides_length_mm``, ``beard_trimmed``, ``beard_length_mm``, ``razor_line_used``, ``hot_towel_used``, ``wash_included``, ``massage_minutes``, ``products_used``, ``tools_used``, ``client_hair_type``, ``client_satisfaction``, ``requested_same_barber_next``, ``rebooked``, ``rebook_interval_days``, ``tips_amount``, ``before_photo_url``, ``after_photo_url``, ``hair_advice``, ``recommended_service``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Haircut Record |
        """
        appointment = appointment or self.generate_barber_appointment()
        customer = customer or {"customer_id": appointment.get("customer_id"), "name": appointment.get("customer_name"), "preferred_style": appointment.get("haircut_style")}
        barber = barber or {"barber_id": appointment.get("barber_id"), "name": appointment.get("barber_name"), "specialty": appointment.get("barber_specialty")}
        return {
            "haircut_id": f"bhcut_{secrets.token_hex(5)}",
            "record_number": f"HC-{random.randint(100000, 999999)}",
            "appointment_id": appointment.get("appointment_id"),
            "booking_reference": appointment.get("booking_reference"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "barber_id": barber.get("barber_id"),
            "barber_name": barber.get("name"),
            "shop_name": appointment.get("shop_name"),
            "haircut_date": appointment.get("appointment_date"),
            "start_time": appointment.get("start_time"),
            "duration_minutes": appointment.get("duration_minutes"),
            "style_delivered": appointment.get("haircut_style") or random.choice(self.HAIR_STYLES),
            "fade_type": appointment.get("fade_type"),
            "top_length_mm": random.choice([6, 10, 15, 20, 25, 40, 60]),
            "sides_length_mm": random.choice([0, 0.5, 1, 3, 6, 9]),
            "beard_trimmed": bool(appointment.get("beard_included")) or random.choice([False, True]),
            "beard_length_mm": random.choice([3, 5, 8, 12, 20]) if random.choice([False, True]) else None,
            "razor_line_used": random.choice([True, True, False]),
            "hot_towel_used": random.choice([False, False, True]),
            "wash_included": bool(appointment.get("hair_wash_included")) or random.choice([False, True]),
            "massage_minutes": random.choice([0, 0, 5, 10]),
            "products_used": random.sample(self.PRODUCTS, k=random.randint(1, 3)),
            "tools_used": random.sample(["Clippers", "Trimmer", "Foil shaver", "Scissors", "Thinning shears", "Straight razor", "Blow dryer", "Comb", "Brush"], k=random.randint(3, 6)),
            "client_hair_type": random.choice(self.HAIR_TYPES),
            "client_satisfaction": random.choice([None, None, 4, 5, 5, 3]),
            "requested_same_barber_next": random.choice([True, True, False]),
            "rebooked": random.choice([True, True, False]),
            "rebook_interval_days": random.choice([14, 21, 30]),
            "tips_amount": float(appointment.get("tip_amount", 0) or 0),
            "before_photo_url": f"https://cdn.barbershop.example.sa/haircuts/{secrets.token_hex(3)}-before.jpg",
            "after_photo_url": f"https://cdn.barbershop.example.sa/haircuts/{secrets.token_hex(3)}-after.jpg",
            "hair_advice": random.choice(["", "Use matte clay daily", "Apply pomade to damp hair", "Trim every 3 weeks", "Use beard oil nightly", "Avoid washing daily"]),
            "recommended_service": random.choice(self.SERVICES),
            "status": status or random.choice(["completed", "completed", "completed", "reviewed", "archived"]),
            "notes": random.choice(["", "Very happy with result", "Asked for lighter top", "Will come back in 2 weeks", "Photo taken for portfolio"]),
        }

    @keyword("Generate Barbershop Membership")
    def generate_barbershop_membership(self, customer=None, shop=None, tier=None, status=None):
        """Generates a barber-shop membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``customer_id``, ``customer_name``, ``customer_phone``, ``shop_id``, ``shop_name``, ``city``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``cuts_included``, ``cuts_used``, ``cuts_remaining``, ``beard_trims_included``, ``discount_percent``, ``priority_booking``, ``free_product``, ``guest_pass``, ``free_hair_wash``, ``birthday_discount``, ``payment_method``, ``payment_status``, ``loyalty_points``, ``total_saved``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Premium``, ``VIP``, ``Student``, ``Family``, ``Unlimited Cuts``, ``Beard Club``.

        Example:
        | ${result}= | Generate Barbershop Membership |
        """
        customer = customer or self.generate_barbershop_customer()
        shop = shop or self.generate_barbershop(city=customer.get("city"))
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 199, "Premium": 349, "VIP": 599, "Student": 149, "Family": 499, "Unlimited Cuts": 699, "Beard Club": 299}
        price = round(float(price_map.get(tier, 349)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 365]))
        cuts_included = {"Basic": 2, "Premium": 4, "VIP": 8, "Student": 2, "Family": 8, "Unlimited Cuts": 999, "Beard Club": 4}.get(tier, 2)
        return {
            "membership_id": f"bms_{secrets.token_hex(5)}",
            "membership_number": f"BM-{random.randint(100000, 999999)}",
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "cuts_included": cuts_included,
            "cuts_used": random.randint(0, min(cuts_included if cuts_included < 999 else 10, 10)),
            "cuts_remaining": random.randint(0, min(cuts_included if cuts_included < 999 else 10, 10)),
            "beard_trims_included": tier in ("Premium", "VIP", "Beard Club") or random.choice([False, True]),
            "discount_percent": {"Basic": 5, "Premium": 10, "VIP": 15, "Student": 10, "Family": 12, "Unlimited Cuts": 20, "Beard Club": 10}.get(tier, 5),
            "priority_booking": tier in ("Premium", "VIP", "Unlimited Cuts"),
            "free_product": tier in ("VIP", "Unlimited Cuts"),
            "guest_pass": tier in ("Family", "VIP"),
            "free_hair_wash": random.choice([True, True, False]),
            "birthday_discount": random.choice([True, True, False]),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "loyalty_points": random.randint(0, 2000),
            "total_saved": round(random.uniform(0, 600), 2),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Loves VIP chair", "Monthly regular", "Student discount", "Family plan", "Uses beard club weekly"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Barber Product Sale")
    def generate_barber_product_sale(self, customer=None, shop=None, items_count=None, status=None):
        """Generates a barbershop retail product sale with items, totals, payment and status.

        Arguments:
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``shop`` (default ``None``): Optional shop value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sale_id``, ``sale_number``, ``shop_id``, ``shop_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``sold_by_barber``, ``sold_with_haircut``, ``loyalty_points_earned``, ``product_recommendation``, ``promotion``, ``returned``, ``return_reason``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Barber Product Sale |
        """
        customer = customer or self.generate_barbershop_customer()
        shop = shop or self.generate_barbershop(city=customer.get("city"))
        count = int(items_count) if items_count is not None else random.randint(1, 4)
        items = []
        for _ in range(count):
            product = random.choice(self.PRODUCTS)
            qty = random.randint(1, 3)
            price = round(random.uniform(25, 180), 2)
            items.append({"product": product, "quantity": qty, "unit_price": price, "line_total": round(qty * price, 2)})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        return {
            "sale_id": f"bps_{secrets.token_hex(5)}",
            "sale_number": f"PDS-{date.today().strftime('%y%m%d')}-{random.randint(100, 999)}",
            "shop_id": shop.get("shop_id"),
            "shop_name": shop.get("name"),
            "city": shop.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "items": items,
            "items_count": sum(i["quantity"] for i in items),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "sold_by_barber": self._person(),
            "sold_with_haircut": random.choice([True, True, False]),
            "loyalty_points_earned": int(total / 5),
            "product_recommendation": random.choice(self.PRODUCTS),
            "promotion": random.choice([None, None, None, "BUY2GET1", "VIP10", "BEARD15"]),
            "returned": random.choice([False, False, False, True]),
            "return_reason": random.choice([None, None, None, "Opened product", "Wrong product", "Allergic reaction"]),
            "status": status or random.choice(["completed", "completed", "completed", "completed", "refunded", "cancelled", "pending"]),
            "notes": random.choice(["", "Customer loved product", "Bought as gift", "Barber recommended", "Restock soon"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
        }
