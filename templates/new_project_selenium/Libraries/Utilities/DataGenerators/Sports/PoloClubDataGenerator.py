import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PoloClubDataGenerator:
    """
    Robot Framework library for polo-club test data: clubs, players, ponies,
    fields, matches, tournaments, lessons, memberships, stable bookings and
    invoices.

    Generators are dynamic, derive match outcomes, fees and totals from parent
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${club}= | Generate Polo Club | city=Riyadh |
    | ${match}= | Generate Polo Match | goals_home=8 | goals_away=6 |
    | ${membership}= | Generate Polo Membership | tier=Gold |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    LEVELS = ["Beginner", "Novice", "Intermediate", "Advanced", "Pro", "Open Handicap"]
    MATCH_FORMATS = ["2 Chukka", "4 Chukka", "6 Chukka", "8 Chukka", "Arena Polo", "Beach Polo", "Snow Polo", "Exhibition"]
    POSITIONS = ["Attacker", "Forward", "Midfielder", "Defender", "Back", "Goalkeeper", "Team Captain"]
    PONY_BREEDS = ["Thoroughbred", "Anglo-Arab", "Arabian", "Argentine Polo Horse", "Crossbred", "Quarter Horse"]
    FIELD_SURFACES = ["Natural Grass", "Sand", "Artificial Turf", "Clay", "Arena Sand", "Hybrid"]
    MEMBERSHIP_TIERS = {"Social": 2500.0, "Rider": 6000.0, "Player": 12000.0, "Gold": 20000.0, "Platinum": 35000.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Taif", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Diplomatic Quarter", "Countryside"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLUB_NAMES = ["Desert Polo Club", "Royal Polo Fields", "Green Oasis Polo", "Riyadh Polo Club", "Golden Mallet", "Corniche Polo", "Arabian Polo", "AlUla Polo"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PoloClubDataGenerator.FIRST_NAMES)} {random.choice(PoloClubDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Polo Club Levels")
    def get_polo_club_levels(self):
        """Returns supported polo playing levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Polo Club Levels |
        """
        return list(self.LEVELS)

    @keyword("Get Polo Match Formats")
    def get_polo_match_formats(self):
        """Returns supported polo match formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Polo Match Formats |
        """
        return list(self.MATCH_FORMATS)

    @keyword("Generate Polo Club")
    def generate_polo_club(self, name=None, city=None, status=None, overrides=None):
        """Generates a polo club with fields, stables, ponies, members, facilities and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``club_manager``, ``head_coach``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``fields_count``, ``field_surfaces``, ``arenas_count``, ``stables_count``, ``stalls_count``, ``ponies_count``, ``players_count``, ``members_count``, ``coaches_count``, ``grooms_count``, ``match_formats``, ``membership_tiers``, ``initiation_fee``, ``social_membership_fee``, ``player_membership_fee``, ``field_rental_hourly``, ``lesson_price_per_hour``, ``pony_lease_monthly``, ``clubhouse``, ``restaurant``, ``gym``, ``veterinary_clinic``, ``floodlights``, ``spectator_seating``, ``parking_spaces``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Polo Club |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CLUB_NAMES)} {city}"
        fields = random.randint(1, 12)
        record = {
            "club_id": f"plc_{secrets.token_hex(4)}",
            "club_code": f"PLC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "president_name": self._person(),
            "club_manager": self._person(),
            "head_coach": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Country Road', 'Farm Road', 'Equestrian Way'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@poloclub.example.sa",
            "website": f"https://www.poloclub_{secrets.token_hex(2)}.example.sa",
            "fields_count": fields,
            "field_surfaces": random.sample(self.FIELD_SURFACES, k=random.randint(1, 3)),
            "arenas_count": random.randint(1, 4),
            "stables_count": random.randint(1, 10),
            "stalls_count": random.randint(20, 200),
            "ponies_count": random.randint(20, 240),
            "players_count": random.randint(15, 180),
            "members_count": random.randint(50, 1500),
            "coaches_count": random.randint(2, 20),
            "grooms_count": random.randint(5, 80),
            "match_formats": random.sample(self.MATCH_FORMATS, k=random.randint(3, 6)),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()),
            "initiation_fee": round(random.uniform(1000, 8000), 2),
            "social_membership_fee": self.MEMBERSHIP_TIERS["Social"],
            "player_membership_fee": self.MEMBERSHIP_TIERS["Player"],
            "field_rental_hourly": round(random.uniform(300, 1200), 2),
            "lesson_price_per_hour": round(random.uniform(250, 900), 2),
            "pony_lease_monthly": round(random.uniform(1500, 6500), 2),
            "clubhouse": random.choice([True, True, False]),
            "restaurant": random.choice([True, True, False]),
            "gym": random.choice([True, False]),
            "veterinary_clinic": random.choice([True, False]),
            "floodlights": random.choice([True, True, False]),
            "spectator_seating": random.randint(50, 1500),
            "parking_spaces": random.randint(30, 500),
            "opening_hours": random.choice(["06:00-22:00", "07:00-21:00", "06:30-20:30", "24 hours"]),
            "staff_count": random.randint(20, 220),
            "rating": round(random.uniform(4.1, 4.9), 1),
            "reviews_count": random.randint(10, 1200),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "matches_today", "maintenance", "closed"]),
            "notes": random.choice(["", "Floodlit night matches", "Junior academy", "International arena", "Stabling available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Polo Player")
    def generate_polo_player(self, club=None, name=None, handicap=None, position=None, status=None, overrides=None):
        """Generates a polo player profile with handicap, position, membership, experience and contact.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``handicap`` (default ``None``): Optional handicap value; the default or a generated value is used when omitted.
        - ``position`` (default ``None``): Optional position value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``handicap``, ``handicap_level``, ``position``, ``membership_tier``, ``nationality``, ``experience_years``, ``ponies_owned``, ``matches_played``, ``goals_scored``, ``best_handicap``, ``rating``, ``joined_date``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Polo Player |
        """
        club = club or self.generate_polo_club()
        name = name or self._person()
        handicap = int(handicap) if handicap is not None else random.randint(0, 10)
        record = {
            "player_id": f"plp_{secrets.token_hex(4)}",
            "player_code": f"PLR-{random.randint(10000, 99999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@poloplayer.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "handicap": handicap,
            "handicap_level": "Open Handicap" if handicap >= 8 else ("Pro" if handicap >= 6 else ("Advanced" if handicap >= 4 else ("Intermediate" if handicap >= 2 else "Beginner"))),
            "position": position or random.choice(self.POSITIONS),
            "membership_tier": random.choice(["Rider", "Player", "Gold", "Platinum"]),
            "nationality": random.choice(["Saudi", "Argentine", "British", "Spanish", "Egyptian", "Pakistani", "UAE"]),
            "experience_years": random.randint(1, 25),
            "ponies_owned": random.randint(0, 30),
            "matches_played": random.randint(5, 1200),
            "goals_scored": random.randint(0, 1800),
            "best_handicap": random.randint(handicap, 10),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "joined_date": (self._now().date() - timedelta(days=random.randint(30, 4000))).isoformat(),
            "club": club,
            "status": status or random.choice(["active", "active", "active", "playing", "training", "on_leave", "inactive"]),
            "notes": random.choice(["", "Team captain", "Junior mentor", "Handicap rising", "Sponsorship interest"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Polo Pony")
    def generate_polo_pony(self, club=None, name=None, breed=None, status=None, overrides=None):
        """Generates a polo pony with breed, age, handicap, value, health and stabling details.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``breed`` (default ``None``): Optional breed value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``pony_id``, ``pony_code``, ``club_id``, ``club_name``, ``name``, ``breed``, ``color``, ``gender``, ``age_years``, ``height_hands``, ``weight_kg``, ``handicap``, ``estimated_value``, ``purchase_price``, ``owner_type``, ``stall_number``, ``health_status``, ``vaccinations_up_to_date``, ``last_vet_check``, ``next_vet_check``, ``feed_cost_monthly``, ``lease_monthly_rate``, ``matches_played``, ``trainer_name``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Polo Pony |
        """
        club = club or self.generate_polo_club()
        name = name or f"{random.choice(['Sultan', 'Zara', 'Star', 'Amir', 'Luna', 'Faris', 'Noor', 'Breeze', 'Desert', 'Storm'])} {random.randint(1, 99)}"
        breed = breed or random.choice(self.PONY_BREEDS)
        age = random.randint(5, 16)
        record = {
            "pony_id": f"plh_{secrets.token_hex(4)}",
            "pony_code": f"PONY-{random.randint(1000, 9999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name,
            "breed": breed,
            "color": random.choice(["Bay", "Chestnut", "Gray", "Black", "Brown", "Palomino"]),
            "gender": random.choice(["Gelding", "Mare", "Stallion"]),
            "age_years": age,
            "height_hands": round(random.uniform(14.2, 16.1), 1),
            "weight_kg": random.randint(380, 520),
            "handicap": random.randint(0, 10),
            "estimated_value": round(random.uniform(25000, 300000), 2),
            "purchase_price": round(random.uniform(20000, 250000), 2),
            "owner_type": random.choice(["Club owned", "Player owned", "Leased", "Partnership"]),
            "stall_number": f"S-{random.randint(1, 200):03d}",
            "health_status": random.choice(["Healthy", "Healthy", "Healthy", "Under observation", "Recovering"]),
            "vaccinations_up_to_date": random.choice([True, True, False]),
            "last_vet_check": self._date_from_days(-random.randint(1, 120)).isoformat(),
            "next_vet_check": self._date_from_days(random.randint(1, 60)).isoformat(),
            "feed_cost_monthly": round(random.uniform(500, 1500), 2),
            "lease_monthly_rate": float(club.get("pony_lease_monthly", 3000.0)),
            "matches_played": random.randint(0, 200),
            "trainer_name": self._person(),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "in_match", "in_training", "resting", "vet_care", "leased"]),
            "notes": random.choice(["", "Fast pony", "Good for beginners", "Top team pick", "Needs rest"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Polo Field")
    def generate_polo_field(self, club=None, field_name=None, surface=None, status=None, overrides=None):
        """Generates a polo field with dimensions, area, lighting, irrigation and condition.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``field_name`` (default ``None``): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).
        - ``surface`` (default ``None``): Optional surface value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``field_id``, ``field_code``, ``club_id``, ``club_name``, ``field_name``, ``surface``, ``length_m``, ``width_m``, ``area_sqm``, ``arena``, ``floodlights``, ``covered``, ``irrigation_system``, ``drainage``, ``goal_width_m``, ``board_height_m``, ``condition``, ``last_groomed_date``, ``last_fertilized_date``, ``matches_hosted``, ``hourly_rental_rate``, ``spectator_capacity``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Polo Field |
        """
        club = club or self.generate_polo_club()
        field_name = field_name or f"Field {random.randint(1, 12)}"
        surface = surface or random.choice(club.get("field_surfaces", self.FIELD_SURFACES))
        length = random.choice([270, 275, 280, 285, 290, 300])
        width = random.choice([145, 150, 155, 160, 170, 180])
        record = {
            "field_id": f"plf_{secrets.token_hex(4)}",
            "field_code": f"FLD-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "field_name": field_name,
            "surface": surface,
            "length_m": length,
            "width_m": width,
            "area_sqm": length * width,
            "arena": random.choice([True, False]),
            "floodlights": random.choice([True, True, False]),
            "covered": random.choice([False, False, True]),
            "irrigation_system": random.choice([True, True, False]),
            "drainage": random.choice(["Excellent", "Good", "Fair"]),
            "goal_width_m": round(random.uniform(7.0, 8.0), 1),
            "board_height_m": round(random.uniform(0.25, 0.35), 2),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Good", "Fair", "Under maintenance"]),
            "last_groomed_date": self._date_from_days(-random.randint(0, 7)).isoformat(),
            "last_fertilized_date": self._date_from_days(-random.randint(7, 60)).isoformat(),
            "matches_hosted": random.randint(0, 250),
            "hourly_rental_rate": float(club.get("field_rental_hourly", 500.0)),
            "spectator_capacity": random.randint(50, 800),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "in_use", "booked", "maintenance", "closed"]),
            "notes": random.choice(["", "Main match field", "Arena field", "New irrigation", "Great condition"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Polo Match")
    def generate_polo_match(self, club=None, field=None, home_team=None, away_team=None, match_format=None, match_date=None, start_time=None, goals_home=None, goals_away=None, status=None, overrides=None):
        """Generates a polo match with teams, schedule, field, score, result and attendance.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``field`` (default ``None``): Optional field value; the default or a generated value is used when omitted.
        - ``home_team`` (default ``None``): Optional home team value; the default or a generated value is used when omitted.
        - ``away_team`` (default ``None``): Optional away team value; the default or a generated value is used when omitted.
        - ``match_format`` (default ``None``): Optional match format value; the default or a generated value is used when omitted.
        - ``match_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``goals_home`` (default ``None``): Optional goals home value; the default or a generated value is used when omitted.
        - ``goals_away`` (default ``None``): Optional goals away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``match_id``, ``match_code``, ``club_id``, ``club_name``, ``field_id``, ``field_name``, ``home_team``, ``away_team``, ``match_format``, ``chukkas``, ``date``, ``start_time``, ``goals_home``, ``goals_away``, ``total_goals``, ``winner``, ``result``, ``attendance``, ``umpires``, ``streamed``, ``weather``, ``duration_minutes``, ``ticket_price``, ``club``, ``field``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Polo Match |
        """
        club = club or self.generate_polo_club()
        field = field or self.generate_polo_field(club=club)
        match_format = match_format or random.choice(club.get("match_formats", self.MATCH_FORMATS))
        home_team = home_team or f"{club.get('name', 'Polo Club')} A"
        away_team = away_team or f"{random.choice(['Desert Riders', 'Royal Mallet', 'Green Valley', 'Coastal Polo', 'City Team', 'Visitors'])}"
        day = date.fromisoformat(str(match_date)) if match_date else self._date_from_days(None)
        start_time = start_time or random.choice(["15:30", "16:00", "17:00", "18:00", "19:00"])
        home = int(goals_home) if goals_home is not None else random.randint(0, 12)
        away = int(goals_away) if goals_away is not None else random.randint(0, 12)
        chukkas = {"2 Chukka": 2, "4 Chukka": 4, "6 Chukka": 6, "8 Chukka": 8}.get(match_format, random.choice([4, 6]))
        record = {
            "match_id": f"plm_{secrets.token_hex(4)}",
            "match_code": f"MATCH-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "field_id": field.get("field_id"),
            "field_name": field.get("field_name"),
            "home_team": home_team,
            "away_team": away_team,
            "match_format": match_format,
            "chukkas": chukkas,
            "date": day.isoformat(),
            "start_time": start_time,
            "goals_home": home,
            "goals_away": away,
            "total_goals": home + away,
            "winner": home_team if home > away else (away_team if away > home else "Draw"),
            "result": "Draw" if home == away else ("Home Win" if home > away else "Away Win"),
            "attendance": random.randint(50, int(field.get("spectator_capacity", 300) or 300)),
            "umpires": random.sample(["Ali Hassan", "Roberto Diaz", "James Carter", "Faisal Al-Nasser", "Diego Torres"], k=2),
            "streamed": random.choice([True, False]),
            "weather": random.choice(["Clear", "Clear", "Hot", "Cloudy", "Windy"]),
            "duration_minutes": chukkas * 7 + random.randint(20, 50),
            "ticket_price": round(random.uniform(20, 150), 2),
            "club": club,
            "field": field,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "completed", "postponed", "cancelled"]),
            "notes": random.choice(["", "High handicap players", "Family day", "Charity match", "Final match"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Polo Tournament")
    def generate_polo_tournament(self, club=None, name=None, tournament_format=None, start_date=None, teams=None, status=None, overrides=None):
        """Generates a polo tournament with format, teams, dates, prizes, entry fees and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``tournament_format`` (default ``None``): Optional tournament format value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``teams`` (default ``None``): Optional teams value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``tournament_format``, ``start_date``, ``end_date``, ``days``, ``teams_count``, ``teams``, ``matches_count``, ``handicap_limit``, ``entry_fee_per_team``, ``total_entry_fees``, ``prize_pool``, ``umpires_count``, ``venue``, ``sponsors``, ``international``, ``trophies``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Polo Tournament |
        """
        club = club or self.generate_polo_club()
        tournament_format = tournament_format or random.choice(self.MATCH_FORMATS)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        team_count = int(teams) if teams is not None else random.choice([4, 6, 8, 12, 16])
        duration = max(2, team_count // 2)
        entry = round(random.uniform(15000, 120000), 2)
        prize = round(entry * team_count * random.uniform(0.15, 0.4), 2)
        record = {
            "tournament_id": f"plt_{secrets.token_hex(4)}",
            "tournament_code": f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "name": name or f"{random.choice(['Crown', 'Desert', 'Green', 'Royal', 'International', 'Gold Cup'])} Polo Tournament",
            "tournament_format": tournament_format,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration)).isoformat(),
            "days": duration,
            "teams_count": team_count,
            "teams": [f"Team {chr(65 + i)}" for i in range(team_count)],
            "matches_count": team_count * 2,
            "handicap_limit": random.choice([4, 6, 8, 12, 16]),
            "entry_fee_per_team": entry,
            "total_entry_fees": round(entry * team_count, 2),
            "prize_pool": prize,
            "umpires_count": random.randint(2, 10),
            "venue": club.get("name"),
            "sponsors": random.sample(["Royal Bank", "Gulf Motors", "Desert Water", "Al Noor", "City Mall"], k=random.randint(1, 3)),
            "international": random.choice([True, False]),
            "trophies": random.randint(1, 3),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["planned", "open", "entries_open", "draw_published", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "International teams", "VIP pavilion", "Charity partner", "Live streaming"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Polo Lesson")
    def generate_polo_lesson(self, club=None, coach=None, lesson_date=None, duration_hours=None, participants=None, status=None, overrides=None):
        """Generates a polo lesson with coach, date, duration, participants, price and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``lesson_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``lesson_id``, ``lesson_code``, ``club_id``, ``club_name``, ``coach_id``, ``coach_name``, ``date``, ``start_time``, ``duration_hours``, ``participants``, ``participant_names``, ``level``, ``focus``, ``ponies_provided``, ``equipment_provided``, ``field_id``, ``price_per_hour``, ``total``, ``vat_amount``, ``due_now``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Polo Lesson |
        """
        club = club or self.generate_polo_club()
        coach = coach or self.generate_polo_player(club=club, handicap=random.randint(6, 10))
        day = date.fromisoformat(str(lesson_date)) if lesson_date else self._date_from_days(None)
        duration = float(duration_hours) if duration_hours is not None else random.choice([1.0, 1.5, 2.0])
        count = int(participants) if participants is not None else random.randint(1, 6)
        unit = float(club.get("lesson_price_per_hour", 500.0))
        total = round(unit * duration * count, 2)
        record = {
            "lesson_id": f"pll_{secrets.token_hex(4)}",
            "lesson_code": f"LESS-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "coach_id": coach.get("player_id"),
            "coach_name": coach.get("name"),
            "date": day.isoformat(),
            "start_time": random.choice(["07:00", "08:00", "09:00", "15:00", "16:00", "17:00"]),
            "duration_hours": duration,
            "participants": count,
            "participant_names": [self._person() for _ in range(count)],
            "level": random.choice(self.LEVELS),
            "focus": random.choice(["Riding basics", "Mallet skills", "Horsemanship", "Ball control", "Game tactics", "Arena polo", "Pony handling"]),
            "ponies_provided": random.choice([True, True, False]),
            "equipment_provided": random.choice([True, True, False]),
            "field_id": random.choice(["Field 1", "Field 2", "Arena 1"]),
            "price_per_hour": unit,
            "total": total,
            "vat_amount": round(total * 0.15, 2),
            "due_now": round(total * 1.15, 2),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Helmets provided", "Beginner friendly", "Bring boots", "Private lesson"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Polo Membership")
    def generate_polo_membership(self, club=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a polo club membership with tier, fees, benefits, validity dates and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional membership or subscription tier override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``initiation_fee``, ``subtotal``, ``vat_amount``, ``total``, ``discount_percent``, ``field_hours_included``, ``lessons_included``, ``guest_passes``, ``stable_discount``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Polo Membership |
        """
        club = club or self.generate_polo_club()
        member_name = member_name or self._person()
        tier = tier if tier in self.MEMBERSHIP_TIERS else random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        annual = self.MEMBERSHIP_TIERS[tier]
        monthly = round(annual / 12.0, 2)
        total = round(monthly * duration, 2)
        init_fee = float(club.get("initiation_fee", 3000.0))
        record = {
            "membership_id": f"plmem_{secrets.token_hex(4)}",
            "membership_number": f"PLM-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "member_name": member_name,
            "tier": tier,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "monthly_fee": monthly,
            "initiation_fee": init_fee,
            "subtotal": round(total + init_fee, 2),
            "vat_amount": round((total + init_fee) * 0.15, 2),
            "total": round((total + init_fee) * 1.15, 2),
            "discount_percent": {"Social": 5, "Rider": 10, "Player": 15, "Gold": 20, "Platinum": 25}.get(tier, 5),
            "field_hours_included": {"Social": 0, "Rider": 4, "Player": 10, "Gold": 20, "Platinum": 40}.get(tier, 0),
            "lessons_included": {"Social": 0, "Rider": 1, "Player": 3, "Gold": 6, "Platinum": 12}.get(tier, 0),
            "guest_passes": {"Social": 1, "Rider": 2, "Player": 4, "Gold": 8, "Platinum": 16}.get(tier, 1),
            "stable_discount": tier in ("Gold", "Platinum"),
            "club": club,
            "currency": club.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Member discount applied", "Includes arena access", "VIP events included", "Family add-on"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Polo Stable Booking")
    def generate_polo_stable_booking(self, club=None, pony=None, days=None, start_date=None, status=None, overrides=None):
        """Generates a stable booking with stall, duration, daily rate, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``pony`` (default ``None``): Optional pony value; the default or a generated value is used when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``stable_booking_id``, ``booking_code``, ``club_id``, ``club_name``, ``pony_id``, ``pony_code``, ``pony_name``, ``stall_number``, ``start_date``, ``end_date``, ``days``, ``daily_rate``, ``subtotal``, ``includes_bedding``, ``includes_hay``, ``includes_exercise``, ``vet_monitoring``, ``groom_assigned``, ``club``, ``pony``, ``currency``, ``vat_amount``, ``total``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Polo Stable Booking |
        """
        club = club or self.generate_polo_club()
        pony = pony or self.generate_polo_pony(club=club)
        duration = int(days) if days is not None else random.choice([7, 14, 30, 60, 90])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        daily = round(float(pony.get("feed_cost_monthly", 900.0)) / 10.0 + random.uniform(20, 120), 2)
        subtotal = round(daily * duration, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "stable_booking_id": f"plsb_{secrets.token_hex(4)}",
            "booking_code": f"STB-{random.randint(100000, 999999)}",
            "club_id": club.get("club_id"),
            "club_name": club.get("name"),
            "pony_id": pony.get("pony_id"),
            "pony_code": pony.get("pony_code"),
            "pony_name": pony.get("name"),
            "stall_number": pony.get("stall_number") or f"S-{random.randint(1, 200):03d}",
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration)).isoformat(),
            "days": duration,
            "daily_rate": daily,
            "subtotal": subtotal,
            "includes_bedding": random.choice([True, True, False]),
            "includes_hay": random.choice([True, True, False]),
            "includes_exercise": random.choice([True, False]),
            "vet_monitoring": random.choice([True, True, False]),
            "groom_assigned": self._person(),
            "club": club,
            "pony": pony,
            "currency": club.get("currency", "SAR"),
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "status": status or random.choice(["pending", "confirmed", "active", "active", "completed", "cancelled"]),
            "notes": random.choice(["", "Pony arrives early", "Owner supplies feed", "Special care requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Polo Club Invoice")
    def generate_polo_club_invoice(self, club=None, membership=None, lesson=None, stable_booking=None, field_booking_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled polo-club invoice from memberships, lessons, stable bookings and field fees.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``lesson`` (default ``None``): Optional lesson value; the default or a generated value is used when omitted.
        - ``stable_booking`` (default ``None``): Optional stable booking value; the default or a generated value is used when omitted.
        - ``field_booking_fee`` (default ``None``): Optional field booking fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``membership``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Polo Club Invoice |
        """
        club = club or self.generate_polo_club()
        items = []
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("monthly_fee", 0.0)) * int(membership.get("months", 1) or 1)})
        if lesson:
            items.append({"description": f"Polo lesson ({lesson.get('duration_hours', 1)} h)", "quantity": 1, "unit_price": float(lesson.get("total", 0.0))})
        if stable_booking:
            items.append({"description": f"Stable booking ({stable_booking.get('days', 1)} days)", "quantity": 1, "unit_price": float(stable_booking.get("subtotal", 0.0))})
        if field_booking_fee is not None:
            items.append({"description": "Field rental", "quantity": 1, "unit_price": float(field_booking_fee)})
        if not items:
            items.append({"description": "Polo club social membership", "quantity": 1, "unit_price": float(club.get("social_membership_fee", 2500.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"pli_{secrets.token_hex(4)}",
            "invoice_number": f"INV-PLC-{random.randint(100000, 999999)}",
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
            "due_date": (self._now().date() + timedelta(days=14)).isoformat(),
            "payment_method": random.choice(["Card", "Bank Transfer", "Apple Pay", "Cash"]),
            "club": club,
            "membership": membership,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Season invoice", "Stable fee included"]),
        }
        return self._merge_overrides(record, overrides)
