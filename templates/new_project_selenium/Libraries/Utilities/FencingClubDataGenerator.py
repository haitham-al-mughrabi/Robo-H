import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FencingClubDataGenerator:
    """
    Robot Framework library for fencing-club test data: clubs, pistes, fencers,
    lesson bookings, bouts, tournaments, equipment rentals and memberships.

    Examples:
    | ${club}= | Generate Fencing Club | city=Riyadh |
    | ${fencer}= | Generate Fencer | club=${club} |
    | ${bout}= | Generate Fencing Bout | club=${club} | piste=${piste} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    WEAPON_TYPES = ["Foil", "Épée", "Épée", "Sabre", "Sabre", "Training Foil", "Training Épée", "Training Sabre"]
    SKILL_LEVELS = ["Beginner", "Beginner", "Intermediate", "Intermediate", "Advanced", "Competitor", "Elite", "Veteran"]
    PISTE_TYPES = ["Competition Piste", "Training Piste", "Electric Piste", "Dry Piste", "Portable Piste", "Practice Piste", "Final Piste"]
    FENCER_STYLES = ["Attacker", "Defensive", "Counter-attacker", "Distance player", "Blade-taker", "Explosive", "Analytical", "Technical"]
    LESSON_TYPES = ["Private Lesson", "Group Lesson", "Beginner Class", "Intermediate Class", "Advanced Class", "Footwork Session", "Blade Work", "Competition Prep", "Junior Class", "Women's Class", "Sparring Session"]
    MEMBERSHIP_TIERS = ["Basic", "Silver", "Gold", "VIP", "Family", "Junior", "Student", "Competitor"]
    CLUB_NAMES = ["Riyadh Fencing Club", "Saudi Sabre Club", "Golden Blade Fencing", "Elite Piste Club", "Kingdom Fencing Academy", "Desert Blades", "Piste One", "Royal Fencing Club"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    GEAR_BRANDS = ["Allstar", "Uhlmann", "Negrini", "PBT", "Leon Paul", "Absolute Fencing", "Folo", "Blaise Frères"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(FencingClubDataGenerator.FIRST_NAMES)} {random.choice(FencingClubDataGenerator.LAST_NAMES)}"

    @keyword("Get Fencing Weapon Types")
    def get_fencing_weapon_types(self):
        """Returns supported fencing weapon types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fencing Weapon Types |
        """
        return list(self.WEAPON_TYPES)

    @keyword("Get Fencing Skill Levels")
    def get_fencing_skill_levels(self):
        """Returns supported fencing skill levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fencing Skill Levels |
        """
        return list(self.SKILL_LEVELS)

    @keyword("Generate Fencing Club")
    def generate_fencing_club(self, name=None, city=None, status=None):
        """Generates a fencing club with pistes, coaches, programs, facilities, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``owner_name``, ``club_manager``, ``head_coach``, ``armorer``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``founded_year``, ``area_sqm``, ``pistes_count``, ``piste_types``, ``electric_pistes``, ``training_pistes``, ``final_piste``, ``weapon_types``, ``lockers``, ``changing_rooms``, ``showers``, ``armory``, ``repair_workshop``, ``observation_area``, ``scoreboard``, ``club_room``, ``cafe``, ``pro_shop``, ``gym``, ``wheelchair_accessible``, ``parking_spaces``, ``coaches_count``, ``members_count``, ``fencers_count``, ``junior_program``, ``women_program``, ``veteran_program``, ``competition_team``, ``teams``, ``tournaments_per_year``, ``private_lesson_price``, ``group_class_price``, ``membership_monthly_price``, ``junior_membership_price``, ``equipment_rental_price``, ``competition_fee``, ``currency``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``staff_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fencing Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        pistes = random.randint(2, 16)
        return {
            "club_id": f"fncl_{secrets.token_hex(4)}",
            "club_code": f"FC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "club_manager": self._person(),
            "head_coach": self._person(),
            "armorer": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@fencingclub.example.sa",
            "website": f"https://www.fencingclub_{secrets.token_hex(2)}.example.sa",
            "founded_year": random.randint(2005, 2023),
            "area_sqm": round(random.uniform(300, 2500), 1),
            "pistes_count": pistes,
            "piste_types": random.sample(self.PISTE_TYPES, k=random.randint(2, 5)),
            "electric_pistes": random.randint(0, pistes),
            "training_pistes": random.randint(0, pistes),
            "final_piste": random.choice([True, True, False]),
            "weapon_types": random.sample(self.WEAPON_TYPES, k=random.randint(2, 5)),
            "lockers": random.randint(20, 200),
            "changing_rooms": random.choice([True, True, False]),
            "showers": random.choice([True, True, False]),
            "armory": random.choice([True, True, False]),
            "repair_workshop": random.choice([True, True, False]),
            "observation_area": random.choice([True, True, False]),
            "scoreboard": random.choice([True, True, False]),
            "club_room": random.choice([True, False]),
            "cafe": random.choice([False, False, True]),
            "pro_shop": random.choice([True, True, False]),
            "gym": random.choice([True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "parking_spaces": random.randint(10, 150),
            "coaches_count": random.randint(2, 12),
            "members_count": random.randint(30, 600),
            "fencers_count": random.randint(30, 600),
            "junior_program": random.choice([True, True, False]),
            "women_program": random.choice([True, True, False]),
            "veteran_program": random.choice([False, False, True]),
            "competition_team": random.choice([True, True, False]),
            "teams": random.randint(0, 6),
            "tournaments_per_year": random.randint(0, 15),
            "private_lesson_price": round(random.uniform(100, 300), 2),
            "group_class_price": round(random.uniform(40, 100), 2),
            "membership_monthly_price": round(random.uniform(250, 800), 2),
            "junior_membership_price": round(random.uniform(180, 450), 2),
            "equipment_rental_price": round(random.uniform(20, 70), 2),
            "competition_fee": round(random.uniform(100, 400), 2),
            "currency": "SAR",
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "staff_count": random.randint(5, 40),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1500),
            "opening_hours": random.choice(["08:00-22:00", "09:00-23:00", "10:00-22:00", "08:00-21:00", "09:00-21:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Strong épée program", "Sabre specialists", "Junior academy", "Women's program", "Competition team", "New electric pistes"]),
        }

    @keyword("Generate Fencing Piste")
    def generate_fencing_piste(self, club=None, piste_type=None, status=None):
        """Generates a fencing piste with dimensions, surface, scoring, condition, equipment and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``piste_type`` (default ``None``): Optional piste type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``piste_id``, ``piste_code``, ``piste_number``, ``piste_type``, ``club_id``, ``club_name``, ``city``, ``weapons_allowed``, ``length_m``, ``width_m``, ``runback_m``, ``surface``, ``surface_color``, ``surface_condition``, ``grounding``, ``scoring_machine``, ``electric``, ``reels_count``, ``cables_condition``, ``body_cords_available``, ``lamé_available``, ``scoreboard``, ``timer``, ``lights``, ``camera``, ``spectator_seating``, ``mirror_wall``, ``barriers``, ``last_inspected_date``, ``next_maintenance_date``, ``maintenance_required``, ``maintenance_notes``, ``booked``, ``booking_rate``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fencing Piste |
        """
        club = club or self.generate_fencing_club()
        piste_type = piste_type or random.choice(club.get("piste_types", self.PISTE_TYPES))
        if piste_type not in self.PISTE_TYPES:
            piste_type = "Training Piste"
        number = random.randint(1, int(club.get("pistes_count", 6) or 6))
        return {
            "piste_id": f"fnpt_{secrets.token_hex(4)}",
            "piste_code": f"P-{number:02d}",
            "piste_number": number,
            "piste_type": piste_type,
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "weapons_allowed": random.sample(self.WEAPON_TYPES, k=random.randint(1, 3)),
            "length_m": 14.0,
            "width_m": 2.0,
            "runback_m": 3.5,
            "surface": random.choice(["Metal strip", "Rubber mat", "Synthetic", "Wood", "Vinyl"]),
            "surface_color": random.choice(["Grey", "Blue", "Red", "Black", "Green"]),
            "surface_condition": random.choice(["excellent", "good", "good", "fair", "worn"]),
            "grounding": random.choice(["grounded", "grounded", "not grounded", "needs check"]),
            "scoring_machine": random.choice(["Favere", "Allstar", "Uhlmann", "PBT", "Negrini", "None"]),
            "electric": "Electric" in piste_type or random.choice([False, True]),
            "reels_count": random.randint(0, 2),
            "cables_condition": random.choice(["excellent", "good", "good", "frayed"]),
            "body_cords_available": random.randint(0, 6),
            "lamé_available": random.choice([True, True, False]),
            "scoreboard": random.choice([True, True, False]),
            "timer": random.choice([True, True, False]),
            "lights": random.randint(300, 1000),
            "camera": random.choice([False, False, True]),
            "spectator_seating": random.choice([True, True, False]),
            "mirror_wall": random.choice([False, True]),
            "barriers": random.choice([True, True, False]),
            "last_inspected_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "next_maintenance_date": (date.today() + timedelta(days=random.randint(1, 45))).isoformat(),
            "maintenance_required": random.choice([False, False, False, True]),
            "maintenance_notes": random.choice([None, None, None, "Scoring cable intermittent", "Reel spring loose", "Strip surface worn", "Grounding check due", "Scoreboard flicker"]),
            "booked": random.choice([False, False, False, True]),
            "booking_rate": round(random.uniform(50, 150), 2),
            "status": status or random.choice(["available", "available", "available", "booked", "in_use", "maintenance", "closed"]),
            "notes": random.choice(["", "Final piste", "Great for épée", "Electric piste", "Training piste", "New strip", "Near observation area"]),
        }

    @keyword("Generate Fencer")
    def generate_fencer(self, club=None, name=None, weapon=None, status=None):
        """Generates a fencer with weapon, hand, level, ratings, equipment, history, contacts and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``weapon`` (default ``None``): Optional weapon value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``fencer_id``, ``fencer_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``club_id``, ``club_name``, ``weapon``, ``secondary_weapon``, ``handedness``, ``skill_level``, ``fencing_style``, ``years_fencing``, ``starts_per_week``, ``lessons_per_month``, ``favorite_action``, ``strongest_skill``, ``weakest_skill``, ``competition_status``, ``rating_points``, ``national_rank``, ``clubs_attended``, ``bouts_total``, ``bouts_won``, ``win_rate_percent``, ``medals``, ``trophies``, ``favorite_piste``, ``preferred_lesson``, ``preferred_time``, ``owns_mask``, ``owns_jacket``, ``owns_glove``, ``owns_breeches``, ``owns_lamé``, ``owns_body_cord``, ``gear_size``, ``glove_size``, ``shoe_size_eu``, ``injuries``, ``medical_cleared``, ``has_membership``, ``membership_tier``, ``loyalty_points``, ``birthday``, ``emergency_contact``, ``emergency_phone``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Fencer |
        """
        club = club or self.generate_fencing_club()
        name = name or self._person()
        weapon = weapon or random.choice(club.get("weapon_types", self.WEAPON_TYPES))
        if weapon not in self.WEAPON_TYPES:
            weapon = "Foil"
        age = random.randint(7, 70)
        return {
            "fencer_id": f"fncr_{secrets.token_hex(4)}",
            "fencer_number": f"FN-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"fencer_{secrets.token_hex(3)}@example.sa",
            "city": club.get("city", random.choice(self.CITIES)),
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "weapon": weapon,
            "secondary_weapon": random.choice([None, None, random.choice(self.WEAPON_TYPES)]),
            "handedness": random.choice(["Right", "Right", "Right", "Left"]),
            "skill_level": random.choice(self.SKILL_LEVELS),
            "fencing_style": random.choice(self.FENCER_STYLES),
            "years_fencing": random.randint(0, 30),
            "starts_per_week": random.randint(1, 5),
            "lessons_per_month": random.randint(0, 12),
            "favorite_action": random.choice(["Lunge", "Fleche", "Parry riposte", "Beat attack", "Disengage", "Counter-attack", "Point in line", "Remise"]),
            "strongest_skill": random.choice(["Footwork", "Distance", "Blade work", "Timing", "Speed", "Defense", "Counter-attack", "Tactics"]),
            "weakest_skill": random.choice(["Footwork", "Distance", "Blade work", "Timing", "Speed", "Defense", "Counter-attack", "Tactics"]),
            "competition_status": random.choice(["Recreational", "Recreational", "Club Competitor", "National Competitor", "International Competitor"]),
            "rating_points": random.randint(0, 500) if random.choice([True, False]) else None,
            "national_rank": random.randint(1, 200) if random.choice([False, True]) else None,
            "clubs_attended": random.randint(1, 3),
            "bouts_total": random.randint(0, 800),
            "bouts_won": random.randint(0, 500),
            "win_rate_percent": round(random.uniform(20, 85), 1),
            "medals": random.randint(0, 30),
            "trophies": random.randint(0, 10),
            "favorite_piste": random.choice(["Final Piste", "Training Piste", "Electric Piste", "Practice Piste"]),
            "preferred_lesson": random.choice(self.LESSON_TYPES),
            "preferred_time": random.choice(["Morning", "Afternoon", "Evening", "Weekend"]),
            "owns_mask": random.choice([False, False, True]),
            "owns_jacket": random.choice([False, False, True]),
            "owns_glove": random.choice([True, True, False]),
            "owns_breeches": random.choice([False, False, True]),
            "owns_lamé": random.choice([False, False, True]) if weapon in ("Foil", "Sabre") else None,
            "owns_body_cord": random.choice([False, True]),
            "gear_size": random.choice(["XS", "S", "M", "L", "XL", "XXL"]),
            "glove_size": random.choice(["6", "6.5", "7", "7.5", "8", "8.5", "9", "10"]),
            "shoe_size_eu": random.randint(34, 47),
            "injuries": random.sample(["None", "None", "Ankle sprain", "Knee pain", "Wrist pain", "Shoulder pain", "Blade hand blister"], k=random.randint(1, 2)),
            "medical_cleared": random.choice([True, True, True, False]),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "loyalty_points": random.randint(0, 3000),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "School", "Competition", "Club event"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "injured", "inactive"]),
            "notes": random.choice(["", "Competition team", "Strong footwork", "Left-handed", "Junior program", "Loves sabre", "Épée specialist", "Veteran fencer"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Fencing Lesson Booking")
    def generate_fencing_lesson_booking(self, club=None, fencer=None, lesson_type=None, days_from_now=None, status=None):
        """Generates a fencing lesson booking with weapon, coach, schedule, pricing, payment and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``fencer`` (default ``None``): Optional fencer value; the default or a generated value is used when omitted.
        - ``lesson_type`` (default ``None``): Optional lesson type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``club_id``, ``club_name``, ``city``, ``fencer_id``, ``fencer_name``, ``fencer_phone``, ``weapon``, ``lesson_type``, ``skill_level``, ``coach_name``, ``coach_certification``, ``piste_number``, ``lesson_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``participants_count``, ``focus_areas``, ``drills``, ``equipment_provided``, ``equipment_needed``, ``rating_before``, ``rating_after``, ``homework``, ``coach_notes``, ``price``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``checked_in``, ``attended``, ``coach_rating``, ``next_lesson_date``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Fencing Lesson Booking |
        """
        club = club or self.generate_fencing_club()
        fencer = fencer or self.generate_fencer(club)
        lesson_type = lesson_type or random.choice(self.LESSON_TYPES)
        if lesson_type not in self.LESSON_TYPES:
            lesson_type = "Private Lesson"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 1, 2, 3, 5, 7]))
        hour = random.choice([9, 10, 11, 14, 15, 16, 17, 18, 19, 20])
        duration = random.choice([30, 45, 60, 90])
        private = "Private" in lesson_type
        unit = float(club.get("private_lesson_price", 200)) if private else float(club.get("group_class_price", 70))
        subtotal = round(unit, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"fnbk_{secrets.token_hex(5)}",
            "booking_reference": f"FNB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "fencer_id": fencer.get("fencer_id"),
            "fencer_name": fencer.get("name"),
            "fencer_phone": fencer.get("phone"),
            "weapon": fencer.get("weapon", random.choice(self.WEAPON_TYPES)),
            "lesson_type": lesson_type,
            "skill_level": fencer.get("skill_level"),
            "coach_name": self._person(),
            "coach_certification": random.choice(["National Fencing Coach", "FIE Level 1", "FIE Level 2", "Weapon Specialist", "Junior Coach"]),
            "piste_number": random.randint(1, int(club.get("pistes_count", 6) or 6)),
            "lesson_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "participants_count": 1 if private else random.randint(2, 8),
            "focus_areas": random.sample(["Footwork", "Distance", "Lunge", "Parry riposte", "Blade work", "Tactics", "Competition prep", "Timing", "Defense", "Counter-attack"], k=random.randint(2, 4)),
            "drills": random.sample(["Advance-lunge", "Glissade", "Footwork ladder", "Wall targets", "Parry drills", "Bout practice", "Distance mirror", "Speed lunge", "Blade beats"], k=random.randint(2, 4)),
            "equipment_provided": random.choice([False, True]),
            "equipment_needed": random.sample(["Mask", "Jacket", "Glove", "Breeches", "Lamé", "Body cord", "Weapon"], k=random.randint(1, 4)),
            "rating_before": random.randint(1, 5),
            "rating_after": random.choice([None, 2, 3, 4, 5]),
            "homework": random.choice(["", "Footwork 10 min daily", "Wall target 100 hits", "Shadow fencing 5 min", "Lunge practice 20x", "Watch bout video"]),
            "coach_notes": random.choice(["", "Improving distance", "Good blade work", "Needs faster recovery", "Strong lunge", "Footwork needs work", "Ready for competition"]),
            "price": unit,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid"]),
            "booking_channel": random.choice(["Website", "App", "Phone", "Walk-in", "Coach Booking"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "attended": random.choice([True, True, False]) if day < date.today() else None,
            "coach_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "next_lesson_date": (day + timedelta(days=random.choice([3, 7, 14]))).isoformat() if random.choice([False, True]) else None,
            "status": status or ("completed" if day < date.today() else random.choice(["pending", "confirmed", "confirmed", "confirmed", "completed", "cancelled", "no_show"])),
            "notes": random.choice(["", "First lesson", "Competition prep", "Footwork focus", "Junior fencer", "Needs equipment rental", "Private lesson"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Fencing Bout")
    def generate_fencing_bout(self, club=None, piste=None, fencer=None, opponent_name=None):
        """Generates a fencing bout with weapon, score, touches, cards, duration, winner and notes.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``piste`` (default ``None``): Optional piste value; the default or a generated value is used when omitted.
        - ``fencer`` (default ``None``): Optional fencer value; the default or a generated value is used when omitted.
        - ``opponent_name`` (default ``None``): Optional opponent name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``bout_id``, ``bout_number``, ``club_id``, ``club_name``, ``city``, ``piste_id``, ``piste_number``, ``weapon``, ``fencer_id``, ``fencer_name``, ``fencer_hand``, ``opponent_name``, ``round``, ``bout_date``, ``start_time``, ``duration_minutes``, ``fencer_score``, ``opponent_score``, ``winner_name``, ``fencer_won``, ``touches_scored``, ``touches_conceded``, ``double_touches``, ``simultaneous_actions``, ``cards_awarded``, ``card_reasons``, ``start_priority_coin_toss``, ``prioirty_point_awarded``, ``referee_name``, ``video_review_used``, ``equipment_failure``, ``fencer_rating``, ``lesson_learned``, ``coin_toss_winner``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fencing Bout |
        """
        club = club or self.generate_fencing_club()
        piste = piste or self.generate_fencing_piste(club)
        fencer = fencer or self.generate_fencer(club)
        opponent_name = opponent_name or self._person()
        weapon = fencer.get("weapon", random.choice(self.WEAPON_TYPES))
        max_score = 15
        fencer_score = random.randint(0, max_score)
        opponent_score = max_score if fencer_score < max_score else random.randint(0, max_score - 1)
        if fencer_score == max_score:
            winner = fencer.get("name")
        else:
            winner = opponent_name
        return {
            "bout_id": f"fnbt_{secrets.token_hex(5)}",
            "bout_number": f"BT-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "piste_id": piste.get("piste_id"),
            "piste_number": piste.get("piste_number"),
            "weapon": weapon,
            "fencer_id": fencer.get("fencer_id"),
            "fencer_name": fencer.get("name"),
            "fencer_hand": fencer.get("handedness"),
            "opponent_name": opponent_name,
            "round": random.choice(["Pool", "Table of 64", "Table of 32", "Table of 16", "Quarterfinal", "Semifinal", "Final", "Friendly", "Club Ranking"]),
            "bout_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "start_time": random.choice(["09:00", "10:15", "11:30", "14:00", "15:30", "17:00", "18:45"]),
            "duration_minutes": random.randint(3, 25),
            "fencer_score": fencer_score,
            "opponent_score": opponent_score,
            "winner_name": winner,
            "fencer_won": fencer_score == max_score,
            "touches_scored": fencer_score,
            "touches_conceded": opponent_score,
            "double_touches": random.randint(0, 3) if "Épée" in weapon else 0,
            "simultaneous_actions": random.randint(0, 4) if "Sabre" in weapon else 0,
            "cards_awarded": random.sample(["Yellow card", "Red card", "Black card", "None"], k=1) if random.choice([False, True]) else ["None"],
            "card_reasons": random.sample(["Line crossing", "Body contact", "Refusal to salute", "Equipment issue", "Delay of bout"], k=random.randint(0, 1)),
            "start_priority_coin_toss": random.choice(["fencer", "opponent"]) if random.choice([False, True]) else None,
            "prioirty_point_awarded": random.choice(["fencer", "opponent", "none"]),
            "referee_name": self._person(),
            "video_review_used": random.choice([False, False, True]),
            "equipment_failure": random.choice([None, None, None, "Body cord", "Weapon wire", "Scoring machine"]),
            "fencer_rating": random.randint(1, 5),
            "lesson_learned": random.choice(["", "Need more distance", "Watch opponent's hand", "Improve parry riposte", "Good speed", "Work on recovery"]),
            "coin_toss_winner": random.choice(["fencer", "opponent"]),
            "status": random.choice(["completed", "completed", "completed", "abandoned", "cancelled"]),
            "notes": random.choice(["", "Close bout", "Great comeback", "One-touch margin", "Referee decision", "Excellent defense", "Pool win"]),
        }

    @keyword("Generate Fencing Tournament")
    def generate_fencing_tournament(self, club=None, days_from_now=None, status=None):
        """Generates a fencing tournament with weapons, categories, format, entries, prizes and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``name``, ``club_id``, ``club_name``, ``city``, ``tournament_date``, ``start_time``, ``duration_hours``, ``weapons``, ``categories``, ``format``, ``pistes_used``, ``entries_max``, ``entries_count``, ``waitlist_count``, ``entry_fee``, ``currency``, ``prize_pool``, ``trophies``, ``medals``, ``certificates``, ``ranking_points``, ``sanctioned``, ``sanctioning_body``, ``referees_count``, ``directoire_technique``, ``armorer_on_site``, ``equipment_check_required``, ``mask_check_required``, ``registration_deadline``, ``checkin_minutes``, ``min_age``, ``skill_level``, ``spectators_allowed``, ``live_scoring``, ``live_stream``, ``sponsor``, ``organizer_name``, ``organizer_phone``, ``winner_name``, ``runner_up_name``, ``results_published``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fencing Tournament |
        """
        club = club or self.generate_fencing_club()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 30]))
        entries = random.randint(8, 120)
        fee = round(random.uniform(60, 350), 2)
        weapons = random.sample(["Foil", "Épée", "Sabre"], k=random.randint(1, 3))
        return {
            "tournament_id": f"fntn_{secrets.token_hex(4)}",
            "tournament_code": f"FNT-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{club.get('name')} {random.choice(['Open Championship', 'Club Cup', 'Riyadh Open', 'Blade Masters', 'Junior Open', 'Grand Prix'])} {day.year}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "tournament_date": day.isoformat(),
            "start_time": random.choice(["08:00", "09:00", "10:00", "13:00", "15:00", "17:00"]),
            "duration_hours": random.choice([6, 8, 10, 12]),
            "weapons": weapons,
            "categories": random.sample(["Senior Men", "Senior Women", "Junior U20", "Cadet U17", "Veteran 40+", "Veteran 50+", "Open", "Novice", "School"], k=random.randint(2, 5)),
            "format": random.choice(["Pools + Direct Elimination", "Direct Elimination", "Round Robin", "Team Event", "Mixed Pools"]),
            "pistes_used": random.randint(2, int(club.get("pistes_count", 6) or 6)),
            "entries_max": entries * 2,
            "entries_count": entries,
            "waitlist_count": random.randint(0, 20),
            "entry_fee": fee,
            "currency": "SAR",
            "prize_pool": round(random.uniform(0, 30000), 2),
            "trophies": random.choice([True, True, False]),
            "medals": random.choice([True, True, False]),
            "certificates": random.choice([True, True, False]),
            "ranking_points": random.choice([0, 50, 100, 250, 500]),
            "sanctioned": random.choice([False, False, True]),
            "sanctioning_body": random.choice([None, None, "Saudi Fencing Federation", "FIE", "Arab Fencing Federation"]),
            "referees_count": random.randint(2, 10),
            "directoire_technique": self._person(),
            "armorer_on_site": random.choice([True, True, False]),
            "equipment_check_required": True,
            "mask_check_required": True,
            "registration_deadline": (day - timedelta(days=random.randint(1, 14))).isoformat(),
            "checkin_minutes": random.choice([30, 45, 60]),
            "min_age": random.choice([8, 10, 12, 14, 16, 18]),
            "skill_level": random.choice(["Beginner", "All levels", "Intermediate", "Advanced", "Open"]),
            "spectators_allowed": random.choice([True, True, False]),
            "live_scoring": random.choice([True, True, False]),
            "live_stream": random.choice([False, False, True]),
            "sponsor": random.choice([None, "Fencing Gear Co.", "Local Sports Store", "Energy Drink Brand"]),
            "organizer_name": self._person(),
            "organizer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "winner_name": self._person() if day < date.today() else None,
            "runner_up_name": self._person() if day < date.today() else None,
            "results_published": random.choice([False, True]) if day <= date.today() else False,
            "photos_count": random.randint(0, 60) if day <= date.today() else 0,
            "status": status or ("completed" if day < date.today() else random.choice(["announced", "registration_open", "registration_open", "entries_closed", "scheduled", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "All weapons welcome", "Junior categories popular", "Ranking event", "Team event", "Open to beginners", "Equipment check at 8 AM"]),
        }

    @keyword("Generate Fencing Equipment Rental")
    def generate_fencing_equipment_rental(self, club=None, fencer=None, item_type=None, status=None):
        """Generates fencing equipment rental with item, size, condition, deposit, fee, return and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``fencer`` (default ``None``): Optional fencer value; the default or a generated value is used when omitted.
        - ``item_type`` (default ``None``): Optional item type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``club_id``, ``club_name``, ``city``, ``fencer_id``, ``fencer_name``, ``phone``, ``item_type``, ``brand``, ``weapon``, ``size``, ``hand``, ``serial_number``, ``condition_out``, ``condition_in``, ``rented_at``, ``returned_at``, ``returned``, ``fee``, ``deposit``, ``deposit_paid``, ``deposit_refunded``, ``damage_fee``, ``damage_notes``, ``late_fee``, ``sanitized``, ``payment_method``, ``payment_status``, ``currency``, ``staff_name``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fencing Equipment Rental |
        """
        club = club or self.generate_fencing_club()
        fencer = fencer or self.generate_fencer(club)
        item_type = item_type or random.choice(["Mask", "Jacket", "Glove", "Breeches", "Lamé", "Body Cord", "Weapon", "Chest Protector", "Fencing Bag", "Shoe Covers"])
        rented = self._now() - timedelta(minutes=random.randint(30, 240))
        returned = random.choice([False, False, False, True])
        fee = round(random.uniform(15, 80), 2)
        deposit = round(random.uniform(0, 250), 2) if item_type in ("Weapon", "Mask", "Jacket") else round(random.uniform(0, 80), 2)
        size = random.choice(["XS", "S", "M", "L", "XL", "XXL", "6", "7", "8", "9", "10"]) if item_type in ("Mask", "Jacket", "Breeches", "Glove", "Lamé") else "One Size"
        return {
            "rental_id": f"fnrt_{secrets.token_hex(5)}",
            "rental_number": f"FNR-{rented.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "fencer_id": fencer.get("fencer_id"),
            "fencer_name": fencer.get("name"),
            "phone": fencer.get("phone"),
            "item_type": item_type,
            "brand": random.choice(self.GEAR_BRANDS),
            "weapon": random.choice(["Foil", "Épée", "Sabre"]) if item_type == "Weapon" else None,
            "size": size,
            "hand": random.choice(["Right", "Left"]) if item_type in ("Glove", "Weapon") else None,
            "serial_number": f"FE-{secrets.token_hex(4).upper()}",
            "condition_out": random.choice(["excellent", "good", "good", "fair"]),
            "condition_in": random.choice([None, "excellent", "good", "fair", "damaged"]),
            "rented_at": self._iso(rented),
            "returned_at": self._iso(rented + timedelta(minutes=random.randint(60, 240))) if returned else None,
            "returned": returned,
            "fee": fee,
            "deposit": deposit,
            "deposit_paid": deposit if random.choice([True, True, False]) else 0.0,
            "deposit_refunded": deposit if returned and random.choice([True, True, False]) else 0.0,
            "damage_fee": round(random.uniform(0, 200), 2) if returned and random.choice([False, False, True]) else 0.0,
            "damage_notes": random.choice([None, None, None, "Blade bent", "Glove torn", "Mask strap loose", "Jacket zipper broken", "Body cord damaged"]),
            "late_fee": round(random.uniform(0, 40), 2) if not returned and random.choice([False, True]) else 0.0,
            "sanitized": random.choice([True, True, False]),
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "currency": "SAR",
            "staff_name": self._person(),
            "status": status or ("returned" if returned else random.choice(["reserved", "picked_up", "out", "out", "overdue", "damaged", "lost", "cancelled"])),
            "notes": random.choice(["", "Beginner lesson rental", "Left-handed glove", "Competition rental", "Returned after class", "Mask hygiene cover provided", "Sizes exchanged"]),
        }

    @keyword("Generate Fencing Club Membership")
    def generate_fencing_club_membership(self, club=None, fencer=None, tier=None, status=None):
        """Generates a fencing club membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``fencer`` (default ``None``): Optional fencer value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``city``, ``fencer_id``, ``fencer_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``group_classes_included``, ``group_classes_used``, ``private_lessons_included``, ``private_lessons_used``, ``open_fencing_access``, ``equipment_rental_included``, ``competition_team_included``, ``priority_booking``, ``free_equipment_rental``, ``armory_service_discount``, ``tournament_discount_percent``, ``guest_passes``, ``locker_included``, ``free_glove``, ``family_members_count``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Family``, ``Junior``, ``Student``, ``Competitor``.

        Example:
        | ${result}= | Generate Fencing Club Membership |
        """
        club = club or self.generate_fencing_club()
        fencer = fencer or self.generate_fencer(club)
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 299, "Silver": 499, "Gold": 799, "VIP": 1299, "Family": 1099, "Junior": 199, "Student": 249, "Competitor": 999}
        price = round(float(price_map.get(tier, 499)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([30, 90, 180, 365]))
        return {
            "membership_id": f"fnms_{secrets.token_hex(5)}",
            "membership_number": f"FNM-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "fencer_id": fencer.get("fencer_id"),
            "fencer_name": fencer.get("name"),
            "phone": fencer.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Monthly", "Quarterly", "Annual"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "group_classes_included": {"Basic": 4, "Silver": 8, "Gold": 999, "VIP": 999, "Family": 999, "Junior": 8, "Student": 8, "Competitor": 999}.get(tier, 8),
            "group_classes_used": random.randint(0, 10),
            "private_lessons_included": {"Basic": 0, "Silver": 1, "Gold": 2, "VIP": 4, "Family": 2, "Junior": 1, "Student": 1, "Competitor": 4}.get(tier, 1),
            "private_lessons_used": random.randint(0, 2),
            "open_fencing_access": tier in ("Silver", "Gold", "VIP", "Competitor") or random.choice([False, True]),
            "equipment_rental_included": tier in ("Gold", "VIP", "Competitor", "Junior") or random.choice([False, True]),
            "competition_team_included": tier in ("Competitor", "Gold", "VIP") or random.choice([False, False, True]),
            "priority_booking": tier in ("Gold", "VIP", "Competitor"),
            "free_equipment_rental": random.choice([False, True]),
            "armory_service_discount": random.choice([0, 10, 15, 20]),
            "tournament_discount_percent": random.choice([0, 10, 15, 20]),
            "guest_passes": random.randint(0, 3),
            "locker_included": tier in ("Gold", "VIP", "Competitor") or random.choice([False, True]),
            "free_glove": tier in ("Gold", "VIP", "Competitor") or random.choice([False, False, True]),
            "family_members_count": random.randint(2, 4) if tier == "Family" else 1,
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 1800), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Competition fencer", "Junior program", "Loves épée", "Gold member", "Family plan", "Weekly private lesson", "Sabre specialist"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }
