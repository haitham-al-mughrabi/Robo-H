import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PhotographyStudioDataGenerator:
    """
    Robot Framework library for photography-studio test data: studios,
    photographers, clients, packages, bookings, shoots, print orders, studio
    rentals, albums, memberships and invoices.

    Generators are dynamic, derive booking deposits and balances, shoot and
    print totals, album prices, rental and membership totals and invoice totals
    from linked records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${studio}= | Generate Photography Studio | city=Riyadh |
    | ${booking}= | Generate Photography Booking | duration_minutes=120 |
    | ${shoot}= | Generate Photography Shoot Record | photos_taken=300 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SESSION_TYPES = ["Portrait", "Wedding", "Product", "Event", "Maternity", "Newborn", "Family", "Corporate", "Real Estate", "Fashion", "Engagement", "Graduation"]
    PACKAGES = ["Mini Session", "Standard Portrait", "Premium Portrait", "Wedding Full Day", "Product Catalog", "Event Coverage", "Corporate Headshots", "Family Deluxe", "Newborn Studio"]
    PRINT_SIZES = {"4x6": 15.0, "5x7": 25.0, "8x10": 45.0, "11x14": 80.0, "16x20": 160.0, "20x30": 280.0, "Canvas 16x20": 380.0, "Canvas 24x36": 650.0}
    MEMBERSHIP_TIERS = {"Social": 500.0, "Family": 1400.0, "Creative": 2600.0, "Business": 5200.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    STUDIO_NAMES = ["Lens & Light Studio", "Al Noor Photography", "Frame Studio", "Golden Hour Studio", "Aperture Studio", "Shutter House", "Pixel Story", " Daylight Studio"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PhotographyStudioDataGenerator.FIRST_NAMES)} {random.choice(PhotographyStudioDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Photography Studio Session Types")
    def get_photography_studio_session_types(self):
        """Returns supported photography session types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Photography Studio Session Types |
        """
        return list(self.SESSION_TYPES)

    @keyword("Get Photography Studio Packages")
    def get_photography_studio_packages(self):
        """Returns supported photography package names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Photography Studio Packages |
        """
        return list(self.PACKAGES)

    @keyword("Generate Photography Studio")
    def generate_photography_studio(self, name=None, city=None, status=None, overrides=None):
        """Generates a photography studio with sets, gear, photographers, services, packages and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``studio_id``, ``studio_code``, ``name``, ``owner_name``, ``lead_photographer``, ``studio_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``studios_count``, ``backdrops_count``, ``photographers_count``, ``editors_count``, ``session_types``, ``packages``, ``camera_brands``, ``lighting_equipment``, ``natural_light_studio``, ``outdoor_shoots``, ``video_service``, ``drone_service``, ``makeup_artist``, ``wardrobe_room``, ``print_service``, ``album_service``, ``studio_rental``, ``online_gallery``, ``editing_minutes_per_photo``, ``mini_session_price``, ``portrait_session_price``, ``wedding_price_from``, ``studio_rental_hourly``, ``membership_tiers``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Photography Studio |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.STUDIO_NAMES)} {city}"
        record = {
            "studio_id": f"pho_{secrets.token_hex(4)}",
            "studio_code": f"PHO-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "lead_photographer": self._person(),
            "studio_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@photography.example.sa",
            "website": f"https://www.photo_{secrets.token_hex(2)}.example.sa",
            "studios_count": random.randint(1, 8),
            "backdrops_count": random.randint(5, 40),
            "photographers_count": random.randint(1, 16),
            "editors_count": random.randint(1, 12),
            "session_types": random.sample(self.SESSION_TYPES, k=random.randint(5, 9)),
            "packages": random.sample(self.PACKAGES, k=random.randint(4, 7)),
            "camera_brands": random.sample(["Canon", "Nikon", "Sony", "Fujifilm", "Hasselblad", "Leica"], k=random.randint(2, 4)),
            "lighting_equipment": random.sample(["Profoto", "Godox", "Elinchrom", "Broncolor", "Aputure"], k=random.randint(2, 4)),
            "natural_light_studio": random.choice([True, True, False]),
            "outdoor_shoots": random.choice([True, True, False]),
            "video_service": random.choice([True, True, False]),
            "drone_service": random.choice([True, False]),
            "makeup_artist": random.choice([True, True, False]),
            "wardrobe_room": random.choice([True, True, False]),
            "print_service": random.choice([True, True, False]),
            "album_service": random.choice([True, True, False]),
            "studio_rental": random.choice([True, True, False]),
            "online_gallery": random.choice([True, True, True, False]),
            "editing_minutes_per_photo": round(random.uniform(1.5, 8.0), 1),
            "mini_session_price": round(random.uniform(250, 600), 2),
            "portrait_session_price": round(random.uniform(500, 1500), 2),
            "wedding_price_from": round(random.uniform(3500, 12000), 2),
            "studio_rental_hourly": round(random.uniform(150, 550), 2),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "opening_hours": random.choice(["09:00-21:00", "10:00-22:00", "08:00-20:00", "By appointment"]),
            "staff_count": random.randint(3, 50),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "shooting", "maintenance", "closed"]),
            "notes": random.choice(["", "Natural light studio", "Print & album service", "Online galleries", "Makeup artist available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Studio Photographer")
    def generate_studio_photographer(self, studio=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a photographer with specialty, gear, experience, languages and session rate.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``photographer_id``, ``photographer_code``, ``studio_id``, ``studio_name``, ``name``, ``email``, ``phone``, ``specialty``, ``camera_setup``, ``lenses``, ``lighting_skill``, ``certifications``, ``experience_years``, ``languages``, ``session_rate``, ``wedding_rate``, ``hourly_rate``, ``retouched_photos_per_hour``, ``sessions_completed``, ``rating``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Studio Photographer |
        """
        studio = studio or self.generate_photography_studio()
        name = name or self._person()
        record = {
            "photographer_id": f"phg_{secrets.token_hex(4)}",
            "photographer_code": f"PHG-{random.randint(10000, 99999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@photographer.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Portrait", "Wedding", "Product", "Corporate", "Fashion", "Newborn", "Event", "Real Estate", "Food"]),
            "camera_setup": random.choice(["Canon R5", "Sony A7 IV", "Nikon Z8", "Fujifilm GFX", "Hasselblad X2D"]),
            "lenses": random.sample(["24-70mm f2.8", "70-200mm f2.8", "50mm f1.2", "85mm f1.4", "100mm macro", "35mm f1.4"], k=random.randint(2, 4)),
            "lighting_skill": random.choice(["Natural", "Studio Strobes", "Speedlights", "Hybrid", "Continuous"]),
            "certifications": random.sample(["Adobe Certified", "Lightroom Expert", "Drone Pilot", "First Aid", "Color Management"], k=random.randint(0, 3)),
            "experience_years": random.randint(1, 25),
            "languages": random.sample(["Arabic", "English", "French", "Hindi", "Tagalog"], k=random.randint(1, 3)),
            "session_rate": round(random.uniform(350, 2500), 2),
            "wedding_rate": round(random.uniform(2500, 9000), 2),
            "hourly_rate": round(random.uniform(150, 600), 2),
            "retouched_photos_per_hour": random.randint(8, 35),
            "sessions_completed": random.randint(10, 1500),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "studio": studio,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_shoot", "editing", "on_leave", "inactive"]),
            "notes": random.choice(["", "Wedding specialist", "Product expert", "Natural light", "Drone certified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Photography Client")
    def generate_photography_client(self, studio=None, name=None, client_type=None, status=None, overrides=None):
        """Generates a photography client with type, contact, preferences, history and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``client_type`` (default ``None``): Optional client type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``client_id``, ``client_code``, ``studio_id``, ``name``, ``phone``, ``email``, ``client_type``, ``city``, ``district``, ``company_name``, ``preferred_session_type``, ``preferred_style``, ``preferred_contact``, ``sessions_count``, ``lifetime_spend``, ``loyalty_points``, ``membership_active``, ``referral_source``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Photography Client |
        """
        studio = studio or self.generate_photography_studio()
        name = name or self._person()
        record = {
            "client_id": f"phc_{secrets.token_hex(4)}",
            "client_code": f"CLI-{random.randint(100000, 999999)}",
            "studio_id": studio.get("studio_id"),
            "name": name,
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@client.example.sa",
            "client_type": client_type or random.choice(["Individual", "Individual", "Family", "Corporate", "Brand", "Event Planner", "Real Estate Agency"]),
            "city": studio.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "company_name": random.choice([None, None, "Al Noor Co", "Desert Brand", "Gulf Realty", "Prime Events"]),
            "preferred_session_type": random.choice(studio.get("session_types", self.SESSION_TYPES)),
            "preferred_style": random.choice(["Natural", "Editorial", "Classic", "Documentary", "Cinematic", "Minimal", "Warm"]),
            "preferred_contact": random.choice(["WhatsApp", "Phone", "Email", "Instagram"]),
            "sessions_count": random.randint(0, 40),
            "lifetime_spend": round(random.uniform(0, 45000), 2),
            "loyalty_points": random.randint(0, 1200),
            "membership_active": random.choice([True, False]),
            "referral_source": random.choice(["Instagram", "Google", "Friend", "Repeat", "Wedding Planner", "Corporate"]),
            "studio": studio,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "new", "vip", "inactive"]),
            "notes": random.choice(["", "Prefers outdoor shoot", "Corporate account", "Repeat client", "Wedding client"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Photography Package")
    def generate_photography_package(self, studio=None, name=None, session_type=None, duration_minutes=None, edited_photos=None, price=None, overrides=None):
        """Generates a photography package with session type, duration, photos, price, cost and margin.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``session_type`` (default ``None``): Optional session type override; a realistic value is chosen when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``edited_photos`` (default ``None``): Optional edited photos value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``package_id``, ``package_code``, ``studio_id``, ``studio_name``, ``name``, ``session_type``, ``duration_minutes``, ``edited_photos``, ``raw_photos_included``, ``online_gallery``, ``prints_included``, ``album_included``, ``makeup_included``, ``outfit_changes``, ``locations_count``, ``delivery_days``, ``price``, ``deposit_percent``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``revisions_included``, ``travel_fee_included``, ``popular``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Photography Package |
        """
        studio = studio or self.generate_photography_studio()
        session_type = session_type or random.choice(studio.get("session_types", self.SESSION_TYPES))
        name = name or f"{random.choice(['Mini', 'Standard', 'Premium', 'Deluxe', 'Signature', 'Golden'])} {session_type} Package"
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([30, 45, 60, 90, 120, 240, 480])
        edited = int(edited_photos) if edited_photos is not None else random.choice([5, 10, 15, 20, 30, 50, 80, 150])
        computed_price = round(120 + duration * 4.5 + edited * 18, 2)
        package_price = float(price) if price is not None else computed_price
        cost = round(package_price * random.uniform(0.2, 0.38), 2)
        record = {
            "package_id": f"php_{secrets.token_hex(4)}",
            "package_code": f"PKG-{random.randint(1000, 9999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "name": name,
            "session_type": session_type,
            "duration_minutes": duration,
            "edited_photos": edited,
            "raw_photos_included": random.choice([True, True, False]),
            "online_gallery": random.choice([True, True, False]),
            "prints_included": random.randint(0, 10),
            "album_included": random.choice([True, False]),
            "makeup_included": random.choice([True, False]),
            "outfit_changes": random.randint(0, 4),
            "locations_count": random.choice([1, 1, 1, 2, 3]),
            "delivery_days": random.choice([3, 5, 7, 10, 14, 21, 30]),
            "price": package_price,
            "deposit_percent": random.choice([25, 30, 40, 50]),
            "cost_price": cost,
            "margin_amount": round(package_price - cost, 2),
            "margin_percent": round((package_price - cost) / package_price * 100.0, 1) if package_price else 0.0,
            "revisions_included": random.choice([1, 1, 2, 3]),
            "travel_fee_included": random.choice([True, False]),
            "popular": random.choice([True, True, False]),
            "studio": studio,
            "currency": studio.get("currency", "SAR"),
            "status": random.choice(["active", "active", "active", "seasonal", "archived"]),
            "notes": random.choice(["", "Best seller", "Great for families", "Wedding season", "Includes prints"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Photography Booking")
    def generate_photography_booking(self, studio=None, package=None, photographer=None, client=None, session_date=None, duration_minutes=None, discount_percent=None, status=None, overrides=None):
        """Generates a booking with schedule, package price, discount, VAT, total, deposit and balance.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``photographer`` (default ``None``): Optional photographer value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``studio_id``, ``package_id``, ``package_name``, ``photographer_id``, ``photographer_name``, ``client_id``, ``client_name``, ``session_type``, ``date``, ``start_time``, ``duration_minutes``, ``location``, ``add_ons``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``deposit``, ``balance``, ``contract_signed``, ``questionnaire_sent``, ``reminder_sent``, ``trial_shoot``, ``studio``, ``package``, ``photographer``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Photography Booking |
        """
        studio = studio or self.generate_photography_studio()
        package = package or self.generate_photography_package(studio=studio)
        photographer = photographer or self.generate_studio_photographer(studio=studio)
        client = client or self.generate_photography_client(studio=studio)
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(None)
        duration = int(duration_minutes) if duration_minutes is not None else int(package.get("duration_minutes", 60) or 60)
        base = float(package.get("price", 600.0))
        extra = round(max(0, duration - int(package.get("duration_minutes", duration) or duration)) * float(photographer.get("hourly_rate", 300.0)) / 60.0, 2)
        subtotal = round(base + extra, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else (10 if client.get("membership_active") else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * float(package.get("deposit_percent", 30) or 30) / 100.0, 2)
        record = {
            "booking_id": f"phb_{secrets.token_hex(4)}",
            "booking_code": f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "studio_id": studio.get("studio_id"),
            "package_id": package.get("package_id"),
            "package_name": package.get("name"),
            "photographer_id": photographer.get("photographer_id"),
            "photographer_name": photographer.get("name"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "session_type": package.get("session_type"),
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "11:00", "13:00", "15:00", "16:00", "17:00"]),
            "duration_minutes": duration,
            "location": random.choice(["Studio A", "Studio B", "Client Home", "Outdoor Location", "Hotel", "Office", "Event Venue"]),
            "add_ons": random.sample(["Makeup", "Extra retouched photos", "Album", "Drone", "Second photographer", "Express delivery"], k=random.randint(0, 2)),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": total,
            "deposit": deposit,
            "balance": round(total - deposit, 2),
            "contract_signed": random.choice([True, True, False]),
            "questionnaire_sent": random.choice([True, True, False]),
            "reminder_sent": random.choice([True, False]),
            "trial_shoot": random.choice([False, False, True]),
            "studio": studio,
            "package": package,
            "photographer": photographer,
            "client": client,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["enquiry", "pending", "confirmed", "confirmed", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Contract signed", "Deposit received", "Special location", "Needs makeup artist"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Photography Shoot Record")
    def generate_photography_shoot_record(self, studio=None, booking=None, photographer=None, shoot_date=None, photos_taken=None, edited_count=None, extra_edited_photos=None, status=None, overrides=None):
        """Generates a shoot record with photos taken/edited, extra editing cost, VAT and total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``photographer`` (default ``None``): Optional photographer value; the default or a generated value is used when omitted.
        - ``shoot_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``photos_taken`` (default ``None``): Optional photos taken value; the default or a generated value is used when omitted.
        - ``edited_count`` (default ``None``): Optional number of edited items; randomized when omitted.
        - ``extra_edited_photos`` (default ``None``): Optional extra edited photos value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``shoot_id``, ``shoot_code``, ``studio_id``, ``booking_id``, ``client_id``, ``client_name``, ``photographer_id``, ``photographer_name``, ``date``, ``photos_taken``, ``photos_edited``, ``photos_included``, ``extra_edited_photos``, ``extra_editing_cost``, ``vat_percent``, ``vat_amount``, ``total``, ``keep_rate_percent``, ``raw_files_backed_up``, ``backup_location``, ``gallery_published``, ``client_selection_received``, ``editing_status``, ``delivery_date``, ``extra_editing_allowed``, ``studio``, ``booking``, ``photographer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Photography Shoot Record |
        """
        studio = studio or self.generate_photography_studio()
        booking = booking or self.generate_photography_booking(studio=studio)
        photographer = photographer or booking.get("photographer") or self.generate_studio_photographer(studio=studio)
        day = date.fromisoformat(str(shoot_date)) if shoot_date else self._date_from_days(0)
        taken = int(photos_taken) if photos_taken is not None else random.randint(80, 1200)
        included = int(booking.get("package", {}).get("edited_photos", 10) or 10)
        edited = int(edited_count) if edited_count is not None else included
        extra = int(extra_edited_photos) if extra_edited_photos is not None else max(0, edited - included)
        extra_cost = round(extra * random.uniform(15, 35), 2)
        vat = round(extra_cost * 0.15, 2)
        record = {
            "shoot_id": f"phs_{secrets.token_hex(4)}",
            "shoot_code": f"SHOOT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "studio_id": studio.get("studio_id"),
            "booking_id": booking.get("booking_id"),
            "client_id": booking.get("client_id"),
            "client_name": booking.get("client_name"),
            "photographer_id": photographer.get("photographer_id"),
            "photographer_name": photographer.get("name"),
            "date": day.isoformat(),
            "photos_taken": taken,
            "photos_edited": edited,
            "photos_included": included,
            "extra_edited_photos": extra,
            "extra_editing_cost": extra_cost,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(extra_cost + vat, 2),
            "keep_rate_percent": round(edited / taken * 100.0, 1) if taken else 0.0,
            "raw_files_backed_up": random.choice([True, True, True]),
            "backup_location": random.choice(["NAS 1", "NAS 2", "Cloud Gallery", "External Drive"]),
            "gallery_published": random.choice([True, True, False]),
            "client_selection_received": random.choice([True, True, False]),
            "editing_status": random.choice(["Not started", "Culling", "Retouching", "Final review", "Delivered"]),
            "delivery_date": (day + timedelta(days=random.choice([3, 5, 7, 10, 14]))).isoformat(),
            "extra_editing_allowed": True,
            "studio": studio,
            "booking": booking,
            "photographer": photographer,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "shooting", "culling", "editing", "review", "delivered", "delivered"]),
            "notes": random.choice(["", "Great session", "Client selected photos", "Gallery sent", "Extra edits requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Photography Print Order")
    def generate_photography_print_order(self, studio=None, booking=None, client=None, print_size=None, quantity=None, order_date=None, discount_percent=None, status=None, overrides=None):
        """Generates a print order with size, quantity, unit price, subtotal, discount, delivery, VAT and total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``print_size`` (default ``None``): Optional print size value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``print_order_id``, ``order_number``, ``studio_id``, ``booking_id``, ``client_id``, ``client_name``, ``print_size``, ``finish``, ``quantity``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``photo_selection_count``, ``print_lab``, ``order_date``, ``ready_date``, ``payment_method``, ``paid``, ``gift_wrap``, ``studio``, ``booking``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Photography Print Order |
        """
        studio = studio or self.generate_photography_studio()
        booking = booking or self.generate_photography_booking(studio=studio)
        client = client or booking.get("client") or self.generate_photography_client(studio=studio)
        print_size = print_size if print_size in self.PRINT_SIZES else random.choice(list(self.PRINT_SIZES.keys()))
        qty = int(quantity) if quantity is not None else random.randint(1, 12)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        unit = float(self.PRINT_SIZES[print_size])
        subtotal = round(unit * qty, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else (10 if qty >= 6 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        delivery = round(random.choice([0, 15, 25, 40]), 2)
        vat = round((subtotal - discount + delivery) * 0.15, 2)
        record = {
            "print_order_id": f"phpo_{secrets.token_hex(4)}",
            "order_number": f"PRT-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "studio_id": studio.get("studio_id"),
            "booking_id": booking.get("booking_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "print_size": print_size,
            "finish": random.choice(["Glossy", "Matte", "Satin", "Lustre", "Canvas Wrap", "Acrylic"]),
            "quantity": qty,
            "unit_price": unit,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "delivery_fee": delivery,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + delivery + vat, 2),
            "photo_selection_count": qty,
            "print_lab": random.choice(["ColorLab", "ProPhoto Lab", "Gulf Print House", "In-House Printer"]),
            "order_date": day.isoformat(),
            "ready_date": (day + timedelta(days=random.choice([2, 3, 5, 7]))).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Online"]),
            "paid": random.choice([True, True, False]),
            "gift_wrap": random.choice([True, False]),
            "studio": studio,
            "booking": booking,
            "client": client,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["placed", "placed", "confirmed", "printing", "ready", "delivered", "cancelled"]),
            "notes": random.choice(["", "Matte finish", "Gift wrap requested", "Rush order", "Customer will pick up"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Photography Studio Rental")
    def generate_photography_studio_rental(self, studio=None, client=None, rental_date=None, duration_hours=None, status=None, overrides=None):
        """Generates a studio rental with schedule, duration, lighting, hourly rate, VAT and total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``rental_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``studio_id``, ``client_id``, ``client_name``, ``date``, ``start_time``, ``duration_hours``, ``backdrop``, ``lighting_included``, ``lighting_kit``, ``modifiers``, ``equipment_rental``, ``assistant_included``, ``changing_room``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``deposit``, ``deposit_returned``, ``overtime_minutes``, ``studio``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Photography Studio Rental |
        """
        studio = studio or self.generate_photography_studio()
        client = client or self.generate_photography_client(studio=studio)
        day = date.fromisoformat(str(rental_date)) if rental_date else self._date_from_days(0)
        hours = float(duration_hours) if duration_hours is not None else random.choice([1, 2, 3, 4, 6, 8])
        hourly = float(studio.get("studio_rental_hourly", 300.0))
        subtotal = round(hourly * hours, 2)
        discount_pct = 10 if hours >= 6 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "rental_id": f"phr_{secrets.token_hex(4)}",
            "rental_code": f"RENT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "studio_id": studio.get("studio_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "11:00", "13:00", "15:00", "17:00"]),
            "duration_hours": hours,
            "backdrop": random.choice(["White", "Black", "Gray", "Green Screen", "Textured", "Warm Beige"]),
            "lighting_included": True,
            "lighting_kit": random.choice(["Profoto", "Godox", "Elinchrom", "Continuous", "Natural Light Only"]),
            "modifiers": random.sample(["Softbox", "Octabox", "Beauty Dish", "Umbrella", "Reflector", "Gel Set"], k=random.randint(1, 3)),
            "equipment_rental": random.choice([True, False]),
            "assistant_included": random.choice([True, False]),
            "changing_room": True,
            "hourly_rate": hourly,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "deposit": round(subtotal * 0.25, 2),
            "deposit_returned": random.choice([True, True, False]),
            "overtime_minutes": random.choice([0, 0, 0, 15, 30]),
            "studio": studio,
            "client": client,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["booked", "booked", "confirmed", "in_use", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Bring own camera", "Backdrop requested", "Assistant booked", "Overtime approved"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Photography Album")
    def generate_photography_album(self, studio=None, booking=None, client=None, pages=None, cover_type=None, order_date=None, discount_percent=None, status=None, overrides=None):
        """Generates a photo album with pages, cover, price per page, subtotal, discount, VAT and total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``pages`` (default ``None``): Optional pages value; the default or a generated value is used when omitted.
        - ``cover_type`` (default ``None``): Optional cover type override; a realistic value is chosen when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``album_id``, ``album_code``, ``studio_id``, ``booking_id``, ``client_id``, ``client_name``, ``title``, ``pages``, ``size``, ``cover_type``, ``cover_color``, ``paper_type``, ``layflat``, ``photo_count``, ``proof_rounds``, ``proof_approved``, ``price_per_page``, ``cover_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``estimated_delivery_date``, ``copies``, ``studio``, ``booking``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Photography Album |
        """
        studio = studio or self.generate_photography_studio()
        booking = booking or self.generate_photography_booking(studio=studio)
        client = client or booking.get("client") or self.generate_photography_client(studio=studio)
        page_count = int(pages) if pages is not None else random.randint(20, 80)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        per_page = round(random.uniform(22, 65), 2)
        cover = cover_type or random.choice(["Hardcover", "Leather", "Linen", "Velvet", "Photo Cover", "Acrylic Cover", "Wood"])
        cover_fee = round(random.uniform(180, 650), 2)
        subtotal = round(per_page * page_count + cover_fee, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "album_id": f"phalb_{secrets.token_hex(4)}",
            "album_code": f"ALB-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "studio_id": studio.get("studio_id"),
            "booking_id": booking.get("booking_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "title": random.choice(["Wedding Story", "Family Memories", "Portrait Collection", "Year in Review", "Product Lookbook", "Event Highlights"]),
            "pages": page_count,
            "size": random.choice(["8x8", "10x10", "12x12", "8x12", "Square 20cm", "Square 30cm"]),
            "cover_type": cover,
            "cover_color": random.choice(["Ivory", "Black", "Navy", "Burgundy", "Gray", "Tan"]),
            "paper_type": random.choice(["Lustre", "Matte", "Silk", "Metallic"]),
            "layflat": random.choice([True, True, False]),
            "photo_count": random.randint(page_count, page_count * 3),
            "proof_rounds": random.randint(0, 2),
            "proof_approved": random.choice([True, True, False]),
            "price_per_page": per_page,
            "cover_fee": cover_fee,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "order_date": day.isoformat(),
            "estimated_delivery_date": (day + timedelta(days=random.choice([7, 10, 14, 21, 30]))).isoformat(),
            "copies": random.randint(1, 3),
            "studio": studio,
            "booking": booking,
            "client": client,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["draft", "proofing", "approved", "printing", "binding", "shipped", "delivered", "completed", "cancelled"]),
            "notes": random.choice(["", "Proof approved", "Ivory cover requested", "Rush delivery", "Extra copies"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Photography Membership")
    def generate_photography_membership(self, studio=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a studio membership with tier, fees, benefits, discount, VAT, total and validity.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``studio_id``, ``studio_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``mini_sessions_included``, ``discount_percent_on_bookings``, ``print_discount_percent``, ``studio_rental_hours_monthly``, ``priority_booking``, ``guest_passes``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Photography Membership |
        """
        studio = studio or self.generate_photography_studio()
        member_name = member_name or self._person()
        tier = tier if tier in self.MEMBERSHIP_TIERS else random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        annual = self.MEMBERSHIP_TIERS[tier]
        monthly = round(annual / 12.0, 2)
        subtotal = round(monthly * duration, 2)
        discount_pct = 15 if duration >= 12 else (5 if duration >= 6 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "membership_id": f"phmm_{secrets.token_hex(4)}",
            "membership_number": f"PHM-{random.randint(100000, 999999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "member_name": member_name,
            "tier": tier,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "monthly_fee": monthly,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "mini_sessions_included": {"Social": 1, "Family": 2, "Creative": 4, "Business": 6}.get(tier, 1),
            "discount_percent_on_bookings": {"Social": 5, "Family": 10, "Creative": 15, "Business": 20}.get(tier, 5),
            "print_discount_percent": {"Social": 5, "Family": 10, "Creative": 15, "Business": 20}.get(tier, 5),
            "studio_rental_hours_monthly": {"Social": 0, "Family": 2, "Creative": 4, "Business": 8}.get(tier, 0),
            "priority_booking": tier in ("Creative", "Business"),
            "guest_passes": {"Social": 1, "Family": 2, "Creative": 4, "Business": 6}.get(tier, 1),
            "studio": studio,
            "currency": studio.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Mini session included", "Booking discount", "Renewal reminder set", "Priority booking"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Photography Studio Invoice")
    def generate_photography_studio_invoice(self, studio=None, booking=None, shoot=None, print_order=None, studio_rental=None, album=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled photography invoice from bookings, shoots, prints, rentals, albums and memberships.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``shoot`` (default ``None``): Optional shoot value; the default or a generated value is used when omitted.
        - ``print_order`` (default ``None``): Optional print order value; the default or a generated value is used when omitted.
        - ``studio_rental`` (default ``None``): Optional studio rental value; the default or a generated value is used when omitted.
        - ``album`` (default ``None``): Optional album value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``studio_id``, ``studio_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``studio``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Photography Studio Invoice |
        """
        studio = studio or self.generate_photography_studio()
        items = []
        if booking:
            items.append({"description": f"Photography booking: {booking.get('package_name', '')}", "quantity": 1, "unit_price": float(booking.get("subtotal", 0.0))})
        if shoot and float(shoot.get("extra_editing_cost", 0.0) or 0.0) > 0:
            items.append({"description": f"Extra retouched photos ({shoot.get('extra_edited_photos', 0)})", "quantity": 1, "unit_price": float(shoot.get("extra_editing_cost", 0.0))})
        if print_order:
            items.append({"description": f"Print order: {print_order.get('quantity', 0)} x {print_order.get('print_size', '')}", "quantity": 1, "unit_price": float(print_order.get("subtotal", 0.0))})
            if float(print_order.get("delivery_fee", 0.0) or 0.0) > 0:
                items.append({"description": "Print delivery", "quantity": 1, "unit_price": float(print_order.get("delivery_fee", 0.0))})
        if studio_rental:
            items.append({"description": f"Studio rental ({studio_rental.get('duration_hours', 0)} hours)", "quantity": 1, "unit_price": float(studio_rental.get("subtotal", 0.0))})
        if album:
            items.append({"description": f"Photo album: {album.get('title', '')} ({album.get('pages', 0)} pages)", "quantity": 1, "unit_price": float(album.get("subtotal", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Photography session", "quantity": 1, "unit_price": 500.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"phi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-PHO-{random.randint(100000, 999999)}",
            "studio_id": studio.get("studio_id"),
            "studio_name": studio.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": studio.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "studio": studio,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Album included", "Print order included"]),
        }
        return self._merge_overrides(record, overrides)
