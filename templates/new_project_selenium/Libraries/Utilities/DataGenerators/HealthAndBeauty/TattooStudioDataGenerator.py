import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TattooStudioDataGenerator:
    """
    Robot Framework library for tattoo/piercing-studio test data: artists,
    tattoo designs, clients, consultations, appointments, consent forms,
    aftercare records and reviews.

    Examples:
    | ${artist}= | Generate Tattoo Artist | style="Fine Line" |
    | ${design}= | Generate Tattoo Design | style="Minimalist" |
    | ${appointment}= | Generate Tattoo Appointment | design=${design} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    STYLES = ["Fine Line", "Traditional", "Neo-Traditional", "Realism", "Blackwork", "Minimalist", "Tribal", "Script", "Geometric", "Watercolor", "Japanese", "Dotwork", "Illustrative", "Portrait", "Arabic Calligraphy"]
    PLACEMENTS = ["Forearm", "Upper Arm", "Wrist", "Shoulder", "Back", "Chest", "Ribs", "Thigh", "Calf", "Ankle", "Neck", "Finger", "Sternum", "Hand", "Leg"]
    SIZES = [("Micro", 3, 90), ("Small", 8, 180), ("Medium", 15, 350), ("Large", 25, 650), ("Half Sleeve", 45, 1200), ("Full Sleeve", 90, 2200), ("Back Piece", 120, 3200)]
    COLORS = ["Black & Grey", "Blackwork", "Color", "Red & Black", "White Ink", "Watercolor", "Gold Ink", "Minimal Black"]
    SKIN_TONES = ["Fair", "Light", "Medium", "Olive", "Tan", "Brown", "Dark"]
    STATUSES = ["inquiry", "consultation", "quoted", "deposit_paid", "scheduled", "scheduled", "in_progress", "completed", "completed", "no_show", "cancelled"]
    DESIGN_STATUSES = ["requested", "draft", "review", "revision", "approved", "approved", "tattooed", "archived", "rejected"]
    AFTERCARE_ISSUES = ["None", "None", "Mild redness", "Dryness", "Itching", "Minor scabbing", "Color fading in spots", "Possible infection", "Allergic reaction", "Healing uneven"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    PLACEMENT_OPTIONS = ["Forearm", "Upper Arm", "Wrist", "Shoulder", "Back", "Chest", "Ribs", "Thigh", "Calf", "Ankle", "Neck", "Hand", "Sternum", "Finger"]
    STUDIO_NAMES = ["Ink District", "Blackline Studio", "Desert Ink", "Riyadh Tattoo Collective", "Fine Line House", "Nomad Ink", "Al Noor Tattoo", "Skin Stories"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(TattooStudioDataGenerator.FIRST_NAMES)} {random.choice(TattooStudioDataGenerator.LAST_NAMES)}"

    @keyword("Get Tattoo Styles")
    def get_tattoo_styles(self):
        """Returns supported tattoo styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Tattoo Styles |
        """
        return list(self.STYLES)

    @keyword("Get Tattoo Placements")
    def get_tattoo_placements(self):
        """Returns supported body placement areas.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Tattoo Placements |
        """
        return list(self.PLACEMENTS)

    @keyword("Generate Tattoo Artist")
    def generate_tattoo_artist(self, name=None, style=None, experience_years=None, city=None, status=None):
        """Generates a tattoo artist with styles, portfolio, hygiene certs, rates and availability.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``artist_id``, ``artist_code``, ``name``, ``stage_name``, ``primary_style``, ``styles``, ``experience_years``, ``specialties``, ``city``, ``studio_id``, ``phone``, ``email``, ``instagram_handle``, ``portfolio_url``, ``hourly_rate``, ``minimum_charge``, ``day_rate``, ``deposit_requirement``, ``currency``, ``hygiene_certified``, ``bloodborne_pathogens_certified``, ``work_days``, ``books_open``, ``waitlist_weeks``, ``rating``, ``reviews_count``, ``appointments_completed``, ``guest_artist``, ``status``.

        Example:
        | ${result}= | Generate Tattoo Artist |
        """
        style = style or random.choice(self.STYLES)
        if style not in self.STYLES:
            style = random.choice(self.STYLES)
        years = int(experience_years) if experience_years is not None else random.randint(1, 20)
        name = name or self._person()
        return {
            "artist_id": f"tart_{secrets.token_hex(4)}",
            "artist_code": f"TA-{random.randint(1000, 9999)}",
            "name": name,
            "stage_name": random.choice([name, name.split()[0], f"{name.split()[0]} Ink", f"Artist {name.split()[0]}"]),
            "primary_style": style,
            "styles": list(dict.fromkeys([style] + random.sample(self.STYLES, k=random.randint(1, 3)))),
            "experience_years": years,
            "specialties": random.sample(["Fine line", "Realism", "Blackwork", "Cover-ups", "Large scale", "Color", "Portrait", "Script", "Minimalist"], k=random.randint(1, 3)),
            "city": city or random.choice(self.CITIES),
            "studio_id": f"tstd_{secrets.token_hex(3)}",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"artist_{secrets.token_hex(3)}@example.sa",
            "instagram_handle": f"@{name.split()[0].lower()}ink{random.randint(1, 99)}",
            "portfolio_url": f"https://portfolio.example.com/{secrets.token_hex(3)}",
            "hourly_rate": round(random.uniform(250, 1200), 2),
            "minimum_charge": round(random.uniform(300, 1000), 2),
            "day_rate": round(random.uniform(1500, 6000), 2),
            "deposit_requirement": round(random.uniform(200, 1000), 2),
            "currency": "SAR",
            "hygiene_certified": random.choice([True, True, True, False]),
            "bloodborne_pathogens_certified": random.choice([True, True, True, False]),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(3, 6)),
            "books_open": random.choice([True, True, False]),
            "waitlist_weeks": random.randint(0, 12),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(5, 800),
            "appointments_completed": random.randint(20, 3000),
            "guest_artist": random.choice([False, False, False, True]),
            "status": status or random.choice(["active", "active", "active", "guest", "on_leave", "inactive"]),
        }

    @keyword("Generate Tattoo Design")
    def generate_tattoo_design(self, artist=None, client=None, style=None, placement=None, size=None, status=None):
        """Generates a tattoo design with style, placement, size, description, quote and approval.

        Arguments:
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``placement`` (default ``None``): Optional body placement override.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``design_id``, ``design_code``, ``name``, ``style``, ``placement``, ``body_side``, ``size_category``, ``size_cm``, ``color_mode``, ``subject``, ``description``, ``custom_design``, ``reference_images_count``, ``artist_id``, ``artist_name``, ``client_id``, ``client_name``, ``estimated_sessions``, ``estimated_hours``, ``estimated_price``, ``deposit_required``, ``deposit_amount``, ``currency``, ``image_files_count``, ``created_date``, ``approval_deadline``, ``revision_count``, ``approved``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tattoo Design |
        """
        artist = artist or self.generate_tattoo_artist()
        style = style or artist.get("primary_style", random.choice(self.STYLES))
        if style not in self.STYLES:
            style = random.choice(self.STYLES)
        placement = placement or random.choice(self.PLACEMENTS)
        if placement not in self.PLACEMENTS:
            placement = random.choice(self.PLACEMENTS)
        if size:
            found = next((s for s in self.SIZES if str(size).lower() in s[0].lower()), None)
            size_name, size_cm, base_price = found or (str(size), random.uniform(3, 30), random.uniform(150, 1500))
        else:
            size_name, size_cm, base_price = random.choice(self.SIZES)
        design_price = round(float(base_price) * random.uniform(0.9, 1.3), 2)
        created = date.today() - timedelta(days=random.randint(0, 60))
        return {
            "design_id": f"tdes_{secrets.token_hex(4)}",
            "design_code": f"DSG-{random.randint(10000, 99999)}",
            "name": random.choice(["Moon Phrase", "Floral Bunch", "Compass", "Snake & Flower", "Geometric Lion", "Arabic Quote", "Minimal Wave", "Mountain Range", "Butterfly", "Skull & Rose", "Abstract Lines", "Family Date", "Eye of Protection", "Dagger & Rose", "Koi Fish"]),
            "style": style,
            "placement": placement,
            "body_side": random.choice(["Left", "Right", "Center", "Back"]),
            "size_category": size_name,
            "size_cm": round(float(size_cm), 1),
            "color_mode": random.choice(self.COLORS),
            "subject": random.choice(["Floral", "Animal", "Quote/Text", "Symbol", "Portrait", "Nature", "Geometric", "Abstract", "Traditional Motif"]),
            "description": f"{style} design of {random.choice(['floral elements', 'geometric shapes', 'Arabic calligraphy', 'a snake and flower', 'minimal lines', 'a mountain landscape'])} for the {placement.lower()}.",
            "custom_design": random.choice([True, True, False]),
            "reference_images_count": random.randint(0, 6),
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("name"),
            "client_id": (client or {}).get("client_id"),
            "client_name": (client or {}).get("name"),
            "estimated_sessions": random.choice([1, 1, 1, 2, 3, 4]),
            "estimated_hours": round(random.uniform(0.5, 8.0), 1),
            "estimated_price": design_price,
            "deposit_required": design_price > 500 and random.choice([True, False]),
            "deposit_amount": round(design_price * 0.25, 2),
            "currency": "SAR",
            "image_files_count": random.randint(1, 5),
            "created_date": created.isoformat(),
            "approval_deadline": (created + timedelta(days=random.choice([3, 5, 7]))).isoformat(),
            "revision_count": random.randint(0, 3),
            "approved": random.choice([True, False, None]),
            "status": status or random.choice(self.DESIGN_STATUSES),
            "notes": random.choice(["", "Client wants fine lines", "Add date in Arabic", "Keep minimal shading", "Touch-up may be needed"]),
        }

    @keyword("Generate Tattoo Client")
    def generate_tattoo_client(self, name=None, age=None, city=None, status=None):
        """Generates a tattoo client profile with skin tone, medical flags, preferences and consent.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``age`` (default ``None``): Optional age in years.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``client_id``, ``client_number``, ``name``, ``gender``, ``age``, ``birth_date``, ``phone``, ``email``, ``city``, ``skin_tone``, ``preferred_styles``, ``preferred_artist``, ``existing_tattoos``, ``first_tattoo``, ``pain_tolerance``, ``allergies``, ``medical_flags``, ``on_medication``, ``tattoo_cover_up_request``, ``budget_range``, ``deposit_credit``, ``loyalty_points``, ``referral_source``, ``consent_signed``, ``id_verified``, ``status``.

        Example:
        | ${result}= | Generate Tattoo Client |
        """
        gender = random.choice(["male", "female", "female"])
        age = int(age) if age is not None else random.randint(18, 65)
        first = random.choice(self.FIRST_NAMES)
        last = random.choice(self.LAST_NAMES)
        name = name or f"{first} {last}"
        return {
            "client_id": f"tcli_{secrets.token_hex(4)}",
            "client_number": f"TC-{random.randint(100000, 999999)}",
            "name": name,
            "gender": gender,
            "age": age,
            "birth_date": (date.today() - timedelta(days=age * 365 + random.randint(0, 364))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"client_{secrets.token_hex(3)}@example.sa",
            "city": city or random.choice(self.CITIES),
            "skin_tone": random.choice(self.SKIN_TONES),
            "preferred_styles": random.sample(self.STYLES, k=random.randint(1, 3)),
            "preferred_artist": self._person(),
            "existing_tattoos": random.randint(0, 15),
            "first_tattoo": random.choice([True, False]),
            "pain_tolerance": random.choice(["low", "moderate", "moderate", "high"]),
            "allergies": random.sample(["Latex", "Ink pigment", "Antiseptic", "Lidocaine", "None"], k=1),
            "medical_flags": random.sample(["None", "None", "Diabetes", "Blood thinner", "Pregnant", "Psoriasis", "Keloid tendency", "Heart condition", "Hepatitis"], k=random.randint(1, 2)),
            "on_medication": random.choice([False, False, True]),
            "tattoo_cover_up_request": random.choice([False, False, False, True]),
            "budget_range": random.choice(["Under 500", "500-1500", "1500-3000", "3000-6000", "6000+"]),
            "deposit_credit": round(random.uniform(0, 500), 2),
            "loyalty_points": random.randint(0, 1000),
            "referral_source": random.choice(["Instagram", "Friend", "Google", "TikTok", "Walk-in", "Returning"]),
            "consent_signed": random.choice([True, True, False]),
            "id_verified": random.choice([True, True, False]),
            "status": status or random.choice(["active", "active", "active", "new", "inactive", "blacklisted"]),
        }

    @keyword("Generate Tattoo Consultation")
    def generate_tattoo_consultation(self, client=None, artist=None, design=None, days_from_now=None, status=None):
        """Generates a tattoo consultation with date, duration, brief, deposit and outcome.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``design`` (default ``None``): Optional tattoo design dictionary used to link fields.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_number``, ``client_id``, ``client_name``, ``client_phone``, ``artist_id``, ``artist_name``, ``design_id``, ``design_name``, ``consultation_date``, ``start_time``, ``duration_minutes``, ``type``, ``brief``, ``placement_discussed``, ``size_discussed``, ``reference_images_received``, ``deposit_quoted``, ``deposit_collected``, ``booking_followed``, ``medical_screening_done``, ``age_id_checked``, ``skin_suitability_discussed``, ``aftercare_explained``, ``outcome``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tattoo Consultation |
        """
        client = client or self.generate_tattoo_client()
        artist = artist or self.generate_tattoo_artist()
        design = design or self.generate_tattoo_design(artist=artist, client=client)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 3, 5, 7, 14]))
        hour = random.choice([11, 12, 13, 14, 15, 16, 17, 18])
        duration = random.choice([15, 20, 30, 45, 60])
        deposit = round(float(design.get("estimated_price", 800)) * 0.2, 2)
        return {
            "consultation_id": f"tcon_{secrets.token_hex(4)}",
            "consultation_number": f"CONS-{random.randint(100000, 999999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "client_phone": client.get("phone"),
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("name"),
            "design_id": design.get("design_id"),
            "design_name": design.get("name"),
            "consultation_date": day.isoformat(),
            "start_time": f"{hour:02d}:{random.choice(['00', '15', '30'])}",
            "duration_minutes": duration,
            "type": random.choice(["In-person", "Video Call", "Phone", "Walk-in"]),
            "brief": random.choice(["Minimal line tattoo on forearm", "Floral shoulder piece", "Arabic calligraphy on arm", "Cover-up consultation", "Half sleeve planning", "Small wrist symbol"]),
            "placement_discussed": design.get("placement", random.choice(self.PLACEMENTS)),
            "size_discussed": design.get("size_category", random.choice([s[0] for s in self.SIZES])),
            "reference_images_received": random.randint(0, 8),
            "deposit_quoted": deposit,
            "deposit_collected": random.choice([True, True, False]),
            "booking_followed": random.choice([True, True, False]),
            "medical_screening_done": random.choice([True, True, False]),
            "age_id_checked": client.get("age", 20) >= 18 and random.choice([True, True, False]),
            "skin_suitability_discussed": random.choice([True, True, False]),
            "aftercare_explained": random.choice([True, True, False]),
            "outcome": random.choice(["Booked appointment", "Booked appointment", "Needs design revision", "Client considering", "Referral to specialist", "Declined - medical reason"]),
            "currency": "SAR",
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "no_show", "cancelled"]),
            "notes": random.choice(["", "Client wants fine lines", "Sensitive skin", "Prefers Saturdays", "Bring reference printout", "Discuss cover-up options"]),
        }

    @keyword("Generate Tattoo Appointment")
    def generate_tattoo_appointment(self, client=None, artist=None, design=None, days_from_now=None, status=None):
        """Generates a tattoo appointment with schedule, duration, price, deposit, seat and status.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``design`` (default ``None``): Optional tattoo design dictionary used to link fields.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``booking_reference``, ``client_id``, ``client_name``, ``client_phone``, ``artist_id``, ``artist_name``, ``studio_name``, ``city``, ``design_id``, ``design_name``, ``style``, ``placement``, ``appointment_date``, ``start_time``, ``duration_hours``, ``seat_room``, ``price``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``session_number``, ``total_sessions_planned``, ``numbing_cream``, ``skin_prepared``, ``second_artist_assist``, ``break_minutes``, ``touch_up_included``, ``touch_up_window_days``, ``aftercare_kit_provided``, ``consent_form_signed``, ``age_verified``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Tattoo Appointment |
        """
        client = client or self.generate_tattoo_client()
        artist = artist or self.generate_tattoo_artist()
        design = design or self.generate_tattoo_design(artist=artist, client=client)
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14, 30]))
        start_hour = random.choice([11, 12, 13, 14, 15, 16, 17, 18])
        duration = random.choice([1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0])
        price = round(float(design.get("estimated_price", 800)) * random.uniform(0.95, 1.25), 2)
        deposit = round(price * 0.25, 2)
        return {
            "appointment_id": f"tapp_{secrets.token_hex(5)}",
            "booking_reference": f"TAT-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "client_phone": client.get("phone"),
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("name"),
            "studio_name": random.choice(self.STUDIO_NAMES),
            "city": client.get("city", random.choice(self.CITIES)),
            "design_id": design.get("design_id"),
            "design_name": design.get("name"),
            "style": design.get("style"),
            "placement": design.get("placement"),
            "appointment_date": day.isoformat(),
            "start_time": f"{start_hour:02d}:{random.choice(['00', '15', '30'])}",
            "duration_hours": duration,
            "seat_room": random.choice(["Station 1", "Station 2", "Station 3", "Private Room", "Guest Artist Booth"]),
            "price": price,
            "deposit_paid": deposit,
            "balance_due": round(price - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Bank Transfer"]),
            "payment_status": random.choice(["deposit_paid", "deposit_paid", "paid", "paid", "pending"]),
            "session_number": random.randint(1, 4),
            "total_sessions_planned": random.randint(1, 4),
            "numbing_cream": random.choice([False, False, True]),
            "skin_prepared": random.choice([True, True, False]),
            "second_artist_assist": random.choice([False, False, False, True]),
            "break_minutes": random.choice([0, 5, 10, 15]),
            "touch_up_included": random.choice([True, False]),
            "touch_up_window_days": 90 if random.random() < 0.5 else None,
            "aftercare_kit_provided": random.choice([True, True, False]),
            "consent_form_signed": random.choice([True, True, True, False]),
            "age_verified": client.get("age", 20) >= 18 and random.choice([True, True, True, False]),
            "status": status or random.choice(self.STATUSES),
            "notes": random.choice(["", "Client nervous", "Eat before session", "Bring reference photos", "Expect 2 sessions", "Sensitive skin - mild products"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
        }

    @keyword("Generate Tattoo Consent Form")
    def generate_tattoo_consent_form(self, client=None, artist=None, appointment=None, signed=None, status=None):
        """Generates a tattoo consent form with declarations, medical answers and signature status.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``signed`` (default ``None``): Optional consent signature state override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``consent_id``, ``form_number``, ``client_id``, ``client_name``, ``age``, ``id_number``, ``artist_id``, ``artist_name``, ``appointment_id``, ``design_description``, ``placement``, ``medical_answers``, ``declarations``, ``photo_consent``, ``guardian_required``, ``guardian_present``, ``signed``, ``signed_at``, ``signature_method``, ``witness_name``, ``version``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Tattoo Consent Form |
        """
        client = client or self.generate_tattoo_client()
        artist = artist or self.generate_tattoo_artist()
        appointment = appointment or {}
        signed_flag = bool(signed) if signed is not None else random.choice([True, True, False])
        declarations = [
            "I confirm I am 18 years or older and have provided valid ID.",
            "I have disclosed all medical conditions, medications and allergies.",
            "I understand tattoo/piercing is permanent and results may vary.",
            "I have received aftercare instructions and understand healing risks.",
            "I consent to photographs for studio portfolio (optional).",
            "I understand the deposit is non-refundable within 48 hours of appointment.",
            "I confirm I am not under the influence of alcohol or drugs.",
        ]
        return {
            "consent_id": f"tcf_{secrets.token_hex(4)}",
            "form_number": f"CF-{random.randint(100000, 999999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "age": client.get("age"),
            "id_number": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("name"),
            "appointment_id": appointment.get("appointment_id"),
            "design_description": (appointment.get("design_name") or "Custom design"),
            "placement": (appointment.get("placement") or random.choice(self.PLACEMENTS)),
            "medical_answers": {
                "diabetes": random.choice([False, False, False, True]),
                "bleeding_disorder": random.choice([False, False, False, True]),
                "pregnant": random.choice([False, False, False, True]),
                "epilepsy": random.choice([False, False, False, True]),
                "hepatitis": random.choice([False, False, False, True]),
                "heart_condition": random.choice([False, False, False, True]),
                "skin_condition": random.choice([False, False, False, True]),
                "allergies": random.sample(["Latex", "Lidocaine", "Metal", "Ink pigment", "None"], k=1),
                "on_medication": random.choice([False, False, True]),
                "alcohol_or_drugs": random.choice([False, False, False, True]),
            },
            "declarations": declarations,
            "photo_consent": random.choice([True, True, False]),
            "guardian_required": client.get("age", 20) < 18,
            "guardian_present": client.get("age", 20) < 18 and random.choice([True, False]),
            "signed": signed_flag,
            "signed_at": self._iso(self._now() - timedelta(hours=random.randint(1, 100))) if signed_flag else None,
            "signature_method": random.choice(["Digital", "Paper", "Tablet"]) if signed_flag else None,
            "witness_name": self._person() if signed_flag else None,
            "version": "v2.1",
            "status": status or ("signed" if signed_flag else random.choice(["pending", "pending", "declined", "expired"])),
            "notes": random.choice(["", "Client asked questions about healing", "Medical flag reviewed", "Deposit policy explained"]),
        }

    @keyword("Generate Aftercare Follow-Up")
    def generate_aftercare_followup(self, appointment=None, client=None, issue=None, days_after=None, status=None):
        """Generates a tattoo aftercare follow-up with healing assessment, issue and advice.

        Arguments:
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``issue`` (default ``None``): Optional issue description override.
        - ``days_after`` (default ``None``): Optional number of days after the appointment for the follow-up.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``followup_id``, ``followup_number``, ``appointment_id``, ``client_id``, ``client_name``, ``artist_name``, ``design_name``, ``placement``, ``followup_date``, ``day_after_procedure``, ``healing_status``, ``issue``, ``photos_received``, ``redness_level``, ``swelling_level``, ``scabbing``, ``itching``, ``infection_signs``, ``advice_given``, ``product_recommended``, ``medical_referral``, ``touch_up_needed``, ``touch_up_booked``, ``satisfaction_rating``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Aftercare Follow-Up |
        """
        appointment = appointment or self.generate_tattoo_appointment()
        client = client or {"client_id": appointment.get("client_id"), "name": appointment.get("client_name")}
        issue = issue or random.choice(self.AFTERCARE_ISSUES)
        if issue not in self.AFTERCARE_ISSUES:
            issue = random.choice(self.AFTERCARE_ISSUES)
        day = date.today() + timedelta(days=int(days_after) if days_after is not None else random.choice([1, 3, 7, 14, 30]))
        healing = "excellent" if issue == "None" else ("good" if issue in ("Mild redness", "Dryness", "Itching", "Minor scabbing") else random.choice(["fair", "poor"]))
        return {
            "followup_id": f"tfu_{secrets.token_hex(4)}",
            "followup_number": f"FU-{random.randint(100000, 999999)}",
            "appointment_id": appointment.get("appointment_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name") or appointment.get("client_name"),
            "artist_name": appointment.get("artist_name"),
            "design_name": appointment.get("design_name"),
            "placement": appointment.get("placement"),
            "followup_date": day.isoformat(),
            "day_after_procedure": int(days_after) if days_after is not None else (day - date.fromisoformat(str(appointment.get("appointment_date", date.today().isoformat()))[:10])).days,
            "healing_status": healing,
            "issue": issue,
            "photos_received": random.randint(0, 5) if random.random() < 0.7 else 0,
            "redness_level": random.choice(["none", "mild", "moderate", "severe"]),
            "swelling_level": random.choice(["none", "none", "mild", "moderate"]),
            "scabbing": random.choice([False, False, True]),
            "itching": random.choice([False, False, True]),
            "infection_signs": issue in ("Possible infection", "Allergic reaction"),
            "advice_given": random.sample(["Keep clean and dry", "Apply thin layer of ointment", "Avoid sun exposure", "Do not scratch", "Avoid swimming/sauna", "Contact studio if fever starts", "Book touch-up at 6 weeks"], k=random.randint(2, 4)),
            "product_recommended": random.choice(["Fragrance-free moisturizer", "Antibacterial ointment", "Tattoo aftercare balm", "Saline wash", "None"]),
            "medical_referral": issue in ("Possible infection", "Allergic reaction") and random.choice([True, False]),
            "touch_up_needed": random.choice([False, False, True]),
            "touch_up_booked": False,
            "satisfaction_rating": random.randint(3, 5) if issue == "None" else random.randint(1, 4),
            "status": status or ("healed" if issue == "None" and random.random() < 0.5 else random.choice(["contacted", "contacted", "healing", "needs_check", "resolved", "escalated"])),
            "notes": random.choice(["", "Client happy with healing", "Advised to visit pharmacy", "Photo sent to artist", "Booked touch-up"]),
        }

    @keyword("Generate Tattoo Review")
    def generate_tattoo_review(self, artist=None, appointment=None, client_name=None, rating=None):
        """Generates a tattoo studio review with ratings, comment and recommendation.

        Arguments:
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``client_name`` (default ``None``): Optional client name value used to override the generated default; a realistic value is chosen when omitted.
        - ``rating`` (default ``None``): Optional review/test rating override.

        Returns:
        Dictionary with keys: ``review_id``, ``artist_id``, ``artist_name``, ``appointment_id``, ``client_name``, ``rating``, ``artistry_rating``, ``cleanliness_rating``, ``professionalism_rating``, ``value_rating``, ``comment``, ``recommended``, ``would_return``, ``tattoo_style``, ``placement``, ``photos_shared``, ``verified_client``, ``helpful_count``, ``created_at``, ``studio_response``, ``status``.

        Example:
        | ${result}= | Generate Tattoo Review |
        """
        artist = artist or self.generate_tattoo_artist()
        rating = int(rating) if rating is not None else random.choice([2, 3, 4, 4, 5, 5, 5])
        comments = {
            1: ["Very unhappy with hygiene and result.", "Artist did not follow design."],
            2: ["Decent line work but rushed session.", "Studio was not clean enough."],
            3: ["Good tattoo, average experience.", "Fair price and decent work."],
            4: ["Love my tattoo and great atmosphere!", "Artist was professional and skilled.", "Clean studio and friendly staff."],
            5: ["Best tattoo studio in town!", "Absolutely love the result, highly recommended!", "Amazing artist and perfect line work!"],
        }
        return {
            "review_id": f"trv_{secrets.token_hex(4)}",
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("name"),
            "appointment_id": (appointment or {}).get("appointment_id"),
            "client_name": client_name or self._person(),
            "rating": rating,
            "artistry_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "cleanliness_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "professionalism_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "value_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "comment": random.choice(comments.get(rating, comments[4])),
            "recommended": rating >= 4,
            "would_return": rating >= 3,
            "tattoo_style": random.choice(self.STYLES),
            "placement": random.choice(self.PLACEMENTS),
            "photos_shared": random.randint(0, 5),
            "verified_client": random.choice([True, True, False]),
            "helpful_count": random.randint(0, 200),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 90))),
            "studio_response": random.choice([None, None, "Thank you for the feedback!", "We are glad you love your tattoo!", "Please contact us to discuss your concerns."]),
            "status": random.choice(["published", "published", "pending_moderation", "hidden"]),
        }
