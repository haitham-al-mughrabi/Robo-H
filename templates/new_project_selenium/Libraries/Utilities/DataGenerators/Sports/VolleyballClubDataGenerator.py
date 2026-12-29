import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class VolleyballClubDataGenerator:
    """
    Robot Framework library for volleyball-club test data: clubs, teams,
    players, coaches, courts, training sessions, matches, tournaments,
    memberships and invoices.

    Generators are dynamic, derive jersey counts, match winners, fees and totals
    from parent records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Volleyball Club | city=Riyadh |
    | ${player}= | Generate Volleyball Player | position=Setter |
    | ${match}= | Generate Volleyball Match | sets_home=3 | sets_away=1 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    POSITIONS = ["Setter", "Outside Hitter", "Opposite", "Middle Blocker", "Libero", "Defensive Specialist", "Universal", "Coach"]
    LEVELS = ["Beginner", "Intermediate", "Advanced", "Competitive", "Junior", "Masters", "National"]
    COURT_SURFACES = ["Indoor Wood", "Indoor Synthetic", "Beach Sand", "Outdoor Court", "Grass", "Sports Hall"]
    MEMBERSHIP_TIERS = {"Social": 900.0, "Recreational": 2400.0, "Competitive": 5200.0, "Junior": 2800.0, "Masters": 3600.0, "Elite": 8000.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "University District", "Sports City"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Desert Spikers", "Riyadh Volleyball Club", "Blue Nets", "City Aces", "Al Noor Volleyball", "Coastal Spike", "Green Court", "Champions Club"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(VolleyballClubDataGenerator.FIRST_NAMES)} {random.choice(VolleyballClubDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Volleyball Club Positions")
    def get_volleyball_club_positions(self):
        """Returns supported volleyball player positions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Volleyball Club Positions |
        """
        return list(self.POSITIONS)

    @keyword("Get Volleyball Club Levels")
    def get_volleyball_club_levels(self):
        """Returns supported volleyball skill levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Volleyball Club Levels |
        """
        return list(self.LEVELS)

    @keyword("Generate Volleyball Club")
    def generate_volleyball_club(self, name=None, city=None, status=None, overrides=None):
        """Generates a volleyball club with teams, courts, coaches, players, tiers and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``club_manager``, ``head_coach``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``courts_count``, ``indoor_courts``, ``beach_courts``, ``court_surfaces``, ``teams_count``, ``players_count``, ``coaches_count``, ``levels``, ``membership_tiers``, ``youth_academy``, ``beach_program``, ``fitness_room``, ``changing_rooms``, ``cafe``, ``parking_spaces``, ``coaching_price_per_hour``, ``court_hourly_rate``, ``membership_annual``, ``sports_shop``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Volleyball Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        record = {
            "club_id": f"vbc_{secrets.token_hex(4)}",
            "club_code": f"VBC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "president_name": self._person(),
            "club_manager": self._person(),
            "head_coach": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Sports City Road', 'Olaya Street', 'University Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@volleyballclub.example.sa",
            "website": f"https://www.volley_{secrets.token_hex(2)}.example.sa",
            "courts_count": random.randint(1, 12),
            "indoor_courts": random.randint(1, 8),
            "beach_courts": random.randint(0, 6),
            "court_surfaces": random.sample(self.COURT_SURFACES, k=random.randint(1, 3)),
            "teams_count": random.randint(2, 20),
            "players_count": random.randint(30, 420),
            "coaches_count": random.randint(2, 18),
            "levels": random.sample(self.LEVELS, k=random.randint(3, 6)),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "youth_academy": random.choice([True, True, False]),
            "beach_program": random.choice([True, True, False]),
            "fitness_room": random.choice([True, False]),
            "changing_rooms": True,
            "cafe": random.choice([True, False]),
            "parking_spaces": random.randint(20, 400),
            "coaching_price_per_hour": round(random.uniform(120, 500), 2),
            "court_hourly_rate": round(random.uniform(120, 500), 2),
            "membership_annual": self.MEMBERSHIP_TIERS["Competitive"],
            "sports_shop": random.choice([True, False]),
            "opening_hours": random.choice(["07:00-23:00", "08:00-00:00", "06:30-22:30", "24 hours"]),
            "staff_count": random.randint(8, 90),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1600),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "training", "match_day", "maintenance", "closed"]),
            "notes": random.choice(["", "Youth academy", "Beach volleyball courts", "Competitive teams", "Tournament venue"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Volleyball Team")
    def generate_volleyball_team(self, club=None, name=None, category=None, level=None, status=None, overrides=None):
        """Generates a volleyball team with category, level, roster size, captain and home court.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``team_id``, ``team_code``, ``club_id``, ``club_name``, ``name``, ``category``, ``level``, ``coach_name``, ``captain_name``, ``roster_size``, ``players_count``, ``average_age``, ``home_court``, ``training_days``, ``training_hours_per_week``, ``matches_played``, ``wins``, ``losses``, ``ranking``, ``jerseys_sponsored``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Volleyball Team |
        """
        club = club or self.generate_volleyball_club()
        category = category or random.choice(["Men", "Women", "U18", "U16", "U14", "Mixed", "Masters", "Beach"])
        name = name or f"{club.get('name', 'Club')} {category} Team"
        level = level or random.choice(club.get("levels", self.LEVELS))
        roster = random.randint(8, 18)
        record = {
            "team_id": f"vbt_{secrets.token_hex(4)}",
            "team_code": f"TEAM-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "category": category,
            "level": level,
            "coach_name": self._person(),
            "captain_name": self._person(),
            "roster_size": roster,
            "players_count": roster,
            "average_age": round(random.uniform(14, 36), 1),
            "home_court": random.choice(["Court 1", "Court 2", "Main Hall", "Beach Court 1", "Sports Hall"]),
            "training_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(2, 4)),
            "training_hours_per_week": random.choice([4, 6, 8, 10, 12]),
            "matches_played": random.randint(0, 80),
            "wins": 0,
            "losses": 0,
            "ranking": random.randint(1, 40),
            "jerseys_sponsored": random.choice([True, False]),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "in_season", "off_season", "training", "inactive"]),
            "notes": random.choice(["", "New roster", "Competitive squad", "Youth development", "Beach team"]),
        }
        record["wins"] = random.randint(0, record["matches_played"])
        record["losses"] = max(0, record["matches_played"] - record["wins"])
        return self._merge_overrides(record, overrides)

    @keyword("Generate Volleyball Player")
    def generate_volleyball_player(self, club=None, team=None, name=None, position=None, level=None, jersey_number=None, status=None, overrides=None):
        """Generates a volleyball player with position, jersey, physical metrics, experience and contact.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``position`` (default ``None``): Optional position value; the default or a generated value is used when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``jersey_number`` (default ``None``): Optional jersey number value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``team_id``, ``team_name``, ``name``, ``email``, ``phone``, ``position``, ``level``, ``jersey_number``, ``height_cm``, ``weight_kg``, ``spike_reach_cm``, ``block_reach_cm``, ``dominant_hand``, ``age``, ``nationality``, ``experience_years``, ``matches_played``, ``aces``, ``blocks``, ``join_date``, ``contract_expiry``, ``medical_clearance``, ``club``, ``team``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Volleyball Player |
        """
        club = club or self.generate_volleyball_club()
        team = team or self.generate_volleyball_team(club=club)
        name = name or self._person()
        position = position or random.choice(self.POSITIONS[:-1])
        level = level or team.get("level", random.choice(self.LEVELS))
        jersey = int(jersey_number) if jersey_number is not None else random.randint(1, 99)
        height = random.randint(155, 205)
        record = {
            "player_id": f"vbp_{secrets.token_hex(4)}",
            "player_code": f"PLR-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "team_id": team.get("team_id"),
            "team_name": team.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@player.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "position": position,
            "level": level,
            "jersey_number": jersey,
            "height_cm": height,
            "weight_kg": round(random.uniform(50, 105), 1),
            "spike_reach_cm": height + random.randint(45, 80),
            "block_reach_cm": 0,
            "dominant_hand": random.choice(["Right", "Left"]),
            "age": random.randint(14, 38),
            "nationality": random.choice(["Saudi", "Egyptian", "Brazilian", "Serbian", "Polish", "Italian", "Tunisian", "Moroccan"]),
            "experience_years": random.randint(1, 20),
            "matches_played": random.randint(5, 500),
            "aces": random.randint(0, 400),
            "blocks": random.randint(0, 300),
            "join_date": (self._now().date() - timedelta(days=random.randint(30, 2500))).isoformat(),
            "contract_expiry": self._date_from_days(random.randint(30, 730)).isoformat(),
            "medical_clearance": random.choice([True, True, False]),
            "club": club,
            "team": team,
            "status": status or random.choice(["active", "active", "active", "starting", "injured", "on_leave", "inactive"]),
            "notes": random.choice(["", "Strong server", "Team captain", "New signing", "Youth prospect"]),
        }
        record["block_reach_cm"] = record["spike_reach_cm"] - random.randint(18, 35)
        return self._merge_overrides(record, overrides)

    @keyword("Generate Volleyball Coach")
    def generate_volleyball_coach(self, club=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a volleyball coach with specialty, certifications, experience and rating.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``teams_coached``, ``championships``, ``hourly_rate``, ``rating``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Volleyball Coach |
        """
        club = club or self.generate_volleyball_club()
        name = name or self._person()
        record = {
            "coach_id": f"vbg_{secrets.token_hex(4)}",
            "coach_code": f"COACH-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@coach.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Head Coach", "Setter Training", "Hitting Mechanics", "Blocking", "Libero Defense", "Beach Volleyball", "Strength & Conditioning", "Youth Development"]),
            "certifications": random.sample(["FIVB Level 1", "FIVB Level 2", "FIVB Level 3", "First Aid", "Strength & Conditioning", "Youth Coach", "Beach Coach"], k=random.randint(2, 4)),
            "experience_years": random.randint(1, 30),
            "languages": random.sample(["Arabic", "English", "Portuguese", "Serbian", "French", "Italian"], k=random.randint(1, 4)),
            "teams_coached": random.randint(1, 40),
            "championships": random.randint(0, 15),
            "hourly_rate": float(club.get("coaching_price_per_hour", 250.0)),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "coaching", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "FIVB certified", "Beach specialist", "Bilingual", "Youth academy lead"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Volleyball Court")
    def generate_volleyball_court(self, club=None, name=None, surface=None, status=None, overrides=None):
        """Generates a volleyball court with surface, dimensions, net height, capacity and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``surface`` (default ``None``): Optional surface value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``court_id``, ``court_code``, ``club_id``, ``club_name``, ``name``, ``surface``, ``indoor``, ``length_m``, ``width_m``, ``net_height_m``, ``attack_line_m``, ``free_zone_m``, ``lights``, ``air_conditioning``, ``scoring_system``, ``seating_capacity``, ``hourly_rate``, ``build_date``, ``condition``, ``bookings_this_month``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Volleyball Court |
        """
        club = club or self.generate_volleyball_club()
        surface = surface or random.choice(club.get("court_surfaces", self.COURT_SURFACES))
        beach = surface == "Beach Sand"
        name = name or f"{'Beach ' if beach else ''}Court {random.randint(1, 12)}"
        record = {
            "court_id": f"vbcrt_{secrets.token_hex(4)}",
            "court_code": f"CRT-{random.randint(1, 99):02d}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "surface": surface,
            "indoor": not beach,
            "length_m": 18.0 if not beach else 16.0,
            "width_m": 9.0 if not beach else 8.0,
            "net_height_m": 2.43 if not beach else 2.24,
            "attack_line_m": 3.0 if not beach else 0.0,
            "free_zone_m": round(random.uniform(2.0, 5.0), 1),
            "lights": random.choice([True, True, False]),
            "air_conditioning": random.choice([True, True, False]) if not beach else False,
            "scoring_system": random.choice(["Electronic", "Manual", "Tablet"]),
            "seating_capacity": random.randint(0, 1200),
            "hourly_rate": float(club.get("court_hourly_rate", 250.0)),
            "build_date": self._date_from_days(-random.randint(90, 3600)).isoformat(),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Fair"]),
            "bookings_this_month": random.randint(0, 120),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "in_use", "booked", "maintenance", "closed"]),
            "notes": random.choice(["", "Competition ready", "New flooring", "Beach training", "Good lighting"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Volleyball Match")
    def generate_volleyball_match(self, club=None, court=None, home_team=None, away_team=None, match_date=None, match_format=None, sets_home=None, sets_away=None, status=None, overrides=None):
        """Generates a volleyball match with teams, court, schedule, sets, winner and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``court`` (default ``None``): Optional court value; the default or a generated value is used when omitted.
        - ``home_team`` (default ``None``): Optional home team value; the default or a generated value is used when omitted.
        - ``away_team`` (default ``None``): Optional away team value; the default or a generated value is used when omitted.
        - ``match_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``match_format`` (default ``None``): Optional match format value; the default or a generated value is used when omitted.
        - ``sets_home`` (default ``None``): Optional sets home value; the default or a generated value is used when omitted.
        - ``sets_away`` (default ``None``): Optional sets away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``match_id``, ``match_code``, ``club_id``, ``court_id``, ``court_name``, ``home_team``, ``away_team``, ``match_format``, ``date``, ``start_time``, ``sets_home``, ``sets_away``, ``total_sets``, ``winner``, ``result``, ``duration_minutes``, ``attendance``, ``referee_name``, ``streamed``, ``mvp_player``, ``ticket_price``, ``club``, ``court``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Volleyball Match |
        """
        club = club or self.generate_volleyball_club()
        court = court or self.generate_volleyball_court(club=club)
        home_team = home_team or f"{club.get('name', 'Home')} A"
        away_team = away_team or random.choice(["City Spikers", "Desert Aces", "Coastal Team", "University Team", "Champions", "Riyadh Blazers"])
        day = date.fromisoformat(str(match_date)) if match_date else self._date_from_days(None)
        home = int(sets_home) if sets_home is not None else random.randint(0, 3)
        away = int(sets_away) if sets_away is not None else random.randint(0, 3)
        if home == away:
            home = 3 if random.choice([True, False]) else home
            away = 3 if home != 3 else 2
        seating_capacity = int(court.get("seating_capacity", 300) or 0) or 100
        attendance = random.randint(min(20, seating_capacity), seating_capacity)
        record = {
            "match_id": f"vbm_{secrets.token_hex(4)}",
            "match_code": f"MATCH-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "club_id": club.get("club_id"),
            "court_id": court.get("court_id"),
            "court_name": court.get("name"),
            "home_team": home_team,
            "away_team": away_team,
            "match_format": match_format or random.choice(["Best of 3", "Best of 5", "Friendly", "League", "Cup", "Beach 2v2"]),
            "date": day.isoformat(),
            "start_time": random.choice(["16:00", "17:00", "18:00", "19:00", "20:00"]),
            "sets_home": home,
            "sets_away": away,
            "total_sets": home + away,
            "winner": home_team if home > away else away_team,
            "result": "Home Win" if home > away else "Away Win",
            "duration_minutes": random.randint(55, 150),
            "attendance": attendance,
            "referee_name": self._person(),
            "streamed": random.choice([True, False]),
            "mvp_player": self._person(),
            "ticket_price": round(random.uniform(0, 80), 2),
            "club": club,
            "court": court,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "completed", "postponed", "cancelled"]),
            "notes": random.choice(["", "Local derby", "League match", "Youth match", "Live streamed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Volleyball Tournament")
    def generate_volleyball_tournament(self, club=None, name=None, tournament_format=None, start_date=None, days=None, teams=None, status=None, overrides=None):
        """Generates a volleyball tournament with format, dates, teams, entry fees, prizes and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``tournament_format`` (default ``None``): Optional tournament format value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``teams`` (default ``None``): Optional teams value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``tournament_format``, ``start_date``, ``end_date``, ``days``, ``teams_count``, ``teams``, ``matches_count``, ``courts_used``, ``entry_fee_per_team``, ``total_entry_fees``, ``prize_pool``, ``referees_count``, ``sponsors``, ``livestream``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Volleyball Tournament |
        """
        club = club or self.generate_volleyball_club()
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = int(days) if days is not None else random.choice([2, 3, 4, 5])
        team_count = int(teams) if teams is not None else random.choice([4, 6, 8, 12, 16, 24])
        entry = round(random.uniform(200, 2500), 2)
        record = {
            "tournament_id": f"vbtn_{secrets.token_hex(4)}",
            "tournament_code": f"VBT-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name or random.choice(["Riyadh Open", "Desert Spike Cup", "National League Finals", "Beach Championship", "Youth Cup", "Champions Trophy"]),
            "tournament_format": tournament_format or random.choice(["League", "Knockout", "Group + Knockout", "Beach 2v2", "Mixed", "Youth"]),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "days": duration,
            "teams_count": team_count,
            "teams": [f"Team {i + 1}" for i in range(team_count)],
            "matches_count": max(1, team_count * (team_count - 1) // 2),
            "courts_used": random.randint(1, max(1, int(club.get("courts_count", 2) or 2))),
            "entry_fee_per_team": entry,
            "total_entry_fees": round(entry * team_count, 2),
            "prize_pool": round(entry * team_count * random.uniform(0.2, 0.5), 2),
            "referees_count": random.randint(2, 16),
            "sponsors": random.sample(["Al Noor Bank", "Gulf Sports", "City Mall", "Blue Water", "Saudi Telecom"], k=random.randint(1, 3)),
            "livestream": random.choice([True, False]),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["planned", "entries_open", "entries_closed", "draw_published", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Prize money", "International teams", "Youth categories", "Beach courts used"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Volleyball Training Session")
    def generate_volleyball_training_session(self, club=None, team=None, coach=None, court=None, session_date=None, duration_minutes=None, status=None, overrides=None):
        """Generates a training session with team, coach, court, schedule, focus and attendance.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional existing coach record to link or reuse.
        - ``court`` (default ``None``): Optional court value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``team_id``, ``team_name``, ``coach_id``, ``coach_name``, ``court_id``, ``court_name``, ``date``, ``start_time``, ``duration_minutes``, ``focus``, ``attendees``, ``roster_size``, ``attendance_percent``, ``drills_count``, ``intensity``, ``warmup_minutes``, ``equipment_used``, ``club``, ``team``, ``coach``, ``court``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Volleyball Training Session |
        """
        club = club or self.generate_volleyball_club()
        team = team or self.generate_volleyball_team(club=club)
        coach = coach or self.generate_volleyball_coach(club=club)
        court = court or self.generate_volleyball_court(club=club)
        day = date.fromisoformat(str(session_date)) if session_date else self._date_from_days(None)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([60, 75, 90, 120])
        attendees = random.randint(6, int(team.get("roster_size", 12) or 12))
        record = {
            "session_id": f"vbtr_{secrets.token_hex(4)}",
            "session_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "team_id": team.get("team_id"),
            "team_name": team.get("name"),
            "coach_id": coach.get("coach_id"),
            "coach_name": coach.get("name"),
            "court_id": court.get("court_id"),
            "court_name": court.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["06:30", "07:00", "16:00", "17:00", "18:00", "19:00"]),
            "duration_minutes": duration,
            "focus": random.choice(["Serving", "Passing", "Setting", "Attacking", "Blocking", "Defense", "Team Tactics", "Conditioning", "Beach Skills"]),
            "attendees": attendees,
            "roster_size": int(team.get("roster_size", 12) or 12),
            "attendance_percent": round(attendees / max(1, int(team.get("roster_size", 12) or 12)) * 100.0, 1),
            "drills_count": random.randint(3, 10),
            "intensity": random.choice(["Low", "Moderate", "High", "Very High"]),
            "warmup_minutes": random.choice([10, 15, 20]),
            "equipment_used": random.sample(["Balls", "Nets", "Antennae", "Cones", "Agility Ladder", "Scoreboard", "Ball Cart"], k=random.randint(2, 5)),
            "club": club,
            "team": team,
            "coach": coach,
            "court": court,
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Video review after", "Focus on serve receive", "New rotation practice", "High-tempo session"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Volleyball Membership")
    def generate_volleyball_membership(self, club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a volleyball club membership with tier, fee, benefits, validity and status.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``sessions_per_week``, ``court_hours_included``, ``coaching_included``, ``guest_passes``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Volleyball Membership |
        """
        club = club or self.generate_volleyball_club()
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
            "membership_id": f"vbmm_{secrets.token_hex(4)}",
            "membership_number": f"VBM-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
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
            "sessions_per_week": {"Social": 1, "Recreational": 2, "Competitive": 5, "Junior": 3, "Masters": 3, "Elite": 7}.get(tier, 2),
            "court_hours_included": {"Social": 0, "Recreational": 2, "Competitive": 6, "Junior": 3, "Masters": 4, "Elite": 10}.get(tier, 2),
            "coaching_included": tier in ("Competitive", "Junior", "Elite"),
            "guest_passes": {"Social": 1, "Recreational": 2, "Competitive": 4, "Junior": 1, "Masters": 2, "Elite": 6}.get(tier, 1),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Court access included", "Coaching included", "Youth member", "Renewal reminder set"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Volleyball Club Invoice")
    def generate_volleyball_club_invoice(self, club=None, membership=None, tournament_entry=None, coaching_fee=None, court_booking_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled volleyball-club invoice from memberships, tournaments, coaching and court fees.

        Arguments:
        - ``club`` (default ``None``): Optional existing club record to link or reuse.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``coaching_fee`` (default ``None``): Optional coaching fee value; the default or a generated value is used when omitted.
        - ``court_booking_fee`` (default ``None``): Optional court booking fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Volleyball Club Invoice |
        """
        club = club or self.generate_volleyball_club()
        items = []
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if tournament_entry:
            items.append({"description": f"Tournament entry: {tournament_entry.get('event_name', 'Team entry')}", "quantity": 1, "unit_price": float(tournament_entry.get("entry_fee", 0.0))})
        if coaching_fee is not None:
            items.append({"description": "Coaching session", "quantity": 1, "unit_price": float(coaching_fee)})
        if court_booking_fee is not None:
            items.append({"description": "Court rental", "quantity": 1, "unit_price": float(court_booking_fee)})
        if not items:
            items.append({"description": "Volleyball club recreational membership", "quantity": 1, "unit_price": self.MEMBERSHIP_TIERS["Recreational"]})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"vbi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-VBC-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": club.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "club": club,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Court booking included", "Tournament entry included"]),
        }
        return self._merge_overrides(record, overrides)
