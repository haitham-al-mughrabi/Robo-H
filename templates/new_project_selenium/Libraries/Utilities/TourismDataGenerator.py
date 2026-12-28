import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TourismDataGenerator:
    """
    Robot Framework library for tourism/travel test data: attractions, tour
    packages, tour bookings, visitor tickets, guides and reviews.

    Examples:
    | ${attraction}= | Generate Attraction |
    | ${booking}= | Generate Tour Booking | package=${package} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CITIES = ["Riyadh", "Jeddah", "AlUla", "Mecca", "Medina", "Abha", "Tabuk", "Dammam"]
    ATTRACTION_TYPES = ["Historical", "Museum", "Nature", "Adventure", "Theme Park", "Beach", "Cultural", "Religious"]
    ATTRACTION_NAMES = {
        "AlUla": ["Hegra", "Elephant Rock", "AlUla Old Town", "Maraya"],
        "Riyadh": ["Kingdom Centre", "Diriyah", "National Museum", "Boulevard Riyadh City"],
        "Jeddah": ["Al-Balad", "Jeddah Corniche", "King Fahd Fountain"],
        "Abha": ["Green Mountain", "Al Soudah", "Rijal Almaa"],
        "Mecca": ["Masjid Al-Haram", "Jabal Al-Nour"],
        "Medina": ["Al-Masjid An-Nabawi", "Quba Mosque"],
        "Tabuk": ["Jabal Hail", "Wadi Disah"],
        "Dammam": ["King Abdullah Park", "Ithra"],
    }
    PACKAGE_TYPES = ["Day Tour", "Half Day", "Multi-Day", "Private Tour", "Group Tour", "Adventure"]
    TRANSPORTS = ["Bus", "Private Car", "Van", "Walking", "Boat", "Train"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "completed", "cancelled"]
    LANGUAGES = ["Arabic", "English", "French", "Spanish", "Chinese"]
    REVIEW_RATINGS = [1, 2, 3, 4, 4, 5, 5, 5]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Tourism Cities")
    def get_tourism_cities(self):
        """Returns supported tourism cities.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Tourism Cities |
        """
        return list(self.CITIES)

    @keyword("Get Attraction Types")
    def get_attraction_types(self):
        """Returns supported attraction types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Attraction Types |
        """
        return list(self.ATTRACTION_TYPES)

    @keyword("Generate Attraction")
    def generate_attraction(self, city=None, attraction_type=None, name=None):
        """Generates a tourist attraction profile.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``attraction_type`` (default ``None``): Optional attraction type override; a realistic value is chosen when omitted.
        - ``name`` (default ``None``): Optional display name override.

        Returns:
        Dictionary with keys: ``attraction_id``, ``name``, ``city``, ``type``, ``description``, ``opening_hours``, ``entry_fee``, ``currency``, ``rating``, ``family_friendly``, ``guided_tours``.

        Example:
        | ${result}= | Generate Attraction |
        """
        city = city or random.choice(self.CITIES)
        attraction_type = attraction_type or random.choice(self.ATTRACTION_TYPES)
        names = self.ATTRACTION_NAMES.get(city, [f"{city} Landmark"])
        return {
            "attraction_id": f"att_{secrets.token_hex(4)}",
            "name": name or random.choice(names),
            "city": city,
            "type": attraction_type,
            "description": f"Popular {attraction_type.lower()} attraction in {city}.",
            "opening_hours": random.choice(["08:00-18:00", "09:00-21:00", "24 hours", "10:00-23:00"]),
            "entry_fee": round(random.choice([0, 20, 50, 75, 100, 150, 250]), 2),
            "currency": "SAR",
            "rating": round(random.uniform(3.5, 5.0), 1),
            "family_friendly": random.choice([True, True, False]),
            "guided_tours": random.choice([True, False]),
        }

    @keyword("Generate Tour Package")
    def generate_tour_package(
        self,
        city=None,
        package_type=None,
        attractions=None,
        price=None,
    ):
        """Generates a tour package with duration, inclusions and price.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``package_type`` (default ``None``): Optional package type override; a realistic value is chosen when omitted.
        - ``attractions`` (default ``None``): Optional attractions value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).

        Returns:
        Dictionary with keys: ``package_id``, ``name``, ``city``, ``package_type``, ``duration_hours``, ``attractions``, ``price``, ``currency``, ``transport``, ``languages``, ``max_group_size``, ``includes_meal``, ``includes_hotel``, ``status``.

        Example:
        | ${result}= | Generate Tour Package |
        """
        city = city or random.choice(self.CITIES)
        package_type = package_type or random.choice(self.PACKAGE_TYPES)
        if attractions is None:
            attractions = [self.generate_attraction(city=city) for _ in range(random.randint(1, 3))]
        duration = random.choice([4, 6, 8, 24, 48, 72])
        return {
            "package_id": f"pkg_{secrets.token_hex(4)}",
            "name": f"{city} {package_type} - {random.choice(['Highlights', 'Discovery', 'Explorer', 'Heritage'])}",
            "city": city,
            "package_type": package_type,
            "duration_hours": duration,
            "attractions": [item.get("name") for item in attractions],
            "price": round(float(price), 2) if price is not None else round(random.uniform(150, 4500), 2),
            "currency": "SAR",
            "transport": random.choice(self.TRANSPORTS),
            "languages": random.sample(self.LANGUAGES, k=random.randint(1, 3)),
            "max_group_size": random.choice([1, 6, 12, 20, 40]),
            "includes_meal": random.choice([True, False]),
            "includes_hotel": duration >= 24 and random.choice([True, False]),
            "status": random.choice(["active", "active", "draft", "sold_out"]),
        }

    @keyword("Generate Tour Guide")
    def generate_tour_guide(self, city=None, languages=None):
        """Generates a tour guide profile.

        Arguments:
        - ``city`` (default ``None``): Optional city name override.
        - ``languages`` (default ``None``): Optional languages value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``guide_id``, ``name``, ``city``, ``languages``, ``specialties``, ``rating``, ``experience_years``, ``license_number``, ``available``, ``price_per_day``, ``currency``.

        Example:
        | ${result}= | Generate Tour Guide |
        """
        city = city or random.choice(self.CITIES)
        return {
            "guide_id": f"gd_{secrets.token_hex(4)}",
            "name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}",
            "city": city,
            "languages": languages or random.sample(self.LANGUAGES, k=random.randint(1, 3)),
            "specialties": random.sample(self.ATTRACTION_TYPES, k=random.randint(1, 3)),
            "rating": round(random.uniform(3.8, 5.0), 1),
            "experience_years": random.randint(1, 20),
            "license_number": f"TG-{random.randint(10000, 99999)}",
            "available": random.choice([True, True, False]),
            "price_per_day": round(random.uniform(250, 2500), 2),
            "currency": "SAR",
        }

    @keyword("Generate Tour Booking")
    def generate_tour_booking(
        self,
        package=None,
        guide=None,
        travelers=None,
        status=None,
    ):
        """Generates a tour booking with consistent traveler pricing.

        Arguments:
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``guide`` (default ``None``): Optional guide value; the default or a generated value is used when omitted.
        - ``travelers`` (default ``None``): Optional travelers value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``package_id``, ``package_name``, ``city``, ``guide_id``, ``traveler_name``, ``travelers``, ``tour_date``, ``unit_price``, ``subtotal``, ``vat_amount``, ``total``, ``currency``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Tour Booking |
        """
        package = package or self.generate_tour_package()
        guide = guide or self.generate_tour_guide(city=package.get("city"))
        travelers = int(travelers) if travelers is not None else random.randint(1, 8)
        unit_price = float(package.get("price", 500.0))
        subtotal = round(unit_price * travelers, 2)
        vat = round(subtotal * 0.15, 2)
        start = date.today() + timedelta(days=random.randint(1, 60))
        return {
            "booking_id": f"tbk_{secrets.token_hex(5)}",
            "booking_reference": f"TRV-{secrets.token_hex(4).upper()}",
            "package_id": package.get("package_id"),
            "package_name": package.get("name"),
            "city": package.get("city"),
            "guide_id": guide.get("guide_id"),
            "traveler_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura'])} {random.choice(['Al-Harbi', 'Al-Qahtani'])}",
            "travelers": travelers,
            "tour_date": start.isoformat(),
            "unit_price": unit_price,
            "subtotal": subtotal,
            "vat_amount": vat,
            "total": round(subtotal + vat, 2),
            "currency": package.get("currency", "SAR"),
            "status": status or random.choice(self.BOOKING_STATUSES),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Visitor Ticket")
    def generate_visitor_ticket(self, attraction=None, quantity=None):
        """Generates an attraction entry ticket.

        Arguments:
        - ``attraction`` (default ``None``): Optional attraction value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``attraction_id``, ``attraction_name``, ``visit_date``, ``quantity``, ``unit_price``, ``total``, ``currency``, ``channel``, ``status``.

        Example:
        | ${result}= | Generate Visitor Ticket |
        """
        attraction = attraction or self.generate_attraction()
        quantity = int(quantity) if quantity is not None else random.randint(1, 10)
        unit_price = float(attraction.get("entry_fee", 50.0))
        return {
            "ticket_id": f"tkt_{secrets.token_hex(5)}",
            "ticket_number": f"TKT-{random.randint(10000000, 99999999)}",
            "attraction_id": attraction.get("attraction_id"),
            "attraction_name": attraction.get("name"),
            "visit_date": (date.today() + timedelta(days=random.randint(0, 30))).isoformat(),
            "quantity": quantity,
            "unit_price": unit_price,
            "total": round(unit_price * quantity, 2),
            "currency": attraction.get("currency", "SAR"),
            "channel": random.choice(["web", "app", "onsite", "agent"]),
            "status": random.choice(["valid", "valid", "used", "cancelled", "expired"]),
        }

    @keyword("Generate Tour Review")
    def generate_tour_review(self, package=None, rating=None):
        """Generates a tourist review for a tour package.

        Arguments:
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``rating`` (default ``None``): Optional review/test rating override.

        Returns:
        Dictionary with keys: ``review_id``, ``package_id``, ``package_name``, ``reviewer_name``, ``rating``, ``title``, ``comment``, ``recommended``, ``created_at``.

        Example:
        | ${result}= | Generate Tour Review |
        """
        package = package or self.generate_tour_package()
        rating = int(rating) if rating is not None else random.choice(self.REVIEW_RATINGS)
        return {
            "review_id": f"rev_{secrets.token_hex(5)}",
            "package_id": package.get("package_id"),
            "package_name": package.get("name"),
            "reviewer_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'James', 'Emily'])} {random.choice(['A.', 'M.', 'S.', 'K.'])}",
            "rating": max(1, min(5, rating)),
            "title": random.choice(["Amazing experience", "Great guide", "Beautiful place", "Could be better", "Highly recommended"]),
            "comment": random.choice(["The tour was well organized.", "Guide was knowledgeable and friendly.", "Loved the scenery.", "Transport was late.", "Great value for money."]),
            "recommended": rating >= 4,
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 90))),
        }
