import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class NailSalonDataGenerator:
    """
    Robot Framework library for nail-salon test data: nail salons, nail
    technicians, services, customers, appointments, nail art designs, service
    records, memberships and product sales.

    Examples:
    | ${salon}= | Generate Nail Salon | city=Riyadh |
    | ${tech}= | Generate Nail Technician | salon=${salon} |
    | ${appointment}= | Generate Nail Salon Appointment | salon=${salon} | technician=${tech} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SERVICES = ["Classic Manicure", "Gel Manicure", "Acrylic Full Set", "Acrylic Fill", "Gel Overlay", "Dip Powder Manicure", "Classic Pedicure", "Spa Pedicure", "Gel Pedicure", "Nail Art (Per Nail)", "Nail Repair", "Nail Removal", "Paraffin Treatment", "Hand Spa", "French Manicure", "Chrome Nails", "Ombre Nails", "Cat Eye Gel", "Kids Manicure", "Bridal Nails"]
    NAIL_SHAPES = ["Square", "Squoval", "Round", "Oval", "Almond", "Stiletto", "Coffin", "Ballarina", "Lipstick", "Edge"]
    COLORS = ["Classic Red", "Nude", "French White", "Baby Pink", "Black", "Glitter Gold", "Chrome Silver", "Deep Blue", "Lavender", "Sage Green", "Coral", "Burgundy", "Mint", "Pearl White", "Milky White"]
    NAIL_ART_STYLES = ["Minimal Lines", "French Tips", "Floral", "Marble", "Ombre", "Chrome Powder", "Glitter Accent", "Animal Print", "Polka Dots", "Geometric", "Abstract Swirls", "3D Charms", "Cat Eye", "Aura Nails", "Rhinestone Accent", "Bridal Lace"]
    FINISH_TYPES = ["Glossy", "Matte", "Chrome", "Glitter", "Satin", "Jelly", "Cat Eye", "Pearl"]
    LENGTHS = ["Short", "Medium", "Long", "Extra Long"]
    APPOINTMENT_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "in_service", "completed", "completed", "completed", "cancelled", "no_show", "rescheduled"]
    MEMBERSHIP_TIERS = ["Basic", "Silver", "Gold", "VIP", "Bride", "Student", "Unlimited"]
    PAYMENT_METHODS = ["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    SALON_NAMES = ["Polished Nails", "Glossy Studio", "The Nail Bar", "Luxe Nails Lounge", "Tip & Toe", "Nail Artistry", "Blush Nail Spa", "Crystal Nails"]
    PRODUCTS = ["Cuticle Oil", "Nail Strengthener", "Top Coat", "Base Coat", "Nail Polish", "Nail File", "Buffer Block", "Hand Cream", "Nail Remover", "Cuticle Balm", "Ridge Filler", "Nail Glue"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(NailSalonDataGenerator.FIRST_NAMES)} {random.choice(NailSalonDataGenerator.LAST_NAMES)}"

    @keyword("Get Nail Salon Services")
    def get_nail_salon_services(self):
        """Returns supported nail salon services.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Nail Salon Services |
        """
        return list(self.SERVICES)

    @keyword("Get Nail Art Styles")
    def get_nail_art_styles(self):
        """Returns supported nail art design styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Nail Art Styles |
        """
        return list(self.NAIL_ART_STYLES)

    @keyword("Generate Nail Salon")
    def generate_nail_salon(self, name=None, city=None, status=None):
        """Generates a nail salon with stations, services, pricing, amenities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``salon_id``, ``salon_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``instagram_handle``, ``opened_year``, ``area_sqm``, ``manicure_stations``, ``pedicure_chairs``, ``private_rooms``, ``technicians_count``, ``services``, ``signature_service``, ``manicure_price_start``, ``pedicure_price_start``, ``gel_manicure_price``, ``acrylic_full_set_price``, ``acrylic_fill_price``, ``nail_art_price_per_nail``, ``average_ticket``, ``currency``, ``walk_ins_welcome``, ``online_booking``, ``booking_system``, ``sterilized_tools``, ``brand_products_used``, ``uv_lamps``, ``dust_collectors``, ``pedicure_jets_cleaned_daily``, ``nail_drills_count``, ``heppa_filter``, ``private_booking``, ``bridal_packages``, ``kids_services``, ``cafe``, ``wifi``, ``card_accepted``, ``wheelchair_accessible``, ``parking_spaces``, ``loyalty_program``, ``membership_available``, ``opening_hours``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nail Salon |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.SALON_NAMES)} {city}"
        stations = random.randint(3, 24)
        return {
            "salon_id": f"nsln_{secrets.token_hex(4)}",
            "salon_code": f"NS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@nailsalon.example.sa",
            "website": f"https://www.nails_{secrets.token_hex(2)}.example.sa",
            "instagram_handle": f"@nails_{city.lower()}_{random.randint(10, 99)}",
            "opened_year": random.randint(2010, 2024),
            "area_sqm": round(random.uniform(35, 350), 1),
            "manicure_stations": stations,
            "pedicure_chairs": random.randint(1, max(1, stations // 2)),
            "private_rooms": random.randint(0, 4),
            "technicians_count": random.randint(2, 25),
            "services": random.sample(self.SERVICES, k=random.randint(10, 16)),
            "signature_service": random.choice(self.SERVICES),
            "manicure_price_start": round(random.uniform(35, 90), 2),
            "pedicure_price_start": round(random.uniform(55, 140), 2),
            "gel_manicure_price": round(random.uniform(90, 180), 2),
            "acrylic_full_set_price": round(random.uniform(140, 320), 2),
            "acrylic_fill_price": round(random.uniform(90, 190), 2),
            "nail_art_price_per_nail": round(random.uniform(5, 25), 2),
            "average_ticket": round(random.uniform(70, 350), 2),
            "currency": "SAR",
            "walk_ins_welcome": random.choice([True, True, False]),
            "online_booking": random.choice([True, True, False]),
            "booking_system": random.choice(["Website", "WhatsApp", "Mobile App", "Phone", "Walk-in", "Instagram"]),
            "sterilized_tools": True,
            "brand_products_used": random.sample(["OPI", "Essie", "CND Shellac", "Gelish", "Kiara Sky", "Aprés", "The Gel Bottle", "Local Brand"], k=random.randint(2, 5)),
            "uv_lamps": stations,
            "dust_collectors": random.randint(1, stations),
            "pedicure_jets_cleaned_daily": True,
            "nail_drills_count": random.randint(1, max(1, stations // 2)),
            "heppa_filter": random.choice([False, False, True]),
            "private_booking": random.choice([False, True]),
            "bridal_packages": random.choice([True, True, False]),
            "kids_services": random.choice([False, True]),
            "cafe": random.choice([False, False, True]),
            "wifi": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([False, False, True]),
            "parking_spaces": random.randint(0, 80),
            "loyalty_program": random.choice([True, True, False]),
            "membership_available": random.choice([True, True, False]),
            "opening_hours": random.choice(["09:00-22:00", "10:00-23:00", "09:00-21:00", "11:00-23:00", "10:00-22:00"]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(10, 2500),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Known for nail art", "Walk-ins fast", "Luxury pedicure chairs", "Bridal specialist", "Clean and modern", "New gel colors"]),
        }

    @keyword("Generate Nail Technician")
    def generate_nail_technician(self, salon=None, name=None, specialty=None, status=None):
        """Generates a nail technician with specialties, certifications, schedule, rates and status.

        Arguments:
        - ``salon`` (default ``None``): Optional salon value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``name``, ``gender``, ``salon_id``, ``salon_name``, ``city``, ``phone``, ``email``, ``specialty``, ``specialties``, ``nail_art_styles``, ``experience_years``, ``certifications``, ``languages``, ``booth_number``, ``employment_type``, ``commission_percent``, ``booth_rent_monthly``, ``hourly_rate``, ``pedicure_certified``, ``acrylic_certified``, ``bridal_certified``, ``chipping_risk_percent``, ``repeat_client_percent``, ``clients_per_day``, ``clients_per_month``, ``clients_total``, ``average_service_minutes``, ``rating``, ``reviews_count``, ``instagram_followers``, ``work_days``, ``shift``, ``own_tools``, ``own_drill``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nail Technician |
        """
        salon = salon or self.generate_nail_salon()
        name = name or self._person()
        specialty = specialty or random.choice(self.SERVICES)
        if specialty not in self.SERVICES:
            specialty = "Gel Manicure"
        return {
            "technician_id": f"ntch_{secrets.token_hex(4)}",
            "technician_code": f"NT-{random.randint(100, 999)}",
            "name": name,
            "gender": random.choice(["female", "female", "female", "male"]),
            "salon_id": salon.get("salon_id"),
            "salon_name": salon.get("name"),
            "city": salon.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"tech_{secrets.token_hex(3)}@nailsalon.example.sa",
            "specialty": specialty,
            "specialties": list(dict.fromkeys([specialty] + random.sample(self.SERVICES, k=random.randint(2, 4)))),
            "nail_art_styles": random.sample(self.NAIL_ART_STYLES, k=random.randint(3, 8)),
            "experience_years": random.randint(1, 20),
            "certifications": random.sample(["Certified Nail Technician", "Gel Specialist", "Acrylic Specialist", "Nail Art Certificate", "Spa Pedicure Certificate", "Sanitation & Safety", "Bridal Nail Stylist"], k=random.randint(2, 5)),
            "languages": random.sample(["Arabic", "English", "Urdu", "Filipino", "Hindi"], k=random.randint(1, 2)),
            "booth_number": random.randint(1, int(salon.get("manicure_stations", 8) or 8)),
            "employment_type": random.choice(["Full-time", "Part-time", "Commission", "Booth Renter", "Freelance"]),
            "commission_percent": random.choice([30, 35, 40, 45, 50]),
            "booth_rent_monthly": round(random.uniform(0, 3500), 2) if random.choice([False, True]) else 0.0,
            "hourly_rate": round(random.uniform(50, 200), 2),
            "pedicure_certified": random.choice([True, True, False]),
            "acrylic_certified": random.choice([True, True, False]),
            "bridal_certified": random.choice([False, False, True]),
            "chipping_risk_percent": round(random.uniform(2, 12), 1),
            "repeat_client_percent": round(random.uniform(45, 92), 1),
            "clients_per_day": random.randint(3, 16),
            "clients_per_month": random.randint(40, 420),
            "clients_total": random.randint(50, 6000),
            "average_service_minutes": random.randint(30, 120),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 900),
            "instagram_followers": random.randint(100, 45000),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Full Day", "Split"]),
            "own_tools": random.choice([True, True, False]),
            "own_drill": random.choice([True, False]),
            "status": status or random.choice(["active", "active", "active", "active", "busy", "on_leave", "inactive"]),
            "notes": random.choice(["", "Excellent nail art", "Fast but precise", "Bridal specialist", "Popular with regulars", "New color techniques"]),
        }

    @keyword("Generate Nail Salon Customer")
    def generate_nail_salon_customer(self, name=None, city=None, status=None):
        """Generates a nail salon customer with preferences, nail profile, history, loyalty and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``preferred_service``, ``preferred_technician``, ``preferred_color``, ``preferred_shape``, ``preferred_length``, ``preferred_finish``, ``favorite_nail_art``, ``nail_condition``, ``allergies``, ``sensitive_cuticles``, ``prefers_short_nails``, ``gel_preference``, ``bites_nails``, ``last_visit_date``, ``visits_count``, ``total_spend``, ``average_ticket``, ``favorite_service``, ``favorite_product``, ``preferred_time``, ``preferred_contact``, ``loyalty_points``, ``has_membership``, ``membership_tier``, ``referral_source``, ``special_occasion``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Nail Salon Customer |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        return {
            "customer_id": f"ncus_{secrets.token_hex(4)}",
            "customer_number": f"NC-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["female", "female", "female", "male"]),
            "age": random.randint(16, 70),
            "date_of_birth": (date.today() - timedelta(days=random.randint(16 * 365, 70 * 365))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"customer_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "preferred_service": random.choice(self.SERVICES),
            "preferred_technician": self._person(),
            "preferred_color": random.choice(self.COLORS),
            "preferred_shape": random.choice(self.NAIL_SHAPES),
            "preferred_length": random.choice(self.LENGTHS),
            "preferred_finish": random.choice(self.FINISH_TYPES),
            "favorite_nail_art": random.choice(self.NAIL_ART_STYLES),
            "nail_condition": random.choice(["Healthy", "Healthy", "Brittle", "Peeling", "Weak", "Dry cuticles", "Damaged from acrylics"]),
            "allergies": random.choice(["None", "None", "None", "Acetone sensitivity", "Fragrance", "Adhesive sensitivity"]),
            "sensitive_cuticles": random.choice([False, False, False, True]),
            "prefers_short_nails": random.choice([False, True]),
            "gel_preference": random.choice(["Gel", "Acrylic", "Dip Powder", "Natural/Nail Polish"]),
            "bites_nails": random.choice([False, False, False, True]),
            "last_visit_date": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "visits_count": random.randint(1, 120),
            "total_spend": round(random.uniform(0, 25000), 2),
            "average_ticket": round(random.uniform(60, 300), 2),
            "favorite_service": random.choice(self.SERVICES),
            "favorite_product": random.choice(self.PRODUCTS),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Weekend"]),
            "preferred_contact": random.choice(["WhatsApp", "Phone", "SMS", "Instagram"]),
            "loyalty_points": random.randint(0, 3000),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Google", "TikTok", "Returning customer"]),
            "special_occasion": random.choice([None, None, "Wedding", "Eid", "Birthday", "Graduation", "Vacation"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "new", "vip", "inactive"]),
            "notes": random.choice(["", "Prefers almond shape", "Loves chrome finish", "Sensitive cuticles", "Always books with same tech", "No acrylics", "Bridal party regular"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
        }

    @keyword("Generate Nail Salon Appointment")
    def generate_nail_salon_appointment(self, salon=None, customer=None, technician=None, services_count=None, days_from_now=None, status=None):
        """Generates a nail salon appointment with services, schedule, technician, pricing, payment and status.

        Arguments:
        - ``salon`` (default ``None``): Optional salon value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``services_count`` (default ``None``): Optional number of services items; randomized when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``booking_reference``, ``salon_id``, ``salon_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``technician_id``, ``technician_name``, ``technician_specialty``, ``booth_number``, ``appointment_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``services``, ``lines``, ``nail_shape``, ``length``, ``color``, ``finish``, ``nail_art``, ``nail_art_nails_count``, ``remove_old_set``, ``soak_off``, ``cuticle_care``, ``para_bath``, ``bridal``, ``kids_service``, ``booking_channel``, ``walk_in``, ``inspiration_photo_shared``, ``technician_notes``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_paid``, ``wait_minutes``, ``checked_in``, ``tip_amount``, ``customer_rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Nail Salon Appointment |
        """
        salon = salon or self.generate_nail_salon()
        customer = customer or self.generate_nail_salon_customer(city=salon.get("city"))
        technician = technician or self.generate_nail_technician(salon)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-7, -1, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(9, 21)
        count = int(services_count) if services_count is not None else random.randint(1, 3)
        services = random.sample(self.SERVICES, k=min(count, len(self.SERVICES)))
        lines = []
        for service in services:
            if service == "Classic Manicure":
                price = round(random.uniform(35, 70), 2)
            elif service in ("Gel Manicure", "Dip Powder Manicure"):
                price = round(random.uniform(90, 180), 2)
            elif service in ("Acrylic Full Set",):
                price = round(random.uniform(160, 320), 2)
            elif service in ("Acrylic Fill", "Gel Overlay"):
                price = round(random.uniform(100, 190), 2)
            elif service in ("Classic Pedicure", "Spa Pedicure", "Gel Pedicure"):
                price = round(random.uniform(60, 190), 2)
            elif service == "Nail Art (Per Nail)":
                price = round(random.uniform(20, 100), 2)
            else:
                price = round(random.uniform(40, 250), 2)
            lines.append({"service": service, "price": price})
        subtotal = round(sum(l["price"] for l in lines), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        duration = sum(random.choice([30, 45, 60, 75, 90]) for _ in services)
        start_dt = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        return {
            "appointment_id": f"napp_{secrets.token_hex(5)}",
            "booking_reference": f"NA-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "salon_id": salon.get("salon_id"),
            "salon_name": salon.get("name"),
            "city": salon.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "technician_specialty": technician.get("specialty"),
            "booth_number": technician.get("booth_number"),
            "appointment_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start_dt.minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "services": services,
            "lines": lines,
            "nail_shape": random.choice(self.NAIL_SHAPES),
            "length": random.choice(self.LENGTHS),
            "color": random.choice(self.COLORS),
            "finish": random.choice(self.FINISH_TYPES),
            "nail_art": random.choice(self.NAIL_ART_STYLES) if random.choice([True, False]) else None,
            "nail_art_nails_count": random.randint(1, 10) if random.choice([False, True]) else 0,
            "remove_old_set": random.choice([False, False, True]),
            "soak_off": random.choice([False, False, True]),
            "cuticle_care": random.choice([True, True, False]),
            "para_bath": random.choice([False, False, True]),
            "bridal": random.choice([False, False, False, True]),
            "kids_service": customer.get("age", 30) < 12 if random.choice([False, True]) else False,
            "booking_channel": random.choice(["Website", "WhatsApp", "Mobile App", "Phone", "Walk-in", "Instagram"]),
            "walk_in": random.choice([False, False, True]),
            "inspiration_photo_shared": random.choice([True, True, False]),
            "technician_notes": random.choice(["", "Wants oval shape", "Soft nude with chrome", "French tips on ring finger", "Keep length short", "Bridal trial", "Remove previous gel"]),
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "NAILS10", "BRIDE15", "STUDENT20"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5]), 2),
            "wait_minutes": random.choice([0, 0, 0, 5, 10, 15, 20]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "tip_amount": round(random.uniform(0, 60), 2) if random.choice([False, False, True]) else 0.0,
            "customer_rating": random.randint(3, 5) if random.choice([True, False]) else None,
            "status": status or random.choice(self.APPOINTMENT_STATUSES),
            "notes": random.choice(["", "First visit", "Regular customer", "Prefers same tech", "Needs quick appointment", "Special event tomorrow"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Nail Art Design")
    def generate_nail_art_design(self, salon=None, technician=None, style=None, status=None):
        """Generates a nail art design reference with style, colors, finish, difficulty, pricing and status.

        Arguments:
        - ``salon`` (default ``None``): Optional salon value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``design_id``, ``design_code``, ``title``, ``style``, ``salon_id``, ``salon_name``, ``city``, ``created_by_technician_id``, ``created_by_technician_name``, ``difficulty``, ``base_colors``, ``accent_colors``, ``nail_shapes``, ``length``, ``finish``, ``number_of_accent_nails``, ``design_elements``, ``tools_required``, ``estimated_time_minutes``, ``price_addon``, ``currency``, ``photo_url``, ``before_photo_url``, ``likes_count``, ``saves_count``, ``bookings_count``, ``seasonal``, ``trending``, ``featured``, ``published``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nail Art Design |
        """
        salon = salon or self.generate_nail_salon()
        technician = technician or self.generate_nail_technician(salon)
        style = style or random.choice(self.NAIL_ART_STYLES)
        if style not in self.NAIL_ART_STYLES:
            style = "Minimal Lines"
        return {
            "design_id": f"ndes_{secrets.token_hex(4)}",
            "design_code": f"NAD-{random.randint(1000, 9999)}",
            "title": f"{style} {random.choice(['Minimal', 'Luxe', 'Bridal', 'Summer', 'Winter', 'Classic', 'Modern', 'Chrome'])} Set",
            "style": style,
            "salon_id": salon.get("salon_id"),
            "salon_name": salon.get("name"),
            "city": salon.get("city"),
            "created_by_technician_id": technician.get("technician_id"),
            "created_by_technician_name": technician.get("name"),
            "difficulty": random.choice(["easy", "easy", "medium", "medium", "hard"]),
            "base_colors": random.sample(self.COLORS, k=random.randint(1, 3)),
            "accent_colors": random.sample(self.COLORS, k=random.randint(0, 2)),
            "nail_shapes": random.sample(self.NAIL_SHAPES, k=random.randint(1, 3)),
            "length": random.choice(self.LENGTHS),
            "finish": random.choice(self.FINISH_TYPES),
            "number_of_accent_nails": random.randint(0, 5),
            "design_elements": random.sample(["Hand-painted lines", "Chrome powder", "Glitter dust", "3D charms", "Rhinestones", "Foil flakes", "Stamping", "Freehand floral", "Ombre fade", "Marble effect", "Cat eye", "French tips"], k=random.randint(2, 5)),
            "tools_required": random.sample(["Fine liner brush", "Dotting tool", "Nail drill", "Chrome applicator", "Stamp plate", "Tweezers", "Sponge", "UV lamp"], k=random.randint(2, 5)),
            "estimated_time_minutes": random.choice([45, 60, 75, 90, 120, 150]),
            "price_addon": round(random.uniform(15, 120), 2),
            "currency": "SAR",
            "photo_url": f"https://cdn.nailsalon.example.sa/designs/{secrets.token_hex(4)}.jpg",
            "before_photo_url": f"https://cdn.nailsalon.example.sa/designs/{secrets.token_hex(4)}-before.jpg",
            "likes_count": random.randint(0, 5000),
            "saves_count": random.randint(0, 800),
            "bookings_count": random.randint(0, 300),
            "seasonal": random.choice([None, "Summer", "Winter", "Ramadan", "Eid", "Bridal Season", "Holiday"]),
            "trending": random.choice([False, False, True]),
            "featured": random.choice([False, False, True]),
            "published": random.choice([True, True, True, False]),
            "status": status or random.choice(["active", "active", "active", "draft", "seasonal", "archived"]),
            "notes": random.choice(["", "Popular on Instagram", "Great for brides", "Beginner-friendly", "Requires chrome powder", "Customer favorite"]),
        }

    @keyword("Generate Nail Service Record")
    def generate_nail_service_record(self, appointment=None, technician=None, customer=None, status=None):
        """Generates a completed nail service record with technical details, products, aftercare, rating and status.

        Arguments:
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``service_id``, ``record_number``, ``appointment_id``, ``booking_reference``, ``salon_name``, ``city``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``service_date``, ``start_time``, ``duration_minutes``, ``services_performed``, ``nail_shape``, ``length``, ``color``, ``finish``, ``nail_art``, ``art_nails_count``, ``products_used``, ``brands_used``, ``removed_previous_set``, ``soak_off_minutes``, ``drill_used``, ``cuticle_work``, ``nails_condition_after``, ``chips_within_week``, ``lifting_within_week``, ``satisfaction_rating``, ``rebooked``, ``rebook_interval_weeks``, ``aftercare_notes``, ``before_photo_url``, ``after_photo_url``, ``photo_shared_with_permission``, ``tip_amount``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nail Service Record |
        """
        appointment = appointment or self.generate_nail_salon_appointment()
        customer = customer or {"customer_id": appointment.get("customer_id"), "name": appointment.get("customer_name")}
        technician = technician or {"technician_id": appointment.get("technician_id"), "name": appointment.get("technician_name")}
        return {
            "service_id": f"nsrv_{secrets.token_hex(5)}",
            "record_number": f"NSR-{random.randint(100000, 999999)}",
            "appointment_id": appointment.get("appointment_id"),
            "booking_reference": appointment.get("booking_reference"),
            "salon_name": appointment.get("salon_name"),
            "city": appointment.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "technician_id": technician.get("technician_id"),
            "technician_name": technician.get("name"),
            "service_date": appointment.get("appointment_date"),
            "start_time": appointment.get("start_time"),
            "duration_minutes": appointment.get("duration_minutes"),
            "services_performed": appointment.get("services", ["Classic Manicure"]),
            "nail_shape": appointment.get("nail_shape", random.choice(self.NAIL_SHAPES)),
            "length": appointment.get("length", random.choice(self.LENGTHS)),
            "color": appointment.get("color", random.choice(self.COLORS)),
            "finish": appointment.get("finish", random.choice(self.FINISH_TYPES)),
            "nail_art": appointment.get("nail_art"),
            "art_nails_count": appointment.get("nail_art_nails_count", 0),
            "products_used": random.sample(["OPI Base Coat", "CND Shellac Top Coat", "Gelish Foundation", "Kiara Sky Dip Powder", "Aprés Gel-X Tips", "Cuticle Oil", "Nail Prep", "Dehydrator", "Primer"], k=random.randint(2, 5)),
            "brands_used": random.sample(["OPI", "CND", "Gelish", "Kiara Sky", "Aprés", "Essie", "The Gel Bottle"], k=random.randint(1, 3)),
            "removed_previous_set": bool(appointment.get("remove_old_set", False)) or random.choice([False, True]),
            "soak_off_minutes": random.choice([0, 10, 15, 20, 30]),
            "drill_used": random.choice([True, True, False]),
            "cuticle_work": random.choice(["light", "standard", "detailed"]),
            "nails_condition_after": random.choice(["healthy", "healthy", "slightly dry", "sensitive", "damaged", "needs break"]),
            "chips_within_week": random.choice([False, False, False, True]),
            "lifting_within_week": random.choice([False, False, False, True]),
            "satisfaction_rating": random.choice([None, None, 4, 5, 5, 3]),
            "rebooked": random.choice([True, True, False]),
            "rebook_interval_weeks": random.choice([2, 3, 4, 6]),
            "aftercare_notes": random.choice(["", "Apply cuticle oil daily", "Avoid hot water for 24h", "Use gloves for cleaning", "Schedule fill in 3 weeks", "Keep nails dry for 2 hours"]),
            "before_photo_url": f"https://cdn.nailsalon.example.sa/services/{secrets.token_hex(3)}-before.jpg",
            "after_photo_url": f"https://cdn.nailsalon.example.sa/services/{secrets.token_hex(3)}-after.jpg",
            "photo_shared_with_permission": random.choice([True, True, False]),
            "tip_amount": float(appointment.get("tip_amount", 0) or 0),
            "currency": "SAR",
            "status": status or random.choice(["completed", "completed", "completed", "reviewed", "archived"]),
            "notes": random.choice(["", "Customer loved the result", "Matrix color change requested", "Nail repair needed on index finger", "Great nail art", "Rebooked for fill"]),
        }

    @keyword("Generate Nail Salon Membership")
    def generate_nail_salon_membership(self, salon=None, customer=None, tier=None, status=None):
        """Generates a nail salon membership with tier, price, benefits, usage, dates, payments and status.

        Arguments:
        - ``salon`` (default ``None``): Optional salon value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``salon_id``, ``salon_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``manicures_included``, ``manicures_used``, ``pedicures_included``, ``pedicures_used``, ``discount_percent``, ``free_nail_art``, ``priority_booking``, ``free_removal``, ``birthday_gift``, ``guest_passes``, ``payment_method``, ``payment_status``, ``loyalty_points``, ``total_saved``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Bride``, ``Student``, ``Unlimited``.

        Example:
        | ${result}= | Generate Nail Salon Membership |
        """
        salon = salon or self.generate_nail_salon()
        customer = customer or self.generate_nail_salon_customer(city=salon.get("city"))
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 199, "Silver": 349, "Gold": 599, "VIP": 999, "Bride": 1499, "Student": 149, "Unlimited": 899}
        price = round(float(price_map.get(tier, 349)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        manicures = {"Basic": 1, "Silver": 2, "Gold": 4, "VIP": 6, "Bride": 8, "Student": 1, "Unlimited": 999}.get(tier, 2)
        return {
            "membership_id": f"nms_{secrets.token_hex(5)}",
            "membership_number": f"NM-{random.randint(100000, 999999)}",
            "salon_id": salon.get("salon_id"),
            "salon_name": salon.get("name"),
            "city": salon.get("city"),
            "customer_id": customer.get("customer_id"),
            "customer_name": customer.get("name"),
            "customer_phone": customer.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "manicures_included": manicures,
            "manicures_used": random.randint(0, min(manicures if manicures < 999 else 8, 8)),
            "pedicures_included": {"Basic": 0, "Silver": 1, "Gold": 1, "VIP": 2, "Bride": 2, "Student": 0, "Unlimited": 2}.get(tier, 0),
            "pedicures_used": random.randint(0, 2),
            "discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 20, "Bride": 20, "Student": 10, "Unlimited": 15}.get(tier, 5),
            "free_nail_art": tier in ("Gold", "VIP", "Bride") or random.choice([False, True]),
            "priority_booking": tier in ("Gold", "VIP", "Bride", "Unlimited"),
            "free_removal": random.choice([False, True]),
            "birthday_gift": random.choice([True, True, False]),
            "guest_passes": random.randint(0, 3),
            "payment_method": random.choice(self.PAYMENT_METHODS),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "loyalty_points": random.randint(0, 3000),
            "total_saved": round(random.uniform(0, 1200), 2),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Regular gel manicure", "Bride-to-be", "Student discount", "VIP member", "Loves free nail art", "Uses monthly pedicure"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Nail Product Sale")
    def generate_nail_product_sale(self, salon=None, customer=None, items_count=None, status=None):
        """Generates a nail product sale with items, totals, discount, VAT, payment and status.

        Arguments:
        - ``salon`` (default ``None``): Optional salon value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sale_id``, ``sale_number``, ``salon_id``, ``salon_name``, ``city``, ``customer_id``, ``customer_name``, ``customer_phone``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``sold_by_technician``, ``sold_with_service``, ``loyalty_points_earned``, ``recommended_product``, ``promotion``, ``returned``, ``return_reason``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Nail Product Sale |
        """
        salon = salon or self.generate_nail_salon()
        customer = customer or self.generate_nail_salon_customer(city=salon.get("city"))
        count = int(items_count) if items_count is not None else random.randint(1, 4)
        items = []
        for _ in range(count):
            product = random.choice(self.PRODUCTS)
            qty = random.randint(1, 3)
            price = round(random.uniform(15, 120), 2)
            items.append({"product": product, "quantity": qty, "unit_price": price, "line_total": round(qty * price, 2)})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        return {
            "sale_id": f"nps_{secrets.token_hex(5)}",
            "sale_number": f"NPS-{date.today().strftime('%y%m%d')}-{random.randint(100, 999)}",
            "salon_id": salon.get("salon_id"),
            "salon_name": salon.get("name"),
            "city": salon.get("city"),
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
            "sold_by_technician": self._person(),
            "sold_with_service": random.choice([True, True, False]),
            "loyalty_points_earned": int(total / 5),
            "recommended_product": random.choice(self.PRODUCTS),
            "promotion": random.choice([None, None, None, "BUY2GET1", "NAILCARE10", "VIP15"]),
            "returned": random.choice([False, False, False, True]),
            "return_reason": random.choice([None, None, None, "Unopened return", "Wrong color", "Allergic reaction"]),
            "status": status or random.choice(["completed", "completed", "completed", "completed", "refunded", "cancelled", "pending"]),
            "notes": random.choice(["", "Customer loved sample", "Take-home cuticle oil", "Gift purchase", "Tech recommended"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
        }
