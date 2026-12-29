import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MovieTheaterDataGenerator:
    """
    Robot Framework library for cinema/movie-theater test data: cinemas, screens,
    movies, showtimes, tickets, concessions, bookings and reviews.

    Examples:
    | ${cinema}= | Generate Cinema | city="Riyadh" |
    | ${movie}= | Generate Movie | genre="Action" |
    | ${showtime}= | Generate Showtime | movie=${movie} | screen=${screen} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GENRES = ["Action", "Comedy", "Drama", "Horror", "Sci-Fi", "Animation", "Romance", "Thriller", "Documentary", "Family", "Adventure", "Mystery", "Crime", "Fantasy"]
    RATINGS = ["G", "PG", "PG-12", "PG-15", "R", "NC-17", "Unrated", "Family"]
    LANGUAGES = ["Arabic", "English", "Arabic/English", "Hindi", "French", "Turkish", "Korean", "Japanese", "Spanish", "Urdu"]
    FORMATS = ["2D", "3D", "IMAX", "4DX", "ScreenX", "Dolby Atmos", "VIP", "Open Air", "D-BOX"]
    SCREEN_TYPES = ["Standard", "IMAX", "VIP", "4DX", "Dolby Atmos", "Open Air", "Kids Screen", "Private Screening"]
    SEAT_TYPES = ["Standard", "Premium", "VIP Recliner", "Couple Seat", "Accessible", "Front Row", "Balcony"]
    CINEMA_BRANDS = ["VOX Cinemas", "AMC", "Cinepolis", "Muvi Cinemas", "Empire Cinemas", "Reel Cinemas", "Grand Cinemas", "Local Cinema"]
    CONCESSIONS = [("Popcorn Medium", 25), ("Popcorn Large", 35), ("Caramel Popcorn", 40), ("Soda Medium", 18), ("Soda Large", 24), ("Nachos", 30), ("Hot Dog", 28), ("Chocolate Bar", 12), ("Coffee", 20), ("Water", 8), ("Kids Combo", 35), ("Combo Popcorn+Soda", 45), ("Ice Cream", 18), ("Pretzel", 22)]
    TICKET_STATUSES = ["reserved", "paid", "confirmed", "checked_in", "used", "cancelled", "refunded", "no_show"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "paid", "checked_in", "completed", "completed", "cancelled", "refunded"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "Abha", "Tabuk"]
    CINEMA_NAMES = ["Riyadh Park Cinema", "Al Nakheel Mall Cinema", "Jeddah Red Sea Mall", "Dammam Mall Cinema", "Khobar Corniche Cinemas", "AlUla Open Air", "Boulevard City Cinema", "Airport Cinema"]
    MOVIE_TITLES = [
        "The Last Horizon", "Desert Storm", "Silent Witness", "Love in Riyadh", "The Golden Key", "Midnight Train",
        "Future City", "The Hidden Path", "A Tale of Two Cities", "Sudden Impact", "The Little Hero", "Beyond the Sea",
        "Shadows of the Past", "Rising Sun", "The Final Mission", "Laugh Out Loud", "Echoes of Time", "Ocean's Secret",
    ]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(MovieTheaterDataGenerator.FIRST_NAMES)} {random.choice(MovieTheaterDataGenerator.LAST_NAMES)}"

    @keyword("Get Movie Genres")
    def get_movie_genres(self):
        """Returns supported movie genres.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Movie Genres |
        """
        return list(self.GENRES)

    @keyword("Get Cinema Formats")
    def get_cinema_formats(self):
        """Returns supported cinema screening formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Cinema Formats |
        """
        return list(self.FORMATS)

    @keyword("Generate Cinema")
    def generate_cinema(self, name=None, brand=None, city=None, screens_count=None, status=None):
        """Generates a cinema with location, screens, seats, facilities, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``brand`` (default ``None``): Optional brand override.
        - ``city`` (default ``None``): Optional city name override.
        - ``screens_count`` (default ``None``): Optional number of cinema screens.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``cinema_id``, ``cinema_code``, ``name``, ``brand``, ``city``, ``district``, ``address``, ``phone``, ``screens_count``, ``total_seats``, ``screen_types``, ``formats``, ``imax_screens``, ``vip_screens``, ``dolby_screens``, ``parking_spaces``, ``wheelchair_accessible``, ``prayer_room``, ``restaurant``, ``cafe``, ``kids_play_area``, ``arcade``, ``online_booking``, ``loyalty_program``, ``ticket_price_standard``, ``ticket_price_premium``, ``ticket_price_imax``, ``ticket_price_vip``, ``currency``, ``opening_time``, ``closing_time``, ``seat_selection_available``, ``food_delivery_to_seat``, ``3d_glasses_rental``, ``rating``, ``reviews_count``, ``status``.

        Example:
        | ${result}= | Generate Cinema |
        """
        brand = brand or random.choice(self.CINEMA_BRANDS)
        city = city or random.choice(self.CITIES)
        screens = int(screens_count) if screens_count is not None else random.randint(1, 18)
        total_seats = screens * random.randint(60, 350)
        return {
            "cinema_id": f"cin_{secrets.token_hex(4)}",
            "cinema_code": f"CIN-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name or f"{brand} {city} {random.choice(['Mall', 'Park', 'Corniche', 'Boulevard', 'Downtown'])}",
            "brand": brand,
            "city": city,
            "district": random.choice(["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Shati"]),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Corniche Road'])}, {city}",
            "phone": f"+9661{random.randint(10000000, 99999999)}",
            "screens_count": screens,
            "total_seats": total_seats,
            "screen_types": random.sample(self.SCREEN_TYPES, k=min(random.randint(1, 4), len(self.SCREEN_TYPES))),
            "formats": random.sample(self.FORMATS, k=random.randint(1, 5)),
            "imax_screens": random.randint(0, 1),
            "vip_screens": random.randint(0, 2),
            "dolby_screens": random.randint(0, 2),
            "parking_spaces": random.randint(50, 1500),
            "wheelchair_accessible": random.choice([True, True, True, False]),
            "prayer_room": random.choice([True, True, False]),
            "restaurant": random.choice([True, True, False]),
            "cafe": random.choice([True, True, False]),
            "kids_play_area": random.choice([True, False]),
            "arcade": random.choice([True, False]),
            "online_booking": True,
            "loyalty_program": random.choice([True, True, False]),
            "ticket_price_standard": round(random.uniform(35, 70), 2),
            "ticket_price_premium": round(random.uniform(65, 120), 2),
            "ticket_price_imax": round(random.uniform(80, 160), 2),
            "ticket_price_vip": round(random.uniform(120, 280), 2),
            "currency": "SAR",
            "opening_time": random.choice(["10:00", "11:00", "12:00"]),
            "closing_time": random.choice(["00:00", "01:00", "02:00", "03:00"]),
            "seat_selection_available": True,
            "food_delivery_to_seat": random.choice([True, False]),
            "3d_glasses_rental": random.choice([True, True, False]),
            "rating": round(random.uniform(3.8, 5.0), 1),
            "reviews_count": random.randint(20, 5000),
            "status": status or random.choice(["open", "open", "open", "renovation", "closed"]),
        }

    @keyword("Generate Screen")
    def generate_screen(self, cinema=None, screen_type=None, number=None, seats_count=None, status=None):
        """Generates a cinema screen with seats, sound, projection, layout and status.

        Arguments:
        - ``cinema`` (default ``None``): Optional cinema dictionary used to link fields.
        - ``screen_type`` (default ``None``): Optional screen type override.
        - ``number`` (default ``None``): Optional desk/screen number override.
        - ``seats_count`` (default ``None``): Optional number of seats/tickets.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``screen_id``, ``screen_code``, ``cinema_id``, ``cinema_name``, ``screen_number``, ``screen_type``, ``seats_count``, ``rows_count``, ``seats_per_row``, ``layout``, ``accessible_seats``, ``couple_seats``, ``recliner_seats``, ``screen_width_m``, ``screen_height_m``, ``projector``, ``projector_lumens``, ``resolution``, ``sound_system``, ``speakers_count``, ``screen_format``, ``3d_capable``, ``environmental_effects``, ``last_calibration_date``, ``next_maintenance_date``, ``status``.

        Example:
        | ${result}= | Generate Screen |
        """
        cinema = cinema or self.generate_cinema()
        screen_type = screen_type or random.choice(self.SCREEN_TYPES)
        if screen_type not in self.SCREEN_TYPES:
            screen_type = "Standard"
        number = str(number) if number is not None else str(random.randint(1, int(cinema.get("screens_count", 8))))
        seats = int(seats_count) if seats_count is not None else random.choice([60, 80, 100, 120, 150, 180, 220, 280, 350])
        rows = max(4, int(seats / random.uniform(10, 18)))
        return {
            "screen_id": f"scr_{secrets.token_hex(4)}",
            "screen_code": f"{cinema.get('cinema_code', 'CIN')}-S{number}",
            "cinema_id": cinema.get("cinema_id"),
            "cinema_name": cinema.get("name"),
            "screen_number": number,
            "screen_type": screen_type,
            "seats_count": seats,
            "rows_count": rows,
            "seats_per_row": int(seats / rows) + 1,
            "layout": random.choice(["Stadium", "Flat", "Curved", "Tiered"]),
            "accessible_seats": random.randint(1, 6),
            "couple_seats": random.randint(0, 20) if screen_type in ("Standard", "VIP") else 0,
            "recliner_seats": random.randint(0, seats) if screen_type == "VIP" else 0,
            "screen_width_m": round(random.uniform(8, 24), 1),
            "screen_height_m": round(random.uniform(4.5, 14), 1),
            "projector": random.choice(["Laser 4K", "Digital 2K", "IMAX Dual Laser", "Digital 4K", "LED Wall"]),
            "projector_lumens": random.choice([15000, 22000, 30000, 50000]),
            "resolution": random.choice(["2K", "4K", "4K HDR", "8K"]),
            "sound_system": random.choice(["Dolby 7.1", "Dolby Atmos", "DTS:X", "IMAX 12.1", "Auro 11.1", "Standard 5.1"]),
            "speakers_count": random.randint(12, 80),
            "screen_format": random.choice(["Flat 1.85:1", "Scope 2.39:1", "IMAX 1.90:1", "4:3"]),
            "3d_capable": screen_type in ("IMAX", "4DX", "Dolby Atmos") or random.choice([False, True]),
            "environmental_effects": random.choice([True, False]) if screen_type == "4DX" else False,
            "last_calibration_date": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "next_maintenance_date": (date.today() + timedelta(days=random.randint(1, 90))).isoformat(),
            "status": status or random.choice(["available", "available", "available", "in_use", "maintenance", "cleaning", "closed"]),
        }

    @keyword("Generate Movie")
    def generate_movie(self, title=None, genre=None, language=None, format=None, release_days_from_now=None, status=None):
        """Generates a movie with metadata, runtime, cast, ratings, formats and release status.

        Arguments:
        - ``title`` (default ``None``): Optional title shown for the attachment.
        - ``genre`` (default ``None``): Optional movie genre override.
        - ``language`` (default ``None``): Optional movie language override.
        - ``format`` (default ``None``): Optional screening format override.
        - ``release_days_from_now`` (default ``None``): Optional day offset from today for the release date.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``movie_id``, ``movie_code``, ``title``, ``original_title``, ``genre``, ``sub_genres``, ``language``, ``subtitles``, ``release_date``, ``release_year``, ``runtime_minutes``, ``format``, ``formats_available``, ``rating``, ``director``, ``writer``, ``producers``, ``cast``, ``studio``, ``country``, ``imdb_rating``, ``rotten_tomatoes_percent``, ``metacritic_score``, ``box_office_usd``, ``budget_usd``, ``trailer_url``, ``poster_url``, ``synopsis``, ``tagline``, ``imax_available``, ``dubbed_arabic``, ``is_new_release``, ``premiere_show``, ``status``.

        Example:
        | ${result}= | Generate Movie |
        """
        genre = genre or random.choice(self.GENRES)
        if genre not in self.GENRES:
            genre = random.choice(self.GENRES)
        title = title or random.choice(self.MOVIE_TITLES)
        runtime = random.randint(75, 180)
        release = date.today() + timedelta(days=int(release_days_from_now) if release_days_from_now is not None else random.choice([-60, -14, 0, 7, 14, 30, 60]))
        return {
            "movie_id": f"mov_{secrets.token_hex(4)}",
            "movie_code": f"MV-{random.randint(10000, 99999)}",
            "title": title,
            "original_title": random.choice([title, f"{title} - Original", f"{title} ({random.randint(1, 3)})"]),
            "genre": genre,
            "sub_genres": random.sample([g for g in self.GENRES if g != genre], k=min(len([g for g in self.GENRES if g != genre]), random.randint(0, 2))),
            "language": language or random.choice(self.LANGUAGES),
            "subtitles": random.sample(["Arabic", "English", "French", "Spanish", "Hindi"], k=random.randint(1, 2)),
            "release_date": release.isoformat(),
            "release_year": release.year,
            "runtime_minutes": runtime,
            "format": format or random.choice(self.FORMATS),
            "formats_available": random.sample(self.FORMATS, k=random.randint(1, 4)),
            "rating": random.choice(self.RATINGS),
            "director": self._person(),
            "writer": self._person(),
            "producers": [self._person() for _ in range(random.randint(1, 3))],
            "cast": [{"actor": self._person(), "role": random.choice(["Lead", "Supporting", "Villain", "Mentor", "Comic Relief"])} for _ in range(random.randint(3, 7))],
            "studio": random.choice(["Saudi Film Studio", "Red Sea Pictures", "MBC Studios", "Global Pictures", "Independent", "Imported"]),
            "country": random.choice(["Saudi Arabia", "Saudi Arabia", "UAE", "Egypt", "USA", "UK", "France", "India", "South Korea", "Japan"]),
            "imdb_rating": round(random.uniform(5.5, 9.2), 1),
            "rotten_tomatoes_percent": random.randint(30, 98),
            "metacritic_score": random.randint(40, 95),
            "box_office_usd": round(random.uniform(0, 1200000000), 2) if release <= date.today() else 0.0,
            "budget_usd": round(random.uniform(500000, 250000000), 2),
            "trailer_url": f"https://trailer.example.com/{secrets.token_hex(4)}",
            "poster_url": f"https://cdn.cinema.example.com/posters/{secrets.token_hex(4)}.jpg",
            "synopsis": f"In a {genre.lower()} adventure, a group of unlikely heroes faces an unexpected challenge that changes everything.",
            "tagline": random.choice(["The journey begins.", "Nothing is as it seems.", "One choice changes everything.", "The truth will surface.", "No turning back."]),
            "imax_available": random.choice([True, False]),
            "dubbed_arabic": random.choice([True, False]),
            "is_new_release": abs((date.today() - release).days) <= 14,
            "premiere_show": random.choice([True, False]),
            "status": status or ("now_showing" if release <= date.today() else random.choice(["coming_soon", "coming_soon", "announced", "delayed", "archived", "ended"])),
        }

    @keyword("Generate Showtime")
    def generate_showtime(self, cinema=None, screen=None, movie=None, days_from_now=None, time=None, status=None):
        """Generates a movie showtime with screen, date/time, format, pricing and seat availability.

        Arguments:
        - ``cinema`` (default ``None``): Optional cinema dictionary used to link fields.
        - ``screen`` (default ``None``): Optional screen dictionary used to link fields.
        - ``movie`` (default ``None``): Optional movie dictionary used to link fields.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``time`` (default ``None``): Optional time value used to override the generated default; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``showtime_id``, ``showtime_code``, ``cinema_id``, ``cinema_name``, ``city``, ``screen_id``, ``screen_number``, ``screen_type``, ``movie_id``, ``movie_title``, ``movie_genre``, ``movie_rating``, ``format``, ``language``, ``subtitles``, ``show_date``, ``day_of_week``, ``start_time``, ``start_at``, ``end_at``, ``runtime_minutes``, ``seats_total``, ``seats_sold``, ``seats_available``, ``occupancy_percent``, ``base_price``, ``premium_price``, ``vip_price``, ``currency``, ``is_prime_time``, ``is_late_show``, ``is_morning_show``, ``subtitled``, ``dubbed``, ``open_caption``, ``wheelchair_spaces_available``, ``status``.

        Example:
        | ${result}= | Generate Showtime |
        """
        cinema = cinema or self.generate_cinema()
        screen = screen or self.generate_screen(cinema)
        movie = movie or self.generate_movie()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 0, 1, 1, 2, 3, 5, 7]))
        slot = time or random.choice(["10:30", "11:45", "13:00", "14:15", "15:30", "17:00", "18:15", "19:30", "20:45", "22:00", "23:15"])
        hour, minute = [int(part) for part in slot.split(":")[:2]]
        runtime = int(movie.get("runtime_minutes", 120))
        seat_count = int(screen.get("seats_count", 120))
        sold = random.randint(0, seat_count) if day <= date.today() else random.randint(0, int(seat_count * 0.7))
        start_dt = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        screen_type = screen.get("screen_type", "Standard")
        base_price = {"IMAX": random.uniform(80, 150), "VIP": random.uniform(120, 260), "4DX": random.uniform(90, 160), "Dolby Atmos": random.uniform(70, 120)}.get(screen_type, random.uniform(35, 70))
        return {
            "showtime_id": f"shw_{secrets.token_hex(4)}",
            "showtime_code": f"SHW-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "cinema_id": cinema.get("cinema_id"),
            "cinema_name": cinema.get("name"),
            "city": cinema.get("city"),
            "screen_id": screen.get("screen_id"),
            "screen_number": screen.get("screen_number"),
            "screen_type": screen_type,
            "movie_id": movie.get("movie_id"),
            "movie_title": movie.get("title"),
            "movie_genre": movie.get("genre"),
            "movie_rating": movie.get("rating"),
            "format": random.choice(movie.get("formats_available", [movie.get("format", "2D")])),
            "language": movie.get("language", random.choice(self.LANGUAGES)),
            "subtitles": movie.get("subtitles", []),
            "show_date": day.isoformat(),
            "day_of_week": day.strftime("%A"),
            "start_time": f"{hour:02d}:{minute:02d}",
            "start_at": self._iso(start_dt),
            "end_at": self._iso(start_dt + timedelta(minutes=runtime + random.randint(10, 25))),
            "runtime_minutes": runtime,
            "seats_total": seat_count,
            "seats_sold": sold,
            "seats_available": seat_count - sold,
            "occupancy_percent": round(sold * 100.0 / max(1, seat_count), 1),
            "base_price": round(base_price, 2),
            "premium_price": round(base_price * random.uniform(1.2, 1.5), 2),
            "vip_price": round(base_price * random.uniform(2.0, 3.2), 2),
            "currency": "SAR",
            "is_prime_time": hour >= 18,
            "is_late_show": hour >= 22,
            "is_morning_show": hour < 12,
            "subtitled": bool(movie.get("subtitles")),
            "dubbed": movie.get("dubbed_arabic", False) and random.choice([False, True]),
            "open_caption": random.choice([False, False, True]),
            "wheelchair_spaces_available": random.randint(0, max(1, int(screen.get("accessible_seats", 2)))),
            "status": status or random.choice(["scheduled", "scheduled", "on_sale", "on_sale", "almost_full", "sold_out", "playing", "completed", "cancelled"]),
        }

    @keyword("Generate Movie Ticket")
    def generate_movie_ticket(self, showtime=None, booking=None, customer_name=None, seat_type=None, quantity=None, status=None):
        """Generates a movie ticket with seats, pricing, fees, VAT, QR and status.

        Arguments:
        - ``showtime`` (default ``None``): Optional showtime dictionary used to link ticket/booking fields.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``seat_type`` (default ``None``): Optional seat type override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_code``, ``booking_id``, ``booking_reference``, ``showtime_id``, ``cinema_name``, ``city``, ``screen_number``, ``movie_title``, ``format``, ``show_date``, ``start_time``, ``customer_name``, ``customer_phone``, ``seat_type``, ``row``, ``seats``, ``quantity``, ``unit_price``, ``subtotal``, ``booking_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``qr_code``, ``barcode``, ``seat_selection``, ``student_discount``, ``loyalty_points_earned``, ``is_online``, ``status``, ``purchased_at``, ``notes``.

        Example:
        | ${result}= | Generate Movie Ticket |
        """
        showtime = showtime or self.generate_showtime()
        customer_name = customer_name or self._person()
        seat_type = seat_type or random.choice(self.SEAT_TYPES)
        qty = int(quantity) if quantity is not None else random.randint(1, 4)
        base = float(showtime.get("base_price", 50))
        multiplier = {"Standard": 1.0, "Premium": 1.25, "VIP Recliner": 2.2, "Couple Seat": 2.0, "Accessible": 0.9, "Front Row": 0.85, "Balcony": 1.3}.get(seat_type, 1.0)
        unit_price = round(base * multiplier, 2)
        subtotal = round(unit_price * qty, 2)
        booking_fee = round(subtotal * random.choice([0.0, 0.03, 0.05]), 2)
        vat = round((subtotal + booking_fee) * 0.15, 2)
        row = random.choice(["A", "B", "C", "D", "E", "F", "G", "H", "J", "K", "L", "M", "N", "P"])
        seats = [f"{row}{random.randint(1, 30)}" for _ in range(qty)]
        return {
            "ticket_id": f"mtkt_{secrets.token_hex(5)}",
            "ticket_code": f"TKT-{random.randint(100000000, 999999999)}",
            "booking_id": (booking or {}).get("booking_id"),
            "booking_reference": (booking or {}).get("booking_reference"),
            "showtime_id": showtime.get("showtime_id"),
            "cinema_name": showtime.get("cinema_name"),
            "city": showtime.get("city"),
            "screen_number": showtime.get("screen_number"),
            "movie_title": showtime.get("movie_title"),
            "format": showtime.get("format"),
            "show_date": showtime.get("show_date"),
            "start_time": showtime.get("start_time"),
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "seat_type": seat_type,
            "row": row,
            "seats": seats,
            "quantity": qty,
            "unit_price": unit_price,
            "subtotal": subtotal,
            "booking_fee": booking_fee,
            "vat": vat,
            "total": round(subtotal + booking_fee + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Credit Card", "Cash", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "qr_code": f"MQR-{secrets.token_hex(6).upper()}",
            "barcode": f"{random.randint(1000000000000, 9999999999999)}",
            "seat_selection": True,
            "student_discount": random.choice([False, False, False, True]),
            "loyalty_points_earned": int(subtotal // 5),
            "is_online": random.choice([True, True, False]),
            "status": status or random.choice(self.TICKET_STATUSES),
            "purchased_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
            "notes": random.choice(["", "Wheelchair space requested", "Group booking", "Student ID to verify", "Late arrival expected"]),
        }

    @keyword("Generate Cinema Booking")
    def generate_cinema_booking(self, customer_name=None, showtime=None, seats_count=None, food_items_count=None, status=None):
        """Generates a cinema booking with tickets, concession items, fees, VAT and total.

        Arguments:
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``showtime`` (default ``None``): Optional showtime dictionary used to link ticket/booking fields.
        - ``seats_count`` (default ``None``): Optional number of seats/tickets.
        - ``food_items_count`` (default ``None``): Optional number of concession food items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``customer_name``, ``customer_phone``, ``customer_email``, ``showtime_id``, ``cinema_name``, ``city``, ``screen_number``, ``movie_title``, ``format``, ``show_date``, ``start_time``, ``seat_type``, ``seats_count``, ``seat_numbers``, ``tickets_total``, ``food_items``, ``food_items_count``, ``food_total``, ``subtotal``, ``booking_fee``, ``discount``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``promo_code``, ``loyalty_tier``, ``is_group``, ``contactless_entry``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Cinema Booking |
        """
        customer_name = customer_name or self._person()
        showtime = showtime or self.generate_showtime()
        seats = int(seats_count) if seats_count is not None else random.randint(1, 6)
        seat_type = random.choice(["Standard", "Standard", "Premium", "VIP Recliner", "Couple Seat"])
        base = float(showtime.get("base_price", 50))
        multiplier = {"Standard": 1.0, "Premium": 1.25, "VIP Recliner": 2.2, "Couple Seat": 2.0}.get(seat_type, 1.0)
        ticket_unit = round(base * multiplier, 2)
        tickets_total = round(ticket_unit * seats, 2)
        food_lines = []
        food_total = 0.0
        for _ in range(int(food_items_count) if food_items_count is not None else random.randint(0, 3)):
            item, price = random.choice(self.CONCESSIONS)
            qty = random.randint(1, 2)
            line = round(price * qty, 2)
            food_total += line
            food_lines.append({"item": item, "quantity": qty, "unit_price": float(price), "line_total": line})
        food_total = round(food_total, 2)
        subtotal = round(tickets_total + food_total, 2)
        booking_fee = round(tickets_total * random.choice([0.0, 0.03, 0.05]), 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        vat = round((subtotal - discount + booking_fee) * 0.15, 2)
        total = round(subtotal - discount + booking_fee + vat, 2)
        reference = f"CIN-{random.randint(1000000, 9999999)}"
        return {
            "booking_id": f"cbn_{secrets.token_hex(5)}",
            "booking_reference": reference,
            "customer_name": customer_name,
            "customer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "customer_email": f"movie_{secrets.token_hex(3)}@example.sa",
            "showtime_id": showtime.get("showtime_id"),
            "cinema_name": showtime.get("cinema_name"),
            "city": showtime.get("city"),
            "screen_number": showtime.get("screen_number"),
            "movie_title": showtime.get("movie_title"),
            "format": showtime.get("format"),
            "show_date": showtime.get("show_date"),
            "start_time": showtime.get("start_time"),
            "seat_type": seat_type,
            "seats_count": seats,
            "seat_numbers": [f"{random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'J', 'K'])}{random.randint(1, 25)}" for _ in range(seats)],
            "tickets_total": tickets_total,
            "food_items": food_lines,
            "food_items_count": len(food_lines),
            "food_total": food_total,
            "subtotal": subtotal,
            "booking_fee": booking_fee,
            "discount": discount,
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Credit Card", "Gift Card", "Loyalty Points"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "promo_code": random.choice([None, None, None, "MOVIE10", "FAMILY15", "TUESDAY20"]),
            "loyalty_tier": random.choice(["None", "Bronze", "Silver", "Gold", "VIP"]),
            "is_group": seats >= 6,
            "contactless_entry": random.choice([True, True, False]),
            "status": status or random.choice(self.BOOKING_STATUSES),
            "notes": random.choice(["", "Birthday celebration", "School group", "Wheelchair seat required", "Food delivered to seat"]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 100))),
        }

    @keyword("Generate Concession Order")
    def generate_concession_order(self, booking=None, customer_name=None, items_count=None, status=None):
        """Generates a cinema concessions order with items, VAT, pickup and status.

        Arguments:
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``booking_id``, ``booking_reference``, ``customer_name``, ``cinema_name``, ``counter``, ``items``, ``items_count``, ``subtotal``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``delivery_to_seat``, ``seat_number``, ``prepared_by``, ``status``, ``created_at``, ``notes``.

        Example:
        | ${result}= | Generate Concession Order |
        """
        booking = booking or self.generate_cinema_booking(food_items_count=0)
        count = int(items_count) if items_count is not None else random.randint(1, 5)
        lines = []
        subtotal = 0.0
        for _ in range(count):
            item, price = random.choice(self.CONCESSIONS)
            qty = random.randint(1, 3)
            line = round(price * qty, 2)
            subtotal += line
            lines.append({"item": item, "quantity": qty, "unit_price": float(price), "line_total": line})
        subtotal = round(subtotal, 2)
        vat = round(subtotal * 0.15, 2)
        return {
            "order_id": f"ccs_{secrets.token_hex(4)}",
            "order_number": f"CON-{random.randint(100000, 999999)}",
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "customer_name": customer_name or booking.get("customer_name"),
            "cinema_name": booking.get("cinema_name"),
            "counter": random.choice(["Counter 1", "Counter 2", "Counter 3", "VIP Lounge", "In-seat delivery"]),
            "items": lines,
            "items_count": len(lines),
            "subtotal": subtotal,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card", "Loyalty Points"]),
            "payment_status": random.choice(["paid", "paid", "pending"]),
            "delivery_to_seat": random.choice([True, False]),
            "seat_number": random.choice(booking.get("seat_numbers", [None])) if random.random() < 0.5 else None,
            "prepared_by": self._person(),
            "status": status or random.choice(["new", "preparing", "ready", "delivered", "delivered", "cancelled"]),
            "created_at": self._iso(self._now() - timedelta(minutes=random.randint(1, 60))),
            "notes": random.choice(["", "Extra butter", "No ice", "Large soda", "Kids combo toy"]),
        }

    @keyword("Generate Movie Review")
    def generate_movie_review(self, movie=None, customer_name=None, rating=None):
        """Generates a movie review with rating, comment, spoiler flag and recommendation.

        Arguments:
        - ``movie`` (default ``None``): Optional movie dictionary used to link fields.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``rating`` (default ``None``): Optional review/test rating override.

        Returns:
        Dictionary with keys: ``review_id``, ``movie_id``, ``movie_title``, ``genre``, ``customer_name``, ``rating``, ``story_rating``, ``acting_rating``, ``visuals_rating``, ``music_rating``, ``headline``, ``comment``, ``recommended``, ``would_watch_again``, ``contains_spoilers``, ``watched_format``, ``watched_cinema``, ``verified_ticket``, ``helpful_count``, ``created_at``, ``status``.

        Example:
        | ${result}= | Generate Movie Review |
        """
        movie = movie or self.generate_movie()
        rating = int(rating) if rating is not None else random.choice([1, 2, 3, 3, 4, 4, 5, 5])
        comments = {
            1: ["Boring plot and bad acting.", "Waste of time."],
            2: ["Good visuals but weak story.", "Too long and predictable."],
            3: ["Decent movie, worth one watch.", "Nice acting, average story."],
            4: ["Great movie with strong performances!", "Loved the cinematography and music.", "Fun for the whole family."],
            5: ["Masterpiece! Must watch in IMAX.", "Best movie of the year!", "Amazing story and unforgettable ending!"],
        }
        return {
            "review_id": f"mrv_{secrets.token_hex(4)}",
            "movie_id": movie.get("movie_id"),
            "movie_title": movie.get("title"),
            "genre": movie.get("genre"),
            "customer_name": customer_name or self._person(),
            "rating": rating,
            "story_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "acting_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "visuals_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "music_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "headline": random.choice(["Loved it", "Great watch", "Average movie", "Not recommended", "Must see", "Masterpiece"]),
            "comment": random.choice(comments.get(rating, comments[4])),
            "recommended": rating >= 4,
            "would_watch_again": rating >= 4,
            "contains_spoilers": random.choice([False, False, False, True]),
            "watched_format": random.choice(self.FORMATS),
            "watched_cinema": random.choice(self.CINEMA_NAMES),
            "verified_ticket": random.choice([True, True, False]),
            "helpful_count": random.randint(0, 400),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 60))),
            "status": random.choice(["published", "published", "pending_moderation", "hidden"]),
        }
