import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class GolfDataGenerator:
    """
    Robot Framework library for golf test data: courses, golfers, tee times,
    scorecards, tournaments, equipment rentals and lessons.

    Examples:
    | ${course}= | Generate Golf Course | holes=18 |
    | ${golfer}= | Generate Golfer | handicap=12.5 |
    | ${scorecard}= | Generate Golf Scorecard | course=${course} | golfer=${golfer} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    COURSE_TYPES = ["Championship", "Desert Links", "Resort", "Parkland", "Executive 9-Hole", "Par-3", "Golf Club"]
    TEE_NAMES = ["Black", "Blue", "White", "Gold", "Red"]
    FORMATS = ["Stroke Play", "Match Play", "Stableford", "Scramble", "Best Ball", "Skins", "Four-Ball"]
    CLUB_TYPES = ["Driver", "Wood", "Hybrid", "Irons 4-9", "Pitching Wedge", "Sand Wedge", "Lob Wedge", "Putter", "Full Set"]
    PLAYER_CATEGORIES = ["Junior", "Adult", "Senior", "Ladies", "Scratch", "Guest", "Corporate"]
    LESSON_FOCUS = ["Driving", "Irons", "Putting", "Chipping", "Bunker Play", "Course Management", "Swing Analysis", "Rules & Etiquette"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "AlUla", "Makkah", "Madinah", "Khobar", "Taif"]
    COURSE_NAMES = ["Riyadh Greens Golf Club", "Jeddah Links", "AlUla Oasis Golf", "Dammam Corniche Club", "Desert Rose Golf Resort", "King Abdullah Golf Club", "Red Sea Golf Club", "Highland Greens"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Ziad", "Huda"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari", "Al-Shammari"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(GolfDataGenerator.FIRST_NAMES)} {random.choice(GolfDataGenerator.LAST_NAMES)}"

    @keyword("Get Golf Formats")
    def get_golf_formats(self):
        """Returns supported golf tournament formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Golf Formats |
        """
        return list(self.FORMATS)

    @keyword("Get Golf Club Types")
    def get_golf_club_types(self):
        """Returns supported golf club/equipment types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Golf Club Types |
        """
        return list(self.CLUB_TYPES)

    @keyword("Generate Golf Course")
    def generate_golf_course(self, name=None, course_type=None, city=None, holes=None, par=None, status=None):
        """Generates a golf course with holes, par, length, rating and facilities.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``course_type`` (default ``None``): Optional course type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``holes`` (default ``None``): Optional holes value; the default or a generated value is used when omitted.
        - ``par`` (default ``None``): Optional par value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``course_id``, ``course_code``, ``name``, ``course_type``, ``city``, ``country``, ``holes``, ``par``, ``length_yards``, ``course_rating``, ``slope_rating``, ``designer``, ``opened_year``, ``holes_detail``, ``driving_range``, ``practice_green``, ``club_house``, ``restaurant``, ``caddies_available``, ``carts_available``, ``walking_allowed``, ``dress_code``, ``green_fee_weekday``, ``green_fee_weekend``, ``currency``, ``status``, ``phone``.

        Example:
        | ${result}= | Generate Golf Course |
        """
        course_type = course_type or random.choice(self.COURSE_TYPES)
        city = city or random.choice(self.CITIES)
        hole_count = int(holes) if holes is not None else random.choice([9, 18, 18, 18, 27, 36])
        if hole_count == 9:
            par_target = int(par) if par is not None else random.choice([34, 35, 36])
        elif hole_count == 18:
            par_target = int(par) if par is not None else random.choice([70, 71, 72, 73])
        else:
            par_target = int(par) if par is not None else random.choice([140, 144])
        holes_list = []
        remaining_par = par_target
        for number in range(1, hole_count + 1):
            holes_left = hole_count - number
            par_value = random.choice([3, 4, 4, 4, 5, 5]) if holes_left else max(3, min(5, remaining_par))
            if number == 1:
                par_value = random.choice([3, 4, 4, 4, 5, 5])
            if remaining_par - par_value < holes_left * 3:
                par_value = 3
            if remaining_par - par_value > holes_left * 5:
                par_value = 5
            remaining_par -= par_value
            yards = {3: random.randint(120, 210), 4: random.randint(320, 460), 5: random.randint(470, 610)}[par_value]
            holes_list.append({"hole_number": number, "par": par_value, "yards": yards, "handicap_index": number if hole_count <= 18 else random.randint(1, 18)})
        total_yards = sum(h["yards"] for h in holes_list)
        return {
            "course_id": f"crs_{secrets.token_hex(4)}",
            "course_code": f"GC-{random.randint(1000, 9999)}",
            "name": name or random.choice(self.COURSE_NAMES),
            "course_type": course_type,
            "city": city,
            "country": random.choice(["Saudi Arabia", "UAE", "Qatar", "Bahrain", "Jordan", "Oman"]),
            "holes": hole_count,
            "par": sum(h["par"] for h in holes_list),
            "length_yards": total_yards,
            "course_rating": round(random.uniform(68.0, 76.5), 1),
            "slope_rating": random.randint(110, 148),
            "designer": f"{random.choice(['Robert', 'David', 'Tom', 'Ali', 'Hassan'])} {random.choice(['Jones', 'Fazio', 'Doak', 'Al-Harbi'])}",
            "opened_year": random.randint(1985, 2024),
            "holes_detail": holes_list,
            "driving_range": random.choice([True, True, False]),
            "practice_green": random.choice([True, True, True, False]),
            "club_house": random.choice([True, True, False]),
            "restaurant": random.choice([True, True, False]),
            "caddies_available": random.choice([True, False]),
            "carts_available": random.choice([True, True, True]),
            "walking_allowed": random.choice([True, False]),
            "dress_code": random.choice(["Collared shirt, no denim", "Golf attire required", "Smart casual"]),
            "green_fee_weekday": round(random.uniform(120, 900), 2),
            "green_fee_weekend": round(random.uniform(180, 1200), 2),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "open", "members_only", "closed_for_maintenance"]),
            "phone": f"+9661{random.randint(10000000, 99999999)}",
        }

    @keyword("Generate Golfer")
    def generate_golfer(self, name=None, handicap=None, category=None, city=None, status=None):
        """Generates a golfer profile with handicap, membership, preferences and contact.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``handicap`` (default ``None``): Optional handicap value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``golfer_id``, ``golfer_number``, ``name``, ``gender``, ``age``, ``handicap``, ``handicap_category``, ``category``, ``city``, ``home_course``, ``email``, ``phone``, ``membership_type``, ``membership_number``, ``membership_expiry``, ``preferred_tee``, ``preferred_time``, ``dominant_hand``, ``clubs_owned``, ``lifetime_rounds``, ``best_score``, ``average_score``, ``has_caddie_preference``, ``cart_preference``, ``status``.

        Example:
        | ${result}= | Generate Golfer |
        """
        name = name or self._person()
        handicap = round(float(handicap), 1) if handicap is not None else round(random.uniform(0.0, 36.0), 1)
        category = category or random.choice(self.PLAYER_CATEGORIES)
        preferred_tee = random.choice(self.TEE_NAMES)
        return {
            "golfer_id": f"glf_{secrets.token_hex(4)}",
            "golfer_number": f"G-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(12, 78),
            "handicap": handicap,
            "handicap_category": "low" if handicap <= 9.9 else ("mid" if handicap <= 19.9 else "high"),
            "category": category,
            "city": city or random.choice(self.CITIES),
            "home_course": random.choice(self.COURSE_NAMES),
            "email": f"golfer_{secrets.token_hex(3)}@example.sa",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "membership_type": random.choice(["Full", "Corporate", "Social", "Weekday", "Junior", "None"]),
            "membership_number": f"MEM-{random.randint(100000, 999999)}" if random.random() < 0.6 else None,
            "membership_expiry": (date.today() + timedelta(days=random.randint(-30, 500))).isoformat(),
            "preferred_tee": preferred_tee,
            "preferred_time": random.choice(["Early morning", "Morning", "Afternoon", "Twilight"]),
            "dominant_hand": random.choice(["Right", "Left"]),
            "clubs_owned": random.randint(0, 14),
            "lifetime_rounds": random.randint(0, 800),
            "best_score": random.randint(65, 120),
            "average_score": round(random.uniform(72, 115), 1),
            "has_caddie_preference": random.choice([True, False]),
            "cart_preference": random.choice(["Cart", "Walking", "Push trolley"]),
            "status": status or random.choice(["active", "active", "active", "inactive", "suspended", "pending_renewal"]),
        }

    @keyword("Generate Tee Time")
    def generate_tee_time(self, course=None, golfer=None, days_ahead=None, time=None, players=None, status=None):
        """Generates a tee-time booking with date, time, players, rate and cart.

        Arguments:
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``golfer`` (default ``None``): Optional golfer value; the default or a generated value is used when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``time`` (default ``None``): Optional time value; the default or a generated value is used when omitted.
        - ``players`` (default ``None``): Optional players value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tee_time_id``, ``booking_reference``, ``course_id``, ``course_name``, ``city``, ``tee_date``, ``day_of_week``, ``tee_time``, ``holes``, ``players_count``, ``players``, ``players_booked``, ``slots_available``, ``tee_name``, ``cart_included``, ``caddie_requested``, ``rental_clubs``, ``rate_per_player``, ``total``, ``deposit_paid``, ``currency``, ``payment_status``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Tee Time |
        """
        course = course or self.generate_golf_course()
        golfer = golfer or self.generate_golfer()
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 1, 2, 3, 5, 7, 14]))
        slot = time or random.choice(["06:30", "07:00", "07:30", "08:00", "09:00", "12:00", "15:00", "16:30", "17:00"])
        hour, minute = [int(part) for part in slot.split(":")[:2]]
        slots = 4
        player_list = [{"golfer_id": golfer.get("golfer_id"), "name": golfer.get("name"), "handicap": golfer.get("handicap")}]
        for _ in range(random.randint(0, 3)):
            player_list.append({"golfer_id": f"glf_{secrets.token_hex(3)}", "name": self._person(), "handicap": round(random.uniform(0, 36), 1)})
        if players is not None:
            player_list = player_list[:max(1, int(players))]
        is_weekend = day.weekday() in (4, 5)
        rate = float(course.get("green_fee_weekend", 500) if is_weekend else course.get("green_fee_weekday", 350))
        cart = random.choice(["Cart", "Cart", "Walking"])
        total = round(rate * len(player_list) + (80 * len(player_list) if cart == "Cart" else 0), 2)
        return {
            "tee_time_id": f"tee_{secrets.token_hex(4)}",
            "booking_reference": f"TT-{random.randint(100000, 999999)}",
            "course_id": course.get("course_id"),
            "course_name": course.get("name"),
            "city": course.get("city"),
            "tee_date": day.isoformat(),
            "day_of_week": day.strftime("%A"),
            "tee_time": f"{hour:02d}:{minute:02d}",
            "holes": random.choice([9, 18, 18]),
            "players_count": len(player_list),
            "players": player_list,
            "players_booked": len(player_list),
            "slots_available": max(0, slots - len(player_list)),
            "tee_name": random.choice(self.TEE_NAMES),
            "cart_included": cart == "Cart",
            "caddie_requested": random.choice([True, False]),
            "rental_clubs": random.choice([True, False]),
            "rate_per_player": rate,
            "total": total,
            "deposit_paid": round(total * 0.25, 2),
            "currency": "SAR",
            "payment_status": random.choice(["paid", "paid", "pending", "partial"]),
            "status": status or random.choice(["available", "booked", "booked", "confirmed", "checked_in", "played", "cancelled", "no_show"]),
            "notes": random.choice(["", "Birthday round", "Corporate group", "Need extra carts", "Join with another twosome"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
        }

    @keyword("Generate Golf Scorecard")
    def generate_golf_scorecard(self, course=None, golfer=None, tee=None, round_date=None, status=None):
        """Generates a golf scorecard with hole-by-hole scores, stats and result.

        Arguments:
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``golfer`` (default ``None``): Optional golfer value; the default or a generated value is used when omitted.
        - ``tee`` (default ``None``): Optional tee value; the default or a generated value is used when omitted.
        - ``round_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``scorecard_id``, ``course_id``, ``course_name``, ``golfer_id``, ``golfer_name``, ``handicap``, ``tee``, ``round_date``, ``holes_played``, ``holes``, ``total_strokes``, ``total_par``, ``score_to_par``, ``stableford_points``, ``fairways_hit``, ``fairways_possible``, ``greens_in_regulation``, ``greens_possible``, ``total_putts``, ``average_putts``, ``longest_drive_yards``, ``sand_saves``, ``penalty_strokes``, ``weather``, ``playing_partners``, ``status``, ``verified_by``, ``notes``.

        Example:
        | ${result}= | Generate Golf Scorecard |
        """
        course = course or self.generate_golf_course()
        golfer = golfer or self.generate_golfer()
        day = date.fromisoformat(str(round_date)[:10]) if round_date else date.today() - timedelta(days=random.randint(0, 60))
        tee = tee or golfer.get("preferred_tee", random.choice(self.TEE_NAMES))
        holes = course.get("holes_detail") or [{"hole_number": i, "par": random.choice([3, 4, 4, 4, 5]), "yards": 350} for i in range(1, 19)]
        handicap = float(golfer.get("handicap", 18))
        scores = []
        total_strokes = 0
        total_par = 0
        stableford = 0
        fairways = 0
        gir = 0
        putts_total = 0
        for hole in holes:
            par = int(hole["par"])
            expected = par + round(handicap / 18.0)
            strokes = max(1, int(random.gauss(expected, 1.2)))
            strokes = min(strokes, par + 4)
            putts = random.randint(1, 3)
            fairway = par >= 4 and random.choice([True, True, True, False])
            green = random.choice([True, True, False])
            total_strokes += strokes
            total_par += par
            points = max(0, par + 1 - strokes + (2 if handicap >= 18 else 1))
            stableford += points
            fairways += 1 if fairway else 0
            gir += 1 if green else 0
            putts_total += putts
            scores.append({"hole": hole["hole_number"], "par": par, "yards": hole["yards"], "strokes": strokes, "score_to_par": strokes - par, "putts": putts, "fairway_hit": fairway, "green_in_regulation": green, "stableford_points": points})
        return {
            "scorecard_id": f"sc_{secrets.token_hex(4)}",
            "course_id": course.get("course_id"),
            "course_name": course.get("name"),
            "golfer_id": golfer.get("golfer_id"),
            "golfer_name": golfer.get("name"),
            "handicap": handicap,
            "tee": tee,
            "round_date": day.isoformat(),
            "holes_played": len(scores),
            "holes": scores,
            "total_strokes": total_strokes,
            "total_par": total_par,
            "score_to_par": total_strokes - total_par,
            "stableford_points": stableford,
            "fairways_hit": fairways,
            "fairways_possible": sum(1 for hole in holes if int(hole["par"]) >= 4),
            "greens_in_regulation": gir,
            "greens_possible": len(holes),
            "total_putts": putts_total,
            "average_putts": round(putts_total / max(1, len(scores)), 2),
            "longest_drive_yards": random.randint(180, 340),
            "sand_saves": random.randint(0, 4),
            "penalty_strokes": random.randint(0, 6),
            "weather": random.choice(["Clear", "Sunny", "Windy", "Hot", "Cloudy"]),
            "playing_partners": [self._person() for _ in range(random.randint(0, 3))],
            "status": status or random.choice(["in_progress", "completed", "completed", "completed", "verified", "disqualified"]),
            "verified_by": self._person() if random.random() < 0.5 else None,
            "notes": random.choice(["", "Great back nine", "Windy conditions", "Course record check", "Stableford competition"]),
        }

    @keyword("Generate Golf Tournament")
    def generate_golf_tournament(self, name=None, course=None, format=None, days_ahead=None, players_count=None, status=None):
        """Generates a golf tournament with format, schedule, field, entry fee and prize.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``format`` (default ``None``): Optional screening format override.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``players_count`` (default ``None``): Optional number of players items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``name``, ``course_id``, ``course_name``, ``format``, ``tournament_type``, ``date_start``, ``date_end``, ``rounds``, ``players_registered``, ``players_capacity``, ``cut_after_round``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``first_prize``, ``currency``, ``handicap_limit``, ``registration_deadline``, ``tee_times_start``, ``shotgun_start``, ``caddies_included``, ``prizes``, ``sponsor``, ``organizer``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Golf Tournament |
        """
        course = course or self.generate_golf_course()
        format = format or random.choice(self.FORMATS)
        if format not in self.FORMATS:
            format = "Stroke Play"
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([-14, 7, 14, 30, 60, 90]))
        field = int(players_count) if players_count is not None else random.choice([24, 48, 72, 96, 120, 144])
        fee = round(random.uniform(200, 3500), 2)
        return {
            "tournament_id": f"gtrn_{secrets.token_hex(4)}",
            "tournament_code": f"GT-{day.year}-{random.randint(1000, 9999)}",
            "name": name or f"{course.get('city', 'Riyadh')} {random.choice(['Open', 'Masters', 'Classic', 'Corporate Cup', 'Invitational', 'Amateur Championship'])} {day.year}",
            "course_id": course.get("course_id"),
            "course_name": course.get("name"),
            "format": format,
            "tournament_type": random.choice(["Amateur", "Professional", "Pro-Am", "Corporate", "Charity", "Junior", "Senior"]),
            "date_start": day.isoformat(),
            "date_end": (day + timedelta(days=random.choice([1, 1, 2, 3]))).isoformat(),
            "rounds": random.choice([1, 2, 3, 4]),
            "players_registered": field,
            "players_capacity": int(field * random.uniform(1.0, 1.5)),
            "cut_after_round": 2 if random.random() < 0.5 else None,
            "entry_fee": fee,
            "total_entry_fees": round(fee * field, 2),
            "prize_pool": round(random.uniform(5000, 500000), 2),
            "first_prize": round(random.uniform(2000, 100000), 2),
            "currency": "SAR",
            "handicap_limit": random.choice([12, 18, 24, 28, 36]),
            "registration_deadline": (day - timedelta(days=random.choice([3, 7, 14, 21]))).isoformat(),
            "tee_times_start": random.choice(["06:30", "07:00", "07:30", "08:00"]),
            "shotgun_start": random.choice([True, False]),
            "caddies_included": random.choice([True, False]),
            "prizes": random.sample(["Trophy", "Cash", "Gift vouchers", "Golf equipment", "Hotel stay", "Car hole-in-one prize"], k=random.randint(1, 4)),
            "sponsor": random.choice(["Saudi Golf Federation", "Al Noor Bank", "Gulf Motors", "Riyadh Season", "Local Club"]),
            "organizer": self._person(),
            "status": status or random.choice(["announced", "registration_open", "registration_open", "full", "in_progress", "completed", "cancelled"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 90))),
        }

    @keyword("Generate Golf Equipment Rental")
    def generate_golf_equipment_rental(self, course=None, golfer=None, items=None, rental_date=None, days=None, status=None):
        """Generates golf equipment rental with item lines, deposit, total and return status.

        Arguments:
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``golfer`` (default ``None``): Optional golfer value; the default or a generated value is used when omitted.
        - ``items`` (default ``None``): List of item texts/values to process.
        - ``rental_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``course_id``, ``course_name``, ``golfer_id``, ``golfer_name``, ``rental_date``, ``days``, ``return_date``, ``items``, ``items_count``, ``subtotal``, ``deposit``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``deposit_refunded``, ``damage_reported``, ``damage_notes``, ``status``, ``handled_by``.

        Example:
        | ${result}= | Generate Golf Equipment Rental |
        """
        course = course or self.generate_golf_course()
        golfer = golfer or self.generate_golfer()
        rental_day = date.fromisoformat(str(rental_date)[:10]) if rental_date else date.today() + timedelta(days=random.choice([0, 1, 2, 3]))
        days_count = int(days) if days is not None else random.choice([1, 1, 1, 2, 3])
        catalog = [("Full Set Clubs", 150), ("Driver", 60), ("Trolley", 30), ("Golf Cart", 100), ("Golf Balls (dozen)", 45), ("Golf Shoes", 40), ("Umbrella", 15), ("Glove", 25), ("Range Balls (100)", 35)]
        selected = items or random.sample(catalog, k=min(len(catalog), random.randint(1, 4)))
        lines = []
        subtotal = 0.0
        for item in selected:
            if isinstance(item, (list, tuple)):
                name, daily = item[0], float(item[1])
            else:
                found = next((c for c in catalog if str(item).lower() in c[0].lower()), None)
                name, daily = found if found else (str(item), round(random.uniform(20, 150), 2))
            qty = random.randint(1, 2)
            line = round(daily * qty * days_count, 2)
            subtotal += line
            lines.append({"item_name": name, "quantity": qty, "rate_per_day": daily, "days": days_count, "line_total": line})
        subtotal = round(subtotal, 2)
        deposit = round(subtotal * 0.3, 2)
        vat = round(subtotal * 0.15, 2)
        return {
            "rental_id": f"grnt_{secrets.token_hex(4)}",
            "rental_number": f"RNT-{random.randint(100000, 999999)}",
            "course_id": course.get("course_id"),
            "course_name": course.get("name"),
            "golfer_id": golfer.get("golfer_id"),
            "golfer_name": golfer.get("name"),
            "rental_date": rental_day.isoformat(),
            "days": days_count,
            "return_date": (rental_day + timedelta(days=days_count)).isoformat(),
            "items": lines,
            "items_count": len(lines),
            "subtotal": subtotal,
            "deposit": deposit,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "pending"]),
            "deposit_refunded": random.choice([True, True, False]),
            "damage_reported": random.choice([False, False, False, True]),
            "damage_notes": random.choice([None, None, "Scratch on driver", "Missing ball marker", "Dirty shoes"]),
            "status": status or random.choice(["reserved", "checked_out", "checked_out", "returned", "returned", "late", "cancelled"]),
            "handled_by": self._person(),
        }

    @keyword("Generate Golf Lesson")
    def generate_golf_lesson(self, course=None, golfer=None, professional=None, focus=None, days_ahead=None, duration_minutes=None, status=None):
        """Generates a golf lesson with date, professional, focus, rate and notes.

        Arguments:
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``golfer`` (default ``None``): Optional golfer value; the default or a generated value is used when omitted.
        - ``professional`` (default ``None``): Optional professional value; the default or a generated value is used when omitted.
        - ``focus`` (default ``None``): Optional lesson focus override.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``lesson_id``, ``lesson_number``, ``course_id``, ``course_name``, ``city``, ``golfer_id``, ``golfer_name``, ``professional_name``, ``pga_certified``, ``focus``, ``lesson_date``, ``start_time``, ``duration_minutes``, ``location``, ``rate``, ``currency``, ``payment_status``, ``swing_analysis_video``, ``launch_monitor_used``, ``handicap_before``, ``handicap_target``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Golf Lesson |
        """
        course = course or self.generate_golf_course()
        golfer = golfer or self.generate_golfer()
        focus = focus or random.choice(self.LESSON_FOCUS)
        if focus not in self.LESSON_FOCUS:
            focus = random.choice(self.LESSON_FOCUS)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([0, 1, 2, 3, 5, 7, 14]))
        time = random.choice(["07:00", "08:00", "09:30", "11:00", "15:00", "16:30", "17:30"])
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([30, 45, 60, 90])
        rate = round(duration / 60.0 * random.uniform(200, 650), 2)
        return {
            "lesson_id": f"glsn_{secrets.token_hex(4)}",
            "lesson_number": f"LS-{random.randint(100000, 999999)}",
            "course_id": course.get("course_id"),
            "course_name": course.get("name"),
            "city": course.get("city"),
            "golfer_id": golfer.get("golfer_id"),
            "golfer_name": golfer.get("name"),
            "professional_name": professional or self._person(),
            "pga_certified": random.choice([True, True, False]),
            "focus": focus,
            "lesson_date": day.isoformat(),
            "start_time": time,
            "duration_minutes": duration,
            "location": random.choice(["Driving Range", "Practice Green", "Chipping Area", "Golf Course", "Indoor Studio"]),
            "rate": rate,
            "currency": "SAR",
            "payment_status": random.choice(["paid", "paid", "pending"]),
            "swing_analysis_video": random.choice([True, False]),
            "launch_monitor_used": random.choice([True, False]),
            "handicap_before": golfer.get("handicap"),
            "handicap_target": round(max(0.0, float(golfer.get("handicap", 20)) - random.uniform(0.5, 3.0)), 1),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "no_show", "cancelled"]),
            "notes": random.choice(["", "Work on tempo", "Fix grip", "Improve putting distance control", "Bring own clubs", "Video review after session"]),
        }
