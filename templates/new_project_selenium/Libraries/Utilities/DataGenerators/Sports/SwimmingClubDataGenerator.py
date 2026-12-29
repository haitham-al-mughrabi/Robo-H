import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SwimmingClubDataGenerator:
    """
    Robot Framework library for swimming-club test data: clubs, swimmers,
    coaches, pools, lane bookings, swim meets, entries, training sessions,
    memberships and invoices.

    Generators are dynamic, derive lane-booking and training totals, meet
    fees, membership discounts and invoice totals from linked records and accept
    optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Swimming Club | city=Riyadh |
    | ${swimmer}= | Generate Swimmer | stroke=Freestyle |
    | ${booking}= | Generate Lane Booking | duration_minutes=90 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    STROKES = ["Freestyle", "Backstroke", "Breaststroke", "Butterfly", "Individual Medley", "Open Water", "Diving", "Water Polo"]
    POOL_TYPES = ["25m Indoor", "50m Olympic", "Outdoor", "Teaching Pool", "Diving Pool", "Warm-up Pool", "Saltwater"]
    LEVELS = ["Beginner", "Novice", "Intermediate", "Advanced", "Competitive", "Elite", "Junior", "Masters"]
    MEMBERSHIP_TIERS = {"Social": 400.0, "Recreational": 1200.0, "Competitive": 2800.0, "Junior": 900.0, "Elite": 5200.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Sports City", "Al Sahafah"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Riyadh Swim Club", "Blue Waves", "Aqua Dolphins", "Al Noor Swimming", "Splash Academy", "Fast Lane Swim", "Gulf Swimmers", "Desert Aquatics"]

    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self, dt): return dt.isoformat().replace("+00:00", "Z")
    @staticmethod
    def _person(): return f"{random.choice(SwimmingClubDataGenerator.FIRST_NAMES)} {random.choice(SwimmingClubDataGenerator.LAST_NAMES)}"
    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self, days_from_now):
        return self._now().date() + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Swimming Club Stroke Types")
    def get_swimming_club_stroke_types(self):
        """Returns supported swimming stroke and discipline types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Swimming Club Stroke Types |
        """
        return list(self.STROKES)

    @keyword("Get Swimming Club Pool Types")
    def get_swimming_club_pool_types(self):
        """Returns supported swimming pool types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Swimming Club Pool Types |
        """
        return list(self.POOL_TYPES)

    @keyword("Generate Swimming Club")
    def generate_swimming_club(self, name=None, city=None, status=None, overrides=None):
        """Generates a swimming club with pools, swimmers, coaches, facilities, tiers and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``pools_count``, ``pool_types``, ``lanes_count``, ``swimmers_count``, ``coaches_count``, ``members_count``, ``strokes``, ``levels``, ``membership_tiers``, ``heated_pool``, ``diving_boards``, ``kids_program``, ``adult_lessons``, ``competitive_team``, ``masters_program``, ``gym``, ``sauna``, ``cafe``, ``spectator_seating``, ``parking_spaces``, ``coaching_price_per_hour``, ``lane_hourly_rate``, ``membership_annual``, ``meets_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swimming Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        record = {
            "club_id": f"swc2_{secrets.token_hex(4)}", "club_code": f"SWM-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name, "president_name": self._person(), "head_coach": self._person(), "club_manager": self._person(),
            "city": city, "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Sports City Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}", "email": f"info_{secrets.token_hex(3)}@swimclub.example.sa",
            "website": f"https://www.swim_{secrets.token_hex(2)}.example.sa",
            "pools_count": random.randint(1, 6), "pool_types": random.sample(self.POOL_TYPES, k=random.randint(1, 4)),
            "lanes_count": random.randint(4, 20), "swimmers_count": random.randint(40, 800), "coaches_count": random.randint(1, 14),
            "members_count": random.randint(50, 1200), "strokes": random.sample(self.STROKES, k=random.randint(3, 6)),
            "levels": random.sample(self.LEVELS, k=random.randint(4, 7)), "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "heated_pool": random.choice([True, True, False]), "diving_boards": random.choice([True, False]),
            "kids_program": random.choice([True, True, False]), "adult_lessons": random.choice([True, True, False]),
            "competitive_team": random.choice([True, True, False]), "masters_program": random.choice([True, False]),
            "gym": random.choice([True, False]), "sauna": random.choice([True, False]), "cafe": random.choice([True, False]),
            "spectator_seating": random.randint(20, 400), "parking_spaces": random.randint(20, 250),
            "coaching_price_per_hour": round(random.uniform(100, 450), 2), "lane_hourly_rate": round(random.uniform(40, 180), 2),
            "membership_annual": self.MEMBERSHIP_TIERS["Competitive"], "meets_per_year": random.randint(2, 16),
            "opening_hours": random.choice(["06:00-22:00", "05:30-23:00", "07:00-21:00", "24 hours"]),
            "staff_count": random.randint(5, 70), "rating": round(random.uniform(4.0, 4.9), 1), "reviews_count": random.randint(10, 1300),
            "currency": "SAR", "status": status or random.choice(["open", "open", "open", "training", "meet_day", "maintenance", "closed"]),
            "notes": random.choice(["", "Heated pool", "Competitive team", "Kids program", "Masters squad"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Swimmer")
    def generate_swimmer(self, club=None, name=None, level=None, stroke=None, status=None, overrides=None):
        """Generates a swimmer with level, favorite stroke, personal bests, squad and contact details.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``stroke`` (default ``None``): Optional stroke value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``swimmer_id``, ``swimmer_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``level``, ``favorite_stroke``, ``age``, ``age_group``, ``gender``, ``personal_best_50m_seconds``, ``personal_best_100m_seconds``, ``squad``, ``sessions_per_week``, ``membership_tier``, ``goggles_brand``, ``joined_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swimmer |
        """
        club = club or self.generate_swimming_club()
        name = name or self._person()
        level = level or random.choice(club.get("levels", self.LEVELS))
        record = {
            "swimmer_id": f"swp_{secrets.token_hex(4)}", "swimmer_code": f"SWM-P-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"), "club_name": club.get("name"), "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@swimmer.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "level": level, "favorite_stroke": stroke or random.choice(club.get("strokes", self.STROKES)),
            "age": random.randint(6, 72), "age_group": random.choice(["U8", "U10", "U12", "U14", "U16", "U18", "Senior", "Masters"]),
            "gender": random.choice(["Male", "Female"]), "personal_best_50m_seconds": round(random.uniform(24.5, 75.0), 2),
            "personal_best_100m_seconds": round(random.uniform(55.0, 160.0), 2),
            "squad": random.choice(["Learn to Swim", "Junior Squad", "Age Group", "Senior Squad", "Masters", "Triathlon"]),
            "sessions_per_week": random.randint(1, 8), "membership_tier": random.choice(["Junior", "Social", "Recreational", "Competitive", "Elite"]),
            "goggles_brand": random.choice(["Speedo", "Arena", "TYR", "Finis", "Dolphin", "Nike"]),
            "joined_date": (self._now().date() - timedelta(days=random.randint(20, 1800))).isoformat(),
            "club": club, "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "competing", "training", "inactive"]),
            "notes": random.choice(["", "Competitive squad", "Open water swimmer", "Junior talent", "Masters swimmer"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Swimming Coach")
    def generate_swimming_coach(self, club=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a swimming coach with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``swimmers_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swimming Coach |
        """
        club = club or self.generate_swimming_club()
        name = name or self._person()
        record = {
            "coach_id": f"swg_{secrets.token_hex(4)}", "coach_code": f"COACH-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"), "club_name": club.get("name"), "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@coach.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Freestyle Technique", "Butterfly", "Breaststroke", "Backstroke", "Starts & Turns", "Junior Development", "Masters Training", "Open Water", "Diving", "Endurance"]),
            "certifications": random.sample(["Swim Coach Level 1", "Swim Coach Level 2", "Swim Coach Level 3", "First Aid", "Lifeguard", "Strength & Conditioning", "Open Water Safety"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 28), "swimmers_coached": random.randint(10, 500),
            "languages": random.sample(["Arabic", "English", "French", "Russian", "Chinese"], k=random.randint(1, 3)),
            "hourly_rate": float(club.get("coaching_price_per_hour", 220.0)), "rating": round(random.uniform(4.1, 5.0), 1),
            "club": club, "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "coaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Junior specialist", "Masters coach", "Starts & turns expert", "Bilingual"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Swimming Facility Pool")
    def generate_swimming_facility_pool(self, club=None, name=None, pool_type=None, length_m=None, lanes=None, status=None, overrides=None):
        """Generates a swimming pool with type, dimensions, lanes, temperature, condition and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``pool_type`` (default ``None``): Optional pool type override.
        - ``length_m`` (default ``None``): Optional length m value; the default or a generated value is used when omitted.
        - ``lanes`` (default ``None``): Optional lanes value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``pool_id``, ``pool_code``, ``club_id``, ``club_name``, ``name``, ``pool_type``, ``length_m``, ``width_m``, ``depth_m``, ``lanes``, ``indoor``, ``heated``, ``temperature_c``, ``water_type``, ``lighting``, ``starting_blocks``, ``touch_pads``, ``wheelchair_accessible``, ``condition``, ``last_maintenance_date``, ``next_maintenance_date``, ``hourly_rate``, ``bookings_this_month``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swimming Facility Pool |
        """
        club = club or self.generate_swimming_club()
        pool_type = pool_type or random.choice(club.get("pool_types", self.POOL_TYPES))
        length = int(length_m) if length_m is not None else random.choice([15, 20, 25, 50])
        lane_count = int(lanes) if lanes is not None else random.choice([4, 6, 8, 10])
        name = name or f"{pool_type} Pool"
        last_maint = self._date_from_days(-random.randint(1, 120))
        record = {
            "pool_id": f"swpl_{secrets.token_hex(4)}", "pool_code": f"POOL-{random.randint(1, 99):02d}",
            "club_id": club.get("club_id"), "club_name": club.get("name"), "name": name, "pool_type": pool_type,
            "length_m": length, "width_m": random.choice([10, 12.5, 15, 21, 25]), "depth_m": random.choice([1.2, 1.5, 1.8, 2.0, 3.0]),
            "lanes": lane_count, "indoor": "Indoor" in str(pool_type) or "Teaching" in str(pool_type) or "Warm-up" in str(pool_type),
            "heated": random.choice([True, True, False]), "temperature_c": round(random.uniform(26.0, 29.5), 1),
            "water_type": "Saltwater" if "Saltwater" in str(pool_type) else random.choice(["Chlorinated", "Chlorinated", "Ozone", "UV"]),
            "lighting": random.choice([True, True, True, False]), "starting_blocks": random.choice([True, True, False]),
            "touch_pads": random.choice([True, False]), "wheelchair_accessible": random.choice([True, False]),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Fair"]),
            "last_maintenance_date": last_maint.isoformat(), "next_maintenance_date": (last_maint + timedelta(days=random.choice([60, 120, 180]))).isoformat(),
            "hourly_rate": float(club.get("lane_hourly_rate", 80.0)), "bookings_this_month": random.randint(0, 220),
            "club": club, "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "in_use", "booked", "maintenance", "closed"]),
            "notes": random.choice(["", "Olympic size", "Teaching pool", "Heated water", "Competition ready"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Lane Booking")
    def generate_lane_booking(self, club=None, pool=None, swimmer=None, booking_date=None, duration_minutes=None, lanes=None, status=None, overrides=None):
        """Generates a lane booking with duration, lane count, hourly rate, subtotal, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``pool`` (default ``None``): Optional swimming pool dictionary used to link fields.
        - ``swimmer`` (default ``None``): Optional swimmer value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``lanes`` (default ``None``): Optional lanes value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``pool_id``, ``pool_name``, ``swimmer_id``, ``swimmer_name``, ``date``, ``start_time``, ``duration_minutes``, ``lanes``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``swimmers_count``, ``coach_included``, ``equipment_rental``, ``payment_method``, ``paid``, ``club``, ``pool``, ``swimmer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Lane Booking |
        """
        club = club or self.generate_swimming_club()
        pool = pool or self.generate_swimming_facility_pool(club=club)
        swimmer = swimmer or self.generate_swimmer(club=club)
        day = date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([60, 90, 120])
        lane_count = int(lanes) if lanes is not None else random.randint(1, 4)
        hourly = float(pool.get("hourly_rate", 80.0))
        subtotal = round(hourly * duration / 60.0 * lane_count, 2)
        discount_pct = 10 if duration >= 120 or lane_count >= 2 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "booking_id": f"swbk_{secrets.token_hex(4)}", "booking_code": f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"), "pool_id": pool.get("pool_id"), "pool_name": pool.get("name"),
            "swimmer_id": swimmer.get("swimmer_id"), "swimmer_name": swimmer.get("name"), "date": day.isoformat(),
            "start_time": random.choice(["06:00", "07:00", "08:00", "16:00", "17:00", "18:00", "19:00", "20:00"]),
            "duration_minutes": duration, "lanes": lane_count, "hourly_rate": hourly, "subtotal": subtotal,
            "discount_percent": discount_pct, "discount_amount": discount, "vat_percent": 15.0, "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2), "swimmers_count": random.randint(1, 8),
            "coach_included": random.choice([True, False]), "equipment_rental": random.choice([True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash", "Online"]), "paid": random.choice([True, True, False]),
            "club": club, "pool": pool, "swimmer": swimmer, "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["booked", "booked", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Lane reserved", "Equipment requested", "Early morning swim", "Evening training"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Swim Meet")
    def generate_swim_meet(self, club=None, pool=None, name=None, start_date=None, days=None, participants=None, status=None, overrides=None):
        """Generates a swim meet with dates, events, participants, entry fees, pool fees and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``pool`` (default ``None``): Optional swimming pool dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``meet_id``, ``meet_code``, ``club_id``, ``club_name``, ``pool_id``, ``pool_name``, ``name``, ``start_date``, ``end_date``, ``days``, ``participants``, ``events_count``, ``entry_fee_per_event``, ``max_events_per_swimmer``, ``total_entry_fees``, ``prize_budget``, ``distances_m``, ``strokes``, ``officials_count``, ``timing_system``, ``live_results``, ``sanctioned``, ``pool``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swim Meet |
        """
        club = club or self.generate_swimming_club()
        pool = pool or self.generate_swimming_facility_pool(club=club)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = int(days) if days is not None else random.choice([1, 2, 3])
        count = int(participants) if participants is not None else random.choice([16, 32, 64, 128, 256])
        entry = round(random.uniform(30, 200), 2)
        events_count = random.randint(4, 20)
        record = {
            "meet_id": f"swm_{secrets.token_hex(4)}", "meet_code": f"MEET-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"), "club_name": club.get("name"), "pool_id": pool.get("pool_id"), "pool_name": pool.get("name"),
            "name": name or f"{random.choice(['Open', 'Junior', 'Club', 'National', 'Masters', 'Ramadan'])} Swimming Championship",
            "start_date": day.isoformat(), "end_date": (day + timedelta(days=duration - 1)).isoformat(), "days": duration,
            "participants": count, "events_count": events_count, "entry_fee_per_event": entry, "max_events_per_swimmer": random.randint(2, 6),
            "total_entry_fees": round(entry * count, 2), "prize_budget": round(random.uniform(1000, 12000), 2),
            "distances_m": random.sample([50, 100, 200, 400, 800, 1500], k=random.randint(2, 5)),
            "strokes": random.sample(club.get("strokes", self.STROKES), k=min(len(club.get("strokes", self.STROKES)), random.randint(2, 5))),
            "officials_count": random.randint(4, 30), "timing_system": random.choice(["Automatic", "Manual", "Semi-Automatic"]),
            "live_results": random.choice([True, True, False]), "sanctioned": random.choice([True, True, False]),
            "pool": pool, "club": club, "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["planned", "entries_open", "entries_closed", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Sanctioned event", "Automatic timing", "Live results", "Qualifying meet"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Swim Meet Entry")
    def generate_swim_meet_entry(self, club=None, meet=None, swimmer=None, event_name=None, entry_date=None, status=None, overrides=None):
        """Generates a meet entry with event, seed time, heat, lane, fee, payment state and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``meet`` (default ``None``): Optional meet value; the default or a generated value is used when omitted.
        - ``swimmer`` (default ``None``): Optional swimmer value; the default or a generated value is used when omitted.
        - ``event_name`` (default ``None``): JavaScript event name to dispatch (for example ``click``).
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``club_id``, ``meet_id``, ``meet_name``, ``swimmer_id``, ``swimmer_name``, ``date``, ``event_name``, ``distance_m``, ``stroke``, ``seed_time_seconds``, ``heat``, ``lane``, ``entry_fee``, ``paid``, ``payment_method``, ``waiver_signed``, ``club``, ``meet``, ``swimmer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swim Meet Entry |
        """
        club = club or self.generate_swimming_club()
        meet = meet or self.generate_swim_meet(club=club)
        swimmer = swimmer or self.generate_swimmer(club=club)
        day = date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        distance = random.choice([50, 100, 200, 400])
        stroke = random.choice(meet.get("strokes", self.STROKES))
        record = {
            "entry_id": f"swme_{secrets.token_hex(4)}", "entry_code": f"ENT-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"), "meet_id": meet.get("meet_id"), "meet_name": meet.get("name"),
            "swimmer_id": swimmer.get("swimmer_id"), "swimmer_name": swimmer.get("name"), "date": day.isoformat(),
            "event_name": event_name or f"{distance}m {stroke}", "distance_m": distance, "stroke": stroke,
            "seed_time_seconds": round(random.uniform(28.0, 180.0), 2), "heat": random.randint(1, 12), "lane": random.randint(1, 8),
            "entry_fee": float(meet.get("entry_fee_per_event", 50.0)), "paid": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]), "waiver_signed": random.choice([True, True, False]),
            "club": club, "meet": meet, "swimmer": swimmer, "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["registered", "registered", "confirmed", "confirmed", "scratched", "no_show"]),
            "notes": random.choice(["", "Paid entry", "Heat seeded", "Season best target", "Needs lane assignment"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Swimming Training Session")
    def generate_swimming_training_session(self, club=None, coach=None, pool=None, swimmer=None, session_date=None, duration_minutes=None, distance_m=None, status=None, overrides=None):
        """Generates a training session with coach, pool, duration, distance, costs, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``pool`` (default ``None``): Optional swimming pool dictionary used to link fields.
        - ``swimmer`` (default ``None``): Optional swimmer value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``distance_m`` (default ``None``): Optional distance m value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``pool_id``, ``pool_name``, ``swimmer_id``, ``swimmer_name``, ``date``, ``start_time``, ``duration_minutes``, ``distance_m``, ``focus``, ``laps_count``, ``coaching_cost``, ``lane_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``pace_per_100m_seconds``, ``club``, ``coach``, ``pool``, ``swimmer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swimming Training Session |
        """
        club = club or self.generate_swimming_club()
        coach = coach or self.generate_swimming_coach(club=club)
        pool = pool or self.generate_swimming_facility_pool(club=club)
        swimmer = swimmer or self.generate_swimmer(club=club)
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 90, 120])
        distance = int(distance_m) if distance_m is not None else random.choice([500, 1000, 1500, 2000, 3000, 4000])
        coaching_cost = round(float(coach.get("hourly_rate", 220.0)) * duration / 60.0, 2)
        lane_cost = round(float(pool.get("hourly_rate", 80.0)) * duration / 60.0, 2)
        subtotal = round(coaching_cost + lane_cost, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "session_id": f"swts_{secrets.token_hex(4)}", "session_code": f"SES-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"), "coach_id": coach.get("coach_id"), "coach_name": coach.get("name"),
            "pool_id": pool.get("pool_id"), "pool_name": pool.get("name"), "swimmer_id": swimmer.get("swimmer_id"), "swimmer_name": swimmer.get("name"),
            "date": day.isoformat(), "start_time": random.choice(["06:00", "07:00", "08:00", "16:00", "17:00", "18:00", "19:00"]),
            "duration_minutes": duration, "distance_m": distance, "focus": random.choice(["Technique", "Endurance", "Sprint", "Starts & Turns", "Stroke Correction", "Race Pace", "Open Water", "Recovery"]),
            "laps_count": max(1, int(distance / max(1, int(pool.get("length_m", 25) or 25)))),
            "coaching_cost": coaching_cost, "lane_cost": lane_cost, "subtotal": subtotal, "vat_percent": 15.0, "vat_amount": vat,
            "total": round(subtotal + vat, 2), "pace_per_100m_seconds": round(duration * 60.0 / max(1, distance / 100.0), 1),
            "club": club, "coach": coach, "pool": pool, "swimmer": swimmer, "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Focus on turns", "Endurance set", "Sprint work", "Video feedback"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Swimming Membership")
    def generate_swimming_membership(self, club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a swimming membership with tier, fees, benefits, discount, VAT, total and validity.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``sessions_included_monthly``, ``coaching_included``, ``guest_passes``, ``meet_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swimming Membership |
        """
        club = club or self.generate_swimming_club()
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
            "membership_id": f"swmm_{secrets.token_hex(4)}", "membership_number": f"SWM-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"), "club_name": club.get("name"), "member_name": member_name, "tier": tier,
            "start_date": day.isoformat(), "end_date": (day + timedelta(days=duration * 30)).isoformat(), "months": duration,
            "monthly_fee": monthly, "subtotal": subtotal, "discount_percent": discount_pct, "discount_amount": discount,
            "vat_amount": vat, "total": round(subtotal - discount + vat, 2),
            "sessions_included_monthly": {"Social": 4, "Recreational": 8, "Competitive": 20, "Junior": 10, "Elite": 40}.get(tier, 4),
            "coaching_included": tier in ("Competitive", "Junior", "Elite"),
            "guest_passes": {"Social": 1, "Recreational": 2, "Competitive": 4, "Junior": 1, "Elite": 6}.get(tier, 1),
            "meet_discount_percent": {"Social": 5, "Recreational": 10, "Competitive": 20, "Junior": 15, "Elite": 30}.get(tier, 5),
            "club": club, "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Pool access included", "Coaching included", "Meet discount", "Renewal reminder set"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Swimming Club Invoice")
    def generate_swimming_club_invoice(self, club=None, booking=None, meet_entry=None, training_session=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled swimming invoice from lane bookings, meet entries, training and memberships.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``meet_entry`` (default ``None``): Optional meet entry value; the default or a generated value is used when omitted.
        - ``training_session`` (default ``None``): Optional training session value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Swimming Club Invoice |
        """
        club = club or self.generate_swimming_club()
        items = []
        if booking:
            items.append({"description": f"Lane booking {booking.get('pool_name', '')} ({booking.get('duration_minutes', 0)} min)", "quantity": 1, "unit_price": float(booking.get("subtotal", 0.0))})
        if meet_entry:
            items.append({"description": f"Meet entry: {meet_entry.get('event_name', '')}", "quantity": 1, "unit_price": float(meet_entry.get("entry_fee", 0.0))})
        if training_session:
            items.append({"description": f"Training session: {training_session.get('focus', 'Coaching')}", "quantity": 1, "unit_price": float(training_session.get("subtotal", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} swimming membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Swimming lane session", "quantity": 1, "unit_price": float(club.get("lane_hourly_rate", 80.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"swi2_{secrets.token_hex(4)}", "invoice_number": f"INV-SWM-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"), "club_name": club.get("name"), "line_items": items, "subtotal": subtotal,
            "discount_percent": extra_pct, "discount_amount": discount, "vat_percent": 15.0, "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2), "currency": club.get("currency", "SAR"),
            "issued_at": self._iso(self._now()), "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]), "club": club,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Training included", "Meet entry included"]),
        }
        return self._merge_overrides(record, overrides)
