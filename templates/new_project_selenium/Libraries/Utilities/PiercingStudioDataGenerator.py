import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PiercingStudioDataGenerator:
    """
    Robot Framework library for piercing-studio test data: studios, piercers,
    clients, appointments, jewelry items, aftercare plans, memberships and
    jewelry sales.

    Examples:
    | ${studio}= | Generate Piercing Studio | city=Riyadh |
    | ${piercer}= | Generate Piercer | studio=${studio} |
    | ${appointment}= | Generate Piercing Appointment | studio=${studio} | piercer=${piercer} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PIERCING_TYPES = ["Earlobe", "Upper Lobe", "Tragus", "Helix", "Forward Helix", "Rook", "Daith", "Conch", "Industrial", "Nostril", "Septum", "Eyebrow", "Lip", "Medusa", "Navel", "Nipple", "Bridge", "Smiley", "Tongue", "Dermal Anchor", "Surface Piercing", "Ear Stack", "Snug", "Anti-Tragus"]
    BODY_LOCATIONS = ["Left Ear", "Right Ear", "Both Ears", "Nose", "Eyebrow", "Lip", "Tongue", "Navel", "Chest", "Back", "Wrist", "Neck", "Collarbone"]
    JEWELRY_MATERIALS = ["Implant-Grade Titanium", "14K Gold", "18K Gold", "Surgical Steel", "Niobium", "Bioflex", "Glass", "Sterling Silver", "Platinum", "ASTM F136 Titanium"]
    JEWELRY_TYPES = ["Labret Stud", "Flat Back Stud", "Circular Barbell", "Horseshoe", "Captive Bead Ring", "Seamless Ring", "Curved Barbell", "Straight Barbell", "Threadless End", "Bead Ring", "Nose Screw", "L-Bar", "Septum Clicker", "Dermal Top"]
    GAUGE_SIZES = ["18G", "16G", "14G", "12G", "10G", "8G", "20G", "22G"]
    STUDIO_NAMES = ["Iron Lotus Piercing", "Urban Pin Studio", "The Piercing Room", "Silver Needle Studio", "Adorn Piercing Co.", "Golden Needle", "Rebel Ink & Piercing", "Luxe Piercing Bar"]
    APPOINTMENT_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "in_service", "completed", "completed", "completed", "cancelled", "no_show", "rescheduled"]
    MEMBERSHIP_TIERS = ["Basic", "Silver", "Gold", "VIP", "Student", "Piercing Pack", "Jewelry Club"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    JEWELRY_NAMES = ["Titanium Flat Back", "Gold Trinity End", "Opal Cabochon", "Crystal Cluster", "Moonstone Stud", "Black Onyx Bead", "Rose Gold Hoop", "Emerald Cut End", "Swarovski Sparkle", "Minimal Ball Stud", "Celestial Trio", "Floral Fan"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PiercingStudioDataGenerator.FIRST_NAMES)} {random.choice(PiercingStudioDataGenerator.LAST_NAMES)}"

    @keyword("Get Piercing Types")
    def get_piercing_types(self):
        """Returns supported piercing types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Piercing Types |
        """
        return list(self.PIERCING_TYPES)

    @keyword("Get Piercing Jewelry Materials")
    def get_piercing_jewelry_materials(self):
        """Returns supported piercing jewelry materials.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Piercing Jewelry Materials |
        """
        return list(self.JEWELRY_MATERIALS)

    @keyword("Generate Piercing Studio")
    def generate_piercing_studio(self, name=None, city=None, status=None):
        """Generates a piercing studio with rooms, piercers, services, hygiene, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``studio_id``, ``studio_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``instagram_handle``, ``opened_year``, ``area_sqm``, ``piercing_rooms``, ``waiting_seats``, ``piercers_count``, ``apprentices_count``, ``piercing_types``, ``jewelry_materials``, ``jewelry_count``, ``jewelry_brands``, ``autoclave_sterilization``, ``single_use_needles``, ``implant_grade_only``, ``needle_cartridges_used``, ``gloves_and_masks``, ``cleaning_protocol``, ``licensed``, ``license_number``, ``license_expiry``, ``age_policy``, ``appointment_only``, ``walk_ins_welcome``, ``ear_piercing_gun``, ``basic_piercing_price``, ``ear_curation_price``, ``jewelry_starting_price``, ``dermal_price``, ``aftercare_kit_price``, ``average_ticket``, ``currency``, ``aftercare_kit_available``, ``downsize_included``, ``downsize_weeks``, ``free_checkup``, ``online_booking``, ``card_accepted``, ``wheelchair_accessible``, ``parking_spaces``, ``opening_hours``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Piercing Studio |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.STUDIO_NAMES)} {city}"
        rooms = random.randint(1, 10)
        return {
            "studio_id": f"pstu_{secrets.token_hex(4)}",
            "studio_code": f"PS-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "manager_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"hello_{secrets.token_hex(3)}@piercing.example.sa",
            "website": f"https://www.piercing_{secrets.token_hex(2)}.example.sa",
            "instagram_handle": f"@piercing_{city.lower()}_{random.randint(10, 99)}",
            "opened_year": random.randint(2012, 2024),
            "area_sqm": round(random.uniform(30, 260), 1),
            "piercing_rooms": rooms,
            "waiting_seats": random.randint(4, 30),
            "piercers_count": random.randint(1, 12),
            "apprentices_count": random.randint(0, 4),
            "piercing_types": random.sample(self.PIERCING_TYPES, k=random.randint(10, 18)),
            "jewelry_materials": random.sample(self.JEWELRY_MATERIALS, k=random.randint(4, 8)),
            "jewelry_count": random.randint(100, 4000),
            "jewelry_brands": random.sample(["Anatometal", "NeoMetal", "BVLA", "Junipurr", "Buddha Jewelry", "Tether", "Local Maker"], k=random.randint(1, 4)),
            "autoclave_sterilization": True,
            "single_use_needles": True,
            "implant_grade_only": random.choice([True, True, False]),
            "needle_cartridges_used": random.choice([True, True, False]),
            "gloves_and_masks": True,
            "cleaning_protocol": random.choice(["Hospital grade", "Medical grade", "Enhanced sanitation", "Standard"]),
            "licensed": random.choice([True, True, True, False]),
            "license_number": f"MOH-PS-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 1000))).isoformat(),
            "age_policy": random.choice(["16+ with guardian", "18+", "All ages with guardian", "14+ with guardian"]),
            "appointment_only": random.choice([False, True]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "ear_piercing_gun": random.choice([False, False, True]),
            "basic_piercing_price": round(random.uniform(60, 180), 2),
            "ear_curation_price": round(random.uniform(200, 900), 2),
            "jewelry_starting_price": round(random.uniform(80, 350), 2),
            "dermal_price": round(random.uniform(250, 650), 2),
            "aftercare_kit_price": round(random.uniform(25, 90), 2),
            "average_ticket": round(random.uniform(120, 550), 2),
            "currency": "SAR",
            "aftercare_kit_available": random.choice([True, True, False]),
            "downsize_included": random.choice([True, True, False]),
            "downsize_weeks": random.choice([4, 6, 8, 10]),
            "free_checkup": random.choice([True, True, False]),
            "online_booking": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([False, False, True]),
            "parking_spaces": random.randint(0, 70),
            "opening_hours": random.choice(["11:00-23:00", "12:00-00:00", "11:00-22:00", "10:00-23:00", "13:00-01:00"]),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "reviews_count": random.randint(10, 2500),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Implant-grade titanium only", "Great ear curation", "Female piercer available", "Certified hygienist", "Private piercing room", "Same-day appointments"]),
        }

    @keyword("Generate Piercer")
    def generate_piercer(self, studio=None, name=None, status=None):
        """Generates a piercer with specialty, certifications, license, schedule, ratings and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``piercer_id``, ``piercer_code``, ``name``, ``gender``, ``age``, ``studio_id``, ``studio_name``, ``city``, ``phone``, ``email``, ``specialty``, ``specialties``, ``experience_years``, ``certifications``, ``license_number``, ``license_expiry``, ``portfolio_url``, ``languages``, ``chair_number``, ``employment_type``, ``hourly_rate``, ``commission_percent``, ``piercings_per_day``, ``piercings_total``, ``special_skill``, ``works_with_children``, ``advanced_jewelry_certified``, ``rating``, ``reviews_count``, ``work_days``, ``shift``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Piercer |
        """
        studio = studio or self.generate_piercing_studio()
        name = name or self._person()
        specialty = random.choice(["Ear Curation", "Nostril & Septum", "Dermal Piercings", "Surface Piercings", "Body Piercing", "Children's Ear Piercing", "Jewelry Styling", "Microdermal", "Tongue Piercing"])
        return {
            "piercer_id": f"prcr_{secrets.token_hex(4)}",
            "piercer_code": f"PR-{random.randint(100, 999)}",
            "name": name,
            "gender": random.choice(["female", "female", "male", "male"]),
            "age": random.randint(21, 48),
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "city": studio.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"piercer_{secrets.token_hex(3)}@piercing.example.sa",
            "specialty": specialty,
            "specialties": list(dict.fromkeys([specialty] + random.sample(["Ear Curation", "Nostril & Septum", "Dermal Piercings", "Surface Piercings", "Body Piercing", "Jewelry Styling", "Microdermal"], k=random.randint(1, 3)))),
            "experience_years": random.randint(1, 20),
            "certifications": random.sample(["Bloodborne Pathogens", "First Aid & CPR", "Sterilization Certified", "Advanced Piercing Course", "Jewelry Handling", "Infection Control", "Skin Anatomy"], k=random.randint(2, 5)),
            "license_number": f"BP-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(30, 900))).isoformat(),
            "portfolio_url": f"https://www.instagram.com/piercer_{secrets.token_hex(2)}",
            "languages": random.sample(["Arabic", "English", "Urdu", "Tagalog", "Hindi"], k=random.randint(1, 2)),
            "chair_number": random.randint(1, max(1, int(studio.get("piercing_rooms", 3) or 3))),
            "employment_type": random.choice(["Full-time", "Part-time", "Chair Rental", "Commission", "Apprentice"]),
            "hourly_rate": round(random.uniform(60, 250), 2),
            "commission_percent": random.choice([30, 35, 40, 45, 50]),
            "piercings_per_day": random.randint(2, 15),
            "piercings_total": random.randint(50, 8000),
            "special_skill": random.choice(["Ear curation", "Precision alignment", "Dermal work", "Nervous client care", "Fast healing aftercare", "Jewelry styling"]),
            "works_with_children": random.choice([True, True, False]),
            "advanced_jewelry_certified": random.choice([True, False]),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "reviews_count": random.randint(5, 900),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Full Day", "Split"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "busy", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Ear curation specialist", "Very gentle with first-timers", "Great with kids", "Implant-grade expert", "Booked weeks ahead", "Excellent aftercare advice"]),
        }

    @keyword("Generate Piercing Client")
    def generate_piercing_client(self, name=None, city=None, status=None):
        """Generates a piercing client with preferences, skin profile, allergies, history, loyalty and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``client_id``, ``client_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``preferred_piercer``, ``preferred_piercing``, ``preferred_location``, ``preferred_material``, ``preferred_metal_finish``, ``jewelry_style``, ``skin_sensitivity``, ``keloid_prone``, ``known_allergies``, ``previous_piercings_count``, ``current_piercings``, ``failed_healings_count``, ``piercing_experience``, ``prefers_numbing_cream``, ``gets_nervous``, ``needs_fainting_protection``, ``preferred_contact``, ``referral_source``, ``visits_count``, ``total_spend``, ``loyalty_points``, ``has_membership``, ``membership_tier``, ``aftercare_kit_purchased``, ``downsize_reminder_sent``, ``marketing_consent``, ``photo_consent``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Piercing Client |
        """
        name = name or self._person()
        city = city or random.choice(self.CITIES)
        return {
            "client_id": f"pcli_{secrets.token_hex(4)}",
            "client_number": f"PC-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["female", "female", "female", "male"]),
            "age": random.randint(16, 62),
            "date_of_birth": (date.today() - timedelta(days=random.randint(16 * 365, 62 * 365))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"client_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if random.choice([False, False, True]) else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if random.choice([False, True]) else None,
            "preferred_piercer": self._person(),
            "preferred_piercing": random.choice(self.PIERCING_TYPES),
            "preferred_location": random.choice(self.BODY_LOCATIONS),
            "preferred_material": random.choice(self.JEWELRY_MATERIALS),
            "preferred_metal_finish": random.choice(["Silver", "Gold", "Rose Gold", "Black", "Rainbow", "Gunmetal"]),
            "jewelry_style": random.choice(["Minimal", "Statement", "Gemstone", "Opal", "Crystal", "Vintage", "Modern", "Mix & Match"]),
            "skin_sensitivity": random.choice(["Normal", "Sensitive", "Very sensitive", "Oily", "Dry", "Eczema-prone"]),
            "keloid_prone": random.choice([False, False, False, True]),
            "known_allergies": random.sample(["None", "None", "None", "Nickel", "Latex", "Silver", "Fragrance", "Betadine", "Adhesive"], k=random.randint(1, 2)),
            "previous_piercings_count": random.randint(0, 18),
            "current_piercings": random.sample(self.PIERCING_TYPES, k=random.randint(0, 5)),
            "failed_healings_count": random.randint(0, 2),
            "piercing_experience": random.choice(["First piercing", "Some experience", "Experienced", "Collector"]),
            "prefers_numbing_cream": random.choice([False, False, True]),
            "gets_nervous": random.choice([False, False, True]),
            "needs_fainting_protection": random.choice([False, False, False, True]),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Phone", "Email", "Instagram"]),
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "TikTok", "Google", "Returning client", "Event"]),
            "visits_count": random.randint(0, 40),
            "total_spend": round(random.uniform(0, 12000), 2),
            "loyalty_points": random.randint(0, 3000),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "aftercare_kit_purchased": random.choice([True, True, False]),
            "downsize_reminder_sent": random.choice([False, True]),
            "marketing_consent": random.choice([True, True, False]),
            "photo_consent": random.choice([True, True, False]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "new", "vip", "inactive"]),
            "notes": random.choice(["", "Loves gold jewelry", "Prefers female piercer", "First piercing", "Keloid-prone - needs extra care", "Ear curation project", "Very sensitive skin"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
        }

    @keyword("Generate Piercing Appointment")
    def generate_piercing_appointment(self, studio=None, client=None, piercer=None, piercing_type=None, days_from_now=None, status=None):
        """Generates a piercing appointment with piercing details, jewelry, pricing, consent, payment and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``piercer`` (default ``None``): Optional piercer value; the default or a generated value is used when omitted.
        - ``piercing_type`` (default ``None``): Optional piercing type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``booking_reference``, ``studio_id``, ``studio_name``, ``city``, ``client_id``, ``client_name``, ``client_phone``, ``client_age``, ``piercer_id``, ``piercer_name``, ``chair_number``, ``piercing_type``, ``body_location``, ``piercing_count``, ``symmetry_both_sides``, ``jewelry_type``, ``jewelry_material``, ``jewelry_name``, ``jewelry_gauge``, ``jewelry_size_mm``, ``jewelry_color``, ``gemstone``, ``appointment_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``skin_prep_completed``, ``consent_form_signed``, ``guardian_consent_signed``, ``id_checked``, ``allergy_check``, ``numbing_cream_used``, ``single_use_needle``, ``needle_gauge``, ``jewelry_autoclaved``, ``gloves_changed``, ``service_fee``, ``jewelry_price``, ``aftercare_kit``, ``aftercare_kit_fee``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``checked_in``, ``checked_in_at``, ``aftercare_given``, ``downsize_reminder_weeks``, ``photo_taken``, ``client_rating``, ``tip_amount``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Piercing Appointment |
        """
        studio = studio or self.generate_piercing_studio()
        client = client or self.generate_piercing_client(city=studio.get("city"))
        piercer = piercer or self.generate_piercer(studio)
        piercing_type = piercing_type or random.choice(studio.get("piercing_types", self.PIERCING_TYPES))
        if piercing_type not in self.PIERCING_TYPES:
            piercing_type = "Earlobe"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-5, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(11, 22)
        duration = random.choice([20, 30, 40, 45, 60, 75])
        base = float(studio.get("basic_piercing_price", 120))
        piercing_count = random.randint(1, 3)
        service_fee = round(base * piercing_count, 2)
        jewelry = random.choice(self.JEWELRY_TYPES)
        material = random.choice(studio.get("jewelry_materials", self.JEWELRY_MATERIALS))
        jewelry_price = round(random.uniform(80, 650), 2)
        aftercare = random.choice([False, True])
        aftercare_fee = float(studio.get("aftercare_kit_price", 45)) if aftercare else 0.0
        subtotal = round(service_fee + jewelry_price + aftercare_fee, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        return {
            "appointment_id": f"pap_{secrets.token_hex(5)}",
            "booking_reference": f"PAP-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "city": studio.get("city"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "client_phone": client.get("phone"),
            "client_age": client.get("age"),
            "piercer_id": piercer.get("piercer_id"),
            "piercer_name": piercer.get("name"),
            "chair_number": piercer.get("chair_number"),
            "piercing_type": piercing_type,
            "body_location": random.choice(self.BODY_LOCATIONS),
            "piercing_count": piercing_count,
            "symmetry_both_sides": random.choice([False, False, True]),
            "jewelry_type": jewelry,
            "jewelry_material": material,
            "jewelry_name": random.choice(self.JEWELRY_NAMES),
            "jewelry_gauge": random.choice(self.GAUGE_SIZES),
            "jewelry_size_mm": random.choice([1.5, 2, 2.5, 3, 4, 6, 8, 10]),
            "jewelry_color": random.choice(["Silver", "Gold", "Rose Gold", "Black", "Blue", "Red", "Green", "Opal"]),
            "gemstone": random.choice([None, "Crystal", "Opal", "Moonstone", "Onyx", "Emerald", "Ruby", "Zircon"]),
            "appointment_date": day.isoformat(),
            "start_time": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "skin_prep_completed": random.choice([True, True, False]),
            "consent_form_signed": random.choice([True, True, True, False]),
            "guardian_consent_signed": random.choice([True, True, False]) if int(client.get("age", 25) or 25) < 18 else None,
            "id_checked": random.choice([True, True, True, False]),
            "allergy_check": random.choice(["None", "None", "Nickel sensitivity", "Latex sensitivity"]),
            "numbing_cream_used": random.choice([False, False, True]),
            "single_use_needle": True,
            "needle_gauge": random.choice(self.GAUGE_SIZES),
            "jewelry_autoclaved": True,
            "gloves_changed": True,
            "service_fee": service_fee,
            "jewelry_price": jewelry_price,
            "aftercare_kit": aftercare,
            "aftercare_kit_fee": aftercare_fee,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "PIERCE10", "STUDENT15"]),
            "vat": vat,
            "total": total,
            "deposit_paid": round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid", "deposit_paid"]),
            "booking_channel": random.choice(["Website", "WhatsApp", "Walk-in", "App", "Phone", "Instagram"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 60))) if day <= date.today() and random.choice([False, True]) else None,
            "aftercare_given": random.choice([True, True, False]) if day <= date.today() else False,
            "downsize_reminder_weeks": random.choice([4, 6, 8]),
            "photo_taken": random.choice([True, True, False]) if day <= date.today() else False,
            "client_rating": random.randint(3, 5) if day <= date.today() and random.choice([True, False]) else None,
            "tip_amount": round(random.uniform(0, 40), 2) if random.choice([False, False, True]) else 0.0,
            "notes": random.choice(["", "First piercing", "Prefers gold jewelry", "Nervous client", "Bringing friend", "Wants matching ear project", "Guardian attending"]),
            "status": status or random.choice(self.APPOINTMENT_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Piercing Jewelry Item")
    def generate_piercing_jewelry_item(self, studio=None, material=None, status=None):
        """Generates a piercing jewelry inventory item with material, type, gauge, size, price, stock and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``material`` (default ``None``): Optional recyclable material override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``item_id``, ``sku``, ``name``, ``jewelry_type``, ``material``, ``studio_id``, ``studio_name``, ``city``, ``brand``, ``finish``, ``color``, ``gauge``, ``length_mm``, ``diameter_mm``, ``gemstone``, ``gemstone_count``, ``implant_grade``, ``hypoallergenic``, ``nickel_free``, ``autoclavable``, ``waterproof``, ``stock_quantity``, ``reserved_quantity``, ``reorder_level``, ``cost_price``, ``selling_price``, ``currency``, ``supplier``, ``lead_time_days``, ``warranty_months``, ``best_seller``, ``new_arrival``, ``photo_url``, ``last_restocked_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Piercing Jewelry Item |
        """
        studio = studio or self.generate_piercing_studio()
        material = material or random.choice(studio.get("jewelry_materials", self.JEWELRY_MATERIALS))
        if material not in self.JEWELRY_MATERIALS:
            material = "Implant-Grade Titanium"
        stock = random.randint(0, 40)
        cost = round(random.uniform(15, 400), 2)
        price = round(cost * random.uniform(2.0, 3.2), 2)
        return {
            "item_id": f"pjwl_{secrets.token_hex(4)}",
            "sku": f"JWL-{random.randint(10000, 99999)}",
            "name": random.choice(self.JEWELRY_NAMES),
            "jewelry_type": random.choice(self.JEWELRY_TYPES),
            "material": material,
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "city": studio.get("city"),
            "brand": random.choice(["Anatometal", "NeoMetal", "BVLA", "Junipurr", "Buddha Jewelry", "Tether", "Local Maker", "Studio Custom"]),
            "finish": random.choice(["Polished", "Matte", "Brushed", "Hammered", "Anodized", "Gold Plated"]),
            "color": random.choice(["Silver", "Gold", "Rose Gold", "Black", "Blue", "Green", "Purple", "Rainbow"]),
            "gauge": random.choice(self.GAUGE_SIZES),
            "length_mm": random.choice([4, 6, 8, 10, 12, 14, 16, 20, 25]),
            "diameter_mm": random.choice([1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8]),
            "gemstone": random.choice([None, "Crystal", "Opal", "Moonstone", "Onyx", "Emerald", "Ruby", "Zircon"]),
            "gemstone_count": random.randint(0, 5),
            "implant_grade": material in self.JEWELRY_MATERIALS[:2] or "Titanium" in material or random.choice([False, True]),
            "hypoallergenic": material in ("Implant-Grade Titanium", "14K Gold", "18K Gold", "Niobium", "Platinum", "ASTM F136 Titanium") or random.choice([False, True]),
            "nickel_free": material in ("Implant-Grade Titanium", "14K Gold", "18K Gold", "Niobium", "Platinum", "ASTM F136 Titanium") or random.choice([False, True]),
            "autoclavable": random.choice([True, True, True, False]),
            "waterproof": random.choice([True, True, False]),
            "stock_quantity": stock,
            "reserved_quantity": random.randint(0, stock),
            "reorder_level": random.randint(1, 6),
            "cost_price": cost,
            "selling_price": price,
            "currency": "SAR",
            "supplier": random.choice(["Anatometal", "NeoMetal", "Local Wholesale", "Gulf Body Jewelry Supply", "Studio Order"]),
            "lead_time_days": random.randint(3, 45),
            "warranty_months": random.choice([0, 3, 6, 12, 24]),
            "best_seller": random.choice([False, False, True]),
            "new_arrival": random.choice([False, False, True]),
            "photo_url": f"https://cdn.piercing.example.sa/jewelry/{secrets.token_hex(4)}.jpg",
            "last_restocked_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat(),
            "status": status or random.choice(["in_stock", "in_stock", "in_stock", "low_stock", "out_of_stock", "discontinued", "reserved"]),
            "notes": random.choice(["", "Best seller", "Great for ear stacks", "New seasonal collection", "Implant-grade titanium", "Limited edition", "Customer favorite"]),
        }

    @keyword("Generate Piercing Aftercare Plan")
    def generate_piercing_aftercare_plan(self, appointment=None, client=None, piercing_type=None):
        """Generates an aftercare plan with cleaning routine, healing timeline, warnings, products and status.

        Arguments:
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``piercing_type`` (default ``None``): Optional piercing type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``aftercare_id``, ``plan_number``, ``appointment_id``, ``booking_reference``, ``client_id``, ``client_name``, ``client_phone``, ``studio_name``, ``piercing_type``, ``body_location``, ``jewelry_material``, ``created_date``, ``healing_time_weeks``, ``downsize_after_weeks``, ``cleaning_frequency``, ``cleaning_solution``, ``cleaning_method``, ``avoid_products``, ``do_not_touch``, ``do_not_rotate_jewelry``, ``sleep_position_advice``, ``clean_pillowcase_days``, ``avoid_swimming_weeks``, ``jewelry_downsize_required``, ``downsize_reminder_date``, ``checkup_included``, ``checkup_date``, ``aftercare_kit_given``, ``kit_contents``, ``warning_signs``, ``when_to_contact``, ``emergency_contact``, ``sms_reminders_enabled``, ``emailed_care_sheet``, ``language``, ``version``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Piercing Aftercare Plan |
        """
        appointment = appointment or self.generate_piercing_appointment()
        client = client or {"client_id": appointment.get("client_id"), "name": appointment.get("client_name"), "phone": appointment.get("client_phone")}
        piercing_type = piercing_type or appointment.get("piercing_type", random.choice(self.PIERCING_TYPES))
        healing_weeks = random.choice([6, 8, 10, 12, 16, 24, 36, 48])
        return {
            "aftercare_id": f"pac_{secrets.token_hex(4)}",
            "plan_number": f"AC-{random.randint(100000, 999999)}",
            "appointment_id": appointment.get("appointment_id"),
            "booking_reference": appointment.get("booking_reference"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "client_phone": client.get("phone"),
            "studio_name": appointment.get("studio_name"),
            "piercing_type": piercing_type,
            "body_location": appointment.get("body_location"),
            "jewelry_material": appointment.get("jewelry_material"),
            "created_date": appointment.get("appointment_date", date.today().isoformat()),
            "healing_time_weeks": healing_weeks,
            "downsize_after_weeks": random.choice([4, 6, 8]),
            "cleaning_frequency": random.choice(["Twice daily", "Twice daily", "3 times daily", "Once daily"]),
            "cleaning_solution": random.choice(["Sterile saline 0.9%", "Saline wound wash", "Sterile saline + soap", "Warm water rinse"]),
            "cleaning_method": "Spray saline on fresh gauze and gently clean around the jewelry; pat dry with clean gauze.",
            "avoid_products": random.sample(["Alcohol", "Hydrogen peroxide", "Antibiotic ointment", "Rubbing alcohol", "Soap with fragrance", "Lotion", "Makeup on piercing", "Swimming pools", "Hot tubs"], k=random.randint(4, 7)),
            "do_not_touch": True,
            "do_not_rotate_jewelry": True,
            "sleep_position_advice": random.choice(["Try not to sleep on piercing side", "Use travel pillow", "Avoid sleeping on piercing", "Use clean pillowcase"]),
            "clean_pillowcase_days": random.choice([2, 3, 4, 7]),
            "avoid_swimming_weeks": random.choice([2, 4, 6, 8]),
            "jewelry_downsize_required": random.choice([True, True, False]),
            "downsize_reminder_date": (date.fromisoformat(str(appointment.get("appointment_date", date.today().isoformat()))[:10]) + timedelta(weeks=random.choice([4, 6, 8]))).isoformat(),
            "checkup_included": random.choice([True, True, False]),
            "checkup_date": (date.fromisoformat(str(appointment.get("appointment_date", date.today().isoformat()))[:10]) + timedelta(days=random.randint(14, 60))).isoformat() if random.choice([False, True]) else None,
            "aftercare_kit_given": bool(appointment.get("aftercare_kit", False)) or random.choice([False, True]),
            "kit_contents": random.sample(["Saline spray", "Sterile gauze", "Aftercare soap", "Travel pouch", "Printed instructions", "Ice pack"], k=random.randint(2, 5)),
            "warning_signs": random.sample(["Increasing redness", "Swelling after 1 week", "Yellow/green discharge", "Fever", "Jewelry embedding", "Severe pain", "Rash around jewelry"], k=random.randint(3, 6)),
            "when_to_contact": "Contact the studio immediately if jewelry starts embedding or signs of infection appear.",
            "emergency_contact": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "sms_reminders_enabled": random.choice([True, True, False]),
            "emailed_care_sheet": random.choice([True, True, False]),
            "language": random.choice(["Arabic", "English", "Bilingual"]),
            "version": f"v{random.randint(1, 3)}.{random.randint(0, 5)}",
            "status": random.choice(["active", "active", "active", "completed", "archived"]),
            "notes": random.choice(["", "Client received printed plan", "Saline only", "Downsize reminder scheduled", "Checkup booked", "Sensitive skin routine"]),
        }

    @keyword("Generate Piercing Membership")
    def generate_piercing_membership(self, studio=None, client=None, tier=None, status=None):
        """Generates a piercing studio membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``studio_id``, ``studio_name``, ``city``, ``client_id``, ``client_name``, ``client_phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``discount_percent``, ``piercings_included``, ``piercings_used``, ``jewelry_discount_percent``, ``free_aftercare_kit``, ``free_downsize``, ``priority_booking``, ``free_jewelry_change``, ``birthday_perk``, ``guest_pass``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Student``, ``Piercing Pack``, ``Jewelry Club``.

        Example:
        | ${result}= | Generate Piercing Membership |
        """
        studio = studio or self.generate_piercing_studio()
        client = client or self.generate_piercing_client(city=studio.get("city"))
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 199, "Silver": 349, "Gold": 599, "VIP": 999, "Student": 149, "Piercing Pack": 499, "Jewelry Club": 299}
        price = round(float(price_map.get(tier, 349)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"pms_{secrets.token_hex(5)}",
            "membership_number": f"PM-{random.randint(100000, 999999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "city": studio.get("city"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "client_phone": client.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 20, "Student": 10, "Piercing Pack": 15, "Jewelry Club": 20}.get(tier, 10),
            "piercings_included": {"Basic": 1, "Silver": 2, "Gold": 3, "VIP": 6, "Student": 2, "Piercing Pack": 4, "Jewelry Club": 0}.get(tier, 1),
            "piercings_used": random.randint(0, 3),
            "jewelry_discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 25, "Student": 10, "Piercing Pack": 10, "Jewelry Club": 30}.get(tier, 10),
            "free_aftercare_kit": tier in ("Gold", "VIP", "Piercing Pack") or random.choice([False, True]),
            "free_downsize": tier in ("Gold", "VIP", "Piercing Pack") or random.choice([False, True]),
            "priority_booking": tier in ("Gold", "VIP", "Piercing Pack"),
            "free_jewelry_change": tier in ("VIP", "Jewelry Club") or random.choice([False, True]),
            "birthday_perk": random.choice([True, True, False]),
            "guest_pass": random.randint(0, 2),
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 800), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "STC Pay"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Ear project regular", "Loves gold jewelry", "VIP member", "Student discount", "Uses free downsize", "Jewelry collector"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Piercing Jewelry Sale")
    def generate_piercing_jewelry_sale(self, studio=None, client=None, items_count=None, status=None):
        """Generates a piercing jewelry retail sale with items, totals, discount, VAT, payment and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sale_id``, ``sale_number``, ``studio_id``, ``studio_name``, ``city``, ``client_id``, ``client_name``, ``client_phone``, ``items``, ``items_count``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``sold_with_piercing``, ``sold_by_piercer``, ``gift_wrap``, ``gift_wrap_fee``, ``loyalty_points_earned``, ``recommended_item``, ``returned``, ``return_reason``, ``warranty_days``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Piercing Jewelry Sale |
        """
        studio = studio or self.generate_piercing_studio()
        client = client or self.generate_piercing_client(city=studio.get("city"))
        count = int(items_count) if items_count is not None else random.randint(1, 4)
        items = []
        for _ in range(count):
            name = random.choice(self.JEWELRY_NAMES)
            material = random.choice(studio.get("jewelry_materials", self.JEWELRY_MATERIALS))
            qty = random.randint(1, 2)
            price = round(random.uniform(60, 750), 2)
            items.append({"item": name, "material": material, "jewelry_type": random.choice(self.JEWELRY_TYPES), "quantity": qty, "unit_price": price, "line_total": round(qty * price, 2)})
        subtotal = round(sum(i["line_total"] for i in items), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        return {
            "sale_id": f"pjs_{secrets.token_hex(5)}",
            "sale_number": f"PJS-{date.today().strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "city": studio.get("city"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "client_phone": client.get("phone"),
            "items": items,
            "items_count": sum(i["quantity"] for i in items),
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "JEWEL10", "MEMBER15"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "sold_with_piercing": random.choice([True, True, False]),
            "sold_by_piercer": self._person(),
            "gift_wrap": random.choice([False, False, True]),
            "gift_wrap_fee": round(random.uniform(0, 25), 2) if random.choice([False, True]) else 0.0,
            "loyalty_points_earned": int(total / 10),
            "recommended_item": random.choice(self.JEWELRY_NAMES),
            "returned": random.choice([False, False, False, True]),
            "return_reason": random.choice([None, None, None, "Unopened return", "Wrong size", "Reaction to metal"]),
            "warranty_days": random.choice([0, 7, 14, 30]),
            "status": status or random.choice(["completed", "completed", "completed", "completed", "refunded", "cancelled", "pending"]),
            "notes": random.choice(["", "Purchased after piercing", "Bought as gift", "Client loved opal", "Implant-grade upgrade", "Size exchange later"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
        }
