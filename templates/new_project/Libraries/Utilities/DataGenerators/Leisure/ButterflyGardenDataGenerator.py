import random
import secrets
from datetime import date, datetime, timedelta, timezone
from datetime import date as date_type
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ButterflyGardenDataGenerator:
    """
    Robot Framework library for butterfly-garden test data: gardens, butterfly
    species records, zones, visitors, tickets, guided tours, release events,
    school programs, memberships and invoices.

    Generators are dynamic and accept explicit optional arguments plus an
    ``overrides`` dictionary for customizing any returned field.

    Examples:
    | ${garden}= | Generate Butterfly Garden | city=Riyadh |
    | ${species}= | Generate Butterfly Species Record | count=120 |
    | ${ticket}= | Generate Butterfly Garden Ticket | quantity=2 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SPECIES = ["Monarch", "Blue Morpho", "Swallowtail", "Painted Lady", "Peacock", "Owl Butterfly", "Glasswing", "Common Blue", "Red Admiral", "Lime Butterfly", "Zebra Longwing", "Tiger Butterfly"]
    ZONE_TYPES = ["Tropical House", "Desert House", "Butterfly Flight House", "Caterpillar Lab", "Garden Cafe", "Gift Shop", "Education Room", "Native Garden", "Pond Area"]
    TOUR_TYPES = ["Guided Tour", "Butterfly Lifecycle Tour", "Photography Tour", "Kids Discovery Tour", "School Tour", "Sunset Tour", "Gardener Walk"]
    EVENT_TYPES = ["Butterfly Release", "Gardening Workshop", "Kids Craft", "Photography Day", "Pollinator Talk", "Nature Festival"]
    MEMBERSHIP_TIERS = {"Explorer": 120.0, "Family": 250.0, "Butterfly Friend": 450.0, "Patron": 900.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    GARDEN_NAMES = ["Wings of Nature", "Butterfly Oasis", "Flutter Garden", "Rainbow Wings", "Nature's Jewels", "Pollinator Park", "Butterfly Kingdom", "Garden of Wings"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ButterflyGardenDataGenerator.FIRST_NAMES)} {random.choice(ButterflyGardenDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Butterfly Species")
    def get_butterfly_species(self):
        """Returns supported butterfly species names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Butterfly Species |
        """
        return list(self.SPECIES)

    @keyword("Get Butterfly Garden Zones")
    def get_butterfly_garden_zones(self):
        """Returns supported butterfly garden zone types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Butterfly Garden Zones |
        """
        return list(self.ZONE_TYPES)

    @keyword("Get Butterfly Garden Tour Types")
    def get_butterfly_garden_tour_types(self):
        """Returns supported guided tour types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Butterfly Garden Tour Types |
        """
        return list(self.TOUR_TYPES)

    @keyword("Generate Butterfly Garden")
    def generate_butterfly_garden(self, name=None, city=None, status=None, overrides=None):
        """Generates a butterfly garden with zones, species, capacity, prices and amenities.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``garden_id``, ``garden_code``, ``name``, ``director_name``, ``entomologist_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``zones_count``, ``zone_types``, ``species_count``, ``featured_species``, ``butterflies_population``, ``area_sqm``, ``indoor_greenhouse``, ``outdoor_garden``, ``caterpillar_lab``, ``education_room``, ``cafe``, ``gift_shop``, ``wheelchair_accessible``, ``max_capacity``, ``adult_ticket_price``, ``child_ticket_price``, ``guided_tour_price``, ``membership_fee``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butterfly Garden |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.GARDEN_NAMES)} {city}"
        zones = random.randint(3, 9)
        record = {
            "garden_id": f"bfg_{secrets.token_hex(4)}",
            "garden_code": f"BFG-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "director_name": self._person(),
            "entomologist_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"wings_{secrets.token_hex(3)}@butterflygarden.example.sa",
            "website": f"https://www.butterfly_{secrets.token_hex(2)}.example.sa",
            "zones_count": zones,
            "zone_types": random.sample(self.ZONE_TYPES, k=min(zones, len(self.ZONE_TYPES))),
            "species_count": random.randint(8, 45),
            "featured_species": random.sample(self.SPECIES, k=random.randint(4, 8)),
            "butterflies_population": random.randint(200, 4000),
            "area_sqm": random.randint(500, 8000),
            "indoor_greenhouse": random.choice([True, True, False]),
            "outdoor_garden": random.choice([True, True, False]),
            "caterpillar_lab": random.choice([True, True, False]),
            "education_room": random.choice([True, True, False]),
            "cafe": random.choice([True, False]),
            "gift_shop": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "max_capacity": random.randint(80, 700),
            "adult_ticket_price": round(random.uniform(25, 80), 2),
            "child_ticket_price": round(random.uniform(15, 45), 2),
            "guided_tour_price": round(random.uniform(120, 300), 2),
            "membership_fee": self.MEMBERSHIP_TIERS["Family"],
            "opening_hours": random.choice(["09:00-18:00", "09:00-20:00", "08:30-17:30", "10:00-21:00"]),
            "staff_count": random.randint(5, 35),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 1800),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "seasonal", "closed"]),
            "notes": random.choice(["", "School tours daily", "Butterfly release weekends", "Photography permits available", "Caterpillar lab demonstrations"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butterfly Species Record")
    def generate_butterfly_species_record(self, garden=None, species=None, count=None, status=None, overrides=None):
        """Generates a species population record with wingspan, lifespan, host plants and status.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``species`` (default ``None``): Optional fish species override.
        - ``count`` (default ``None``): Number of items to generate or process.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``species_record_id``, ``species_code``, ``garden_id``, ``garden_name``, ``species``, ``scientific_family``, ``wingspan_mm``, ``lifespan_days``, ``population_count``, ``male_count``, ``female_count``, ``host_plants``, ``nectar_plants``, ``native_species``, ``migratory``, ``flight_season``, ``conservation_status``, ``zone``, ``last_counted_date``, ``garden``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butterfly Species Record |
        """
        garden = garden or self.generate_butterfly_garden()
        species = species or random.choice(self.SPECIES)
        population = int(count) if count is not None else random.randint(20, 600)
        male_count = random.randint(0, population)
        record = {
            "species_record_id": f"bfs_{secrets.token_hex(4)}",
            "species_code": f"SP-{species[:3].upper()}-{random.randint(100, 999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "species": species,
            "scientific_family": random.choice(["Nymphalidae", "Papilionidae", "Pieridae", "Lycaenidae", "Riodinidae", "Hesperiidae"]),
            "wingspan_mm": random.randint(35, 160),
            "lifespan_days": random.randint(7, 42),
            "population_count": population,
            "male_count": male_count,
            "female_count": population - male_count,
            "host_plants": random.sample(["Milkweed", "Passionflower", "Citrus", "Fennel", "Parsley", "Buddleja", "Lantana", "Hibiscus"], k=random.randint(1, 4)),
            "nectar_plants": random.sample(["Lantana", "Zinnia", "Marigold", "Lavender", "Salvia", "Cosmos"], k=random.randint(1, 4)),
            "native_species": random.choice([True, True, False]),
            "migratory": species in ("Monarch", "Painted Lady", "Red Admiral"),
            "flight_season": random.choice(["Spring", "Summer", "Autumn", "Year-round", "Spring-Autumn"]),
            "conservation_status": random.choice(["Least Concern", "Least Concern", "Near Threatened", "Vulnerable", "Protected"]),
            "zone": random.choice(garden.get("zone_types", self.ZONE_TYPES)),
            "last_counted_date": self._date_from_days(-random.randint(1, 30)).isoformat(),
            "garden": garden,
            "status": status or random.choice(["active", "active", "active", "breeding", "released", "quarantine", "low_population"]),
            "notes": random.choice(["", "Breeding program", "Popular with visitors", "New host plants added", "Population recovering"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butterfly Garden Zone")
    def generate_butterfly_garden_zone(self, garden=None, zone_type=None, capacity=None, status=None, overrides=None):
        """Generates a garden zone with area, climate settings, plant and species counts.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``zone_type`` (default ``None``): Optional zone type override; a realistic value is chosen when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``zone_id``, ``zone_code``, ``garden_id``, ``garden_name``, ``zone_name``, ``zone_type``, ``area_sqm``, ``capacity``, ``visitors_inside``, ``temperature_c``, ``humidity_percent``, ``lighting``, ``plants_count``, ``host_plants_count``, ``butterfly_species_count``, ``caterpillar_station``, ``feeding_station``, ``mist_system``, ``accessible``, ``last_inspection_date``, ``garden``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butterfly Garden Zone |
        """
        garden = garden or self.generate_butterfly_garden()
        zone_type = zone_type or random.choice(self.ZONE_TYPES)
        cap = int(capacity) if capacity is not None else random.randint(15, 180)
        record = {
            "zone_id": f"bfz_{secrets.token_hex(4)}",
            "zone_code": f"ZONE-{zone_type[:3].upper()}-{random.randint(10, 99)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "zone_name": f"{zone_type} {random.choice('ABCDEFGH')}",
            "zone_type": zone_type,
            "area_sqm": random.randint(50, 1200),
            "capacity": cap,
            "visitors_inside": random.randint(0, cap),
            "temperature_c": random.choice([22, 24, 26, 27, 28, 30]),
            "humidity_percent": random.randint(45, 85),
            "lighting": random.choice(["Natural", "Natural + UV", "LED grow", "Glass roof"]),
            "plants_count": random.randint(30, 800),
            "host_plants_count": random.randint(10, 200),
            "butterfly_species_count": random.randint(2, 25),
            "caterpillar_station": zone_type == "Caterpillar Lab" or random.choice([False, False, True]),
            "feeding_station": True,
            "mist_system": random.choice([True, True, False]),
            "accessible": random.choice([True, True, False]),
            "last_inspection_date": self._date_from_days(-random.randint(1, 60)).isoformat(),
            "garden": garden,
            "status": status or random.choice(["open", "open", "open", "busy", "cleaning", "maintenance", "closed"]),
            "notes": random.choice(["", "Climate controlled", "School groups enter here", "Butterfly release viewings", "Quiet zone"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butterfly Garden Visitor")
    def generate_butterfly_garden_visitor(self, garden=None, name=None, visitor_type=None, status=None, overrides=None):
        """Generates a visitor profile with type, interests, visits and contact details.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``visitor_type`` (default ``None``): Optional visitor type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_code``, ``garden_id``, ``garden_name``, ``name``, ``email``, ``phone``, ``visitor_type``, ``age_group``, ``interests``, ``visits_count``, ``loyalty_points``, ``newsletter``, ``garden``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butterfly Garden Visitor |
        """
        garden = garden or self.generate_butterfly_garden()
        name = name or self._person()
        record = {
            "visitor_id": f"bfv_{secrets.token_hex(4)}",
            "visitor_code": f"VIS-{random.randint(100000, 999999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@visitor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "visitor_type": visitor_type or random.choice(["Individual", "Family", "Student", "School Group", "Tourist", "Photographer", "VIP", "Member"]),
            "age_group": random.choice(["Child", "Teen", "Adult", "Senior"]),
            "interests": random.sample(["Butterflies", "Gardening", "Nature Photography", "Insects", "Kids Activities", "Pollinators"], k=random.randint(1, 4)),
            "visits_count": random.randint(0, 25),
            "loyalty_points": random.randint(0, 900),
            "newsletter": random.choice([True, True, False]),
            "garden": garden,
            "status": status or random.choice(["active", "active", "active", "inside", "checked_out", "inactive"]),
            "notes": random.choice(["", "Birthday visit", "Photography fan", "School group organizer", "Loves butterfly releases"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butterfly Garden Ticket")
    def generate_butterfly_garden_ticket(self, garden=None, visitor=None, ticket_type=None, quantity=None, date=None, status=None, overrides=None):
        """Generates a ticket order with quantity, pricing, booking fee, VAT and total.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``date`` (default ``None``): Optional date value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``garden_id``, ``garden_name``, ``visitor_id``, ``visitor_name``, ``ticket_type``, ``quantity``, ``visit_date``, ``time_slot``, ``unit_price``, ``subtotal``, ``booking_fee``, ``vat_amount``, ``total``, ``currency``, ``qr_code``, ``garden``, ``visitor``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butterfly Garden Ticket |
        """
        garden = garden or self.generate_butterfly_garden()
        visitor = visitor or self.generate_butterfly_garden_visitor(garden=garden)
        ticket_type = ticket_type or random.choice(["Adult", "Child", "Student", "Senior", "Family", "School Group", "VIP"])
        qty = int(quantity) if quantity is not None else random.randint(1, 6)
        day = date_type.fromisoformat(str(date)) if date else self._date_from_days(None)
        adult = float(garden.get("adult_ticket_price", 50.0))
        child = float(garden.get("child_ticket_price", 30.0))
        unit = {
            "Adult": adult, "Child": child, "Student": round(adult * 0.75, 2), "Senior": round(adult * 0.65, 2),
            "Family": round(adult * 2 + child * 2, 2), "School Group": round(child * 0.8, 2), "VIP": round(adult * 1.8, 2),
        }.get(ticket_type, adult)
        subtotal = round(unit * qty, 2)
        fee = round(subtotal * 0.02, 2)
        vat = round((subtotal + fee) * 0.15, 2)
        record = {
            "ticket_id": f"bft_{secrets.token_hex(4)}",
            "ticket_number": f"BFT-{random.randint(10000000, 99999999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "ticket_type": ticket_type,
            "quantity": qty,
            "visit_date": day.isoformat(),
            "time_slot": random.choice(["09:00-11:00", "11:00-13:00", "13:00-15:00", "15:00-17:00", "17:00-19:00"]),
            "unit_price": unit,
            "subtotal": subtotal,
            "booking_fee": fee,
            "vat_amount": vat,
            "total": round(subtotal + fee + vat, 2),
            "currency": garden.get("currency", "SAR"),
            "qr_code": f"BFG-{secrets.token_hex(6).upper()}",
            "garden": garden,
            "visitor": visitor,
            "status": status or random.choice(["confirmed", "confirmed", "pending", "used", "cancelled", "refunded"]),
            "notes": random.choice(["", "Arrive 10 minutes early", "Photography permitted", "Includes guided talk", "Non-refundable"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butterfly Guided Tour")
    def generate_butterfly_guided_tour(self, garden=None, guide=None, tour_type=None, start_date=None, start_time=None, capacity=None, status=None, overrides=None):
        """Generates a guided tour with guide, schedule, capacity, price and availability.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``guide`` (default ``None``): Optional guide value; the default or a generated value is used when omitted.
        - ``tour_type`` (default ``None``): Optional tour type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``tour_id``, ``tour_code``, ``garden_id``, ``garden_name``, ``tour_type``, ``guide_name``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``language``, ``capacity``, ``enrolled_count``, ``seats_available``, ``price``, ``includes_garden_entry``, ``zone_visited``, ``garden``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butterfly Guided Tour |
        """
        garden = garden or self.generate_butterfly_garden()
        tour_type = tour_type or random.choice(self.TOUR_TYPES)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        start_time = start_time or random.choice(["09:30", "11:00", "13:00", "15:00", "17:00"])
        hour, minute = (int(x) for x in str(start_time).split(":")[:2])
        starts = datetime(day.year, day.month, day.day, hour, minute, tzinfo=timezone.utc)
        cap = int(capacity) if capacity is not None else random.randint(8, 30)
        enrolled = random.randint(0, cap)
        price = float(garden.get("guided_tour_price", 150.0))
        record = {
            "tour_id": f"bfu_{secrets.token_hex(4)}",
            "tour_code": f"TOUR-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "tour_type": tour_type,
            "guide_name": guide or self._person(),
            "date": day.isoformat(),
            "start_time": start_time,
            "start_at": self._iso(starts),
            "end_at": self._iso(starts + timedelta(minutes=random.choice([45, 60, 75, 90]))),
            "duration_minutes": random.choice([45, 60, 75, 90]),
            "language": random.choice(["Arabic", "English", "Bilingual"]),
            "capacity": cap,
            "enrolled_count": enrolled,
            "seats_available": cap - enrolled,
            "price": price,
            "includes_garden_entry": random.choice([True, True, False]),
            "zone_visited": random.choice(garden.get("zone_types", self.ZONE_TYPES)),
            "garden": garden,
            "currency": garden.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "open", "full", "in_progress", "completed", "cancelled"]),
            "notes": random.choice(["", "Great for photographers", "Kids welcome", "Meet at entrance", "Wheelchair accessible route"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butterfly Release Event")
    def generate_butterfly_release_event(self, garden=None, species=None, butterflies_count=None, date=None, status=None, overrides=None):
        """Generates a butterfly release event with species, quantity, schedule and price.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``species`` (default ``None``): Optional fish species override.
        - ``butterflies_count`` (default ``None``): Optional number of butterflies items; randomized when omitted.
        - ``date`` (default ``None``): Optional date value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``release_event_id``, ``event_code``, ``garden_id``, ``garden_name``, ``title``, ``species``, ``butterflies_count``, ``date``, ``start_time``, ``duration_minutes``, ``location``, ``host_name``, ``ticket_price``, ``capacity``, ``registered_count``, ``permit_number``, ``weather_dependent``, ``garden``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butterfly Release Event |
        """
        garden = garden or self.generate_butterfly_garden()
        species = species or random.choice(self.SPECIES)
        count = int(butterflies_count) if butterflies_count is not None else random.randint(20, 300)
        day = date_type.fromisoformat(str(date)) if date else self._date_from_days(None)
        price = round(random.uniform(120, 400), 2)
        capacity = random.randint(30, 250)
        record = {
            "release_event_id": f"bfe_{secrets.token_hex(4)}",
            "event_code": f"REL-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "title": f"{species} Butterfly Release",
            "species": species,
            "butterflies_count": count,
            "date": day.isoformat(),
            "start_time": random.choice(["10:00", "11:00", "16:00", "17:00", "18:00"]),
            "duration_minutes": random.choice([30, 45, 60]),
            "location": random.choice(["Outdoor Garden", "Butterfly Flight House", "Event Lawn", "Pond Area"]),
            "host_name": self._person(),
            "ticket_price": price,
            "capacity": capacity,
            "registered_count": random.randint(0, capacity),
            "permit_number": f"ENV-{random.randint(100000, 999999)}",
            "weather_dependent": True,
            "garden": garden,
            "currency": garden.get("currency", "SAR"),
            "status": status or random.choice(["planned", "open", "open", "full", "completed", "cancelled", "weather_hold"]),
            "notes": random.choice(["", "Includes garden entry", "Butterfly care kit available", "Arrive 15 minutes early"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butterfly Garden School Program")
    def generate_butterfly_garden_school_program(self, garden=None, school_name=None, students=None, date=None, status=None, overrides=None):
        """Generates a school program booking with students, schedule, fee and education extras.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``school_name`` (default ``None``): Optional school name override; a realistic value is chosen when omitted.
        - ``students`` (default ``None``): Optional students value; the default or a generated value is used when omitted.
        - ``date`` (default ``None``): Optional date value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``program_booking_id``, ``program_code``, ``garden_id``, ``garden_name``, ``school_name``, ``contact_name``, ``contact_phone``, ``students_count``, ``teachers_count``, ``date``, ``start_time``, ``program_name``, ``guided_tour_included``, ``worksheet_included``, ``lunch_area_reserved``, ``student_price``, ``subtotal``, ``booking_fee``, ``vat_amount``, ``total``, ``currency``, ``garden``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butterfly Garden School Program |
        """
        garden = garden or self.generate_butterfly_garden()
        school = school_name or f"{random.choice(['Al Noor', 'Al Faisal', 'Al Manar', 'Al Rawda', 'Discovery'])} School"
        student_count = int(students) if students is not None else random.randint(15, 120)
        day = date_type.fromisoformat(str(date)) if date else self._date_from_days(None)
        unit = round(float(garden.get("child_ticket_price", 30.0)) * 0.8, 2)
        subtotal = round(unit * student_count, 2)
        fee = round(subtotal * 0.02, 2)
        vat = round((subtotal + fee) * 0.15, 2)
        record = {
            "program_booking_id": f"bfp_{secrets.token_hex(4)}",
            "program_code": f"SCH-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "school_name": school,
            "contact_name": self._person(),
            "contact_phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "students_count": student_count,
            "teachers_count": max(1, student_count // 15),
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "09:30", "10:00", "11:00", "12:00"]),
            "program_name": random.choice(["Butterfly Lifecycle", "Garden Exploration", "Pollinator Discovery", "Caterpillar Lab Visit"]),
            "guided_tour_included": True,
            "worksheet_included": random.choice([True, True, False]),
            "lunch_area_reserved": random.choice([True, False]),
            "student_price": unit,
            "subtotal": subtotal,
            "booking_fee": fee,
            "vat_amount": vat,
            "total": round(subtotal + fee + vat, 2),
            "currency": garden.get("currency", "SAR"),
            "garden": garden,
            "status": status or random.choice(["requested", "confirmed", "confirmed", "completed", "cancelled", "rescheduled"]),
            "notes": random.choice(["", "Bus parking required", "Arabic guide requested", "Allergy list attached"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butterfly Garden Membership")
    def generate_butterfly_garden_membership(self, garden=None, visitor=None, tier=None, months=None, status=None, overrides=None):
        """Generates a garden membership with tier, benefits, fees and validity dates.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``garden_id``, ``garden_name``, ``visitor_id``, ``visitor_name``, ``tier``, ``months``, ``annual_fee``, ``monthly_equivalent``, ``total_fee``, ``discount_percent``, ``free_entries``, ``free_tours``, ``guest_passes``, ``start_date``, ``end_date``, ``auto_renew``, ``garden``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butterfly Garden Membership |
        """
        garden = garden or self.generate_butterfly_garden()
        visitor = visitor or self.generate_butterfly_garden_visitor(garden=garden)
        tier = tier if tier in self.MEMBERSHIP_TIERS else random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12])
        annual = self.MEMBERSHIP_TIERS[tier]
        monthly = round(annual / 12.0, 2)
        total = round(annual * duration / 12.0, 2)
        start = self._now().date()
        record = {
            "membership_id": f"bfm_{secrets.token_hex(4)}",
            "membership_number": f"BFM-{random.randint(100000, 999999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "tier": tier,
            "months": duration,
            "annual_fee": annual,
            "monthly_equivalent": monthly,
            "total_fee": total,
            "discount_percent": {"Explorer": 10, "Family": 15, "Butterfly Friend": 20, "Patron": 25}.get(tier, 10),
            "free_entries": {"Explorer": 4, "Family": 8, "Butterfly Friend": 12, "Patron": 24}.get(tier, 4),
            "free_tours": 1 if tier in ("Explorer", "Family") else (4 if tier == "Butterfly Friend" else 10),
            "guest_passes": 2 if tier in ("Butterfly Friend", "Patron") else 0,
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration * 30)).isoformat(),
            "auto_renew": random.choice([True, True, False]),
            "garden": garden,
            "visitor": visitor,
            "currency": garden.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Includes gift shop discount", "Priority event booking", "Family plan"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Butterfly Garden Invoice")
    def generate_butterfly_garden_invoice(self, garden=None, ticket=None, tour_booking=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled garden invoice from tickets, tours and/or memberships.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``ticket`` (default ``None``): Optional ticket value; the default or a generated value is used when omitted.
        - ``tour_booking`` (default ``None``): Optional tour booking value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``garden_id``, ``garden_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``garden``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Butterfly Garden Invoice |
        """
        garden = garden or self.generate_butterfly_garden()
        items = []
        if ticket:
            items.append({"description": f"{ticket.get('ticket_type', 'Ticket')} x {ticket.get('quantity', 1)}", "quantity": 1, "unit_price": float(ticket.get("subtotal", 0.0))})
        if tour_booking:
            items.append({"description": f"{tour_booking.get('tour_type', 'Guided tour')}", "quantity": 1, "unit_price": float(tour_booking.get("price", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("total_fee", 0.0))})
        if not items:
            items.append({"description": "Butterfly garden admission", "quantity": 1, "unit_price": float(garden.get("adult_ticket_price", 50.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"bfi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-BFG-{random.randint(100000, 999999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": garden.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=7)).isoformat(),
            "payment_method": random.choice(["Card", "Apple Pay", "Bank Transfer", "Cash"]),
            "garden": garden,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "School group booking"]),
        }
        return self._merge_overrides(record, overrides)
