import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class BotanicalGardenDataGenerator:
    """
    Robot Framework library for botanical-garden test data: gardens, guides,
    visitors, plants, tours, workshops, plant sale orders, annual passes, seed
    batches and invoices.

    Generators are dynamic, derive plant maturation, tour and workshop totals,
    pass discounts, seed viability dates and invoice totals from linked records
    and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${garden}= | Generate Botanical Garden Park | city=Riyadh |
    | ${plant}= | Generate Botanical Garden Plant | plant_type=Succulent |
    | ${tour}= | Generate Botanical Garden Tour | group_size=20 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ZONES = ["Tropical House", "Desert Garden", "Rose Garden", "Cactus Garden", "Herb Garden", "Orchid House", "Palm Grove", "Wildflower Meadow", "Japanese Garden", "Mediterranean Garden", "Water Garden", "Forest Trail", "Children's Garden", "Conservation Greenhouse"]
    PLANT_TYPES = ["Cactus", "Succulent", "Orchid", "Fern", "Palm", "Rose", "Herb", "Tree", "Shrub", "Vine", "Bulb", "Aquatic", "Wildflower", "Bonsai"]
    BLOOM_SEASONS = ["Spring", "Summer", "Autumn", "Winter", "Year-round", "Spring-Summer"]
    CONSERVATION_STATUS = ["Least Concern", "Near Threatened", "Vulnerable", "Endangered", "Critically Endangered", "Extinct in the Wild"]
    PASS_TYPES = {"Individual": 250.0, "Family": 650.0, "Student": 150.0, "Senior": 180.0, "Patron": 1800.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    GARDEN_NAMES = ["Riyadh Botanical Garden", "Desert Bloom Garden", "Al Noor Botanical", "Green Oasis Garden", "Kingdom Flora", "Gulf Botanical", "Emerald Garden", "Falcon Botanical Garden"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(BotanicalGardenDataGenerator.FIRST_NAMES)} {random.choice(BotanicalGardenDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Botanical Garden Zones")
    def get_botanical_garden_zones(self):
        """Returns supported botanical garden zones.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Botanical Garden Zones |
        """
        return list(self.ZONES)

    @keyword("Get Botanical Garden Plant Types")
    def get_botanical_garden_plant_types(self):
        """Returns supported botanical garden plant types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Botanical Garden Plant Types |
        """
        return list(self.PLANT_TYPES)

    @keyword("Generate Botanical Garden Park")
    def generate_botanical_garden_park(self, name=None, city=None, status=None, overrides=None):
        """Generates a botanical garden with zones, plant collections, facilities, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``garden_id``, ``garden_code``, ``name``, ``director_name``, ``head_botanist``, ``garden_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``area_hectares``, ``zones_count``, ``zones``, ``plant_types``, ``species_count``, ``rare_species_count``, ``greenhouses_count``, ``conservatory``, ``seed_bank``, ``herbarium``, ``research_labs``, ``educational_programs``, ``guided_tours``, ``workshops``, ``plant_sales``, ``cafe``, ``gift_shop``, ``library``, ``wheelchair_accessible``, ``parking_spaces``, ``opening_hours``, ``ticket_price_adult``, ``ticket_price_child``, ``annual_pass_price``, ``guided_tour_price``, ``workshop_price``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Botanical Garden Park |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.GARDEN_NAMES)} {city}"
        record = {
            "garden_id": f"bg_{secrets.token_hex(4)}",
            "garden_code": f"BOT-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "director_name": self._person(),
            "head_botanist": self._person(),
            "garden_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'University Road', 'Sports City Road'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"info_{secrets.token_hex(3)}@botanicalgarden.example.sa",
            "website": f"https://www.garden_{secrets.token_hex(2)}.example.sa",
            "area_hectares": round(random.uniform(2.0, 120.0), 1),
            "zones_count": random.randint(4, 16),
            "zones": random.sample(self.ZONES, k=random.randint(5, 10)),
            "plant_types": random.sample(self.PLANT_TYPES, k=random.randint(6, 11)),
            "species_count": random.randint(300, 9000),
            "rare_species_count": random.randint(5, 300),
            "greenhouses_count": random.randint(1, 12),
            "conservatory": random.choice([True, True, False]),
            "seed_bank": random.choice([True, True, False]),
            "herbarium": random.choice([True, True, False]),
            "research_labs": random.choice([True, True, False]),
            "educational_programs": random.choice([True, True, True, False]),
            "guided_tours": random.choice([True, True, True, False]),
            "workshops": random.choice([True, True, False]),
            "plant_sales": random.choice([True, True, False]),
            "cafe": random.choice([True, True, False]),
            "gift_shop": random.choice([True, True, False]),
            "library": random.choice([True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "parking_spaces": random.randint(30, 500),
            "opening_hours": random.choice(["08:00-18:00", "07:00-19:00", "09:00-17:00", "06:30-18:30"]),
            "ticket_price_adult": round(random.uniform(15, 60), 2),
            "ticket_price_child": round(random.uniform(5, 30), 2),
            "annual_pass_price": self.PASS_TYPES["Individual"],
            "guided_tour_price": round(random.uniform(25, 90), 2),
            "workshop_price": round(random.uniform(80, 350), 2),
            "staff_count": random.randint(10, 180),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 2400),
            "currency": "SAR",
            "status": status or random.choice(["open", "open", "open", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Conservation greenhouse", "Seed bank active", "Guided tours daily", "Rare desert flora"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Botanical Garden Guide")
    def generate_botanical_garden_guide(self, garden=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a garden guide with specialty, languages, certifications, experience and rating.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``guide_id``, ``guide_code``, ``garden_id``, ``garden_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``languages``, ``experience_years``, ``tours_per_week``, ``visitors_per_tour``, ``rating``, ``garden``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Botanical Garden Guide |
        """
        garden = garden or self.generate_botanical_garden_park()
        name = name or self._person()
        record = {
            "guide_id": f"bgg_{secrets.token_hex(4)}",
            "guide_code": f"GUIDE-{random.randint(10000, 99999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@guide.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Desert Flora", "Tropical Plants", "Orchids", "Medicinal Herbs", "Conservation", "Bird Watching", "Plant Taxonomy", "Children's Education", "Sustainability"]),
            "certifications": random.sample(["Botanical Guide", "First Aid", "Plant Taxonomy", "Environmental Education", "Tourism License", "Conservation Awareness"], k=random.randint(1, 4)),
            "languages": random.sample(["Arabic", "English", "French", "Spanish", "German", "Mandarin"], k=random.randint(1, 3)),
            "experience_years": random.randint(1, 24),
            "tours_per_week": random.randint(2, 20),
            "visitors_per_tour": random.randint(10, 40),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "garden": garden,
            "currency": garden.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_tour", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "Bilingual guide", "Conservation specialist", "School programs", "Evening tours"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Botanical Garden Visitor")
    def generate_botanical_garden_visitor(self, garden=None, name=None, visitor_type=None, status=None, overrides=None):
        """Generates a visitor with type, group size, preferred zone, visit history and membership state.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``visitor_type`` (default ``None``): Optional visitor type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_code``, ``garden_id``, ``garden_name``, ``name``, ``email``, ``phone``, ``visitor_type``, ``group_size``, ``city``, ``country``, ``favorite_zone``, ``plant_interest``, ``has_annual_pass``, ``first_visit``, ``visits_count``, ``last_visit_date``, ``guided_tour_interest``, ``workshop_interest``, ``accessibility_needs``, ``garden``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Botanical Garden Visitor |
        """
        garden = garden or self.generate_botanical_garden_park()
        name = name or self._person()
        record = {
            "visitor_id": f"bgv_{secrets.token_hex(4)}",
            "visitor_code": f"VIS-{random.randint(100000, 999999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@visitor.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "visitor_type": visitor_type or random.choice(["Individual", "Family", "Tourist", "Student", "Senior", "Researcher", "Educator"]),
            "group_size": random.randint(1, 8),
            "city": random.choice(self.CITIES),
            "country": random.choice(["Saudi Arabia", "Saudi Arabia", "Saudi Arabia", "UAE", "USA", "UK", "France", "India"]),
            "favorite_zone": random.choice(garden.get("zones", self.ZONES)),
            "plant_interest": random.choice(garden.get("plant_types", self.PLANT_TYPES)),
            "has_annual_pass": random.choice([True, True, False]),
            "first_visit": random.choice([True, False]),
            "visits_count": random.randint(1, 120),
            "last_visit_date": self._date_from_days(-random.randint(0, 300)).isoformat(),
            "guided_tour_interest": random.choice([True, True, False]),
            "workshop_interest": random.choice([True, True, False]),
            "accessibility_needs": random.choice(["None", "None", "None", "Wheelchair", "Stroller", "Sign language"]),
            "garden": garden,
            "currency": garden.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "new", "member", "inactive"]),
            "notes": random.choice(["", "Photography interest", "School group", "Plant sale customer", "Tour booked"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Botanical Garden Plant")
    def generate_botanical_garden_plant(self, garden=None, common_name=None, plant_type=None, zone=None, planted_date=None, status=None, overrides=None):
        """Generates a plant with botanical identity, zone, care needs, age, health and conservation status.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``common_name`` (default ``None``): Optional common name override; a realistic value is chosen when omitted.
        - ``plant_type`` (default ``None``): Optional plant type override; a realistic value is chosen when omitted.
        - ``zone`` (default ``None``): Optional desk zone override.
        - ``planted_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plant_id``, ``plant_code``, ``garden_id``, ``garden_name``, ``common_name``, ``botanical_name``, ``plant_type``, ``family``, ``zone``, ``native_region``, ``watering_frequency``, ``sunlight``, ``soil_type``, ``height_m``, ``age_years``, ``planted_date``, ``blooming_season``, ``is_rare``, ``conservation_status``, ``propagation``, ``health``, ``pest_issue``, ``qr_tagged``, ``garden``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Botanical Garden Plant |
        """
        garden = garden or self.generate_botanical_garden_park()
        plant_type = plant_type or random.choice(garden.get("plant_types", self.PLANT_TYPES))
        common_name = common_name or f"{random.choice(['Desert', 'Royal', 'Golden', 'Wild', 'Giant', 'Dwarf', 'Fragrant', 'Rare'])} {plant_type}"
        zone = zone or random.choice(garden.get("zones", self.ZONES))
        planted = date.fromisoformat(str(planted_date)) if planted_date else self._date_from_days(-random.randint(30, 3650))
        record = {
            "plant_id": f"bgp_{secrets.token_hex(4)}",
            "plant_code": f"PLT-{random.randint(10000, 99999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "common_name": common_name,
            "botanical_name": f"{common_name.split()[0].capitalize()} {random.choice(['spp.', 'arabicum', 'desertorum', 'grandiflora', 'minima', 'robusta', 'elegans'])}",
            "plant_type": plant_type,
            "family": random.choice(["Cactaceae", "Crassulaceae", "Orchidaceae", "Arecaceae", "Rosaceae", "Lamiaceae", "Fabaceae", "Poaceae", "Asphodelaceae"]),
            "zone": zone,
            "native_region": random.choice(["Arabian Peninsula", "Tropical Asia", "South America", "Mediterranean", "Africa", "Americas", "Australia", "Madagascar"]),
            "watering_frequency": random.choice(["Daily", "Every 2 days", "Weekly", "Bi-weekly", "Monthly", "Rarely"]),
            "sunlight": random.choice(["Full sun", "Partial shade", "Shade", "Bright indirect light", "Filtered light"]),
            "soil_type": random.choice(["Sandy", "Loamy", "Sandy-loam", "Rocky", "Peat", "Well-drained mix"]),
            "height_m": round(random.uniform(0.2, 15.0), 2),
            "age_years": max(0, (self._now().date() - planted).days // 365),
            "planted_date": planted.isoformat(),
            "blooming_season": random.choice(self.BLOOM_SEASONS),
            "is_rare": random.choice([True, True, False]),
            "conservation_status": random.choice(self.CONSERVATION_STATUS),
            "propagation": random.choice(["Seed", "Cutting", "Division", "Grafting", "Tissue culture", "Bulb"]),
            "health": random.choice(["Excellent", "Excellent", "Healthy", "Healthy", "Needs attention"]),
            "pest_issue": random.choice([False, False, False, True]),
            "qr_tagged": random.choice([True, True, True, False]),
            "garden": garden,
            "currency": garden.get("currency", "SAR"),
            "status": status or random.choice(["growing", "growing", "flowering", "dormant", "quarantined", "removed"]),
            "notes": random.choice(["", "Rare collection", "Pollinator friendly", "Used in education", "Newly propagated"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Botanical Garden Tour")
    def generate_botanical_garden_tour(self, garden=None, guide=None, tour_date=None, start_time=None, duration_minutes=None, group_size=None, theme=None, status=None, overrides=None):
        """Generates a guided tour with schedule, group size, theme, price, discount, VAT and total.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``guide`` (default ``None``): Optional guide value; the default or a generated value is used when omitted.
        - ``tour_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``group_size`` (default ``None``): Optional group size value; the default or a generated value is used when omitted.
        - ``theme`` (default ``None``): Optional theme value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tour_id``, ``tour_code``, ``garden_id``, ``garden_name``, ``guide_id``, ``guide_name``, ``date``, ``start_time``, ``duration_minutes``, ``group_size``, ``theme``, ``zones_visited``, ``language``, ``price_per_person``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``headsets_provided``, ``wheelchair_route``, ``photos_allowed``, ``paid``, ``garden``, ``guide``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Botanical Garden Tour |
        """
        garden = garden or self.generate_botanical_garden_park()
        guide = guide or self.generate_botanical_garden_guide(garden=garden)
        day = date.fromisoformat(str(tour_date)) if tour_date else self._date_from_days(0)
        start_time = start_time or random.choice(["08:00", "09:00", "10:00", "11:00", "15:00", "16:00", "17:00"])
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([45, 60, 90, 120])
        group = int(group_size) if group_size is not None else random.randint(5, 30)
        price = float(garden.get("guided_tour_price", 45.0))
        subtotal = round(price * group, 2)
        discount_pct = 10 if group >= 20 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "tour_id": f"bgt_{secrets.token_hex(4)}",
            "tour_code": f"TOUR-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "guide_id": guide.get("guide_id"),
            "guide_name": guide.get("name"),
            "date": day.isoformat(),
            "start_time": start_time,
            "duration_minutes": duration,
            "group_size": group,
            "theme": theme or random.choice(["Highlights Tour", "Desert Plants", "Medicinal Herbs", "Orchids & Tropicals", "Botany for Kids", "Photography Walk", "Conservation Tour", "Butterfly & Pollinators"]),
            "zones_visited": random.sample(garden.get("zones", self.ZONES), k=min(len(garden.get("zones", self.ZONES)), random.randint(2, 5))),
            "language": random.choice(guide.get("languages", ["Arabic", "English"])),
            "price_per_person": price,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "headsets_provided": group > 15,
            "wheelchair_route": random.choice([True, False]),
            "photos_allowed": True,
            "paid": random.choice([True, True, False]),
            "garden": garden,
            "guide": guide,
            "currency": garden.get("currency", "SAR"),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "School group", "Photography walk", "Tour starts at visitor center", "Guide requested: bilingual"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Botanical Garden Workshop")
    def generate_botanical_garden_workshop(self, garden=None, guide=None, title=None, workshop_date=None, duration_minutes=None, capacity=None, attendees=None, status=None, overrides=None):
        """Generates a workshop with topic, schedule, capacity, attendees, price, discount, VAT and total.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``guide`` (default ``None``): Optional guide value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``workshop_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``workshop_id``, ``workshop_code``, ``garden_id``, ``garden_name``, ``guide_id``, ``instructor_name``, ``title``, ``topic``, ``date``, ``start_time``, ``duration_minutes``, ``capacity``, ``attendees``, ``waitlist_count``, ``level``, ``price_per_person``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``materials_included``, ``certificate_issued``, ``garden``, ``guide``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Botanical Garden Workshop |
        """
        garden = garden or self.generate_botanical_garden_park()
        guide = guide or self.generate_botanical_garden_guide(garden=garden)
        day = date.fromisoformat(str(workshop_date)) if workshop_date else self._date_from_days(None)
        cap = int(capacity) if capacity is not None else random.choice([10, 15, 20, 25, 30, 40])
        count = int(attendees) if attendees is not None else random.randint(0, cap)
        duration = int(duration_minutes) if duration_minutes is not None else random.choice([60, 90, 120, 180, 240])
        price = float(garden.get("workshop_price", 150.0))
        subtotal = round(price * count, 2)
        discount_pct = 10 if count >= 15 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "workshop_id": f"bgw_{secrets.token_hex(4)}",
            "workshop_code": f"WS-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "guide_id": guide.get("guide_id"),
            "instructor_name": guide.get("name"),
            "title": title or random.choice(["Succulent Arrangement", "Seed Starting", "Botanical Watercolor", "Herb Gardening", "Plant Propagation", "Bonsai Basics", "Desert Gardening", "Kids Plant Lab"]),
            "topic": random.choice(["Propagation", "Gardening", "Conservation", "Crafts", "Botany", "Sustainability", "Plant Care"]),
            "date": day.isoformat(),
            "start_time": random.choice(["09:00", "10:00", "11:00", "14:00", "16:00", "17:00"]),
            "duration_minutes": duration,
            "capacity": cap,
            "attendees": count,
            "waitlist_count": random.randint(0, 12),
            "level": random.choice(["Beginner", "All levels", "Intermediate", "Family", "Children"]),
            "price_per_person": price,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "materials_included": random.choice([True, True, True, False]),
            "certificate_issued": random.choice([True, False]),
            "garden": garden,
            "guide": guide,
            "currency": garden.get("currency", "SAR"),
            "status": status or random.choice(["planned", "open", "open", "full", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Materials provided", "Family friendly", "Bring gloves", "Certificate available"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Botanical Garden Plant Sale Order")
    def generate_plant_sale_order(self, garden=None, plant=None, visitor=None, quantity=None, order_date=None, status=None, overrides=None):
        """Generates a plant sale order with plant, quantity, subtotal, discount, VAT and total.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``plant`` (default ``None``): Optional plant value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``garden_id``, ``garden_name``, ``visitor_id``, ``customer_name``, ``plant_id``, ``plant_name``, ``plant_type``, ``quantity``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``order_date``, ``pickup_date``, ``fulfillment``, ``care_guide_included``, ``pot_size``, ``payment_method``, ``paid``, ``garden``, ``plant``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Botanical Garden Plant Sale Order |
        """
        garden = garden or self.generate_botanical_garden_park()
        plant = plant or self.generate_botanical_garden_plant(garden=garden)
        visitor = visitor or self.generate_botanical_garden_visitor(garden=garden)
        day = date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0)
        qty = int(quantity) if quantity is not None else random.randint(1, 10)
        unit = round(random.uniform(25, 650), 2)
        if plant.get("is_rare"):
            unit = round(unit * 1.6, 2)
        subtotal = round(unit * qty, 2)
        discount_pct = 10 if qty >= 5 or visitor.get("has_annual_pass") else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "order_id": f"bgso_{secrets.token_hex(4)}",
            "order_number": f"SO-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "visitor_id": visitor.get("visitor_id"),
            "customer_name": visitor.get("name"),
            "plant_id": plant.get("plant_id"),
            "plant_name": plant.get("common_name"),
            "plant_type": plant.get("plant_type"),
            "quantity": qty,
            "unit_price": unit,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "order_date": day.isoformat(),
            "pickup_date": (day + timedelta(days=random.choice([0, 1, 2, 3]))).isoformat(),
            "fulfillment": random.choice(["Pickup", "Pickup", "Garden delivery", "Courier"]),
            "care_guide_included": random.choice([True, True, False]),
            "pot_size": random.choice(["9 cm", "12 cm", "15 cm", "20 cm", "25 cm"]),
            "payment_method": random.choice(["Card", "Apple Pay", "Cash"]),
            "paid": random.choice([True, True, False]),
            "garden": garden,
            "plant": plant,
            "visitor": visitor,
            "currency": garden.get("currency", "SAR"),
            "status": status or random.choice(["placed", "placed", "confirmed", "ready", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Care guide provided", "Gift wrap requested", "Rare plant sale", "Member discount applied"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Botanical Garden Annual Pass")
    def generate_botanical_garden_annual_pass(self, garden=None, holder_name=None, pass_type=None, months=None, start_date=None, status=None, overrides=None):
        """Generates an annual pass with type, holders, validity, benefits, discount, VAT and total.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``holder_name`` (default ``None``): Optional license holder name override.
        - ``pass_type`` (default ``None``): Optional pass type override; a realistic value is chosen when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``pass_id``, ``pass_number``, ``garden_id``, ``garden_name``, ``holder_name``, ``pass_type``, ``holders_count``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``benefits``, ``guest_passes``, ``tour_discount_percent``, ``workshop_discount_percent``, ``photo_card_issued``, ``auto_renew``, ``garden``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Botanical Garden Annual Pass |
        """
        garden = garden or self.generate_botanical_garden_park()
        holder_name = holder_name or self._person()
        pass_type = pass_type if pass_type in self.PASS_TYPES else random.choice(list(self.PASS_TYPES.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12, 24])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        annual = self.PASS_TYPES[pass_type]
        monthly = round(annual / 12.0, 2)
        subtotal = round(monthly * duration, 2)
        discount_pct = 15 if duration >= 24 else (10 if duration >= 12 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        holders = {"Individual": 1, "Family": 4, "Student": 1, "Senior": 1, "Patron": 2}.get(pass_type, 1)
        record = {
            "pass_id": f"bgap_{secrets.token_hex(4)}",
            "pass_number": f"PASS-{random.randint(100000, 999999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "holder_name": holder_name,
            "pass_type": pass_type,
            "holders_count": holders,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "monthly_fee": monthly,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "benefits": random.sample(["Unlimited entry", "Free guided tour", "Workshop discount", "Gift shop discount", "Member events", "Guest passes", "Plant sale discount", "Library access"], k=random.randint(2, 5)),
            "guest_passes": {"Individual": 1, "Family": 2, "Student": 1, "Senior": 1, "Patron": 6}.get(pass_type, 1),
            "tour_discount_percent": {"Individual": 10, "Family": 15, "Student": 20, "Senior": 20, "Patron": 30}.get(pass_type, 10),
            "workshop_discount_percent": {"Individual": 5, "Family": 10, "Student": 15, "Senior": 15, "Patron": 25}.get(pass_type, 5),
            "photo_card_issued": random.choice([True, True, False]),
            "auto_renew": random.choice([True, False]),
            "garden": garden,
            "currency": garden.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Photo card issued", "Gift purchase", "Renewal reminder set", "Includes guest passes"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Botanical Garden Seed Batch")
    def generate_botanical_garden_seed_batch(self, garden=None, plant=None, collection_date=None, quantity=None, germination_rate=None, status=None, overrides=None):
        """Generates a seed batch with quantity, germination rate, expected germinants, viability and status.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``plant`` (default ``None``): Optional plant value; the default or a generated value is used when omitted.
        - ``collection_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``germination_rate`` (default ``None``): Optional germination rate value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_code``, ``garden_id``, ``garden_name``, ``plant_id``, ``plant_name``, ``botanical_name``, ``seed_source``, ``collection_date``, ``quantity``, ``germination_rate``, ``expected_germinants``, ``viability_months``, ``viability_expiry``, ``storage_location``, ``storage_temp_c``, ``storage_humidity_percent``, ``cleaned``, ``viability_tested``, ``test_date``, ``germination_test_date``, ``propagated_count``, ``rare_species``, ``garden``, ``plant``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Botanical Garden Seed Batch |
        """
        garden = garden or self.generate_botanical_garden_park()
        plant = plant or self.generate_botanical_garden_plant(garden=garden)
        day = date.fromisoformat(str(collection_date)) if collection_date else self._date_from_days(-random.randint(0, 180))
        qty = int(quantity) if quantity is not None else random.randint(20, 2000)
        rate = float(germination_rate) if germination_rate is not None else round(random.uniform(35, 98), 1)
        expected = int(round(qty * rate / 100.0))
        viability_months = random.choice([6, 12, 18, 24, 36, 60])
        record = {
            "batch_id": f"bgseed_{secrets.token_hex(4)}",
            "batch_code": f"SEED-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "garden_id": garden.get("garden_id"),
            "garden_name": garden.get("name"),
            "plant_id": plant.get("plant_id"),
            "plant_name": plant.get("common_name"),
            "botanical_name": plant.get("botanical_name"),
            "seed_source": random.choice(["Garden collection", "Seed bank exchange", "Wild collection", "Donation", "Research partner", "Purchase"]),
            "collection_date": day.isoformat(),
            "quantity": qty,
            "germination_rate": rate,
            "expected_germinants": expected,
            "viability_months": viability_months,
            "viability_expiry": (day + timedelta(days=viability_months * 30)).isoformat(),
            "storage_location": random.choice(["Seed Bank Vault A", "Seed Bank Vault B", "Cold Room 1", "Cold Room 2", "Herbarium Cabinet", "Research Lab"]),
            "storage_temp_c": round(random.uniform(2.0, 18.0), 1),
            "storage_humidity_percent": round(random.uniform(20.0, 45.0), 1),
            "cleaned": random.choice([True, True, False]),
            "viability_tested": random.choice([True, True, False]),
            "test_date": (day + timedelta(days=random.randint(7, 60))).isoformat(),
            "germination_test_date": (day + timedelta(days=random.randint(14, 90))).isoformat(),
            "propagated_count": random.randint(0, max(1, expected)),
            "rare_species": plant.get("is_rare", False),
            "garden": garden,
            "plant": plant,
            "currency": garden.get("currency", "SAR"),
            "status": status or random.choice(["collected", "cleaned", "stored", "testing", "viable", "low_viability", "used", "expired"]),
            "notes": random.choice(["", "Cold stored", "Viability tested", "Research material", "Rare species batch"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Botanical Garden Invoice")
    def generate_botanical_garden_invoice(self, garden=None, tour=None, workshop=None, plant_sale_order=None, annual_pass=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled botanical garden invoice from tours, workshops, sales and passes.

        Arguments:
        - ``garden`` (default ``None``): Optional garden value; the default or a generated value is used when omitted.
        - ``tour`` (default ``None``): Optional tour value; the default or a generated value is used when omitted.
        - ``workshop`` (default ``None``): Optional workshop value; the default or a generated value is used when omitted.
        - ``plant_sale_order`` (default ``None``): Optional plant sale order value; the default or a generated value is used when omitted.
        - ``annual_pass`` (default ``None``): Optional annual pass value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``garden_id``, ``garden_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``garden``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Botanical Garden Invoice |
        """
        garden = garden or self.generate_botanical_garden_park()
        items = []
        if tour:
            items.append({"description": f"Guided tour: {tour.get('theme', '')}", "quantity": 1, "unit_price": float(tour.get("subtotal", 0.0))})
        if workshop:
            items.append({"description": f"Workshop: {workshop.get('title', '')}", "quantity": 1, "unit_price": float(workshop.get("subtotal", 0.0))})
        if plant_sale_order:
            items.append({"description": f"Plant sale: {plant_sale_order.get('quantity', 1)} x {plant_sale_order.get('plant_name', '')}", "quantity": 1, "unit_price": float(plant_sale_order.get("subtotal", 0.0))})
        if annual_pass:
            items.append({"description": f"{annual_pass.get('pass_type', '')} annual pass ({annual_pass.get('months', 1)} months)", "quantity": 1, "unit_price": float(annual_pass.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Botanical garden admission", "quantity": 1, "unit_price": float(garden.get("ticket_price_adult", 30.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"bgi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-BOT-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "Member discount applied", "Tour included", "Workshop included"]),
        }
        return self._merge_overrides(record, overrides)
