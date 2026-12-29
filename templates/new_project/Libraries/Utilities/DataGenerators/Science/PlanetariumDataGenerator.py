import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PlanetariumDataGenerator:
    """
    Robot Framework library for planetarium test data: venues, shows, dome
    sessions, presenters, tickets, school bookings, telescope events, memberships
    and invoices.

    All generators are dynamic and accept optional explicit values plus an
    ``overrides`` dictionary to customize any returned field.

    Examples:
    | ${planetarium}= | Generate Planetarium | city=Riyadh |
    | ${show}= | Generate Planetarium Show | planetarium=${planetarium} |
    | ${session}= | Generate Planetarium Dome Session | show=${show} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SHOW_TITLES = ["Journey to the Stars", "The Solar System", "Black Holes Revealed", "Arab Astronomers", "Back to the Moon", "Mars: The Next Frontier", "Cosmic Origins", "The Night Sky Tonight", "Exoplanets", "Aurora Borealis", "Deep Sky Wonders", "The Life of Stars"]
    SHOW_TYPES = ["Full-dome Movie", "Live-narrated", "Laser Music", "Kids Show", "Astronomy Talk", "3D Immersive"]
    TELESCOPE_TARGETS = ["Moon", "Saturn", "Jupiter", "Mars", "Orion Nebula", "Pleiades", "Andromeda Galaxy", "Venus", "Ring Nebula", "Albireo"]
    LANGUAGES = ["Arabic", "English", "Arabic/English", "Bilingual"]
    MEMBERSHIP_TIERS = {"Explorer": 99.0, "Stargazer": 199.0, "Cosmos": 399.0, "Patron": 799.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "AlUla", "Tabuk", "Khobar"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    DOMES = ["Main Dome", "Mini Dome", "Discovery Dome", "Laser Dome"]
    SECTIONS = ["Front", "Center", "Back", "Balcony", "VIP"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PlanetariumDataGenerator.FIRST_NAMES)} {random.choice(PlanetariumDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 30)))

    @keyword("Get Planetarium Show Types")
    def get_planetarium_show_types(self):
        """Returns supported planetarium show types.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Planetarium Show Types |
        """
        return list(self.SHOW_TYPES)

    @keyword("Get Planetarium Show Titles")
    def get_planetarium_show_titles(self):
        """Returns supported planetarium show titles.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Planetarium Show Titles |
        """
        return list(self.SHOW_TITLES)

    @keyword("Get Telescope Targets")
    def get_telescope_targets(self):
        """Returns supported telescope viewing targets.
        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Telescope Targets |
        """
        return list(self.TELESCOPE_TARGETS)

    @keyword("Generate Planetarium")
    def generate_planetarium(self, name=None, city=None, status=None, overrides=None):
        """Generates a planetarium venue with dome, seating, equipment and prices.
        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``planetarium_id``, ``planetarium_code``, ``name``, ``operator_name``, ``director_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``dome_count``, ``dome_type``, ``dome_diameter_m``, ``seating_capacity``, ``show_types``, ``shows_count``, ``ticket_price``, ``child_ticket_price``, ``school_group_price``, ``vip_price``, ``presenters_count``, ``telescope_count``, ``telescope_viewings``, ``gift_shop``, ``cafe``, ``exhibition_hall``, ``accessible_seating``, ``parking_spaces``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Planetarium |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{city} Planetarium"
        capacity = random.randint(80, 420)
        ticket_price = round(random.uniform(35, 95), 2)
        record = {
            "planetarium_id": f"pla_{secrets.token_hex(4)}",
            "planetarium_code": f"PLN-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "operator_name": self._person(),
            "director_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@planetarium.example.sa",
            "website": f"https://www.planetarium_{secrets.token_hex(2)}.example.sa",
            "dome_count": random.randint(1, 3),
            "dome_type": random.choice(["8K Digital", "4K Laser", "Optomechanical", "Hybrid"]),
            "dome_diameter_m": round(random.uniform(12, 32), 1),
            "seating_capacity": capacity,
            "show_types": random.sample(self.SHOW_TYPES, k=random.randint(3, 6)),
            "shows_count": random.randint(4, 18),
            "ticket_price": ticket_price,
            "child_ticket_price": round(ticket_price * 0.65, 2),
            "school_group_price": round(ticket_price * 0.55, 2),
            "vip_price": round(ticket_price * 1.9, 2),
            "presenters_count": random.randint(3, 25),
            "telescope_count": random.randint(1, 10),
            "telescope_viewings": random.choice([True, True, False]),
            "gift_shop": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "exhibition_hall": random.choice([True, True, False]),
            "accessible_seating": random.choice([True, True, False]),
            "parking_spaces": random.randint(30, 300),
            "opening_hours": random.choice(["09:00-22:00", "10:00-23:00", "08:30-21:30", "12:00-00:00"]),
            "staff_count": random.randint(8, 60),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2500),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "School programs available", "Weekend laser shows", "Telescope night every Thursday"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Planetarium Show")
    def generate_planetarium_show(self, planetarium=None, title=None, show_type=None, duration_minutes=None, status=None, overrides=None):
        """Generates a planetarium show with type, duration, language and pricing.
        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``show_type`` (default ``None``): Optional show type override; a realistic value is chosen when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``show_id``, ``show_code``, ``planetarium_id``, ``planetarium_name``, ``title``, ``show_type``, ``duration_minutes``, ``language``, ``subtitles``, ``age_min``, ``rating``, ``ticket_price``, ``child_price``, ``description``, ``producer``, ``preview_minutes``, ``is_live_narrated``, ``has_3d_glasses``, ``planetarium``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Planetarium Show |
        """
        planetarium = planetarium or self.generate_planetarium()
        title = title or random.choice(self.SHOW_TITLES)
        show_type = show_type or random.choice(self.SHOW_TYPES)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([25, 35, 45, 50, 60])
        base_price = float(planetarium.get("ticket_price", 55.0))
        record = {
            "show_id": f"pls_{secrets.token_hex(4)}",
            "show_code": f"SHOW-{random.randint(1000, 9999)}",
            "planetarium_id": planetarium.get("planetarium_id"),
            "planetarium_name": planetarium.get("name"),
            "title": title,
            "show_type": show_type,
            "duration_minutes": duration,
            "language": random.choice(self.LANGUAGES),
            "subtitles": random.choice(["Arabic", "English", "None", "Arabic/English"]),
            "age_min": random.choice([4, 5, 6, 8, 10]),
            "rating": random.choice(["G", "PG", "Family", "General"]),
            "ticket_price": base_price if show_type != "Laser Music" else round(base_price * 1.2, 2),
            "child_price": round(base_price * 0.65, 2),
            "description": random.choice(["A journey across the solar system", "Explore galaxies far beyond the Milky Way", "Live guided tour of tonight's sky", "An immersive full-dome adventure", "Learn how Arab astronomers shaped science"]),
            "producer": random.choice(["Zeiss", "Sky-Skan", "Evans & Sutherland", "Local Production"]),
            "preview_minutes": random.choice([5, 8, 10]),
            "is_live_narrated": show_type in ("Live-narrated", "Astronomy Talk"),
            "has_3d_glasses": show_type == "3D Immersive",
            "planetarium": planetarium,
            "status": status or random.choice(["active", "active", "active", "seasonal", "archived", "maintenance"]),
            "notes": random.choice(["", "Popular with school groups", "New show", "Limited run", "Includes live Q&A"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Planetarium Presenter")
    def generate_planetarium_presenter(self, planetarium=None, name=None, specialization=None, status=None, overrides=None):
        """Generates a planetarium presenter with languages and certifications.
        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialization`` (default ``None``): Optional specialization value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``presenter_id``, ``presenter_code``, ``planetarium_id``, ``planetarium_name``, ``name``, ``email``, ``phone``, ``specialization``, ``languages``, ``experience_years``, ``certifications``, ``shows_delivered``, ``rating``, ``available_weekends``, ``planetarium``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Planetarium Presenter |
        """
        planetarium = planetarium or self.generate_planetarium()
        name = name or self._person()
        record = {
            "presenter_id": f"plr_{secrets.token_hex(4)}",
            "presenter_code": f"PRS-{random.randint(10000, 99999)}",
            "planetarium_id": planetarium.get("planetarium_id"),
            "planetarium_name": planetarium.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@presenter.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialization": specialization or random.choice(["Astronomy", "Astrophysics", "Space Science", "Science Communication", "Planetary Science"]),
            "languages": random.sample(self.LANGUAGES, k=random.randint(1, 3)),
            "experience_years": random.randint(1, 20),
            "certifications": random.sample(["Dome Operations", "Laser Safety", "First Aid", "Telescope Operation", "Science Communication"], k=random.randint(1, 4)),
            "shows_delivered": random.randint(10, 1800),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "available_weekends": random.choice([True, True, False]),
            "planetarium": planetarium,
            "status": status or random.choice(["active", "active", "active", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Bilingual presenter", "Specializes in school shows", "Laser show certified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Planetarium Dome Session")
    def generate_planetarium_dome_session(self, planetarium=None, show=None, presenter=None, start_date=None, show_time=None, capacity=None, status=None, overrides=None):
        """Generates a scheduled dome session with seats, language and dynamic price.
        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``show`` (default ``None``): Optional show value; the default or a generated value is used when omitted.
        - ``presenter`` (default ``None``): Optional presenter value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``show_time`` (default ``None``): Optional time override (``HH:MM``); derived when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``planetarium_id``, ``planetarium_name``, ``show_id``, ``show_title``, ``presenter_id``, ``presenter_name``, ``dome``, ``session_date``, ``start_at``, ``end_at``, ``show_time``, ``language``, ``capacity``, ``seats_sold``, ``seats_available``, ``ticket_price``, ``child_price``, ``doors_open_minutes``, ``cancelled``, ``planetarium``, ``show``, ``presenter``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Planetarium Dome Session |
        """
        planetarium = planetarium or self.generate_planetarium()
        show = show or self.generate_planetarium_show(planetarium=planetarium)
        presenter = presenter or self.generate_planetarium_presenter(planetarium=planetarium)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        show_time = show_time or random.choice(["10:00", "11:30", "13:00", "15:00", "17:00", "19:00", "20:30"])
        hour, minute = [int(x) for x in str(show_time).split(":")[:2]]
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        cap = int(capacity) if capacity is not None else int(planetarium.get("seating_capacity", 200))
        sold = random.randint(0, cap)
        price = float(show.get("ticket_price", 55.0))
        record = {
            "session_id": f"plx_{secrets.token_hex(4)}",
            "session_code": f"SES-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "planetarium_id": planetarium.get("planetarium_id"),
            "planetarium_name": planetarium.get("name"),
            "show_id": show.get("show_id"),
            "show_title": show.get("title"),
            "presenter_id": presenter.get("presenter_id"),
            "presenter_name": presenter.get("name"),
            "dome": random.choice(self.DOMES),
            "session_date": day.isoformat(),
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=int(show.get("duration_minutes", 45)) + int(show.get("preview_minutes", 8)))),
            "show_time": str(show_time),
            "language": random.choice(self.LANGUAGES),
            "capacity": cap,
            "seats_sold": sold,
            "seats_available": cap - sold,
            "ticket_price": price,
            "child_price": round(price * 0.65, 2),
            "doors_open_minutes": 15,
            "cancelled": (status or "") == "cancelled",
            "planetarium": planetarium,
            "show": show,
            "presenter": presenter,
            "currency": planetarium.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "selling_fast", "sold_out", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "School group attending", "Includes live sky tour", "Laser show session", "Subtitles available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Planetarium Visitor")
    def generate_planetarium_visitor(self, name=None, city=None, visitor_type=None, status=None, overrides=None):
        """Generates a planetarium visitor profile with interests and membership.
        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``visitor_type`` (default ``None``): Optional visitor type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_code``, ``name``, ``email``, ``phone``, ``city``, ``visitor_type``, ``age_group``, ``interests``, ``visits_count``, ``loyalty_points``, ``newsletter``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Planetarium Visitor |
        """
        city = city or random.choice(self.CITIES)
        name = name or self._person()
        record = {
            "visitor_id": f"plv_{secrets.token_hex(4)}",
            "visitor_code": f"VIS-{random.randint(100000, 999999)}",
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@visitor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "city": city,
            "visitor_type": visitor_type or random.choice(["Individual", "Family", "Student", "School Group", "Tourist", "VIP", "Member"]),
            "age_group": random.choice(["Child", "Teen", "Adult", "Senior"]),
            "interests": random.sample(["Planets", "Stars", "Space Exploration", "Astronomy", "Telescopes", "Cosmology"], k=random.randint(1, 4)),
            "visits_count": random.randint(0, 40),
            "loyalty_points": random.randint(0, 1500),
            "newsletter": random.choice([True, True, False]),
            "status": status or random.choice(["active", "active", "active", "inactive"]),
            "notes": random.choice(["", "Interested in telescope nights", "School trip organizer", "Birthday visit"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Planetarium Ticket")
    def generate_planetarium_ticket(self, session=None, show=None, visitor=None, ticket_type=None, quantity=None, status=None, overrides=None):
        """Generates a planetarium ticket order with quantity, fees, VAT and total.
        Arguments:
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.
        - ``show`` (default ``None``): Optional show value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``session_id``, ``session_date``, ``show_time``, ``show_title``, ``planetarium_name``, ``visitor_id``, ``visitor_name``, ``ticket_type``, ``quantity``, ``unit_price``, ``subtotal``, ``booking_fee``, ``vat_amount``, ``total``, ``currency``, ``seat_section``, ``seats``, ``qr_code``, ``session``, ``show``, ``visitor``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Planetarium Ticket |
        """
        planetarium = self.generate_planetarium()
        show = show or self.generate_planetarium_show(planetarium=planetarium)
        session = session or self.generate_planetarium_dome_session(planetarium=planetarium, show=show)
        visitor = visitor or self.generate_planetarium_visitor()
        ticket_type = ticket_type or random.choice(["Adult", "Child", "Student", "Senior", "Family", "VIP", "School Group"])
        qty = int(quantity) if quantity is not None else random.randint(1, 6)
        price_map = {
            "Adult": float(session.get("ticket_price", 55.0)),
            "Child": float(session.get("child_price", 36.0)),
            "Student": round(float(session.get("ticket_price", 55.0)) * 0.75, 2),
            "Senior": round(float(session.get("ticket_price", 55.0)) * 0.7, 2),
            "Family": round(float(session.get("ticket_price", 55.0)) * 2.8, 2),
            "VIP": round(float(session.get("ticket_price", 55.0)) * 1.9, 2),
            "School Group": round(float(session.get("ticket_price", 55.0)) * 0.55, 2),
        }
        unit_price = price_map.get(ticket_type, float(session.get("ticket_price", 55.0)))
        subtotal = round(unit_price * qty, 2)
        booking_fee = round(subtotal * 0.02, 2)
        vat = round((subtotal + booking_fee) * 0.15, 2)
        record = {
            "ticket_id": f"plt_{secrets.token_hex(4)}",
            "ticket_number": f"TKT-{random.randint(10000000, 99999999)}",
            "session_id": session.get("session_id"),
            "session_date": session.get("session_date"),
            "show_time": session.get("show_time"),
            "show_title": session.get("show_title") or show.get("title"),
            "planetarium_name": session.get("planetarium_name"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "ticket_type": ticket_type,
            "quantity": qty,
            "unit_price": unit_price,
            "subtotal": subtotal,
            "booking_fee": booking_fee,
            "vat_amount": vat,
            "total": round(subtotal + booking_fee + vat, 2),
            "currency": session.get("currency", "SAR"),
            "seat_section": random.choice(self.SECTIONS),
            "seats": [f"{random.choice('ABCDEFGH')}{random.randint(1, 20)}" for _ in range(min(qty, 10))],
            "qr_code": f"PLN-{secrets.token_hex(6).upper()}",
            "session": session,
            "show": show,
            "visitor": visitor,
            "status": status or random.choice(["confirmed", "confirmed", "pending", "used", "cancelled", "refunded"]),
            "notes": random.choice(["", "Arrive 15 minutes early", "Includes 3D glasses", "Non-refundable", "Wheelchair seating requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Planetarium School Booking")
    def generate_planetarium_school_booking(self, planetarium=None, show=None, school_name=None, students=None, teachers=None, start_date=None, status=None, overrides=None):
        """Generates a school group booking with students, teachers, price and schedule.
        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``show`` (default ``None``): Optional show value; the default or a generated value is used when omitted.
        - ``school_name`` (default ``None``): Optional school name override; a realistic value is chosen when omitted.
        - ``students`` (default ``None``): Optional students value; the default or a generated value is used when omitted.
        - ``teachers`` (default ``None``): Optional teachers value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``school_booking_id``, ``booking_reference``, ``planetarium_id``, ``planetarium_name``, ``show_id``, ``show_title``, ``school_name``, ``contact_name``, ``contact_phone``, ``students_count``, ``teachers_count``, ``total_attendees``, ``date``, ``start_time``, ``dome``, ``student_price``, ``teacher_price``, ``subtotal``, ``vat_amount``, ``total``, ``currency``, ``worksheet_included``, ``planetarium``, ``show``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Planetarium School Booking |
        """
        planetarium = planetarium or self.generate_planetarium()
        show = show or self.generate_planetarium_show(planetarium=planetarium)
        school = school_name or f"{random.choice(['Al Noor', 'Al Faisal', 'King Saud', 'Al Manar', 'Ibn Sina', 'Al Rawda'])} School"
        student_count = int(students) if students is not None else random.randint(15, 120)
        teacher_count = int(teachers) if teachers is not None else max(1, student_count // 15)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        unit_price = float(planetarium.get("school_group_price", 30.0))
        subtotal = round(unit_price * student_count, 2)
        vat = round(subtotal * 0.15, 2)
        record = {
            "school_booking_id": f"plb_{secrets.token_hex(4)}",
            "booking_reference": f"SCH-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "planetarium_id": planetarium.get("planetarium_id"),
            "planetarium_name": planetarium.get("name"),
            "show_id": show.get("show_id"),
            "show_title": show.get("title"),
            "school_name": school,
            "contact_name": self._person(),
            "contact_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "students_count": student_count,
            "teachers_count": teacher_count,
            "total_attendees": student_count + teacher_count,
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "09:30", "10:00", "10:30", "11:00", "12:00"]),
            "dome": random.choice(self.DOMES),
            "student_price": unit_price,
            "teacher_price": 0.0,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "currency": planetarium.get("currency", "SAR"),
            "worksheet_included": random.choice([True, True, False]),
            "planetarium": planetarium,
            "show": show,
            "status": status or random.choice(["requested", "confirmed", "confirmed", "completed", "cancelled", "rescheduled"]),
            "notes": random.choice(["", "Bus parking required", "Lunch area requested", "Arabic presentation preferred"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Telescope Viewing Event")
    def generate_telescope_viewing_event(self, planetarium=None, target=None, start_date=None, weather=None, status=None, overrides=None):
        """Generates an outdoor telescope viewing event with target, weather and capacity.
        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``target`` (default ``None``): Optional target value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weather`` (default ``None``): Optional weather value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``viewing_event_id``, ``event_code``, ``planetarium_id``, ``title``, ``target``, ``date``, ``start_time``, ``duration_hours``, ``telescope_types``, ``capacity``, ``registered_count``, ``price``, ``member_price``, ``weather``, ``weather_go``, ``light_pollution``, ``planetarium``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Telescope Viewing Event |
        """
        planetarium = planetarium or self.generate_planetarium()
        target = target or random.choice(self.TELESCOPE_TARGETS)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        weather = weather or random.choice(["Clear", "Clear", "Partly cloudy", "Cloudy", "Dusty"])
        cap = random.randint(20, 120)
        weather_ok = weather in ("Clear", "Partly cloudy")
        record = {
            "viewing_event_id": f"plv_{secrets.token_hex(4)}",
            "event_code": f"TEL-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "planetarium_id": planetarium.get("planetarium_id"),
            "title": f"{target} Telescope Viewing Night",
            "target": target,
            "date": day.isoformat(),
            "start_time": random.choice(["18:30", "19:00", "19:30", "20:00", "21:00"]),
            "duration_hours": random.choice([1.5, 2, 2.5, 3]),
            "telescope_types": random.sample(["8-inch Dobsonian", "11-inch SCT", "Refractor 120mm", "Smart Telescope", "Solar Telescope"], k=random.randint(1, 3)),
            "capacity": cap,
            "registered_count": random.randint(0, cap),
            "price": round(random.uniform(20, 80), 2),
            "member_price": round(random.uniform(10, 40), 2),
            "weather": weather,
            "weather_go": weather_ok,
            "light_pollution": random.choice(["Low", "Low", "Moderate", "High"]),
            "planetarium": planetarium,
            "currency": planetarium.get("currency", "SAR"),
            "status": status or ("scheduled" if weather_ok else "weather_hold") if status is None else status,
            "notes": random.choice(["", "Bring a jacket", "Cloud backup date available", "Children welcome", "Hot drinks served"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Planetarium Membership")
    def generate_planetarium_membership(self, planetarium=None, visitor=None, tier=None, months=None, status=None, overrides=None):
        """Generates a planetarium membership with tier benefits and validity dates.
        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``planetarium_id``, ``planetarium_name``, ``visitor_id``, ``visitor_name``, ``tier``, ``months``, ``monthly_fee``, ``total_fee``, ``discount_percent``, ``free_tickets_monthly``, ``telescope_nights_included``, ``start_date``, ``end_date``, ``auto_renew``, ``currency``, ``planetarium``, ``visitor``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Planetarium Membership |
        """
        planetarium = planetarium or self.generate_planetarium()
        visitor = visitor or self.generate_planetarium_visitor(city=planetarium.get("city"))
        tier = tier or random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        if tier not in self.MEMBERSHIP_TIERS:
            tier = random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12])
        monthly = self.MEMBERSHIP_TIERS[tier]
        start = self._now().date()
        record = {
            "membership_id": f"plm_{secrets.token_hex(4)}",
            "membership_number": f"PLM-{random.randint(100000, 999999)}",
            "planetarium_id": planetarium.get("planetarium_id"),
            "planetarium_name": planetarium.get("name"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "tier": tier,
            "months": duration,
            "monthly_fee": monthly,
            "total_fee": round(monthly * duration, 2),
            "discount_percent": {"Explorer": 10, "Stargazer": 15, "Cosmos": 20, "Patron": 30}.get(tier, 10),
            "free_tickets_monthly": {"Explorer": 1, "Stargazer": 2, "Cosmos": 4, "Patron": 8}.get(tier, 1),
            "telescope_nights_included": tier in ("Cosmos", "Patron"),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration * 30)).isoformat(),
            "auto_renew": random.choice([True, True, False]),
            "currency": planetarium.get("currency", "SAR"),
            "planetarium": planetarium,
            "visitor": visitor,
            "status": status or random.choice(["active", "active", "active", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Includes gift shop discount", "Priority event booking", "Complimentary annual show"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Planetarium Invoice")
    def generate_planetarium_invoice(self, planetarium=None, ticket=None, school_booking=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled planetarium invoice from tickets, bookings and memberships.
        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``ticket`` (default ``None``): Optional ticket value; the default or a generated value is used when omitted.
        - ``school_booking`` (default ``None``): Optional school booking value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``planetarium_id``, ``planetarium_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``planetarium``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Planetarium Invoice |
        """
        planetarium = planetarium or self.generate_planetarium()
        items = []
        if ticket:
            items.append({"description": f"{ticket.get('ticket_type', 'Ticket')} x {ticket.get('quantity', 1)} - {ticket.get('show_title', '')}", "quantity": 1, "unit_price": float(ticket.get("subtotal", 0.0))})
        if school_booking:
            items.append({"description": f"School booking: {school_booking.get('school_name', '')}", "quantity": 1, "unit_price": float(school_booking.get("subtotal", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("total_fee", 0.0))})
        if not items:
            items.append({"description": "Planetarium general admission", "quantity": 1, "unit_price": float(planetarium.get("ticket_price", 55.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"pli_{secrets.token_hex(4)}",
            "invoice_number": f"INV-PLN-{random.randint(100000, 999999)}",
            "planetarium_id": planetarium.get("planetarium_id"),
            "planetarium_name": planetarium.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": planetarium.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "planetarium": planetarium,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "School group booking", "Includes VAT", "Discount applied"]),
        }
        return self._merge_overrides(record, overrides)
