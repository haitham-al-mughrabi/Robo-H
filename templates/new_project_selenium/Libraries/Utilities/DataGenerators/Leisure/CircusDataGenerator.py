import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CircusDataGenerator:
    """
    Robot Framework library for circus test data: circuses, performers, shows,
    seat sections, tickets, tours, training sessions, equipment, sponsorships
    and invoices.

    Generators are dynamic, derive seat capacity, pricing and totals from parent
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${circus}= | Generate Circus | city=Riyadh |
    | ${show}= | Generate Circus Show | duration_minutes=120 |
    | ${ticket}= | Generate Circus Ticket | quantity=3 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SHOW_TYPES = ["Big Top Show", "Aerial Show", "Clown Show", "Magic Circus", "Animal-Free Circus", "Themed Show", "Gala Performance", "Kids Matinee"]
    ACTS = ["Trapeze", "Acrobatics", "Juggling", "Clowning", "Contortion", "Aerial Silks", "Tightrope", "Fire Show", "Unicycle", "Illusion", "Wheel of Death", "Hand Balancing"]
    SPONSOR_TIERS = ["Bronze", "Silver", "Gold", "Platinum", "Title Sponsor"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Abha"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Corniche", "Old Town"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CIRCUS_NAMES = ["Golden Circus", "Star Big Top", "Wonder Circus", "Royal Circus", "Dream Arena", "Cirque Riyadh", "Moonlight Circus", "Circus Joy"]
    SPONSORS = ["Al Noor Bank", "Gulf Telecom", "Desert Motors", "City Mall", "Saudi Snacks", "Green Energy", "Panda Retail", "Blue Water"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CircusDataGenerator.FIRST_NAMES)} {random.choice(CircusDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Circus Show Types")
    def get_circus_show_types(self):
        """Returns supported circus show types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Circus Show Types |
        """
        return list(self.SHOW_TYPES)

    @keyword("Get Circus Acts")
    def get_circus_acts(self):
        """Returns supported circus acts.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Circus Acts |
        """
        return list(self.ACTS)

    @keyword("Generate Circus")
    def generate_circus(self, name=None, city=None, status=None, overrides=None):
        """Generates a circus with tent capacity, performers, shows, acts and ticket pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``circus_id``, ``circus_code``, ``name``, ``director_name``, ``artistic_director``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``tent_capacity``, ``tent_type``, ``performers_count``, ``crew_count``, ``acts``, ``show_types``, ``shows_per_week``, ``show_duration_minutes``, ``intermission_minutes``, ``has_live_music``, ``has_aerial_rig``, ``has_sound_system``, ``has_lighting_rig``, ``wheelchair_seats``, ``vip_lounge``, ``parking_spaces``, ``base_ticket_price``, ``vip_ticket_price``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Circus |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.CIRCUS_NAMES)} {city}"
        capacity = random.choice([500, 800, 1200, 1500, 2000, 3000])
        record = {
            "circus_id": f"crc_{secrets.token_hex(4)}",
            "circus_code": f"CRC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "director_name": self._person(),
            "artistic_director": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Corniche Road', 'Festival Grounds'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"tickets_{secrets.token_hex(3)}@circus.example.sa",
            "website": f"https://www.circus_{secrets.token_hex(2)}.example.sa",
            "tent_capacity": capacity,
            "tent_type": random.choice(["Big Top", "Arena", "Theatre", "Outdoor Stage", "Dome"]),
            "performers_count": random.randint(8, 80),
            "crew_count": random.randint(10, 90),
            "acts": random.sample(self.ACTS, k=random.randint(4, 9)),
            "show_types": random.sample(self.SHOW_TYPES, k=random.randint(3, 6)),
            "shows_per_week": random.randint(3, 15),
            "show_duration_minutes": random.choice([75, 90, 105, 120, 135]),
            "intermission_minutes": 15,
            "has_live_music": random.choice([True, True, False]),
            "has_aerial_rig": True,
            "has_sound_system": True,
            "has_lighting_rig": True,
            "wheelchair_seats": random.randint(4, 40),
            "vip_lounge": random.choice([True, False]),
            "parking_spaces": random.randint(50, 700),
            "base_ticket_price": round(random.uniform(50, 160), 2),
            "vip_ticket_price": round(random.uniform(200, 650), 2),
            "staff_count": random.randint(20, 160),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(20, 4000),
            "currency": "SAR",
            "status": status or random.choice(["touring", "touring", "performing", "performing", "rehearsal", "setup", "closed"]),
            "notes": random.choice(["", "Animal-free shows", "Live orchestra", "Kids matinee weekends", "VIP meet-and-greet"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Circus Performer")
    def generate_circus_performer(self, circus=None, name=None, act=None, status=None, overrides=None):
        """Generates a circus performer profile with act, skills, experience, salary and rating.

        Arguments:
        - ``circus`` (default ``None``): Optional circus value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``act`` (default ``None``): Optional act value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``performer_id``, ``performer_code``, ``circus_id``, ``circus_name``, ``stage_name``, ``name``, ``nationality``, ``act``, ``secondary_act``, ``experience_years``, ``skills``, ``languages``, ``salary_per_show``, ``shows_performed``, ``injury_free_days``, ``rating``, ``photo_release``, ``circus``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Circus Performer |
        """
        circus = circus or self.generate_circus()
        name = name or self._person()
        act = act or random.choice(circus.get("acts", self.ACTS))
        record = {
            "performer_id": f"crp_{secrets.token_hex(4)}",
            "performer_code": f"ART-{random.randint(10000, 99999)}",
            "circus_id": circus.get("circus_id"),
            "circus_name": circus.get("name"),
            "stage_name": random.choice(["The Amazing", "Mister", "Miss", "El", "Double Trouble", "The Great"]) + " " + name.split()[0],
            "name": name,
            "nationality": random.choice(["Saudi", "Egyptian", "Moroccan", "Ethiopian", "Ukrainian", "Colombian", "Chinese", "French"]),
            "act": act,
            "secondary_act": random.choice(self.ACTS),
            "experience_years": random.randint(1, 30),
            "skills": random.sample(["Balance", "Flexibility", "Aerial", "Comedy", "Fire", "Timing", "Tumbling", "Rigging", "Stage Presence"], k=random.randint(3, 5)),
            "languages": random.sample(["Arabic", "English", "French", "Spanish", "Russian", "Mandarin"], k=random.randint(1, 3)),
            "salary_per_show": round(random.uniform(400, 2500), 2),
            "shows_performed": random.randint(20, 5000),
            "injury_free_days": random.randint(10, 900),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "photo_release": random.choice([True, True, False]),
            "circus": circus,
            "status": status or random.choice(["active", "active", "active", "performing", "rehearsing", "on_tour", "on_leave", "inactive"]),
            "notes": random.choice(["", "Headline act", "Bilingual", "Kids favorite", "Aerial specialist"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Circus Show")
    def generate_circus_show(self, circus=None, title=None, show_type=None, start_date=None, start_time=None, duration_minutes=None, capacity=None, status=None, overrides=None):
        """Generates a circus show with schedule, duration, capacity, seat prices and status.

        Arguments:
        - ``circus`` (default ``None``): Optional circus value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``show_type`` (default ``None``): Optional show type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``show_id``, ``show_code``, ``circus_id``, ``circus_name``, ``title``, ``show_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``intermission_minutes``, ``acts``, ``performers_count``, ``capacity``, ``seats_sold``, ``seats_available``, ``occupancy_percent``, ``base_ticket_price``, ``vip_ticket_price``, ``language``, ``age_min``, ``wheelchair_seats``, ``circus``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Circus Show |
        """
        circus = circus or self.generate_circus()
        show_type = show_type or random.choice(circus.get("show_types", self.SHOW_TYPES))
        title = title or f"{show_type} - {random.choice(['Night of Stars', 'Amazing Wonders', 'Circus Magic', 'Under the Big Top', 'Aerial Dreams'])}"
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        start_time = start_time or random.choice(["17:00", "18:00", "19:30", "20:00", "21:00"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        duration = int(duration_minutes) if duration_minutes is not None else int(circus.get("show_duration_minutes", 90) or 90)
        cap = int(capacity) if capacity is not None else int(circus.get("tent_capacity", 1000) or 1000)
        seats_sold = random.randint(int(cap * 0.35), cap)
        record = {
            "show_id": f"crs_{secrets.token_hex(4)}",
            "show_code": f"SHOW-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "circus_id": circus.get("circus_id"),
            "circus_name": circus.get("name"),
            "title": title,
            "show_type": show_type,
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "intermission_minutes": int(circus.get("intermission_minutes", 15) or 15),
            "acts": random.sample(circus.get("acts", self.ACTS), k=random.randint(4, min(8, len(circus.get("acts", self.ACTS))))),
            "performers_count": random.randint(6, int(circus.get("performers_count", 30) or 30)),
            "capacity": cap,
            "seats_sold": seats_sold,
            "seats_available": cap - seats_sold,
            "occupancy_percent": round(seats_sold / max(1, cap) * 100.0, 1),
            "base_ticket_price": float(circus.get("base_ticket_price", 90.0)),
            "vip_ticket_price": float(circus.get("vip_ticket_price", 350.0)),
            "language": random.choice(["Arabic", "English", "Bilingual", "No dialogue"]),
            "age_min": random.choice([0, 0, 3, 5, 8]),
            "wheelchair_seats": int(circus.get("wheelchair_seats", 10) or 10),
            "circus": circus,
            "currency": circus.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "on_sale", "on_sale", "sold_out", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Kids discount available", "VIP meet-and-greet", "Limited seats", "Gala night"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Circus Seat Section")
    def generate_circus_seat_section(self, circus=None, section_name=None, rows=None, seats_per_row=None, status=None, overrides=None):
        """Generates a seating section with rows, seats, price multiplier and accessibility.

        Arguments:
        - ``circus`` (default ``None``): Optional circus value; the default or a generated value is used when omitted.
        - ``section_name`` (default ``None``): Optional section name override; a realistic value is chosen when omitted.
        - ``rows`` (default ``None``): Row data or row index list.
        - ``seats_per_row`` (default ``None``): Optional seats per row value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``section_id``, ``section_name``, ``circus_id``, ``circus_name``, ``rows``, ``seats_per_row``, ``total_seats``, ``price_multiplier``, ``seat_price``, ``covered``, ``tiered``, ``accessible_seats``, ``side``, ``view_quality``, ``cushioned``, ``circus``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Circus Seat Section |
        """
        circus = circus or self.generate_circus()
        section_name = section_name or random.choice(["VIP", "Front Row", "Center", "Side", "Balcony", "Family", "Upper Tier", "Ring Side"])
        row_count = int(rows) if rows is not None else random.randint(4, 25)
        per_row = int(seats_per_row) if seats_per_row is not None else random.randint(10, 40)
        multiplier = {"VIP": 2.8, "Front Row": 2.0, "Center": 1.5, "Side": 1.1, "Balcony": 0.8, "Family": 0.9, "Upper Tier": 0.85, "Ring Side": 1.8}.get(section_name, 1.0)
        record = {
            "section_id": f"crsec_{secrets.token_hex(4)}",
            "section_name": section_name,
            "circus_id": circus.get("circus_id"),
            "circus_name": circus.get("name"),
            "rows": row_count,
            "seats_per_row": per_row,
            "total_seats": row_count * per_row,
            "price_multiplier": multiplier,
            "seat_price": round(float(circus.get("base_ticket_price", 90.0)) * multiplier, 2),
            "covered": random.choice([True, True, False]),
            "tiered": random.choice([True, False]),
            "accessible_seats": random.randint(0, max(1, row_count * per_row // 20)),
            "side": random.choice(["North", "South", "East", "West", "Center"]),
            "view_quality": random.choice(["Excellent", "Very Good", "Good", "Restricted"]),
            "cushioned": section_name in ("VIP", "Front Row", "Ring Side") or random.choice([True, False]),
            "circus": circus,
            "status": status or random.choice(["open", "open", "open", "limited", "sold_out", "reserved", "closed"]),
            "notes": random.choice(["", "Best view", "Family friendly", "Behind aerial rig", "Includes cushion"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Circus Ticket")
    def generate_circus_ticket(self, circus=None, show=None, section=None, quantity=None, status=None, overrides=None):
        """Generates a circus ticket order with quantity, fees, VAT and total.

        Arguments:
        - ``circus`` (default ``None``): Optional circus value; the default or a generated value is used when omitted.
        - ``show`` (default ``None``): Optional show value; the default or a generated value is used when omitted.
        - ``section`` (default ``None``): Optional section value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``circus_id``, ``show_id``, ``show_title``, ``show_date``, ``show_time``, ``section``, ``quantity``, ``unit_price``, ``subtotal``, ``booking_fee``, ``vat_amount``, ``total``, ``customer_name``, ``customer_email``, ``channel``, ``qr_code``, ``circus``, ``show``, ``seat_section``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Circus Ticket |
        """
        circus = circus or self.generate_circus()
        show = show or self.generate_circus_show(circus=circus)
        section = section or self.generate_circus_seat_section(circus=circus)
        qty = int(quantity) if quantity is not None else random.randint(1, 6)
        unit = float(section.get("seat_price", 90.0))
        subtotal = round(unit * qty, 2)
        fee = round(subtotal * 0.03, 2)
        vat = round((subtotal + fee) * 0.15, 2)
        record = {
            "ticket_id": f"crt_{secrets.token_hex(4)}",
            "ticket_number": f"CRC-{random.randint(10000000, 99999999)}",
            "circus_id": circus.get("circus_id"),
            "show_id": show.get("show_id"),
            "show_title": show.get("title"),
            "show_date": show.get("date"),
            "show_time": show.get("start_time"),
            "section": section.get("section_name"),
            "quantity": qty,
            "unit_price": unit,
            "subtotal": subtotal,
            "booking_fee": fee,
            "vat_amount": vat,
            "total": round(subtotal + fee + vat, 2),
            "customer_name": self._person(),
            "customer_email": f"fan_{secrets.token_hex(3)}@customer.example.sa",
            "channel": random.choice(["Website", "Box Office", "App", "Partner", "Group Sales"]),
            "qr_code": f"CRC-{secrets.token_hex(6).upper()}",
            "circus": circus,
            "show": show,
            "seat_section": section,
            "currency": circus.get("currency", "SAR"),
            "status": status or random.choice(["confirmed", "confirmed", "pending", "used", "cancelled", "refunded"]),
            "notes": random.choice(["", "Arrive 30 minutes early", "No outside food", "VIP entrance", "Group booking"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Circus Tour")
    def generate_circus_tour(self, circus=None, city=None, venue=None, start_date=None, days=None, status=None, overrides=None):
        """Generates a circus tour stop with venue, dates, shows, tickets sold and revenue.

        Arguments:
        - ``circus`` (default ``None``): Optional circus value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``tour_id``, ``tour_code``, ``circus_id``, ``circus_name``, ``city``, ``venue``, ``start_date``, ``end_date``, ``days``, ``shows_count``, ``capacity_per_show``, ``tickets_sold``, ``average_ticket_price``, ``gross_revenue``, ``travel_cost``, ``venue_rental``, ``net_estimate``, ``local_crew``, ``marketing_campaign``, ``circus``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Circus Tour |
        """
        circus = circus or self.generate_circus()
        city = city or random.choice(self.CITIES)
        venue = venue or f"{random.choice(['King Fahd', 'Al Noor', 'Corniche', 'City', 'Festival'])} Arena"
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = int(days) if days is not None else random.choice([3, 5, 7, 10, 14])
        shows = duration * random.randint(1, 3)
        capacity = int(circus.get("tent_capacity", 1000) or 1000)
        tickets = random.randint(shows * int(capacity * 0.4), shows * capacity)
        price = float(circus.get("base_ticket_price", 90.0))
        record = {
            "tour_id": f"crtour_{secrets.token_hex(4)}",
            "tour_code": f"TOUR-{city[:3].upper()}-{random.randint(100, 999)}",
            "circus_id": circus.get("circus_id"),
            "circus_name": circus.get("name"),
            "city": city,
            "venue": venue,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "days": duration,
            "shows_count": shows,
            "capacity_per_show": capacity,
            "tickets_sold": tickets,
            "average_ticket_price": price,
            "gross_revenue": round(tickets * price, 2),
            "travel_cost": round(random.uniform(10000, 120000), 2),
            "venue_rental": round(random.uniform(5000, 60000), 2),
            "net_estimate": round(tickets * price - random.uniform(20000, 150000), 2),
            "local_crew": random.randint(5, 60),
            "marketing_campaign": random.choice([True, True, False]),
            "circus": circus,
            "currency": circus.get("currency", "SAR"),
            "status": status or random.choice(["planned", "confirmed", "on_sale", "on_sale", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "New city debut", "School group bookings", "Local partners onboard", "Outdoor venue"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Circus Training Session")
    def generate_circus_training_session(self, circus=None, performer=None, coach=None, discipline=None, start_date=None, hours=None, attendees=None, status=None, overrides=None):
        """Generates a training session with discipline, hours, attendees, cost and status.

        Arguments:
        - ``circus`` (default ``None``): Optional circus value; the default or a generated value is used when omitted.
        - ``performer`` (default ``None``): Optional performer value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``discipline`` (default ``None``): Optional discipline value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``training_id``, ``training_code``, ``circus_id``, ``performer_id``, ``performer_name``, ``coach_name``, ``discipline``, ``date``, ``start_time``, ``hours``, ``attendees``, ``location``, ``warmup_minutes``, ``safety_check``, ``rigging_inspected``, ``hourly_rate``, ``total_cost``, ``circus``, ``performer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Circus Training Session |
        """
        circus = circus or self.generate_circus()
        performer = performer or self.generate_circus_performer(circus=circus)
        discipline = discipline or performer.get("act", random.choice(self.ACTS))
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = float(hours) if hours is not None else random.choice([1.0, 1.5, 2.0, 3.0, 4.0])
        count = int(attendees) if attendees is not None else random.randint(1, 18)
        hourly = round(random.uniform(150, 600), 2)
        record = {
            "training_id": f"crtr_{secrets.token_hex(4)}",
            "training_code": f"TRN-CRC-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "circus_id": circus.get("circus_id"),
            "performer_id": performer.get("performer_id"),
            "performer_name": performer.get("name"),
            "coach_name": coach or self._person(),
            "discipline": discipline,
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "11:00", "14:00", "16:00"]),
            "hours": duration,
            "attendees": count,
            "location": random.choice(["Training Tent", "Rehearsal Hall", "Rig Area", "Gym", "Outdoor Yard"]),
            "warmup_minutes": random.choice([10, 15, 20]),
            "safety_check": True,
            "rigging_inspected": discipline in ("Trapeze", "Aerial Silks", "Tightrope", "Wheel of Death"),
            "hourly_rate": hourly,
            "total_cost": round(hourly * duration, 2),
            "circus": circus,
            "performer": performer,
            "currency": circus.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Focus on safety", "New choreography", "Strength conditioning", "Full run-through"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Circus Equipment")
    def generate_circus_equipment(self, circus=None, name=None, category=None, quantity=None, status=None, overrides=None):
        """Generates circus equipment with category, quantity, condition, inspection dates and replacement cost.

        Arguments:
        - ``circus`` (default ``None``): Optional circus value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``equipment_id``, ``equipment_code``, ``circus_id``, ``circus_name``, ``name``, ``category``, ``quantity``, ``condition``, ``brand``, ``purchase_date``, ``last_inspection_date``, ``next_inspection_date``, ``inspection_passed``, ``certified``, ``unit_replacement_cost``, ``total_replacement_cost``, ``storage_location``, ``insured``, ``circus``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Circus Equipment |
        """
        circus = circus or self.generate_circus()
        category = category or random.choice(["Rigging", "Lighting", "Sound", "Tent", "Costumes", "Safety", "Stage", "Props"])
        name = name or f"{category} {random.choice(['Set', 'Unit', 'Kit', 'Rig', 'System'])} {random.randint(1, 50)}"
        qty = int(quantity) if quantity is not None else random.randint(1, 40)
        insp = self._now().date() - timedelta(days=random.randint(1, 180))
        unit_cost = round(random.uniform(200, 15000), 2)
        record = {
            "equipment_id": f"cre_{secrets.token_hex(4)}",
            "equipment_code": f"EQ-{random.randint(1000, 9999)}",
            "circus_id": circus.get("circus_id"),
            "circus_name": circus.get("name"),
            "name": name,
            "category": category,
            "quantity": qty,
            "condition": random.choice(["New", "Excellent", "Good", "Good", "Fair", "Needs repair"]),
            "brand": random.choice(["ShowTex", "Clay Paky", "Martin", "JBL", "Shure", "Sapsis", "Petzl", "Custom"]),
            "purchase_date": self._date_from_days(-random.randint(30, 2500)).isoformat(),
            "last_inspection_date": insp.isoformat(),
            "next_inspection_date": (insp + timedelta(days=random.choice([30, 90, 180]))).isoformat(),
            "inspection_passed": random.choice([True, True, False]),
            "certified": category in ("Rigging", "Safety", "Tent"),
            "unit_replacement_cost": unit_cost,
            "total_replacement_cost": round(unit_cost * qty, 2),
            "storage_location": random.choice(["Truck A", "Truck B", "Warehouse", "Tent Storage", "Backstage"]),
            "insured": random.choice([True, True, False]),
            "circus": circus,
            "currency": circus.get("currency", "SAR"),
            "status": status or random.choice(["in_use", "in_use", "in_storage", "maintenance", "needs_inspection", "retired"]),
            "notes": random.choice(["", "Checked before each show", "Spare unit", "Insurance listed", "Replace soon"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Circus Sponsorship")
    def generate_circus_sponsorship(self, circus=None, sponsor_name=None, tier=None, amount=None, start_date=None, months=None, status=None, overrides=None):
        """Generates a sponsorship agreement with tier, amount, term, benefits and status.

        Arguments:
        - ``circus`` (default ``None``): Optional circus value; the default or a generated value is used when omitted.
        - ``sponsor_name`` (default ``None``): Optional sponsor name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional membership or subscription tier override.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``sponsorship_id``, ``agreement_number``, ``circus_id``, ``circus_name``, ``sponsor_name``, ``tier``, ``amount``, ``monthly_value``, ``start_date``, ``end_date``, ``months``, ``benefits``, ``tickets_included``, ``exclusive_category``, ``payment_terms``, ``circus``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Circus Sponsorship |
        """
        circus = circus or self.generate_circus()
        sponsor_name = sponsor_name or random.choice(self.SPONSORS)
        tier = tier or random.choice(self.SPONSOR_TIERS)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(months) if months is not None else random.choice([3, 6, 12, 24])
        base = {"Bronze": 15000, "Silver": 35000, "Gold": 75000, "Platinum": 150000, "Title Sponsor": 300000}.get(tier, 20000)
        total = float(amount) if amount is not None else round(base * random.uniform(0.85, 1.2), 2)
        record = {
            "sponsorship_id": f"crsp_{secrets.token_hex(4)}",
            "agreement_number": f"SPON-{random.randint(100000, 999999)}",
            "circus_id": circus.get("circus_id"),
            "circus_name": circus.get("name"),
            "sponsor_name": sponsor_name,
            "tier": tier,
            "amount": total,
            "monthly_value": round(total / max(1, duration), 2),
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "benefits": random.sample(["Logo on tent", "Program ads", "VIP tickets", "Meet performers", "Social media posts", "Naming rights", "Banner placement", "Private show"], k=random.randint(2, 5)),
            "tickets_included": {"Bronze": 10, "Silver": 25, "Gold": 60, "Platinum": 150, "Title Sponsor": 300}.get(tier, 10),
            "exclusive_category": random.choice([True, False]),
            "payment_terms": random.choice(["Upfront", "Monthly", "Quarterly", "50% upfront"]),
            "circus": circus,
            "currency": circus.get("currency", "SAR"),
            "status": status or random.choice(["prospect", "negotiation", "signed", "active", "active", "completed", "cancelled"]),
            "notes": random.choice(["", "Renewal option", "VIP hospitality included", "Co-branded campaign", "Title naming rights"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Circus Invoice")
    def generate_circus_invoice(self, circus=None, ticket=None, sponsorship=None, training=None, equipment_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled circus invoice from tickets, sponsorships, training and equipment fees.

        Arguments:
        - ``circus`` (default ``None``): Optional circus value; the default or a generated value is used when omitted.
        - ``ticket`` (default ``None``): Optional ticket value; the default or a generated value is used when omitted.
        - ``sponsorship`` (default ``None``): Optional sponsorship value; the default or a generated value is used when omitted.
        - ``training`` (default ``None``): Optional training value; the default or a generated value is used when omitted.
        - ``equipment_fee`` (default ``None``): Optional equipment fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``circus_id``, ``circus_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``circus``, ``ticket``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Circus Invoice |
        """
        circus = circus or self.generate_circus()
        items = []
        if ticket:
            items.append({"description": f"{ticket.get('show_title', 'Circus show')} x {ticket.get('quantity', 1)}", "quantity": 1, "unit_price": float(ticket.get("subtotal", 0.0))})
            if float(ticket.get("booking_fee", 0.0) or 0.0) > 0:
                items.append({"description": "Booking fee", "quantity": 1, "unit_price": float(ticket.get("booking_fee", 0.0))})
        if sponsorship:
            items.append({"description": f"{sponsorship.get('tier', '')} sponsorship", "quantity": 1, "unit_price": float(sponsorship.get("amount", 0.0))})
        if training:
            items.append({"description": f"{training.get('discipline', 'Circus')} training", "quantity": 1, "unit_price": float(training.get("total_cost", 0.0))})
        if equipment_fee is not None:
            items.append({"description": "Equipment rental", "quantity": 1, "unit_price": float(equipment_fee)})
        if not items:
            items.append({"description": "Circus admission ticket", "quantity": 1, "unit_price": float(circus.get("base_ticket_price", 90.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"cri_{secrets.token_hex(4)}",
            "invoice_number": f"INV-CRC-{random.randint(100000, 999999)}",
            "circus_id": circus.get("circus_id"),
            "circus_name": circus.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": circus.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=14)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash", "Corporate Account"]),
            "circus": circus,
            "ticket": ticket,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Sponsor package", "Group booking", "Training included"]),
        }
        return self._merge_overrides(record, overrides)
