import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class EsportsDataGenerator:
    """
    Robot Framework library for esports test data: teams, players, tournaments,
    matches, standings, sponsorships and merchandise orders.

    Examples:
    | ${tournament}= | Generate Esports Tournament | game="Valorant" |
    | ${team}= | Generate Esports Team |
    | ${match}= | Generate Esports Match | tournament=${tournament} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GAMES = ["Valorant", "League of Legends", "Dota 2", "CS2", "Overwatch 2", "Rocket League", "EA FC", "Street Fighter 6", "PUBG Mobile", "Fortnite"]
    REGIONS = ["MENA", "EMEA", "NA", "LATAM", "APAC", "KSA", "GCC"]
    TEAM_PREFIXES = ["Desert", "Falcon", "Storm", "Titan", "Phantom", "Royal", "Nova", "Crimson", "Vortex", "Atlas"]
    TEAM_SUFFIXES = ["Esports", "Gaming", "Legends", "Wolves", "Knights", "Rangers", "Dynasty", "United"]
    ROLES = ["Duelist", "Controller", "Initiator", "Sentinel", "IGL", "Carry", "Support", "Mid", "Jungler", "AWPer", "Rifler", "Entry Fragger"]
    TOURNAMENT_FORMATS = ["Single Elimination", "Double Elimination", "Round Robin", "Swiss", "Group Stage + Playoffs", "Best of 5 Final"]
    TIERS = ["S-Tier", "A-Tier", "B-Tier", "C-Tier", "Open Qualifier", "Academy"]
    MATCH_STATUSES = ["scheduled", "live", "completed", "completed", "forfeit", "postponed", "cancelled"]
    SPONSOR_CATEGORIES = ["Energy Drink", "Telecom", "Gaming Hardware", "Bank", "Automotive", "Streaming Platform", "Apparel", "Crypto Exchange"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Dubai", "Doha", "Cairo", "Amman", "Berlin", "London", "Seoul"]
    COUNTRIES = ["Saudi Arabia", "UAE", "Qatar", "Egypt", "Jordan", "Morocco", "Germany", "UK", "South Korea", "Sweden", "Brazil"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Esports Games")
    def get_esports_games(self):
        """Returns supported esports titles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Esports Games |
        """
        return list(self.GAMES)

    @keyword("Get Esports Regions")
    def get_esports_regions(self):
        """Returns supported competitive regions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Esports Regions |
        """
        return list(self.REGIONS)

    @keyword("Generate Esports Team")
    def generate_esports_team(self, name=None, game=None, region=None, country=None):
        """Generates an esports team with roster size, ranking, logo colors and socials.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``game`` (default ``None``): Optional game value; the default or a generated value is used when omitted.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``country`` (default ``None``): Country name override.

        Returns:
        Dictionary with keys: ``team_id``, ``team_name``, ``tag``, ``game``, ``region``, ``country``, ``city``, ``founded_year``, ``roster_size``, ``coaches``, ``analysts``, ``world_ranking``, ``regional_ranking``, ``matches_played``, ``wins``, ``losses``, ``win_rate``, ``prize_money_usd``, ``primary_color``, ``secondary_color``, ``organization``, ``streaming_platform``, ``social_followers``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Esports Team |
        """
        game = game or random.choice(self.GAMES)
        if game not in self.GAMES:
            raise ValueError(f"Unsupported game '{game}'")
        region = region or random.choice(self.REGIONS)
        country = country or random.choice(self.COUNTRIES)
        roster_size = random.randint(5, 10)
        wins = random.randint(0, 120)
        losses = random.randint(0, 90)
        return {
            "team_id": f"team_{secrets.token_hex(4)}",
            "team_name": name or f"{random.choice(self.TEAM_PREFIXES)} {random.choice(self.TEAM_SUFFIXES)}",
            "tag": f"{random.choice(['DS', 'FL', 'ST', 'TT', 'PH', 'RY', 'NV', 'CR', 'VX', 'AT'])}{random.randint(10, 99)}",
            "game": game,
            "region": region,
            "country": country,
            "city": random.choice(self.CITIES),
            "founded_year": random.randint(2014, 2025),
            "roster_size": roster_size,
            "coaches": random.randint(1, 3),
            "analysts": random.randint(0, 2),
            "world_ranking": random.randint(1, 120),
            "regional_ranking": random.randint(1, 40),
            "matches_played": wins + losses,
            "wins": wins,
            "losses": losses,
            "win_rate": round(wins * 100.0 / max(1, wins + losses), 1),
            "prize_money_usd": round(random.uniform(0, 2500000), 2),
            "primary_color": random.choice(["Red", "Blue", "Black", "Gold", "Purple", "Green", "White", "Orange", "Cyan"]),
            "secondary_color": random.choice(["Black", "White", "Gold", "Silver", "Red", "Blue"]),
            "organization": random.choice(["Falcon Esports Group", "Desert Gaming Holdings", "Nova Entertainment", "Titan Sports", "Independent"]),
            "streaming_platform": random.choice(["Twitch", "YouTube", "Kick", "Facebook Gaming"]),
            "social_followers": random.randint(1000, 4500000),
            "status": random.choice(["active", "active", "active", "academy", "inactive"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(30, 2500))),
        }

    @keyword("Generate Esports Player")
    def generate_esports_player(self, team=None, game=None, role=None, country=None, nickname=None):
        """Generates a professional player profile with handle, role, stats and contract.

        Arguments:
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``game`` (default ``None``): Optional game value; the default or a generated value is used when omitted.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``country`` (default ``None``): Country name override.
        - ``nickname`` (default ``None``): Optional nickname value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``nickname``, ``full_name``, ``nationality``, ``age``, ``team_name``, ``team_id``, ``game``, ``role``, ``main_agents``, ``matches_played``, ``kills``, ``deaths``, ``assists``, ``kd_ratio``, ``average_rating``, ``headshot_percent``, ``mvp_count``, ``salary_usd``, ``contract_start``, ``contract_end``, ``status``, ``streaming_hours_month``, ``social_followers``, ``device``.

        Example:
        | ${result}= | Generate Esports Player |
        """
        game = game or (team or {}).get("game") or random.choice(self.GAMES)
        team_name = (team or {}).get("team_name") or f"{random.choice(self.TEAM_PREFIXES)} {random.choice(self.TEAM_SUFFIXES)}"
        role = role or random.choice(self.ROLES)
        first = random.choice(["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Yousef", "Layla", "Faisal", "Mariam", "Ziad"])
        last = random.choice(["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Hassan", "Mansour"])
        handle = nickname or f"{random.choice(['Zer0', 'Falcon', 'Shadow', 'Nova', 'Blaze', 'Pixel', 'Viper', 'Echo', 'Storm', 'Ronin', 'Nyx', 'Ace'])}{random.randint(1, 99)}"
        matches = random.randint(20, 400)
        return {
            "player_id": f"plr_{secrets.token_hex(4)}",
            "nickname": handle,
            "full_name": f"{first} {last}",
            "nationality": country or random.choice(self.COUNTRIES),
            "age": random.randint(16, 33),
            "team_name": team_name,
            "team_id": (team or {}).get("team_id"),
            "game": game,
            "role": role,
            "main_agents": random.sample(["Jett", "Raze", "Omen", "Sova", "Cypher", "Killjoy", "Duelist", "Marksman", "Support", "Tank", "Healer"], k=random.randint(2, 4)),
            "matches_played": matches,
            "kills": random.randint(matches * 5, matches * 28),
            "deaths": random.randint(matches * 5, matches * 22),
            "assists": random.randint(matches * 2, matches * 15),
            "kd_ratio": round(random.uniform(0.65, 1.85), 2),
            "average_rating": round(random.uniform(0.75, 1.55), 2),
            "headshot_percent": round(random.uniform(15, 55), 1),
            "mvp_count": random.randint(0, max(1, matches // 4)),
            "salary_usd": round(random.uniform(18000, 350000), 2),
            "contract_start": (date.today() - timedelta(days=random.randint(30, 500))).isoformat(),
            "contract_end": (date.today() + timedelta(days=random.randint(30, 900))).isoformat(),
            "status": random.choice(["active", "active", "active", "benched", "inactive", "retired"]),
            "streaming_hours_month": random.randint(0, 180),
            "social_followers": random.randint(500, 2000000),
            "device": random.choice(["PC - 240Hz", "PC - 360Hz", "Mobile - iPhone", "Mobile - Android", "Console"]),
        }

    @keyword("Generate Esports Tournament")
    def generate_esports_tournament(self, name=None, game=None, region=None, format=None, prize_pool=None, status=None):
        """Generates an esports tournament with schedule, teams, prize pool and venue.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``game`` (default ``None``): Optional game value; the default or a generated value is used when omitted.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``format`` (default ``None``): Optional screening format override.
        - ``prize_pool`` (default ``None``): Optional prize pool value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_name``, ``game``, ``region``, ``tier``, ``format``, ``team_count``, ``start_date``, ``end_date``, ``duration_days``, ``registration_deadline``, ``prize_pool``, ``currency``, ``first_prize``, ``second_prize``, ``third_prize``, ``entry_fee``, ``online``, ``venue``, ``city``, ``broadcast_platforms``, ``organizer``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Esports Tournament |
        """
        game = game or random.choice(self.GAMES)
        region = region or random.choice(self.REGIONS)
        if game not in self.GAMES:
            raise ValueError(f"Unsupported game '{game}'")
        format = format or random.choice(self.TOURNAMENT_FORMATS)
        if format not in self.TOURNAMENT_FORMATS:
            raise ValueError(f"Unsupported format '{format}'")
        teams = random.choice([8, 12, 16, 24, 32, 64])
        pool = round(float(prize_pool), 2) if prize_pool is not None else float(random.choice([10000, 50000, 100000, 250000, 500000, 1000000, 2500000]))
        start = date.today() + timedelta(days=random.randint(-20, 120))
        duration = random.choice([1, 2, 3, 5, 7, 14, 21])
        now = self._now()
        return {
            "tournament_id": f"trn_{secrets.token_hex(5)}",
            "tournament_name": name or f"{region} {game} {random.choice(['Masters', 'Open', 'Championship', 'Invitational', 'Cup', 'League'])} {start.year}",
            "game": game,
            "region": region,
            "tier": random.choice(self.TIERS),
            "format": format,
            "team_count": teams,
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "registration_deadline": (start - timedelta(days=random.randint(3, 21))).isoformat(),
            "prize_pool": pool,
            "currency": "USD",
            "first_prize": round(pool * 0.40, 2),
            "second_prize": round(pool * 0.20, 2),
            "third_prize": round(pool * 0.10, 2),
            "entry_fee": float(random.choice([0, 0, 50, 100, 250, 500])),
            "online": random.choice([True, False]),
            "venue": None if random.random() < 0.5 else f"{random.choice(self.CITIES)} Arena",
            "city": random.choice(self.CITIES),
            "broadcast_platforms": random.sample(["Twitch", "YouTube", "Kick", "TikTok Live", "TV Broadcast"], k=random.randint(1, 3)),
            "organizer": random.choice(["Saudi Esports Federation", "Gamers8", "ESL", "Riot Games", "FACEIT", "BLAST", "Regional League"]),
            "status": status or random.choice(["announced", "registration_open", "registration_open", "in_progress", "completed", "cancelled"]),
            "created_at": self._iso(now - timedelta(days=random.randint(1, 60))),
        }

    @keyword("Generate Esports Match")
    def generate_esports_match(self, tournament=None, team_a=None, team_b=None, best_of=3, status=None):
        """Generates an esports match with maps, score, winner and schedule.

        Arguments:
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``team_a`` (default ``None``): Optional team a value; the default or a generated value is used when omitted.
        - ``team_b`` (default ``None``): Optional team b value; the default or a generated value is used when omitted.
        - ``best_of`` (default ``3``): Optional best of value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``match_id``, ``match_number``, ``tournament_id``, ``tournament_name``, ``game``, ``stage``, ``team_a``, ``team_b``, ``best_of``, ``score_a``, ``score_b``, ``winner``, ``maps``, ``scheduled_at``, ``started_at``, ``ended_at``, ``format``, ``stream_url``, ``peak_viewers``, ``status``, ``notes``, ``team_id``, ``name``, ``tag``, ``region``.

        Example:
        | ${result}= | Generate Esports Match |
        """
        tournament = tournament or self.generate_esports_tournament()
        game = tournament.get("game", random.choice(self.GAMES))
        team_a = team_a or self.generate_esports_team(game=game)
        team_b = team_b or self.generate_esports_team(game=game)
        while team_b.get("team_name") == team_a.get("team_name"):
            team_b = self.generate_esports_team(game=game)
        best_of = int(best_of) if best_of is not None else random.choice([1, 3, 5])
        needed = best_of // 2 + 1
        status = status or random.choice(self.MATCH_STATUSES)
        if status in ("completed", "live"):
            if status == "completed":
                winner_side = random.choice(["a", "b"])
                score_a = needed if winner_side == "a" else random.randint(0, needed - 1)
                score_b = needed if winner_side == "b" else random.randint(0, needed - 1)
            else:
                score_a, score_b = random.randint(0, needed - 1), random.randint(0, needed - 1)
        else:
            score_a = score_b = 0
        maps_pool = ["Ascent", "Bind", "Haven", "Split", "Icebox", "Lotus", "Sunset", "Dust2", "Mirage", "Inferno", "Nuke", "Ancient", "Summoner's Rift", "Erangel"]
        maps = []
        for index in range(best_of):
            maps.append({"map_number": index + 1, "map_name": random.choice(maps_pool), "team_a_rounds": random.randint(0, 16), "team_b_rounds": random.randint(0, 16)})
        scheduled = self._now() + timedelta(hours=random.randint(-72, 240))
        winner = None
        if status == "completed":
            winner = team_a.get("team_name") if score_a > score_b else team_b.get("team_name")
        return {
            "match_id": f"mt_{secrets.token_hex(5)}",
            "match_number": f"M{random.randint(1, 128)}",
            "tournament_id": tournament.get("tournament_id"),
            "tournament_name": tournament.get("tournament_name"),
            "game": game,
            "stage": random.choice(["Group Stage", "Quarterfinal", "Semifinal", "Grand Final", "Upper Bracket", "Lower Bracket", "Round Robin"]),
            "team_a": {"team_id": team_a.get("team_id"), "name": team_a.get("team_name"), "tag": team_a.get("tag"), "region": team_a.get("region")},
            "team_b": {"team_id": team_b.get("team_id"), "name": team_b.get("team_name"), "tag": team_b.get("tag"), "region": team_b.get("region")},
            "best_of": best_of,
            "score_a": score_a,
            "score_b": score_b,
            "winner": winner,
            "maps": maps,
            "scheduled_at": self._iso(scheduled),
            "started_at": self._iso(scheduled) if status in ("live", "completed") else None,
            "ended_at": self._iso(scheduled + timedelta(minutes=random.randint(35, 180))) if status == "completed" else None,
            "format": tournament.get("format", "Best of 3"),
            "stream_url": f"https://stream.example.com/{game.lower().replace(' ', '-')}/{secrets.token_hex(4)}",
            "peak_viewers": random.randint(1000, 1500000) if status in ("live", "completed") else None,
            "status": status,
            "notes": random.choice(["", "Playoffs seeding match", "Pause requested by team B", "Technical restart on map 2"]),
        }

    @keyword("Generate Tournament Standings")
    def generate_tournament_standings(self, tournament=None, team_count=None):
        """Generates tournament standings rows with wins, losses, points and tiebreak.

        Arguments:
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``team_count`` (default ``None``): Optional number of team items; randomized when omitted.

        Returns:
        Dictionary with keys: ``standings_id``, ``tournament_id``, ``tournament_name``, ``game``, ``stage``, ``updated_at``, ``rows``, ``team_count``, ``top_team``.

        Example:
        | ${result}= | Generate Tournament Standings |
        """
        tournament = tournament or self.generate_esports_tournament()
        count = int(team_count) if team_count is not None else random.randint(4, 10)
        used = set()
        rows = []
        for position in range(1, count + 1):
            while True:
                name = f"{random.choice(self.TEAM_PREFIXES)} {random.choice(self.TEAM_SUFFIXES)}"
                if name not in used:
                    used.add(name)
                    break
            wins = random.randint(0, 12)
            losses = random.randint(0, 12)
            rows.append({
                "position": position,
                "team_name": name,
                "matches_played": wins + losses,
                "wins": wins,
                "losses": losses,
                "map_difference": random.randint(-15, 15),
                "round_difference": random.randint(-120, 120),
                "points": wins * 3,
                "qualified": position <= max(2, count // 2),
            })
        for index, row in enumerate(rows):
            row["position"] = index + 1
        return {
            "standings_id": f"std_{secrets.token_hex(4)}",
            "tournament_id": tournament.get("tournament_id"),
            "tournament_name": tournament.get("tournament_name"),
            "game": tournament.get("game"),
            "stage": random.choice(["Group A", "Group B", "Overall", "Regular Season"]),
            "updated_at": self._iso(self._now()),
            "rows": rows,
            "team_count": count,
            "top_team": rows[0]["team_name"] if rows else None,
        }

    @keyword("Generate Esports Sponsorship")
    def generate_esports_sponsorship(self, team=None, sponsor_name=None, category=None, amount=None):
        """Generates a team sponsorship contract with tier, deliverables and dates.

        Arguments:
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``sponsor_name`` (default ``None``): Optional sponsor name override; a realistic value is chosen when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).

        Returns:
        Dictionary with keys: ``sponsorship_id``, ``contract_number``, ``team_id``, ``team_name``, ``game``, ``sponsor_name``, ``category``, ``tier``, ``annual_value``, ``currency``, ``start_date``, ``end_date``, ``days_remaining``, ``exclusivity``, ``logo_on_jersey``, ``deliverables``, ``social_posts_per_month``, ``payment_schedule``, ``status``, ``renewal_option``, ``signed_at``, ``contact_person``.

        Example:
        | ${result}= | Generate Esports Sponsorship |
        """
        team = team or self.generate_esports_team()
        category = category or random.choice(self.SPONSOR_CATEGORIES)
        sponsor = sponsor_name or f"{random.choice(['Turbo', 'Nova', 'Oasis', 'Falcon', 'Halo', 'Pulse', 'Vertex'])} {category}"
        annual = round(float(amount), 2) if amount is not None else round(random.uniform(10000, 1500000), 2)
        start = date.today() - timedelta(days=random.randint(0, 120))
        end = start + timedelta(days=random.choice([180, 365, 730]))
        days_left = (end - date.today()).days
        return {
            "sponsorship_id": f"spn_{secrets.token_hex(4)}",
            "contract_number": f"SP-{random.randint(100000, 999999)}",
            "team_id": team.get("team_id"),
            "team_name": team.get("team_name"),
            "game": team.get("game"),
            "sponsor_name": sponsor,
            "category": category,
            "tier": random.choice(["Title Sponsor", "Main Sponsor", "Official Partner", "Jersey Sponsor", "Content Partner", "Supplier"]),
            "annual_value": annual,
            "currency": "USD",
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": days_left,
            "exclusivity": random.choice([True, False]),
            "logo_on_jersey": random.choice([True, True, False]),
            "deliverables": random.sample(["Jersey logo", "Stream overlay logo", "Social media posts", "Player appearances", "Event activation", "Content series", "Merch collab", "Press conference mentions"], k=random.randint(2, 5)),
            "social_posts_per_month": random.randint(1, 12),
            "payment_schedule": random.choice(["Monthly", "Quarterly", "Annual upfront", "50/50 milestones"]),
            "status": "active" if days_left > 0 else random.choice(["expired", "renewal_pending", "terminated"]),
            "renewal_option": random.choice([True, False]),
            "signed_at": self._iso(self._now() - timedelta(days=random.randint(120, 500))),
            "contact_person": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
        }

    @keyword("Generate Esports Merchandise Order")
    def generate_esports_merchandise_order(self, team=None, product_type=None, quantity=None, currency="SAR"):
        """Generates a team merchandise order with item lines, VAT and shipping.

        Arguments:
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``product_type`` (default ``None``): Optional product type override; a realistic value is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``team_id``, ``team_name``, ``customer_name``, ``items``, ``items_count``, ``total_quantity``, ``subtotal``, ``shipping_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``shipping_method``, ``shipping_country``, ``tracking_number``, ``order_date``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Esports Merchandise Order |
        """
        team = team or self.generate_esports_team()
        product_types = [("Team Jersey", 180), ("Hoodie", 260), ("T-Shirt", 110), ("Cap", 85), ("Mousepad", 60), ("Scarf", 75), ("Keychain", 25), ("Player Card", 35)]
        items = []
        count = random.randint(1, 3)
        subtotal = 0.0
        for product_name, base_price in random.sample(product_types, k=min(len(product_types), count)):
            if product_type and product_type.lower() not in product_name.lower() and count > 1:
                continue
            qty = int(quantity) if quantity is not None else random.randint(1, 5)
            price = round(base_price * random.uniform(0.9, 1.25), 2)
            subtotal += price * qty
            items.append({"product_name": f"{team.get('team_name')} {product_name}", "quantity": qty, "unit_price": price, "line_total": round(price * qty, 2)})
        if not items:
            qty = int(quantity) if quantity is not None else 1
            items.append({"product_name": f"{team.get('team_name')} Team Jersey", "quantity": qty, "unit_price": 180.0, "line_total": round(180.0 * qty, 2)})
            subtotal = 180.0 * qty
        subtotal = round(subtotal, 2)
        shipping = random.choice([0.0, 0.0, 25.0, 35.0, 50.0])
        vat = round((subtotal + shipping) * 0.15, 2) if currency == "SAR" else 0.0
        now = self._now()
        return {
            "order_id": f"em_{secrets.token_hex(5)}",
            "order_number": f"ES-{now.year}-{random.randint(10000, 99999)}",
            "team_id": team.get("team_id"),
            "team_name": team.get("team_name"),
            "customer_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "items": items,
            "items_count": len(items),
            "total_quantity": sum(item["quantity"] for item in items),
            "subtotal": subtotal,
            "shipping_fee": shipping,
            "vat": vat,
            "total": round(subtotal + shipping + vat, 2),
            "currency": currency,
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Credit Card", "Tabby"]),
            "payment_status": random.choice(["paid", "paid", "pending", "failed"]),
            "shipping_method": random.choice(["Standard", "Express", "Pickup at event", "International"]),
            "shipping_country": random.choice(["Saudi Arabia", "UAE", "Kuwait", "Qatar", "Bahrain", "Oman"]),
            "tracking_number": f"ESPRT{random.randint(100000000, 999999999)}",
            "order_date": now.date().isoformat(),
            "status": random.choice(["new", "processing", "shipped", "delivered", "delivered", "returned", "cancelled"]),
            "created_at": self._iso(now),
        }
