import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CricketClubDataGenerator:
    """
    Robot Framework library for cricket-club test data: clubs, pitches, players,
    matches, practice sessions, equipment rentals, tournaments and memberships.

    Examples:
    | ${club}= | Generate Cricket Club | city=Riyadh |
    | ${pitch}= | Generate Cricket Pitch | club=${club} |
    | ${match}= | Generate Cricket Match | club=${club} | pitch=${pitch} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MATCH_FORMATS = ["T20", "T10", "ODI 50 Over", "Test 2-Day", "Club 20 Over", "Club 35 Over", "Hardball T20", "Tennis Ball Cricket", "Indoor Cricket", "Youth 20 Over", "Public Holiday Match", "Six-a-Side"]
    PLAYER_ROLES = ["Batsman", "Bowler", "All-Rounder", "Wicket-Keeper", "Opening Batsman", "Fast Bowler", "Spin Bowler", "Batting All-Rounder", "Bowling All-Rounder", "Captain", "Vice-Captain", "Fielder"]
    PLAYER_LEVELS = ["Beginner", "Beginner", "Club", "Club", "Intermediate", "Advanced", "First Class", "Professional"]
    PITCH_TYPES = ["Turf Pitch", "Matting Pitch", "Concrete Pitch", "Astro Turf Pitch", "Indoor Pitch", "Synthetic Pitch"]
    BALL_TYPES = ["Leather Red", "Leather White", "Tennis Ball", "Synthetic Soft Ball", "Tape Ball", "Indoor Soft Ball"]
    TEAM_NAMES = ["Desert Falcons", "Riyadh Royals", "Gulf XI", "Green Stars", "Thunder XI", "Sandy Smashers", "Blue Warriors", "Lahore Legends", "Jeddah Giants"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid", "Bilal", "Usman", "Imran", "Rizwan"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri", "Khan", "Ahmed", "Iqbal", "Rashid"]
    CLUB_NAMES = ["Riyadh Cricket Club", "Desert Cricket Club", "Cricket Kingdom", "Saudi Strikers", "Gulf Cricket Club", "Green Field Cricket Club", "Jeddah Cricket Club", "Royal Cricket Club"]
    BAT_BRANDS = ["Kookaburra", "Gray-Nicolls", "Gunn & Moore", "SS", "MRF", "CEAT", "New Balance", "Adidas"]
    BALL_BRANDS = ["Kookaburra", "Dukes", "SG", "Gray-Nicolls", "CA", "Club Brand"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CricketClubDataGenerator.FIRST_NAMES)} {random.choice(CricketClubDataGenerator.LAST_NAMES)}"

    @keyword("Get Cricket Club Match Formats")
    def get_cricket_club_match_formats(self):
        """Returns supported cricket match formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cricket Club Match Formats |
        """
        return list(self.MATCH_FORMATS)

    @keyword("Get Cricket Club Player Roles")
    def get_cricket_club_player_roles(self):
        """Returns supported cricket player roles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cricket Club Player Roles |
        """
        return list(self.PLAYER_ROLES)

    @keyword("Generate Cricket Club")
    def generate_cricket_club(self, name=None, city=None, status=None):
        """Generates a cricket club with pitches, teams, coaches, facilities, fees and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``owner_name``, ``club_manager``, ``head_coach``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``founded_year``, ``ground_area_sqm``, ``pitches_count``, ``pitch_types``, ``turf_pitches``, ``matting_pitches``, ``indoor_pitches``, ``practice_nets``, ``bowling_machines``, ``floodlights``, ``night_matches``, ``pavilion``, ``changing_rooms``, ``showers``, ``spectator_seating``, ``scoreboard``, ``electronic_scoreboard``, ``commentary_box``, ``cafe``, ``pro_shop``, ``gym``, ``swimming_pool``, ``teams_count``, ``league_teams``, ``junior_teams``, ``players_count``, ``coaches_count``, ``umpires_count``, ``scorers_count``, ``match_formats``, ``primary_format``, ``ball_types``, ``junior_academy``, ``ladies_cricket``, ``indoor_cricket``, ``practice_net_rate``, ``pitch_booking_rate``, ``floodlight_charge``, ``coaching_fee``, ``membership_fee``, ``season_fee``, ``currency``, ``ball_rental_price``, ``kit_rental_price``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``parking_spaces``, ``wheelchair_accessible``, ``staff_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cricket Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        pitches = random.randint(1, 8)
        return {
            "club_id": f"crcl_{secrets.token_hex(4)}",
            "club_code": f"CC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "club_manager": self._person(),
            "head_coach": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@cricketclub.example.sa",
            "website": f"https://www.cricketclub_{secrets.token_hex(2)}.example.sa",
            "founded_year": random.randint(1995, 2023),
            "ground_area_sqm": round(random.uniform(5000, 50000), 1),
            "pitches_count": pitches,
            "pitch_types": random.sample(self.PITCH_TYPES, k=random.randint(2, 5)),
            "turf_pitches": random.randint(0, pitches),
            "matting_pitches": random.randint(0, pitches),
            "indoor_pitches": random.randint(0, max(1, pitches // 2)),
            "practice_nets": random.randint(2, 12),
            "bowling_machines": random.randint(0, 3),
            "floodlights": random.choice([True, True, False]),
            "night_matches": random.choice([True, True, False]),
            "pavilion": random.choice([True, True, False]),
            "changing_rooms": random.choice([True, True, False]),
            "showers": random.choice([True, True, False]),
            "spectator_seating": random.randint(20, 1000),
            "scoreboard": random.choice([True, True, False]),
            "electronic_scoreboard": random.choice([True, False]),
            "commentary_box": random.choice([False, False, True]),
            "cafe": random.choice([True, True, False]),
            "pro_shop": random.choice([True, True, False]),
            "gym": random.choice([False, False, True]),
            "swimming_pool": random.choice([False, False, True]),
            "teams_count": random.randint(1, 8),
            "league_teams": random.randint(0, 6),
            "junior_teams": random.randint(0, 4),
            "players_count": random.randint(20, 400),
            "coaches_count": random.randint(1, 10),
            "umpires_count": random.randint(0, 8),
            "scorers_count": random.randint(0, 4),
            "match_formats": random.sample(self.MATCH_FORMATS, k=random.randint(4, 8)),
            "primary_format": random.choice(["T20", "Hardball T20", "Club 20 Over", "ODI 50 Over", "Tennis Ball Cricket"]),
            "ball_types": random.sample(self.BALL_TYPES, k=random.randint(2, 5)),
            "junior_academy": random.choice([True, True, False]),
            "ladies_cricket": random.choice([False, False, True]),
            "indoor_cricket": random.choice([False, False, True]),
            "practice_net_rate": round(random.uniform(40, 120), 2),
            "pitch_booking_rate": round(random.uniform(150, 500), 2),
            "floodlight_charge": round(random.uniform(50, 150), 2),
            "coaching_fee": round(random.uniform(150, 450), 2),
            "membership_fee": round(random.uniform(300, 1200), 2),
            "season_fee": round(random.uniform(700, 2500), 2),
            "currency": "SAR",
            "ball_rental_price": round(random.uniform(30, 100), 2),
            "kit_rental_price": round(random.uniform(50, 150), 2),
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "parking_spaces": random.randint(20, 250),
            "wheelchair_accessible": random.choice([False, False, True]),
            "staff_count": random.randint(5, 50),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1500),
            "opening_hours": random.choice(["06:00-23:00", "06:00-22:00", "07:00-23:00", "24/7", "08:00-22:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "seasonal", "renovation", "closed"]),
            "notes": random.choice(["", "Great turf pitch", "Active weekend league", "Junior academy strong", "Floodlit night matches", "Indoor nets available", "Large community ground"]),
        }

    @keyword("Generate Cricket Pitch")
    def generate_cricket_pitch(self, club=None, pitch_type=None, status=None):
        """Generates a cricket pitch with surface, dimensions, condition, bounce, maintenance and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``pitch_type`` (default ``None``): Optional pitch type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``pitch_id``, ``pitch_code``, ``pitch_number``, ``name``, ``pitch_type``, ``club_id``, ``club_name``, ``city``, ``surface``, ``surface_condition``, ``length_m``, ``width_m``, ``soil_type``, ``grass_cover``, ``bounce``, ``pace``, ``turn``, ``crack_width_mm``, ``dampness``, ``preparation_days``, ``last_used_date``, ``next_maintenance_date``, ``maintenance_required``, ``maintenance_notes``, ``floodlights``, ``covered``, ``sight_screens``, ``boundary_rope``, ``pitch_rating``, ``matches_played_season``, ``highest_score``, ``lowest_score``, ``avg_first_innings_score``, ``preferred_ball_type``, ``booking_rate``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cricket Pitch |
        """
        club = club or self.generate_cricket_club()
        pitch_type = pitch_type or random.choice(club.get("pitch_types", self.PITCH_TYPES))
        if pitch_type not in self.PITCH_TYPES:
            pitch_type = "Turf Pitch"
        number = random.randint(1, int(club.get("pitches_count", 4) or 4))
        length_m = random.uniform(20.0, 20.12)
        return {
            "pitch_id": f"crpt_{secrets.token_hex(4)}",
            "pitch_code": f"P-{number:02d}",
            "pitch_number": number,
            "name": f"Pitch {number}",
            "pitch_type": pitch_type,
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "surface": random.choice(["Natural turf", "Matting", "Concrete", "Astro turf", "Synthetic", "Clay"]),
            "surface_condition": random.choice(["excellent", "good", "good", "fair", "worn", "needs_maintenance"]),
            "length_m": round(length_m, 2),
            "width_m": round(random.uniform(2.5, 3.2), 2),
            "soil_type": random.choice(["Clay", "Sandy", "Loam", "Black soil", "Red soil", "Matting"]),
            "grass_cover": random.choice(["Full", "Patchy", "Worn ends", "Bare", "Artificial"]),
            "bounce": random.choice(["Low", "Uneven", "Medium", "Good", "Bouncy", "Two-paced"]),
            "pace": random.choice(["Slow", "Slow-medium", "Medium", "Fast", "Variable"]),
            "turn": random.choice(["None", "Little", "Moderate", "Sharp", "Variable"]),
            "crack_width_mm": random.choice([0, 0, 1, 2, 4, 6]),
            "dampness": random.choice(["Dry", "Dry", "Slightly damp", "Moist"]),
            "preparation_days": random.randint(0, 14),
            "last_used_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat() if random.choice([False, True]) else None,
            "next_maintenance_date": (date.today() + timedelta(days=random.randint(1, 30))).isoformat(),
            "maintenance_required": random.choice([False, False, False, True]),
            "maintenance_notes": random.choice([None, None, None, "Ends worn out", "Crack wide", "Matting torn", "Grass cover thin", "Needs rolling"]),
            "floodlights": bool(club.get("floodlights", True)),
            "covered": "Indoor" in pitch_type,
            "sight_screens": random.choice([True, True, False]),
            "boundary_rope": random.choice([True, True, False]),
            "pitch_rating": random.choice(["Good", "Good", "Good", "Average", "Excellent"]),
            "matches_played_season": random.randint(0, 60),
            "highest_score": random.randint(80, 260),
            "lowest_score": random.randint(30, 110),
            "avg_first_innings_score": random.randint(100, 220),
            "preferred_ball_type": random.choice(["Leather Red", "Leather White", "Tennis Ball", "Tape Ball"]),
            "booking_rate": round(float(club.get("pitch_booking_rate", 250)) * random.uniform(0.95, 1.15), 2),
            "currency": "SAR",
            "status": status or random.choice(["available", "available", "available", "in_use", "preparing", "maintenance", "reserved", "closed"]),
            "notes": random.choice(["", "Pace-friendly", "Great for spinners", "New matting", "High-scoring pitch", "Needs roller", "Center pitch"]),
        }

    @keyword("Generate Cricket Player")
    def generate_cricket_player(self, name=None, role=None, skill_level=None, city=None, status=None):
        """Generates a cricket player with role, batting/bowling styles, stats, equipment, contacts and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``skill_level`` (default ``None``): Optional skill level value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``role``, ``skill_level``, ``batting_hand``, ``bowling_style``, ``wicket_keeper``, ``batting_order``, ``jersey_number``, ``jersey_size``, ``bat_brand``, ``bat_weight_grams``, ``bat_type``, ``gloves_size``, ``pads_size``, ``owns_kit``, ``matches_played``, ``innings_batted``, ``runs_scored``, ``balls_faced``, ``batting_average``, ``strike_rate``, ``highest_score``, ``fifties``, ``hundreds``, ``overs_bowled``, ``wickets_taken``, ``bowling_average``, ``economy_rate``, ``best_bowling``, ``catches_taken``, ``stumpings``, ``player_of_match_awards``, ``team_name``, ``captain``, ``preferred_batting_position``, ``preferred_bowling_overs``, ``fitness_level``, ``injuries``, ``has_membership``, ``membership_type``, ``availability``, ``preferred_format``, ``birthday``, ``preferred_contact``, ``emergency_contact``, ``emergency_phone``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Cricket Player |
        """
        name = name or self._person()
        role = role or random.choice(self.PLAYER_ROLES)
        if role not in self.PLAYER_ROLES:
            role = "All-Rounder"
        skill_level = skill_level or random.choice(self.PLAYER_LEVELS)
        if skill_level not in self.PLAYER_LEVELS:
            skill_level = "Club"
        city = city or random.choice(self.CITIES)
        age = random.randint(8, 48)
        return {
            "player_id": f"crpl_{secrets.token_hex(4)}",
            "player_number": f"CP-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "male", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"player_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "role": role,
            "skill_level": skill_level,
            "batting_hand": random.choice(["Right", "Right", "Right", "Left"]),
            "bowling_style": random.choice(["Right-arm fast", "Right-arm medium", "Right-arm off-spin", "Left-arm fast", "Left-arm medium", "Left-arm orthodox", "Leg spin", "Does not bowl"]),
            "wicket_keeper": role == "Wicket-Keeper" or random.choice([False, False, True]),
            "batting_order": random.choice(["Opener", "Top order", "Middle order", "Lower order", "Tailender"]),
            "jersey_number": random.randint(1, 99),
            "jersey_size": random.choice(["S", "M", "L", "XL", "XXL"]),
            "bat_brand": random.choice(self.BAT_BRANDS),
            "bat_weight_grams": random.randint(1100, 1300),
            "bat_type": random.choice(["English Willow", "Kashmir Willow", "Softball bat", "Tennis ball bat"]),
            "gloves_size": random.choice(["M", "L", "XL"]),
            "pads_size": random.choice(["M", "L", "XL"]),
            "owns_kit": random.choice([True, True, False]),
            "matches_played": random.randint(0, 300),
            "innings_batted": random.randint(0, 280),
            "runs_scored": random.randint(0, 8000),
            "balls_faced": random.randint(0, 6000),
            "batting_average": round(random.uniform(5, 55), 2),
            "strike_rate": round(random.uniform(70, 160), 1),
            "highest_score": random.randint(10, 200),
            "fifties": random.randint(0, 30),
            "hundreds": random.randint(0, 8),
            "overs_bowled": random.randint(0, 1500),
            "wickets_taken": random.randint(0, 300),
            "bowling_average": round(random.uniform(12, 60), 2),
            "economy_rate": round(random.uniform(5, 11), 2),
            "best_bowling": f"{random.randint(2, 7)}/{random.randint(5, 45)}",
            "catches_taken": random.randint(0, 100),
            "stumpings": random.randint(0, 50) if role == "Wicket-Keeper" else 0,
            "player_of_match_awards": random.randint(0, 20),
            "team_name": random.choice([None, None, random.choice(self.TEAM_NAMES)]),
            "captain": role == "Captain" or random.choice([False, False, True]),
            "preferred_batting_position": random.randint(1, 11),
            "preferred_bowling_overs": random.randint(0, 10),
            "fitness_level": random.choice(["Good", "Good", "Average", "Excellent"]),
            "injuries": random.sample(["None", "None", "None", "Hamstring", "Shoulder", "Back pain", "Knee pain", "Finger injury"], k=random.randint(1, 2)),
            "has_membership": random.choice([False, False, True]),
            "membership_type": random.choice(["Season", "Annual", "Team", "Junior"]) if random.choice([False, True]) else None,
            "availability": random.choice(["Weekends", "Friday", "Saturday", "Evenings", "Any day"]),
            "preferred_format": random.choice(self.MATCH_FORMATS),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "referral_source": random.choice(["Walk-in", "Friend", "School", "Tournament", "Instagram", "Club member"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "Power hitter", "Fast bowler", "All-rounder", "Team captain", "Junior player", "Wicket-keeper", "Loves T20"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 900))),
        }

    @keyword("Generate Cricket Match")
    def generate_cricket_match(self, club=None, pitch=None, team_a=None, team_b=None, match_format=None, days_from_now=None, status=None):
        """Generates a cricket match with teams, toss, scorecard, innings, result, awards and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``pitch`` (default ``None``): Optional pitch value; the default or a generated value is used when omitted.
        - ``team_a`` (default ``None``): Optional team a value; the default or a generated value is used when omitted.
        - ``team_b`` (default ``None``): Optional team b value; the default or a generated value is used when omitted.
        - ``match_format`` (default ``None``): Optional match format value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``match_id``, ``match_code``, ``club_id``, ``club_name``, ``city``, ``pitch_id``, ``pitch_number``, ``match_format``, ``overs_per_side``, ``team_a_name``, ``team_b_name``, ``match_date``, ``start_time``, ``start_at``, ``toss_winner``, ``toss_decision``, ``team_a_score``, ``team_a_wickets``, ``team_a_overs``, ``team_b_score``, ``team_b_wickets``, ``team_b_overs``, ``first_innings_score``, ``second_innings_score``, ``winner_team``, ``win_margin``, ``tie``, ``top_scorer_name``, ``top_scorer_runs``, ``top_scorer_balls``, ``best_bowler_name``, ``best_bowler_wickets``, ``best_bowler_runs``, ``sixes_total``, ``fours_total``, ``extras_total``, ``dot_balls_total``, ``player_of_match``, ``umpires``, ``scorer_name``, ``ball_type``, ``weather``, ``temperature_c``, ``floodlights_used``, ``result``, ``scorecard_url``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cricket Match |
        """
        club = club or self.generate_cricket_club()
        pitch = pitch or self.generate_cricket_pitch(club)
        team_a = team_a or random.choice(self.TEAM_NAMES)
        team_b = team_b or random.choice([t for t in self.TEAM_NAMES if t != team_a])
        match_format = match_format or random.choice(club.get("match_formats", self.MATCH_FORMATS))
        if match_format not in self.MATCH_FORMATS:
            match_format = "T20"
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-10, -3, 0, 0, 1, 2, 5, 7, 14]))
        overs = 20 if "T20" in match_format or "20 Over" in match_format else 10 if "T10" in match_format else 50 if "50 Over" in match_format else 35 if "35 Over" in match_format else 20
        start_hour = random.choice([7, 8, 9, 13, 14, 15, 19])
        start = datetime(day.year, day.month, day.day, start_hour, 0, tzinfo=timezone.utc)
        score_a = random.randint(60, overs * 10 + 20)
        score_b = random.randint(50, overs * 10 + 10)
        wickets_a = random.randint(2, 10)
        wickets_b = random.randint(2, 10)
        team_a_won = score_a > score_b
        disciplined = random.choice([True, False])
        return {
            "match_id": f"crmt_{secrets.token_hex(5)}",
            "match_code": f"CRM-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "pitch_id": pitch.get("pitch_id"),
            "pitch_number": pitch.get("pitch_number"),
            "match_format": match_format,
            "overs_per_side": overs,
            "team_a_name": team_a,
            "team_b_name": team_b,
            "match_date": day.isoformat(),
            "start_time": f"{start_hour:02d}:00",
            "start_at": self._iso(start),
            "toss_winner": random.choice([team_a, team_b]),
            "toss_decision": random.choice(["Bat", "Bowl"]),
            "team_a_score": score_a,
            "team_a_wickets": wickets_a,
            "team_a_overs": round(random.uniform(overs * 0.6, overs), 1),
            "team_b_score": score_b,
            "team_b_wickets": wickets_b,
            "team_b_overs": round(random.uniform(overs * 0.55, overs), 1),
            "first_innings_score": score_a,
            "second_innings_score": score_b,
            "winner_team": team_a if team_a_won else team_b,
            "win_margin": f"{abs(score_a - score_b)} runs" if team_a_won else f"{random.randint(1, 8)} wickets",
            "tie": score_a == score_b,
            "top_scorer_name": self._person(),
            "top_scorer_runs": random.randint(25, 120),
            "top_scorer_balls": random.randint(15, 90),
            "best_bowler_name": self._person(),
            "best_bowler_wickets": random.randint(2, 6),
            "best_bowler_runs": random.randint(12, 50),
            "sixes_total": random.randint(2, 30),
            "fours_total": random.randint(5, 40),
            "extras_total": random.randint(1, 30),
            "dot_balls_total": random.randint(20, 90),
            "player_of_match": self._person(),
            "umpires": [self._person(), self._person()],
            "scorer_name": self._person(),
            "ball_type": pitch.get("preferred_ball_type", random.choice(self.BALL_TYPES)),
            "weather": random.choice(["Sunny", "Hot", "Clear", "Cloudy", "Windy", "Evening"]),
            "temperature_c": round(random.uniform(20, 42), 1),
            "floodlights_used": start_hour >= 19 or random.choice([False, True]),
            "result": f"{team_a if team_a_won else team_b} won by {abs(score_a - score_b)} runs" if team_a_won else f"{team_b} won by {random.randint(1, 8)} wickets",
            "scorecard_url": f"https://scores.cricketclub.example.sa/match/{secrets.token_hex(4)}",
            "photos_count": random.randint(0, 25),
            "status": status or ("completed" if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "live", "completed", "abandoned", "cancelled"])),
            "notes": random.choice(["", "Close match", "Great batting display", "Excellent bowling spell", "Rain affected", "Last over thriller", "Good crowd"]),
        }

    @keyword("Generate Cricket Practice Session")
    def generate_cricket_practice_session(self, club=None, player=None, coach_name=None, days_from_now=None, status=None):
        """Generates a cricket practice session with nets, coach, drills, schedule, pricing and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``coach_name`` (default ``None``): Optional coach name override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_number``, ``club_id``, ``club_name``, ``city``, ``player_id``, ``player_name``, ``player_role``, ``coach_name``, ``coach_certification``, ``session_type``, ``session_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``net_number``, ``lane_type``, ``bowling_machine_used``, ``focus_areas``, ``drills``, ``balls_faced``, ``overs_bowled``, ``players_count``, ``coach_feedback``, ``video_recorded``, ``fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``checked_in``, ``attended``, ``rating``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cricket Practice Session |
        """
        club = club or self.generate_cricket_club()
        player = player or self.generate_cricket_player(city=club.get("city"))
        coach_name = coach_name or self._person()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 1, 2, 3, 5, 7]))
        hour = random.choice([6, 7, 8, 17, 18, 19, 20])
        duration = random.choice([60, 90, 120])
        fee = round(float(club.get("practice_net_rate", 70)) * (duration / 60.0) * random.uniform(0.9, 1.2), 2)
        vat = round(fee * 0.15, 2)
        total = round(fee + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "session_id": f"crps_{secrets.token_hex(5)}",
            "session_number": f"CRP-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "player_role": player.get("role"),
            "coach_name": coach_name,
            "coach_certification": random.choice(["Level 2 Cricket Coach", "Level 3 Cricket Coach", "Former First-Class Player", "Club Coach", "Bowling Coach", "Batting Coach"]),
            "session_type": random.choice(["Batting Nets", "Bowling Nets", "Fielding Practice", "Fitness Session", "Wicket-Keeping Practice", "Match Simulation", "Group Practice"]),
            "session_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "net_number": random.randint(1, int(club.get("practice_nets", 6) or 6)),
            "lane_type": random.choice(["Batting lane", "Bowling machine lane", "Bowling lane", "Throwdown lane", "Indoor net"]),
            "bowling_machine_used": random.choice([False, False, True]),
            "focus_areas": random.sample(["Front foot drive", "Pull shot", "Cover drive", "Yorker", "Bouncer", "Off-spin", "Leg-spin", "Swing bowling", "Wicket-keeping", "Ground fielding", "High catching", "Running between wickets"], k=random.randint(2, 4)),
            "drills": random.sample(["Throwdowns", "Target practice", "Line and length", "Build innings", "Power hitting", "Catching drills", "Fitness runs", "Net match", "Spin bowling", "Death bowling"], k=random.randint(2, 4)),
            "balls_faced": random.randint(0, 120) if "Bowling" not in random.choice(["Batting", "Bowling"]) else None,
            "overs_bowled": random.choice([0, 2, 4, 6, 8]) if random.choice([False, True]) else 0,
            "players_count": random.randint(1, 6),
            "coach_feedback": random.choice(["", "Good footwork", "Need to watch ball closely", "Line improving", "Great improvement", "Work on back foot", "Good bowling rhythm"]),
            "video_recorded": random.choice([False, False, True]),
            "fee": fee,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "pending", "unpaid"]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "attended": random.choice([True, True, False]) if day < date.today() else None,
            "rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Batting practice", "Bowling practice", "Coach requested", "Needs indoor net", "Tournament prep", "Fitness session"]),
        }

    @keyword("Generate Cricket Equipment Rental")
    def generate_cricket_equipment_rental(self, club=None, player=None, item_type=None, status=None):
        """Generates cricket equipment rental with item, condition, deposit, fee, return and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``item_type`` (default ``None``): Optional item type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_number``, ``club_id``, ``club_name``, ``city``, ``player_id``, ``player_name``, ``phone``, ``item_type``, ``brand``, ``model``, ``size``, ``weight_grams``, ``serial_number``, ``rented_at``, ``returned_at``, ``returned``, ``condition_out``, ``condition_in``, ``fee``, ``deposit``, ``deposit_paid``, ``deposit_refunded``, ``damage_fee``, ``damage_notes``, ``late_fee``, ``currency``, ``payment_method``, ``payment_status``, ``staff_name``, ``sanitized``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cricket Equipment Rental |
        """
        club = club or self.generate_cricket_club()
        player = player or self.generate_cricket_player(city=club.get("city"))
        item_type = item_type or random.choice(["Cricket Bat", "Batting Pads", "Batting Gloves", "Wicket-Keeping Gloves", "Wicket-Keeping Pads", "Helmet", "Kit Bag", "Cricket Ball", "Practice Ball Pack", "Stumps Set", "Thigh Guard", "Abdominal Guard"])
        rented = self._now() - timedelta(minutes=random.randint(30, 180))
        returned = random.choice([False, False, False, True])
        fee = round(random.uniform(15, 120), 2)
        deposit = round(random.uniform(0, 400), 2) if "Bat" in item_type or "Kit" in item_type else round(random.uniform(0, 80), 2)
        return {
            "rental_id": f"crrt_{secrets.token_hex(5)}",
            "rental_number": f"CRR-{rented.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "phone": player.get("phone"),
            "item_type": item_type,
            "brand": random.choice(self.BAT_BRANDS) if "Bat" in item_type else random.choice(["Kookaburra", "Gray-Nicolls", "SS", "SG", "CA", "Club Brand"]),
            "model": random.choice(["Blaze", "Kahuna", "Legend", "Scoop", "Harrow", "Club Pro"]) if "Bat" in item_type else random.choice(["Standard", "Pro", "Youth", "Club"]),
            "size": random.choice(["SH", "LH", "Harrow", "Size 6", "Youth", "Senior", "M", "L", "XL"]),
            "weight_grams": random.randint(800, 1300) if "Bat" in item_type else None,
            "serial_number": f"CR-{secrets.token_hex(4).upper()}",
            "rented_at": self._iso(rented),
            "returned_at": self._iso(rented + timedelta(minutes=random.randint(60, 240))) if returned else None,
            "returned": returned,
            "condition_out": random.choice(["excellent", "good", "good", "fair"]),
            "condition_in": random.choice([None, "excellent", "good", "fair", "damaged"]),
            "fee": fee,
            "deposit": deposit,
            "deposit_paid": deposit if random.choice([True, True, False]) else 0.0,
            "deposit_refunded": deposit if returned and random.choice([True, True, False]) else 0.0,
            "damage_fee": round(random.uniform(0, 250), 2) if returned and random.choice([False, False, True]) else 0.0,
            "damage_notes": random.choice([None, None, None, "Bat edge cracked", "Glove torn", "Pad strap broken", "Helmet strap missing", "Ball lost"]),
            "late_fee": round(random.uniform(0, 50), 2) if not returned and random.choice([False, True]) else 0.0,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "Member Account"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "staff_name": self._person(),
            "sanitized": random.choice([True, True, False]),
            "status": status or ("returned" if returned else random.choice(["reserved", "picked_up", "out", "out", "overdue", "damaged", "lost", "cancelled"])),
            "notes": random.choice(["", "Youth size requested", "Match day rental", "Member discount applied", "Helmet included", "Returned after nets"]),
        }

    @keyword("Generate Cricket Tournament")
    def generate_cricket_tournament(self, club=None, days_from_now=None, status=None):
        """Generates a cricket tournament with format, teams, schedule, prizes, standings and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``name``, ``club_id``, ``club_name``, ``city``, ``tournament_date``, ``start_time``, ``duration_days``, ``format``, ``match_format``, ``teams_max``, ``teams_registered``, ``players_per_team``, ``entry_fee_per_team``, ``currency``, ``prize_pool``, ``first_prize``, ``second_prize``, ``third_prize``, ``trophies``, ``medals``, ``jerseys``, ``man_of_the_tournament_prize``, ``best_batsman_prize``, ``best_bowler_prize``, ``pitches_used``, ``match_balls``, ``umpires_count``, ``scorers_count``, ``min_age``, ``skill_level``, ``registration_deadline``, ``spectators_allowed``, ``live_scoring``, ``live_stream``, ``sponsor``, ``organizer_name``, ``organizer_phone``, ``winner_team``, ``runner_up_team``, ``player_of_tournament``, ``standings``, ``results_published``, ``photos_count``, ``status``, ``notes``, ``rank``, ``team``, ``points``.

        Example:
        | ${result}= | Generate Cricket Tournament |
        """
        club = club or self.generate_cricket_club()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 5, 7, 14, 30]))
        teams = random.randint(4, 20)
        fee = round(random.uniform(300, 1500), 2)
        return {
            "tournament_id": f"crtn_{secrets.token_hex(4)}",
            "tournament_code": f"CRT-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{club.get('name')} {random.choice(['Cricket Cup', 'T20 Championship', 'Riyadh Premier League', 'Desert Trophy', 'Six-a-Side Cup', 'Community Cup'])} {day.year}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "tournament_date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "14:00", "16:00"]),
            "duration_days": random.choice([1, 2, 3, 5, 7]),
            "format": random.choice(["T20 League", "Knockout T20", "Round Robin", "Group + Semi-Final + Final", "Six-a-Side", "Tennis Ball Cup", "Youth Tournament"]),
            "match_format": random.choice(club.get("match_formats", self.MATCH_FORMATS)),
            "teams_max": teams * 2,
            "teams_registered": teams,
            "players_per_team": random.choice([7, 8, 11, 12]),
            "entry_fee_per_team": fee,
            "currency": "SAR",
            "prize_pool": round(random.uniform(2000, 60000), 2),
            "first_prize": round(random.uniform(1000, 25000), 2),
            "second_prize": round(random.uniform(500, 12000), 2),
            "third_prize": round(random.uniform(250, 6000), 2),
            "trophies": random.choice([True, True, False]),
            "medals": random.choice([True, True, False]),
            "jerseys": random.choice([False, False, True]),
            "man_of_the_tournament_prize": round(random.uniform(100, 2000), 2),
            "best_batsman_prize": round(random.uniform(100, 2000), 2),
            "best_bowler_prize": round(random.uniform(100, 2000), 2),
            "pitches_used": random.randint(1, int(club.get("pitches_count", 4) or 4)),
            "match_balls": random.choice(["Kookaburra", "SG", "Dukes", "Tennis Ball", "Tape Ball"]),
            "umpires_count": random.randint(2, 12),
            "scorers_count": random.randint(1, 6),
            "min_age": random.choice([10, 12, 14, 16, 18]),
            "skill_level": random.choice(["All levels", "Club", "Intermediate", "Advanced", "Open"]),
            "registration_deadline": (day - timedelta(days=random.randint(1, 14))).isoformat(),
            "spectators_allowed": random.choice([True, True, False]),
            "live_scoring": random.choice([True, True, False]),
            "live_stream": random.choice([False, False, True]),
            "sponsor": random.choice([None, "Local Cricket Store", "Energy Drink Brand", "Telecom Partner"]),
            "organizer_name": self._person(),
            "organizer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "winner_team": random.choice(self.TEAM_NAMES) if day < date.today() else None,
            "runner_up_team": random.choice(self.TEAM_NAMES) if day < date.today() else None,
            "player_of_tournament": self._person() if day < date.today() else None,
            "standings": [{"rank": i + 1, "team": random.choice(self.TEAM_NAMES), "points": random.randint(2, 16)} for i in range(min(4, teams))],
            "results_published": random.choice([False, True]) if day <= date.today() else False,
            "photos_count": random.randint(0, 70) if day <= date.today() else 0,
            "status": status or ("completed" if day < date.today() else random.choice(["announced", "registration_open", "registration_open", "entries_closed", "scheduled", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Community event", "Prize money tournament", "Youth teams welcome", "Floodlit matches", "Live scoring on app", "Teams from across city"]),
        }

    @keyword("Generate Cricket Club Membership")
    def generate_cricket_club_membership(self, club=None, player=None, membership_type=None, status=None):
        """Generates a cricket club membership with type, price, benefits, usage, dates and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``membership_type`` (default ``None``): Optional membership type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``city``, ``player_id``, ``player_name``, ``phone``, ``membership_type``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``net_hours_included``, ``net_hours_used``, ``match_fee_discount_percent``, ``practice_net_priority``, ``team_selection_eligible``, ``free_ball_rental``, ``kit_rental_discount_percent``, ``coaching_discount_percent``, ``tournament_entry_discount``, ``guest_passes``, ``locker_included``, ``family_members_count``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Season``, ``Annual``, ``Team``, ``Junior``, ``Student``, ``Family``, ``Practice Only``, ``Life Member``.

        Example:
        | ${result}= | Generate Cricket Club Membership |
        """
        club = club or self.generate_cricket_club()
        player = player or self.generate_cricket_player(city=club.get("city"))
        membership_type = membership_type or random.choice(["Season", "Annual", "Team", "Junior", "Student", "Family", "Practice Only", "Life Member"])
        price_map = {"Season": 700, "Annual": 1200, "Team": 900, "Junior": 350, "Student": 400, "Family": 1600, "Practice Only": 450, "Life Member": 5000}
        price = round(float(price_map.get(membership_type, 900)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([90, 180, 365]))
        return {
            "membership_id": f"crms_{secrets.token_hex(5)}",
            "membership_number": f"CRM-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "city": club.get("city"),
            "player_id": player.get("player_id"),
            "player_name": player.get("name"),
            "phone": player.get("phone"),
            "membership_type": membership_type,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Seasonal", "Annual", "Quarterly"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "net_hours_included": {"Season": 12, "Annual": 30, "Team": 20, "Junior": 10, "Student": 10, "Family": 30, "Practice Only": 999, "Life Member": 999}.get(membership_type, 12),
            "net_hours_used": random.randint(0, 24),
            "match_fee_discount_percent": {"Season": 10, "Annual": 15, "Team": 20, "Junior": 10, "Student": 10, "Family": 15, "Practice Only": 5, "Life Member": 25}.get(membership_type, 10),
            "practice_net_priority": membership_type in ("Team", "Annual", "Life Member"),
            "team_selection_eligible": membership_type in ("Season", "Annual", "Team", "Life Member"),
            "free_ball_rental": random.choice([False, True]),
            "kit_rental_discount_percent": random.choice([0, 10, 20]),
            "coaching_discount_percent": random.choice([0, 10, 15, 20]),
            "tournament_entry_discount": random.choice([0, 10, 15, 20]),
            "guest_passes": random.randint(0, 3),
            "locker_included": membership_type in ("Annual", "Team", "Life Member") or random.choice([False, True]),
            "family_members_count": random.randint(2, 4) if membership_type == "Family" else 1,
            "loyalty_points": random.randint(0, 3000),
            "total_saved": round(random.uniform(0, 1400), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "League player", "Weekend cricketer", "Junior member", "Team captain", "Life member", "Practice net regular"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }
