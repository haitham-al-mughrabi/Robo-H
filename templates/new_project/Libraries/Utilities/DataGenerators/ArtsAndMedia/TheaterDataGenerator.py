import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TheaterDataGenerator:
    """
    Robot Framework library for theater/performing-arts test data: plays,
    productions, cast members, rehearsals, performances, tickets and reviews.

    Examples:
    | ${play}= | Generate Theater Play | genre="Drama" |
    | ${production}= | Generate Theater Production | play=${play} |
    | ${performance}= | Generate Theater Performance | production=${production} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GENRES = ["Drama", "Comedy", "Musical", "Tragedy", "Historical", "Children's Theater", "Experimental", "Opera", "Dance", "Monodrama", "Absurd", "Mystery"]
    PRODUCTION_TYPES = ["Play", "Musical", "Opera", "Dance Performance", "Monodrama", "Children's Show", "Street Theater", "Puppet Show", "Operetta"]
    VENUES = ["King Fahd Cultural Center", "Riyadh Theater", "Jeddah Cultural House", "Dammam Arts Theater", "AlUla Maraya", "King Saud University Theater", "Dhahran Performing Arts Center"]
    ROLE_TYPES = ["Lead", "Lead", "Supporting", "Supporting", "Ensemble", "Understudy", "Featured Guest", "Child Role"]
    SHOW_STATUSES = ["announced", "rehearsals", "previews", "running", "running", "sold_out", "closed", "cancelled"]
    REHEARSAL_TYPES = ["Table Read", "Blocking", "Scene Work", "Full Run", "Tech Rehearsal", "Dress Rehearsal", "Notes Session"]
    TICKET_TIERS = {"Balcony": 60, "Stalls": 120, "Mid Row": 180, "Front Row": 250, "VIP Box": 400}
    LANGUAGES = ["Arabic", "English", "Arabic with English subtitles", "French", "Opera (Italian)"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "AlUla", "Khobar"]
    ACTOR_FIRST = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Ziad", "Huda", "Majid", "Mariam"]
    ACTOR_LAST = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari", "Al-Shammari", "Mansour"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(TheaterDataGenerator.ACTOR_FIRST)} {random.choice(TheaterDataGenerator.ACTOR_LAST)}"

    @staticmethod
    def _production_opening(production=None, days_ahead=None):
        if production and production.get("opening_date"):
            return date.fromisoformat(str(production["opening_date"])[:10])
        if days_ahead is not None:
            return date.today() + timedelta(days=int(days_ahead))
        return date.today() + timedelta(days=random.choice([-30, 7, 14, 30, 60, 90, 120]))

    @keyword("Get Theater Genres")
    def get_theater_genres(self):
        """Returns supported theater genres.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Theater Genres |
        """
        return list(self.GENRES)

    @keyword("Get Theater Venues")
    def get_theater_venues(self):
        """Returns supported theater venues.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Theater Venues |
        """
        return list(self.VENUES)

    @keyword("Generate Theater Play")
    def generate_theater_play(self, title=None, genre=None, playwright=None, language=None, status=None):
        """Generates a play/script with genre, acts, scenes, cast size and synopsis.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``genre`` (default ``None``): Optional movie genre override.
        - ``playwright`` (default ``None``): Optional playwright value; the default or a generated value is used when omitted.
        - ``language`` (default ``None``): Optional movie language override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``play_id``, ``play_code``, ``title``, ``genre``, ``playwright``, ``translator``, ``language``, ``acts_count``, ``scenes_count``, ``cast_size``, ``ensemble_size``, ``musicians_count``, ``duration_minutes``, ``interval_after_minutes``, ``script_pages``, ``synopsis``, ``target_audience``, ``premiere_year``, ``original_or_adaptation``, ``rights_cleared``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Theater Play |
        """
        genre = genre or random.choice(self.GENRES)
        if genre not in self.GENRES:
            raise ValueError(f"Unsupported genre '{genre}'")
        title_value = title or f"{random.choice(['The Night of', 'Return to', 'The Merchant of', 'A House in', 'The Last', 'The Song of', 'The Prisoner of', 'The Secret of', 'Once Upon a Time in'])} {random.choice(['Riyadh', 'AlUla', 'the Oasis', 'the Old City', 'Jeddah', 'the Mountain', 'the Sea', 'the Palace', 'the Market'])}"
        acts = random.choice([1, 2, 2, 3, 3, 5])
        scenes_total = acts * random.randint(1, 5)
        cast_size = random.choice([2, 3, 5, 8, 12, 20, 35])
        return {
            "play_id": f"ply_{secrets.token_hex(4)}",
            "play_code": f"PL-{random.randint(1000, 9999)}",
            "title": title_value,
            "genre": genre,
            "playwright": playwright or self._person(),
            "translator": self._person() if random.random() < 0.25 else None,
            "language": language or random.choice(self.LANGUAGES),
            "acts_count": acts,
            "scenes_count": scenes_total,
            "cast_size": cast_size,
            "ensemble_size": random.randint(0, 10),
            "musicians_count": random.randint(0, 14) if genre in ("Musical", "Opera", "Operetta") else 0,
            "duration_minutes": random.choice([45, 60, 75, 90, 105, 120, 150]),
            "interval_after_minutes": random.choice([40, 45, 50, 60, None]),
            "script_pages": random.randint(40, 160),
            "synopsis": f"A {genre.lower()} following a family in {random.choice(self.CITIES)} whose lives change after an unexpected visitor arrives.",
            "target_audience": random.choice(["Adults", "Families", "Children", "Teens", "General"]),
            "premiere_year": random.randint(2010, 2026),
            "original_or_adaptation": random.choice(["Original", "Adapted from novel", "Adapted from film", "Classic revival", "Folklore adaptation"]),
            "rights_cleared": random.choice([True, True, False]),
            "status": status or random.choice(["draft", "under_review", "approved", "approved", "published", "archived"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 400))),
        }

    @keyword("Generate Theater Production")
    def generate_theater_production(self, play=None, title=None, venue=None, city=None, opening_days=None, budget=None, status=None):
        """Generates a theater production with venue, dates, director, budget and sales.

        Arguments:
        - ``play`` (default ``None``): Optional play value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``opening_days`` (default ``None``): Optional day offset/value for opening days; derived from today when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``production_id``, ``production_code``, ``play_id``, ``title``, ``genre``, ``production_type``, ``language``, ``director``, ``playwright``, ``producer``, ``venue``, ``city``, ``opening_date``, ``closing_date``, ``run_days``, ``shows_per_week``, ``total_shows_planned``, ``total_shows_performed``, ``capacity_per_show``, ``tickets_sold``, ``sell_percent``, ``budget``, ``amount_spent``, ``currency``, ``cast_size``, ``crew_size``, ``musicians``, ``age_rating``, ``has_interval``, ``accessibility``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Theater Production |
        """
        play = play or self.generate_theater_play()
        venue = venue or random.choice(self.VENUES)
        city = city or random.choice(self.CITIES)
        opening = date.today() + timedelta(days=int(opening_days) if opening_days is not None else random.choice([-20, 7, 14, 30, 60, 90]))
        run_days = random.randint(3, 60)
        closing = opening + timedelta(days=run_days)
        shows_per_week = random.choice([3, 4, 5, 6])
        total_shows = max(1, int(run_days / 7 * shows_per_week) + random.randint(0, 3))
        capacity = random.choice([180, 250, 400, 600, 900, 1200, 1800])
        total_budget = round(float(budget), 2) if budget is not None else round(random.uniform(25000, 900000), 2)
        sold = min(total_shows * capacity, int(total_shows * capacity * random.uniform(0.2, 1.0)))
        return {
            "production_id": f"prd_{secrets.token_hex(5)}",
            "production_code": f"TH-{opening.year}-{random.randint(1000, 9999)}",
            "play_id": play.get("play_id"),
            "title": title or play.get("title"),
            "genre": play.get("genre", random.choice(self.GENRES)),
            "production_type": random.choice(self.PRODUCTION_TYPES),
            "language": play.get("language", random.choice(self.LANGUAGES)),
            "director": self._person(),
            "playwright": play.get("playwright", self._person()),
            "producer": self._person(),
            "venue": venue,
            "city": city,
            "opening_date": opening.isoformat(),
            "closing_date": closing.isoformat(),
            "run_days": run_days,
            "shows_per_week": shows_per_week,
            "total_shows_planned": total_shows,
            "total_shows_performed": 0 if opening > date.today() else random.randint(1, total_shows),
            "capacity_per_show": capacity,
            "tickets_sold": sold,
            "sell_percent": round(sold * 100.0 / max(1, total_shows * capacity), 1),
            "budget": total_budget,
            "amount_spent": round(total_budget * random.uniform(0.1, 0.95), 2),
            "currency": "SAR",
            "cast_size": play.get("cast_size", random.randint(2, 30)),
            "crew_size": random.randint(4, 40),
            "musicians": play.get("musicians_count", 0),
            "age_rating": random.choice(["G", "PG", "PG-12", "PG-15", "Family", "All Ages"]),
            "has_interval": play.get("interval_after_minutes") is not None,
            "accessibility": random.sample(["Wheelchair accessible", "Hearing loop", "Audio description", "Subtitle screen", "None"], k=random.randint(1, 2)),
            "status": status or random.choice(self.SHOW_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 120))),
        }

    @keyword("Generate Theater Cast Member")
    def generate_theater_cast_member(self, production=None, role_type=None, actor_name=None, character_name=None, status=None):
        """Generates a cast member with character, role type, contract, salary and status.

        Arguments:
        - ``production`` (default ``None``): Optional production value; the default or a generated value is used when omitted.
        - ``role_type`` (default ``None``): Optional role type override; a realistic value is chosen when omitted.
        - ``actor_name`` (default ``None``): Optional actor name override; a realistic value is chosen when omitted.
        - ``character_name`` (default ``None``): Optional character name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``cast_id``, ``production_id``, ``production_title``, ``actor_name``, ``stage_name``, ``character_name``, ``role_type``, ``gender``, ``age_range``, ``nationality``, ``agent``, ``contract_status``, ``contract_start``, ``contract_end``, ``salary``, ``performance_fee_per_show``, ``currency``, ``scenes_count``, ``lines_count``, ``songs_count``, ``dance_required``, ``dialect_coach_required``, ``availability_confirmed``, ``notes``.

        Example:
        | ${result}= | Generate Theater Cast Member |
        """
        production = production or self.generate_theater_production()
        role_type = role_type or random.choice(self.ROLE_TYPES)
        actor = actor_name or self._person()
        character = character_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla', 'Faisal', 'Reem', 'The King', 'The Mother', 'The Stranger', 'The Merchant'])}"
        opening = self._production_opening(production)
        start = opening - timedelta(days=random.randint(14, 60))
        salary = round(random.uniform(1500, 45000), 2)
        return {
            "cast_id": f"thc_{secrets.token_hex(4)}",
            "production_id": production.get("production_id"),
            "production_title": production.get("title"),
            "actor_name": actor,
            "stage_name": random.choice([actor, actor.split()[0], f"{actor.split()[0]} {random.choice(['Al-Harbi', 'Al-Qahtani'])}"]),
            "character_name": character,
            "role_type": role_type,
            "gender": random.choice(["male", "female"]),
            "age_range": random.choice(["18-25", "25-35", "35-45", "45-60", "60+", "Child"]),
            "nationality": random.choice(["Saudi", "Saudi", "Egyptian", "Syrian", "Jordanian", "Lebanese", "Tunisian", "Moroccan"]),
            "agent": random.choice(["Talent House KSA", "Cream Agency", "Theater Guild", "Independent", None]),
            "contract_status": status or random.choice(["offered", "signed", "signed", "rehearsing", "performing", "completed", "declined"]),
            "contract_start": start.isoformat(),
            "contract_end": (opening + timedelta(days=random.randint(3, 70))).isoformat(),
            "salary": salary,
            "performance_fee_per_show": round(salary / random.choice([10, 15, 20, 30]), 2),
            "currency": "SAR",
            "scenes_count": random.randint(1, 20),
            "lines_count": random.randint(5, 800),
            "songs_count": random.randint(0, 8) if production.get("genre") in ("Musical", "Opera", "Operetta") else 0,
            "dance_required": production.get("genre") in ("Musical", "Dance Performance") and random.choice([True, False]),
            "dialect_coach_required": random.choice([True, False]),
            "availability_confirmed": random.choice([True, True, False]),
            "notes": random.choice(["", "Available for tour", "Needs costume fitting", "Understudy for lead", "Strong stage presence"]),
        }

    @keyword("Generate Rehearsal Schedule")
    def generate_rehearsal_schedule(self, production=None, rehearsal_type=None, days_offset=None, duration_hours=None, location=None):
        """Generates a rehearsal schedule with type, scenes, cast called and notes.

        Arguments:
        - ``production`` (default ``None``): Optional production value; the default or a generated value is used when omitted.
        - ``rehearsal_type`` (default ``None``): Optional rehearsal type override; a realistic value is chosen when omitted.
        - ``days_offset`` (default ``None``): Optional days offset value; the default or a generated value is used when omitted.
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rehearsal_id``, ``rehearsal_number``, ``production_id``, ``production_title``, ``rehearsal_type``, ``rehearsal_date``, ``start_time``, ``end_time``, ``duration_hours``, ``location``, ``director``, ``stage_manager``, ``scenes_covered``, ``cast_called``, ``cast_count``, ``props_required``, ``costume_required``, ``notes``, ``cancelled``, ``status``.

        Example:
        | ${result}= | Generate Rehearsal Schedule |
        """
        production = production or self.generate_theater_production()
        rehearsal_type = rehearsal_type or random.choice(self.REHEARSAL_TYPES)
        if rehearsal_type not in self.REHEARSAL_TYPES:
            rehearsal_type = random.choice(self.REHEARSAL_TYPES)
        day = self._production_opening(production) - timedelta(days=random.randint(1, 45)) + timedelta(days=int(days_offset) if days_offset is not None else 0)
        hours = float(duration_hours) if duration_hours is not None else random.choice([2, 2.5, 3, 3.5, 4, 5])
        start_hour = random.choice([10, 12, 14, 16, 17, 18, 19])
        return {
            "rehearsal_id": f"rhr_{secrets.token_hex(4)}",
            "rehearsal_number": f"RH-{random.randint(1000, 9999)}",
            "production_id": production.get("production_id"),
            "production_title": production.get("title"),
            "rehearsal_type": rehearsal_type,
            "rehearsal_date": day.isoformat(),
            "start_time": f"{start_hour:02d}:00",
            "end_time": f"{int(start_hour + hours):02d}:{int((hours % 1) * 60):02d}",
            "duration_hours": hours,
            "location": location or random.choice(["Main Stage", "Rehearsal Room A", "Rehearsal Room B", "Studio", "Dance Studio", "Outdoor Stage"]),
            "director": production.get("director", self._person()),
            "stage_manager": self._person(),
            "scenes_covered": random.sample(["Act 1 Scene 1", "Act 1 Scene 2", "Act 2 Scene 1", "Act 2 Scene 2", "Final Scene", "Opening", "Musical Numbers"], k=random.randint(1, 4)),
            "cast_called": random.sample(["Lead Actor", "Lead Actress", "Supporting Cast", "Ensemble", "Understudies", "Musicians", "Dancers"], k=random.randint(1, 5)),
            "cast_count": random.randint(2, 30),
            "props_required": random.sample(["Table", "Chairs", "Letter", "Suitcase", "Sword", "Book", "Candle", "None"], k=random.randint(0, 3)),
            "costume_required": random.choice([False, False, True]),
            "notes": random.choice(["", "Focus on Act 2 timing", "Bring scripts", "Full run with music", "Tech cues only", "Notes after run"]),
            "cancelled": random.choice([False, False, False, True]),
            "status": random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled"]),
        }

    @keyword("Generate Theater Performance")
    def generate_theater_performance(self, production=None, venue=None, days_ahead=None, time=None, status=None):
        """Generates a single theater performance with date, time, sales, venue and status.

        Arguments:
        - ``production`` (default ``None``): Optional production value; the default or a generated value is used when omitted.
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``time`` (default ``None``): Optional time value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``performance_id``, ``performance_number``, ``production_id``, ``production_title``, ``production_type``, ``venue``, ``city``, ``performance_date``, ``day_of_week``, ``start_time``, ``doors_open_time``, ``runtime_minutes``, ``has_interval``, ``capacity``, ``tickets_sold``, ``tickets_available``, ``sell_percent``, ``cast_called_time``, ``crew_call_time``, ``curtain_call``, ``post_show_talk``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Theater Performance |
        """
        production = production or self.generate_theater_production()
        performance_date = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.randint(-15, 45))
        start = time or random.choice(["17:00", "18:00", "19:00", "19:30", "20:00", "20:30", "21:00"])
        capacity = int(production.get("capacity_per_show", 400))
        sold = min(capacity, int(capacity * random.uniform(0.25, 1.0)))
        return {
            "performance_id": f"prf_{secrets.token_hex(4)}",
            "performance_number": f"SH-{performance_date.year}-{random.randint(1000, 9999)}",
            "production_id": production.get("production_id"),
            "production_title": production.get("title"),
            "production_type": production.get("production_type"),
            "venue": venue or production.get("venue", random.choice(self.VENUES)),
            "city": production.get("city", random.choice(self.CITIES)),
            "performance_date": performance_date.isoformat(),
            "day_of_week": performance_date.strftime("%A"),
            "start_time": start,
            "doors_open_time": f"{max(0, int(str(start).split(':')[0]) - 1):02d}:{str(start).split(':')[1] if ':' in str(start) else '00'}",
            "runtime_minutes": random.choice([45, 60, 75, 90, 105, 120, 150]),
            "has_interval": random.choice([True, True, False]),
            "capacity": capacity,
            "tickets_sold": sold,
            "tickets_available": max(0, capacity - sold),
            "sell_percent": round(sold * 100.0 / max(1, capacity), 1),
            "cast_called_time": f"{random.randint(15, 19):02d}:00",
            "crew_call_time": f"{random.randint(12, 17):02d}:00",
            "curtain_call": random.choice(["Yes", "Yes", "No"]),
            "post_show_talk": random.choice([False, False, True]),
            "status": status or random.choice(["scheduled", "scheduled", "on_sale", "on_sale", "sold_out", "completed", "cancelled"]),
            "notes": random.choice(["", "Opening night", "Press night", "Signed performance", "School matinee", "Final show"]),
        }

    @keyword("Generate Theater Ticket")
    def generate_theater_ticket(self, performance=None, customer_name=None, tier=None, quantity=None, status=None):
        """Generates a theater ticket order with seating, pricing, fees, VAT and QR.

        Arguments:
        - ``performance`` (default ``None``): Optional performance value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``order_number``, ``performance_id``, ``production_title``, ``venue``, ``performance_date``, ``start_time``, ``customer_name``, ``customer_phone``, ``tier``, ``section``, ``row``, ``seats``, ``quantity``, ``unit_price``, ``subtotal``, ``booking_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``qr_code``, ``status``, ``purchased_at``, ``accessibility_seat``, ``notes``.

        Example:
        | ${result}= | Generate Theater Ticket |
        """
        performance = performance or self.generate_theater_performance()
        tier = tier or random.choice(list(self.TICKET_TIERS.keys()))
        if tier not in self.TICKET_TIERS:
            tier = "Stalls"
        qty = int(quantity) if quantity is not None else random.randint(1, 6)
        unit = round(float(self.TICKET_TIERS[tier]) * random.uniform(0.9, 1.15), 2)
        subtotal = round(unit * qty, 2)
        fee = round(subtotal * random.choice([0.0, 0.03, 0.05]), 2)
        vat = round((subtotal + fee) * 0.15, 2)
        section = {"VIP Box": "VIP Box", "Front Row": "Stalls Front", "Mid Row": "Stalls Mid", "Stalls": "Stalls Back", "Balcony": "Balcony"}.get(tier, "Stalls")
        return {
            "ticket_id": f"thtk_{secrets.token_hex(5)}",
            "order_number": f"TKT-{date.today().year}-{random.randint(100000, 999999)}",
            "performance_id": performance.get("performance_id"),
            "production_title": performance.get("production_title"),
            "venue": performance.get("venue"),
            "performance_date": performance.get("performance_date"),
            "start_time": performance.get("start_time"),
            "customer_name": customer_name or self._person(),
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "tier": tier,
            "section": section,
            "row": random.choice(["A", "B", "C", "D", "E", "F", "G", "H", "J", "K"]),
            "seats": [str(random.randint(1, 40)) for _ in range(qty)],
            "quantity": qty,
            "unit_price": unit,
            "subtotal": subtotal,
            "booking_fee": fee,
            "vat": vat,
            "total": round(subtotal + fee + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "qr_code": f"QR-{secrets.token_hex(6).upper()}",
            "status": status or random.choice(["issued", "issued", "confirmed", "checked_in", "cancelled", "refunded", "exchanged"]),
            "purchased_at": self._iso(self._now() - timedelta(days=random.randint(1, 45))),
            "accessibility_seat": random.choice([False, False, False, True]),
            "notes": random.choice(["", "Wheelchair space", "Late entry allowed at interval", "Student discount", "Group booking"]),
        }

    @keyword("Generate Theater Review")
    def generate_theater_review(self, production=None, critic_name=None, rating=None, publication=None):
        """Generates a theater review with ratings, headline, excerpt and publication.

        Arguments:
        - ``production`` (default ``None``): Optional production value; the default or a generated value is used when omitted.
        - ``critic_name`` (default ``None``): Optional critic name override; a realistic value is chosen when omitted.
        - ``rating`` (default ``None``): Optional review/test rating override.
        - ``publication`` (default ``None``): Optional publication value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``review_id``, ``production_id``, ``production_title``, ``venue``, ``critic_name``, ``publication``, ``rating``, ``max_rating``, ``performance_rating``, ``direction_rating``, ``set_design_rating``, ``headline``, ``excerpt``, ``recommended``, ``published_at``, ``would_watch_again``, ``helpful_count``, ``status``.

        Example:
        | ${result}= | Generate Theater Review |
        """
        production = production or self.generate_theater_production()
        rating = float(rating) if rating is not None else random.choice([1.5, 2, 2.5, 3, 3.5, 4, 4, 4.5, 5])
        headlines = {
            "high": ["A Triumph of Stagecraft", "Unforgettable Night at the Theater", "A Must-See Production", "Brilliant Performances and Direction"],
            "mid": ["Solid Production with Room to Grow", "Strong Cast, Uneven Pacing", "Worth Watching", "A Promising Revival"],
            "low": ["A Disappointing Evening", "Missed Potential", "Strong Design, Weak Execution", "A Production That Loses Its Way"],
        }
        bucket = "high" if rating >= 4 else ("mid" if rating >= 3 else "low")
        return {
            "review_id": f"thr_{secrets.token_hex(4)}",
            "production_id": production.get("production_id"),
            "production_title": production.get("title"),
            "venue": production.get("venue"),
            "critic_name": critic_name or self._person(),
            "publication": publication or random.choice(["Riyadh Daily", "Al Arabiya Culture", "The National", "Arab News", "Stage Arabia", "Local Arts Blog"]),
            "rating": rating,
            "max_rating": 5,
            "performance_rating": round(min(5, max(1, rating + random.choice([-0.5, 0, 0.5]))), 1),
            "direction_rating": round(min(5, max(1, rating + random.choice([-0.5, 0, 0.5]))), 1),
            "set_design_rating": round(min(5, max(1, rating + random.choice([-0.5, 0, 0.5]))), 1),
            "headline": random.choice(headlines[bucket]),
            "excerpt": random.choice([
                "The production brings the text to life with confident staging and memorable performances.",
                "The cast delivers strong work, though the pacing falters in the second act.",
                "Visual design and lighting create an immersive world that supports the story.",
                "Despite committed acting, the production struggles to find a consistent tone.",
            ]),
            "recommended": rating >= 3.5,
            "published_at": self._iso(self._now() - timedelta(days=random.randint(1, 20))),
            "would_watch_again": rating >= 4,
            "helpful_count": random.randint(0, 400),
            "status": random.choice(["published", "published", "draft", "pending_editor", "archived"]),
        }
