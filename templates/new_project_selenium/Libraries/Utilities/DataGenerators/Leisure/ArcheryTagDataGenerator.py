import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ArcheryTagDataGenerator:
    """
    Robot Framework library for archery-range test data: ranges, members,
    coaches, lanes, sessions, competitions, entries, equipment rentals,
    memberships and invoices.

    Generators are dynamic, derive fees, durations, winner-independent
    competition totals and invoice totals from linked records and accept
    optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${range}= | Generate Archery Tag Arena | city=Riyadh |
    | ${member}= | Generate Archery Tag Player | bow_type=Recurve |
    | ${session}= | Generate Archery Tag Session | duration_minutes=90 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    BOW_TYPES = ["Recurve", "Compound", "Traditional Longbow", "Barebow", "Horsebow", "Crossbow", "Youth Bow"]
    DISCIPLINES = ["Target Archery", "Field Archery", "3D Archery", "Clout", "Flight", "Indoor Target", "Traditional"]
    SKILL_LEVELS = ["Beginner", "Novice", "Intermediate", "Advanced", "Competitive", "Elite", "Junior", "Masters"]
    MEMBERSHIP_TIERS = {"Visitor": 300.0, "Social": 900.0, "Recreational": 1800.0, "Competitive": 3600.0, "Junior": 1400.0, "Elite": 6200.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Sports City", "Al Sahafah"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    RANGE_NAMES = ["Riyadh Archery Club", "Golden Arrow Range", "Desert Bow Club", "Target Masters", "Al Noor Archery", "Precision Archery", "Bullseye Range", "Falcon Archery"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ArcheryTagDataGenerator.FIRST_NAMES)} {random.choice(ArcheryTagDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Archery Tag Bow Types")
    def get_archery_tag_bow_types(self):
        """Returns supported archery bow types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Archery Tag Bow Types |
        """
        return list(self.BOW_TYPES)

    @keyword("Get Archery Tag Game Modes")
    def get_archery_tag_game_modes(self):
        """Returns supported archery disciplines.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Archery Tag Game Modes |
        """
        return list(self.DISCIPLINES)

    @keyword("Generate Archery Tag Arena")
    def generate_archery_tag_arena(self, name=None, city=None, status=None, overrides=None):
        """Generates an archery range with facilities, lanes, members, coaches, disciplines and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``range_id``, ``range_code``, ``name``, ``owner_name``, ``range_manager``, ``head_coach``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``lanes_count``, ``max_distance_m``, ``indoor_lanes``, ``outdoor_lanes``, ``members_count``, ``coaches_count``, ``bow_types``, ``disciplines``, ``skill_levels``, ``membership_tiers``, ``indoor_facility``, ``outdoor_field``, ``3d_course``, ``pro_shop``, ``equipment_rental``, ``cafe``, ``changing_rooms``, ``spectator_area``, ``parking_spaces``, ``coaching_price_per_hour``, ``lane_hourly_rate``, ``membership_annual``, ``junior_academy``, ``competitions_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Tag Arena |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.RANGE_NAMES)} {city}"
        record = {
            "range_id": f"arc_{secrets.token_hex(4)}",
            "range_code": f"ARC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "range_manager": self._person(),
            "head_coach": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Sports City Road', 'University Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@archeryrange.example.sa",
            "website": f"https://www.archery_{secrets.token_hex(2)}.example.sa",
            "lanes_count": random.randint(4, 60),
            "max_distance_m": random.choice([30, 50, 70, 90, 100]),
            "indoor_lanes": random.randint(2, 30),
            "outdoor_lanes": random.randint(2, 40),
            "members_count": random.randint(40, 600),
            "coaches_count": random.randint(1, 14),
            "bow_types": random.sample(self.BOW_TYPES, k=random.randint(3, 6)),
            "disciplines": random.sample(self.DISCIPLINES, k=random.randint(3, 6)),
            "skill_levels": random.sample(self.SKILL_LEVELS, k=random.randint(4, 7)),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "indoor_facility": random.choice([True, True, False]),
            "outdoor_field": random.choice([True, True, False]),
            "3d_course": random.choice([True, False]),
            "pro_shop": random.choice([True, True, False]),
            "equipment_rental": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "changing_rooms": True,
            "spectator_area": random.choice([True, True, False]),
            "parking_spaces": random.randint(20, 300),
            "coaching_price_per_hour": round(random.uniform(120, 500), 2),
            "lane_hourly_rate": round(random.uniform(40, 180), 2),
            "membership_annual": self.MEMBERSHIP_TIERS["Competitive"],
            "junior_academy": random.choice([True, True, False]),
            "competitions_per_year": random.randint(2, 16),
            "opening_hours": random.choice(["06:00-22:00", "07:00-23:00", "08:00-21:00", "24 hours"]),
            "staff_count": random.randint(5, 60),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "session_open", "competition_day", "maintenance", "closed"]),
            "notes": random.choice(["", "Junior academy", "Pro shop on site", "3D course available", "Outdoor 90m lanes"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Archery Tag Player")
    def generate_archery_tag_player(self, archery_range=None, name=None, bow_type=None, skill_level=None, status=None, overrides=None):
        """Generates an archery member with bow type, skill level, membership tier, scores and contact details.

        Arguments:
        - ``archery_range`` (default ``None``): Optional archery range value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``bow_type`` (default ``None``): Optional bow type override; a realistic value is chosen when omitted.
        - ``skill_level`` (default ``None``): Optional skill level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``member_id``, ``member_code``, ``range_id``, ``range_name``, ``name``, ``email``, ``phone``, ``bow_type``, ``skill_level``, ``membership_tier``, ``age``, ``age_group``, ``gender``, ``draw_weight_lbs``, ``own_equipment``, ``sessions_attended``, ``best_score``, ``practice_frequency``, ``joined_date``, ``archery_range``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Tag Player |
        """
        archery_range = archery_range or self.generate_archery_tag_arena()
        name = name or self._person()
        bow_type = bow_type or random.choice(archery_range.get("bow_types", self.BOW_TYPES))
        skill = skill_level or random.choice(archery_range.get("skill_levels", self.SKILL_LEVELS))
        tier = random.choice(["Junior", "Social", "Recreational", "Competitive", "Elite"])
        record = {
            "member_id": f"arm_{secrets.token_hex(4)}",
            "member_code": f"ARC-M-{random.randint(10000, 99999)}",
            "range_id": archery_range.get("range_id"),
            "range_name": archery_range.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@member.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "bow_type": bow_type,
            "skill_level": skill,
            "membership_tier": tier,
            "age": random.randint(7, 70),
            "age_group": random.choice(["U11", "U13", "U15", "U17", "U19", "Senior", "Masters", "Open"]),
            "gender": random.choice(["Male", "Female"]),
            "draw_weight_lbs": random.randint(15, 65),
            "own_equipment": random.choice([True, True, False]),
            "sessions_attended": random.randint(0, 400),
            "best_score": random.randint(120, 620) if bow_type != "Crossbow" else random.randint(200, 680),
            "practice_frequency": random.choice(["Weekly", "Twice a week", "Three times a week", "Daily", "Monthly"]),
            "joined_date": (self._now().date() - timedelta(days=random.randint(20, 1800))).isoformat(),
            "archery_range": archery_range,
            "currency": archery_range.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "competing", "training", "injured", "inactive"]),
            "notes": random.choice(["", "Uses club bow", "Own compound bow", "Junior academy", "Competition team"]),
        }
        record["is_junior"] = int(record["age"]) < 18
        return self._merge_overrides(record, overrides)

    @keyword("Generate Archery Tag Coach")
    def generate_archery_tag_coach(self, archery_range=None, name=None, specialty=None, status=None, overrides=None):
        """Generates an archery coach with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``archery_range`` (default ``None``): Optional archery range value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``range_id``, ``range_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``students_coached``, ``languages``, ``hourly_rate``, ``rating``, ``archery_range``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Tag Coach |
        """
        archery_range = archery_range or self.generate_archery_tag_arena()
        name = name or self._person()
        record = {
            "coach_id": f"arcg_{secrets.token_hex(4)}",
            "coach_code": f"COACH-{random.randint(10000, 99999)}",
            "range_id": archery_range.get("range_id"),
            "range_name": archery_range.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@coach.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Recurve Technique", "Compound Setup", "Traditional Archery", "Form & Release", "Junior Development", "Competition Prep", "Bow Tuning", "3D Shooting"]),
            "certifications": random.sample(["World Archery Level 1", "World Archery Level 2", "National Coach", "First Aid", "Junior Coach", "Bow Technician"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 30),
            "students_coached": random.randint(10, 500),
            "languages": random.sample(["Arabic", "English", "French", "Korean", "Turkish"], k=random.randint(1, 3)),
            "hourly_rate": float(archery_range.get("coaching_price_per_hour", 250.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "archery_range": archery_range,
            "status": status or random.choice(["active", "active", "active", "coaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Junior specialist", "Bow tuning expert", "Competition coach", "Bilingual"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Archery Tag Zone")
    def generate_archery_tag_zone(self, archery_range=None, lane_number=None, distance_m=None, indoor=None, status=None, overrides=None):
        """Generates an archery lane with distance, indoor flag, target type, lighting, condition and hourly rate.

        Arguments:
        - ``archery_range`` (default ``None``): Optional archery range value; the default or a generated value is used when omitted.
        - ``lane_number`` (default ``None``): Optional lane number value; the default or a generated value is used when omitted.
        - ``distance_m`` (default ``None``): Optional distance m value; the default or a generated value is used when omitted.
        - ``indoor`` (default ``None``): Optional indoor value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``lane_id``, ``lane_code``, ``range_id``, ``range_name``, ``lane_number``, ``distance_m``, ``indoor``, ``covered``, ``max_archers``, ``target_type``, ``target_faces``, ``lighting``, ``wind_protection``, ``wheelchair_accessible``, ``condition``, ``last_maintenance_date``, ``next_maintenance_date``, ``hourly_rate``, ``bookings_this_month``, ``archery_range``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Tag Zone |
        """
        archery_range = archery_range or self.generate_archery_tag_arena()
        number = int(lane_number) if lane_number is not None else random.randint(1, max(2, int(archery_range.get("lanes_count", 10) or 10)))
        distance = int(distance_m) if distance_m is not None else random.choice([10, 18, 30, 50, 70, 90])
        is_indoor = bool(indoor) if indoor is not None else random.choice([True, False])
        last_maint = self._date_from_days(-random.randint(1, 120))
        record = {
            "lane_id": f"arl_{secrets.token_hex(4)}",
            "lane_code": f"LANE-{number:02d}",
            "range_id": archery_range.get("range_id"),
            "range_name": archery_range.get("name"),
            "lane_number": number,
            "distance_m": distance,
            "indoor": is_indoor,
            "covered": is_indoor or random.choice([True, False]),
            "max_archers": random.choice([1, 2, 4]),
            "target_type": random.choice(["FITA Target", "3D Target", "Field Target", "Standard Target", "Vegas Face"]),
            "target_faces": random.choice([1, 1, 2, 4]),
            "lighting": random.choice([True, True, False]),
            "wind_protection": is_indoor or random.choice([True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Fair"]),
            "last_maintenance_date": last_maint.isoformat(),
            "next_maintenance_date": (last_maint + timedelta(days=random.choice([60, 120, 180]))).isoformat(),
            "hourly_rate": float(archery_range.get("lane_hourly_rate", 80.0)),
            "bookings_this_month": random.randint(0, 200),
            "archery_range": archery_range,
            "currency": archery_range.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "in_use", "booked", "maintenance", "closed"]),
            "notes": random.choice(["", "Competition lane", "Indoor climate controlled", "3D lane", "Great lighting"]),
        }
        record["is_long_range"] = distance >= 50
        return self._merge_overrides(record, overrides)

    @keyword("Generate Archery Tag Session")
    def generate_archery_tag_session(self, archery_range=None, member=None, coach=None, lane=None, session_date=None, duration_minutes=None, arrows=None, status=None, overrides=None):
        """Generates an archery session with coach, lane, schedule, arrows, fee, VAT and total.

        Arguments:
        - ``archery_range`` (default ``None``): Optional archery range value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``lane`` (default ``None``): Optional lane value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``arrows`` (default ``None``): Optional arrows value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``range_id``, ``member_id``, ``member_name``, ``coach_id``, ``coach_name``, ``lane_id``, ``lane_code``, ``date``, ``start_time``, ``duration_minutes``, ``arrows``, ``distance_m``, ``focus``, ``rounds_completed``, ``average_score``, ``best_group_cm``, ``equipment_provided``, ``coaching_cost``, ``lane_cost``, ``arrow_cost``, ``subtotal``, ``vat_amount``, ``total``, ``archery_range``, ``member``, ``coach``, ``lane``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Tag Session |
        """
        archery_range = archery_range or self.generate_archery_tag_arena()
        member = member or self.generate_archery_tag_player(archery_range=archery_range)
        coach = coach or self.generate_archery_tag_coach(archery_range=archery_range)
        lane = lane or self.generate_archery_tag_zone(archery_range=archery_range)
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 90, 120])
        arrow_count = int(arrows) if arrows is not None else random.choice([24, 36, 60, 72, 100])
        hourly = float(coach.get("hourly_rate", 250.0))
        lane_rate = float(lane.get("hourly_rate", 80.0))
        coaching_cost = round(hourly * duration / 60.0, 2)
        lane_cost = round(lane_rate * duration / 60.0, 2)
        arrow_cost = round(arrow_count * random.uniform(0.4, 1.2), 2)
        subtotal = round(coaching_cost + lane_cost + arrow_cost, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "session_id": f"ars_{secrets.token_hex(4)}",
            "session_code": f"SES-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "range_id": archery_range.get("range_id"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "coach_id": coach.get("coach_id"),
            "coach_name": coach.get("name"),
            "lane_id": lane.get("lane_id"),
            "lane_code": lane.get("lane_code"),
            "date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "16:00", "17:00", "18:00", "19:00", "20:00"]),
            "duration_minutes": duration,
            "arrows": arrow_count,
            "distance_m": lane.get("distance_m"),
            "focus": random.choice(["Form & Release", "Bow Tuning", "Grouping", "Blind Bingo", "Competition Prep", "Equipment Setup", "Distance Practice", "3D Practice"]),
            "rounds_completed": random.randint(2, 12),
            "average_score": random.randint(120, 620),
            "best_group_cm": random.choice([5, 8, 10, 12, 15, 20]),
            "equipment_provided": random.choice([True, True, False]),
            "coaching_cost": coaching_cost,
            "lane_cost": lane_cost,
            "arrow_cost": arrow_cost,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "archery_range": archery_range,
            "member": member,
            "coach": coach,
            "lane": lane,
            "currency": archery_range.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Coached session", "Lane reserved", "Own equipment used", "Focus on release"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Archery Tag Tournament")
    def generate_archery_tag_tournament(self, archery_range=None, name=None, discipline=None, start_date=None, days=None, registered_count=None, status=None, overrides=None):
        """Generates an archery competition with discipline, dates, entries, fees, prize pool and status.

        Arguments:
        - ``archery_range`` (default ``None``): Optional archery range value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``registered_count`` (default ``None``): Optional number of registered items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``competition_id``, ``competition_code``, ``range_id``, ``range_name``, ``name``, ``discipline``, ``category``, ``start_date``, ``end_date``, ``days``, ``registered_count``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``distance_m``, ``rounds_count``, ``referees_count``, ``livescore_enabled``, ``international``, ``sponsors``, ``archery_range``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Tag Tournament |
        """
        archery_range = archery_range or self.generate_archery_tag_arena()
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = int(days) if days is not None else random.choice([1, 2, 3])
        count = int(registered_count) if registered_count is not None else random.choice([16, 32, 64, 128])
        entry = round(random.uniform(40, 350), 2)
        record = {
            "competition_id": f"arcp_{secrets.token_hex(4)}",
            "competition_code": f"COMP-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "range_id": archery_range.get("range_id"),
            "range_name": archery_range.get("name"),
            "name": name or f"{random.choice(['Open', 'Junior', 'Masters', 'Club', 'National', 'Desert'])} Archery Championship",
            "discipline": discipline or random.choice(archery_range.get("disciplines", self.DISCIPLINES)),
            "category": random.choice(["Open", "Junior", "Masters", "Women", "Men", "Team", "Handicap"]),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "days": duration,
            "registered_count": count,
            "entry_fee": entry,
            "total_entry_fees": round(entry * count, 2),
            "prize_pool": round(entry * count * random.uniform(0.25, 0.55), 2),
            "distance_m": random.choice([18, 30, 50, 70, 90]),
            "rounds_count": random.choice([1, 2, 3]),
            "referees_count": random.randint(2, 12),
            "livescore_enabled": random.choice([True, True, False]),
            "international": random.choice([True, False]),
            "sponsors": random.sample(["Al Noor Bank", "Gulf Sports", "City Mall", "Blue Water"], k=random.randint(1, 3)),
            "archery_range": archery_range,
            "currency": archery_range.get("currency", "SAR"),
            "status": status or random.choice(["planned", "entries_open", "entries_closed", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Ranking event", "International entries", "Junior categories", "Live scoring"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Archery Tag Tournament Entry")
    def generate_archery_tag_tournament_entry(self, archery_range=None, competition=None, member=None, entry_date=None, status=None, overrides=None):
        """Generates a competition entry with seed, bow class, fee, payment state and status.

        Arguments:
        - ``archery_range`` (default ``None``): Optional archery range value; the default or a generated value is used when omitted.
        - ``competition`` (default ``None``): Optional competition value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``range_id``, ``competition_id``, ``competition_name``, ``member_id``, ``member_name``, ``date``, ``seed``, ``bow_type``, ``category``, ``entry_fee``, ``paid``, ``payment_method``, ``waiver_signed``, ``equipment_inspection_done``, ``archery_range``, ``competition``, ``member``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Tag Tournament Entry |
        """
        archery_range = archery_range or self.generate_archery_tag_arena()
        competition = competition or self.generate_archery_tag_tournament(archery_range=archery_range)
        member = member or self.generate_archery_tag_player(archery_range=archery_range)
        day = date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record = {
            "entry_id": f"arce_{secrets.token_hex(4)}",
            "entry_code": f"ENT-{random.randint(100000, 999999)}",
            "range_id": archery_range.get("range_id"),
            "competition_id": competition.get("competition_id"),
            "competition_name": competition.get("name"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "date": day.isoformat(),
            "seed": random.randint(1, max(2, int(competition.get("registered_count", 32) or 32))),
            "bow_type": member.get("bow_type"),
            "category": competition.get("category"),
            "entry_fee": float(competition.get("entry_fee", 100.0)),
            "paid": random.choice([True, True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "waiver_signed": random.choice([True, True, False]),
            "equipment_inspection_done": random.choice([True, True, False]),
            "archery_range": archery_range,
            "competition": competition,
            "member": member,
            "currency": archery_range.get("currency", "SAR"),
            "status": status or random.choice(["registered", "registered", "confirmed", "confirmed", "withdrawn", "no_show"]),
            "notes": random.choice(["", "Paid entry", "Seeded archer", "Junior category", "Needs lane assignment"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Archery Tag Equipment Rental")
    def generate_archery_tag_equipment_rental(self, archery_range=None, member=None, equipment=None, rental_date=None, hours=None, status=None, overrides=None):
        """Generates an equipment rental with gear package, hours, deposit, fee, VAT and total.

        Arguments:
        - ``archery_range`` (default ``None``): Optional archery range value; the default or a generated value is used when omitted.
        - ``member`` (default ``None``): Optional coworking member dictionary used to link fields.
        - ``equipment`` (default ``None``): Optional pool equipment dictionary used to link repair fields.
        - ``rental_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``range_id``, ``member_id``, ``member_name``, ``equipment``, ``date``, ``hours``, ``base_hourly_rate``, ``fee``, ``deposit``, ``deposit_returned``, ``arrows_included``, ``safety_briefing_done``, ``equipment_condition``, ``damage_reported``, ``archery_range``, ``member``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Tag Equipment Rental |
        """
        archery_range = archery_range or self.generate_archery_tag_arena()
        member = member or self.generate_archery_tag_player(archery_range=archery_range)
        equipment = equipment or random.choice(["Full Recurve Package", "Compound Package", "Traditional Package", "Youth Bow Package", "Bow Only", "Arrows Only", "Target Set"])
        day = date.fromisoformat(str(rental_date)) if rental_date else self._date_from_days(0)
        duration = int(hours) if hours is not None else random.choice([1, 2, 3, 4, 8])
        base = round(random.uniform(60, 180), 2)
        fee = round(base * duration, 2)
        deposit = round(random.choice([100, 200, 300, 500]), 2)
        vat = round(fee * 0.15, 2)
        record = {
            "rental_id": f"arer_{secrets.token_hex(4)}",
            "rental_code": f"RENT-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "range_id": archery_range.get("range_id"),
            "member_id": member.get("member_id"),
            "member_name": member.get("name"),
            "equipment": equipment,
            "date": day.isoformat(),
            "hours": duration,
            "base_hourly_rate": base,
            "fee": fee,
            "deposit": deposit,
            "deposit_returned": random.choice([True, True, False]),
            "arrows_included": random.randint(12, 72),
            "safety_briefing_done": True,
            "equipment_condition": random.choice(["Excellent", "Excellent", "Good", "Fair"]),
            "damage_reported": random.choice([False, False, True]),
            "archery_range": archery_range,
            "member": member,
            "currency": archery_range.get("currency", "SAR"),
            "status": status or random.choice(["reserved", "reserved", "active", "returned", "returned", "overdue", "cancelled"]),
            "notes": random.choice(["", "ID held for deposit", "Youth bow issued", "Arrows returned", "Safety briefing completed"]),
        }
        record["total"] = round(fee + vat, 2)
        record["vat_amount"] = vat
        return self._merge_overrides(record, overrides)

    @keyword("Generate Archery Tag Membership")
    def generate_archery_tag_membership(self, archery_range=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates an archery membership with tier, fees, benefits, discount, VAT, total and validity.

        Arguments:
        - ``archery_range`` (default ``None``): Optional archery range value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``range_id``, ``range_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``lane_hours_monthly``, ``coaching_included``, ``equipment_discount_percent``, ``competition_discount_percent``, ``guest_passes``, ``archery_range``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Tag Membership |
        """
        archery_range = archery_range or self.generate_archery_tag_arena()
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
            "membership_id": f"armm_{secrets.token_hex(4)}",
            "membership_number": f"ARM-{random.randint(100000, 999999)}",
            "range_id": archery_range.get("range_id"),
            "range_name": archery_range.get("name"),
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
            "lane_hours_monthly": {"Visitor": 2, "Social": 6, "Recreational": 12, "Competitive": 24, "Junior": 10, "Elite": 40}.get(tier, 4),
            "coaching_included": tier in ("Competitive", "Elite", "Junior"),
            "equipment_discount_percent": {"Visitor": 0, "Social": 5, "Recreational": 10, "Competitive": 20, "Junior": 15, "Elite": 25}.get(tier, 0),
            "competition_discount_percent": {"Visitor": 0, "Social": 5, "Recreational": 10, "Competitive": 20, "Junior": 15, "Elite": 30}.get(tier, 0),
            "guest_passes": {"Visitor": 0, "Social": 1, "Recreational": 2, "Competitive": 4, "Junior": 1, "Elite": 6}.get(tier, 1),
            "archery_range": archery_range,
            "currency": archery_range.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Lane access included", "Coaching included", "Competition discount", "Renewal reminder set"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Archery Tag Invoice")
    def generate_archery_tag_invoice(self, archery_range=None, membership=None, session=None, equipment_rental=None, competition_entry=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled archery invoice from memberships, sessions, rentals and entries.

        Arguments:
        - ``archery_range`` (default ``None``): Optional archery range value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.
        - ``equipment_rental`` (default ``None``): Optional equipment rental value; the default or a generated value is used when omitted.
        - ``competition_entry`` (default ``None``): Optional competition entry value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``range_id``, ``range_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``archery_range``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Archery Tag Invoice |
        """
        archery_range = archery_range or self.generate_archery_tag_arena()
        items = []
        if membership:
            items.append({"description": f"{membership.get('tier', '')} archery membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if session:
            items.append({"description": f"Archery session: {session.get('focus', 'Coaching')}", "quantity": 1, "unit_price": float(session.get("subtotal", 0.0))})
        if equipment_rental:
            items.append({"description": f"Equipment rental: {equipment_rental.get('equipment', '')}", "quantity": 1, "unit_price": float(equipment_rental.get("fee", 0.0))})
        if competition_entry:
            items.append({"description": f"Competition entry: {competition_entry.get('competition_name', '')}", "quantity": 1, "unit_price": float(competition_entry.get("entry_fee", 0.0))})
        if not items:
            items.append({"description": "Archery range lane session", "quantity": 1, "unit_price": float(archery_range.get("lane_hourly_rate", 80.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"ari_{secrets.token_hex(4)}",
            "invoice_number": f"INV-ARC-{random.randint(100000, 999999)}",
            "range_id": archery_range.get("range_id"),
            "range_name": archery_range.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": archery_range.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "archery_range": archery_range,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Equipment rental included", "Competition entry included"]),
        }
        return self._merge_overrides(record, overrides)
