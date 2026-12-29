import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AquariumDataGenerator:
    """
    Robot Framework library for aquarium test data: aquariums, exhibits,
    animals, visitors, ticket bookings, memberships, feeding sessions and event
    bookings.

    Examples:
    | ${aquarium}= | Generate Aquarium | city=Jeddah |
    | ${exhibit}= | Generate Aquarium Exhibit | aquarium=${aquarium} |
    | ${booking}= | Generate Aquarium Ticket Booking | aquarium=${aquarium} | visitor=${visitor} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    EXHIBIT_TYPES = ["Shark Tunnel", "Coral Reef Tank", "Jellyfish Gallery", "Touch Pool", "Penguin Cove", "Sea Turtle Rescue", "Kelp Forest", "Rainforest River", "Deep Sea Zone", "Manta Ray Bay", "Seahorse Nursery", "Fish Feeding Arena", "Amazon Flooded Forest", "Polar Gallery"]
    ANIMAL_TYPES = ["Shark", "Manta Ray", "Sea Turtle", "Clownfish", "Jellyfish", "Penguin", "Seahorse", "Octopus", "Lionfish", "Pufferfish", "Moray Eel", "Stingray", "Coral", "Starfish", "Crab", "Lobster", "Dolphin", "Beluga", "Crocodile", "Piranha"]
    CONSERVATION_STATUSES = ["Least Concern", "Near Threatened", "Vulnerable", "Endangered", "Critically Endangered", "Data Deficient"]
    DIET_TYPES = ["Carnivore", "Herbivore", "Omnivore", "Planktivore", "Filter Feeder"]
    VISITOR_TYPES = ["Adult", "Child", "Toddler", "Family", "School Group", "Student", "Senior", "VIP"]
    MEMBERSHIP_TIERS = ["Basic", "Silver", "Gold", "VIP", "Family", "Student", "Senior", "Annual Pass"]
    TICKET_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "inside", "completed", "completed", "cancelled", "no_show"]
    CITIES = ["Jeddah", "Riyadh", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    AQUARIUM_NAMES = ["Red Sea Aquarium", "Ocean World", "Blue Planet Aquarium", "Coral Kingdom", "Deep Blue Aquarium", "Sea Life Center", "Aqua Discovery", "Marine Wonders"]
    ANIMAL_NAMES = ["Nemo", "Dory", "Bubbles", "Splash", "Pearl", "Coral", "Neptune", "Ariel", "Skipper", "Shelly", "Finn", "Misty", "Shadow", "Sunny", "Ziggy", "Bubbles Jr"]
    EXHIBIT_NAMES = ["Shark Kingdom", "Coral Garden", "Jellyfish Dream", "Turtle Rescue Bay", "Penguin Paradise", "Deep Ocean Adventure", "Seahorse Hideaway", "Tropical Reef", "River Giants", "Octopus Den"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(AquariumDataGenerator.FIRST_NAMES)} {random.choice(AquariumDataGenerator.LAST_NAMES)}"

    @keyword("Get Aquarium Exhibit Types")
    def get_aquarium_exhibit_types(self):
        """Returns supported aquarium exhibit types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Aquarium Exhibit Types |
        """
        return list(self.EXHIBIT_TYPES)

    @keyword("Get Aquarium Animal Types")
    def get_aquarium_animal_types(self):
        """Returns supported aquarium animal types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Aquarium Animal Types |
        """
        return list(self.ANIMAL_TYPES)

    @keyword("Generate Aquarium")
    def generate_aquarium(self, name=None, city=None, status=None):
        """Generates an aquarium with exhibits, animals, tanks, capacities, pricing, facilities and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``aquarium_id``, ``aquarium_code``, ``name``, ``owner_name``, ``director``, ``curator``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``opened_year``, ``area_sqm``, ``visitor_capacity_daily``, ``exhibits_count``, ``exhibit_types``, ``total_tank_volume_liters``, ``largest_tank_liters``, ``shark_tunnel``, ``touch_pool``, ``jellyfish_gallery``, ``penguin_cove``, ``sea_turtle_rescue``, ``coral_reef_tank``, ``animals_count``, ``species_count``, ``sharks_count``, ``jellyfish_species``, ``penguins_count``, ``sea_turtles_count``, ``animals_rescued``, ``veterinarians_count``, ``biologists_count``, ``aquarists_count``, ``divers_count``, ``tour_guides_count``, ``feeding_sessions_daily``, ``dive_shows_daily``, ``glass_tunnel``, ``underwater_restaurant``, ``cafe``, ``gift_shop``, ``play_area``, ``classrooms``, ``birthday_rooms``, ``education_programs``, ``conservation_program``, ``adult_ticket_price``, ``child_ticket_price``, ``toddler_ticket_price``, ``family_package_price``, ``vip_experience_price``, ``annual_pass_price``, ``dive_show_price``, ``feeding_experience_price``, ``currency``, ``audio_guide``, ``wheelchair_accessible``, ``parking_spaces``, ``staff_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Aquarium |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.AQUARIUM_NAMES)} {city}"
        return {
            "aquarium_id": f"aqar_{secrets.token_hex(4)}",
            "aquarium_code": f"AQ-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "director": self._person(),
            "curator": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['Corniche Road', 'King Fahd Road', 'Olaya Street', 'Waterfront Avenue'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"info_{secrets.token_hex(3)}@aquarium.example.sa",
            "website": f"https://www.aquarium_{secrets.token_hex(2)}.example.sa",
            "opened_year": random.randint(2005, 2024),
            "area_sqm": round(random.uniform(2000, 40000), 1),
            "visitor_capacity_daily": random.randint(1000, 12000),
            "exhibits_count": random.randint(6, 30),
            "exhibit_types": random.sample(self.EXHIBIT_TYPES, k=random.randint(5, 12)),
            "total_tank_volume_liters": random.randint(500000, 15000000),
            "largest_tank_liters": random.randint(200000, 6000000),
            "shark_tunnel": random.choice([True, True, False]),
            "touch_pool": random.choice([True, True, False]),
            "jellyfish_gallery": random.choice([True, True, False]),
            "penguin_cove": random.choice([True, False]),
            "sea_turtle_rescue": random.choice([True, True, False]),
            "coral_reef_tank": random.choice([True, True, False]),
            "animals_count": random.randint(200, 30000),
            "species_count": random.randint(50, 1200),
            "sharks_count": random.randint(0, 20),
            "jellyfish_species": random.randint(0, 12),
            "penguins_count": random.randint(0, 30),
            "sea_turtles_count": random.randint(0, 12),
            "animals_rescued": random.randint(0, 150),
            "veterinarians_count": random.randint(1, 8),
            "biologists_count": random.randint(2, 25),
            "aquarists_count": random.randint(5, 60),
            "divers_count": random.randint(2, 20),
            "tour_guides_count": random.randint(5, 50),
            "feeding_sessions_daily": random.randint(2, 12),
            "dive_shows_daily": random.choice([0, 1, 2, 3]),
            "glass_tunnel": random.choice([True, True, False]),
            "underwater_restaurant": random.choice([False, False, True]),
            "cafe": random.choice([True, True, False]),
            "gift_shop": random.choice([True, True, False]),
            "play_area": random.choice([True, False]),
            "classrooms": random.randint(0, 4),
            "birthday_rooms": random.randint(0, 3),
            "education_programs": random.choice([True, True, False]),
            "conservation_program": random.choice([True, True, False]),
            "adult_ticket_price": round(random.uniform(80, 180), 2),
            "child_ticket_price": round(random.uniform(45, 120), 2),
            "toddler_ticket_price": round(random.uniform(0, 50), 2),
            "family_package_price": round(random.uniform(250, 600), 2),
            "vip_experience_price": round(random.uniform(300, 900), 2),
            "annual_pass_price": round(random.uniform(350, 1200), 2),
            "dive_show_price": round(random.uniform(0, 150), 2),
            "feeding_experience_price": round(random.uniform(100, 350), 2),
            "currency": "SAR",
            "audio_guide": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, True, False]),
            "parking_spaces": random.randint(50, 600),
            "staff_count": random.randint(30, 300),
            "rating": round(random.uniform(4.1, 4.9), 1),
            "reviews_count": random.randint(20, 6000),
            "opening_hours": random.choice(["09:00-22:00", "10:00-22:00", "09:00-23:00", "10:00-21:00", "09:00-21:00"]),
            "status": status or random.choice(["open", "open", "open", "open", "busy", "renovation", "closed"]),
            "notes": random.choice(["", "Great shark tunnel", "Family favorite", "Interactive touch pool", "Rescue turtles", "Jellyfish gallery popular", "Dive shows daily"]),
        }

    @keyword("Generate Aquarium Exhibit")
    def generate_aquarium_exhibit(self, aquarium=None, exhibit_type=None, status=None):
        """Generates an aquarium exhibit with tank specs, animals, feeding, lighting, accessibility and status.

        Arguments:
        - ``aquarium`` (default ``None``): Optional aquarium value; the default or a generated value is used when omitted.
        - ``exhibit_type`` (default ``None``): Optional exhibit type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``exhibit_id``, ``exhibit_code``, ``name``, ``exhibit_type``, ``aquarium_id``, ``aquarium_name``, ``city``, ``zone``, ``tank_volume_liters``, ``tank_shape``, ``viewing_window_m``, ``glass_thickness_mm``, ``length_m``, ``depth_m``, ``water_temperature_c``, ``salinity_ppt``, ``water_clarity``, ``lighting``, ``filtration_system``, ``species_count``, ``animals_count``, ``featured_animals``, ``feeding_times``, ``feeding_duration_minutes``, ``feeding_show``, ``talk_presentation``, ``diver_show``, ``touch_experience``, ``photo_spot``, ``photo_price``, ``capacity_per_hour``, ``queue_time_minutes``, ``audio_guide_available``, ``wheelchair_accessible``, ``indoor``, ``air_conditioned``, ``bench_seating``, ``last_cleaned_date``, ``last_water_test_date``, ``maintenance_required``, ``maintenance_notes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Aquarium Exhibit |
        """
        aquarium = aquarium or self.generate_aquarium()
        exhibit_type = exhibit_type or random.choice(aquarium.get("exhibit_types", self.EXHIBIT_TYPES))
        if exhibit_type not in self.EXHIBIT_TYPES:
            exhibit_type = "Coral Reef Tank"
        return {
            "exhibit_id": f"aqex_{secrets.token_hex(4)}",
            "exhibit_code": f"EX-{random.randint(100, 999)}",
            "name": random.choice(self.EXHIBIT_NAMES),
            "exhibit_type": exhibit_type,
            "aquarium_id": aquarium.get("aquarium_id"),
            "aquarium_name": aquarium.get("name"),
            "city": aquarium.get("city"),
            "zone": random.choice(["Zone A", "Zone B", "Zone C", "Zone D", "Marine Lab", "Outdoor"]),
            "tank_volume_liters": random.randint(10000, 4500000),
            "tank_shape": random.choice(["Cylindrical", "Rectangular", "Tunnel", "Arch", "Cave", "Open pool", "Rounded"]),
            "viewing_window_m": round(random.uniform(2, 20), 1),
            "glass_thickness_mm": random.randint(30, 300),
            "length_m": round(random.uniform(4, 50), 1),
            "depth_m": round(random.uniform(2, 10), 1),
            "water_temperature_c": round(random.uniform(12, 28), 1),
            "salinity_ppt": round(random.uniform(28, 36), 1),
            "water_clarity": random.choice(["crystal clear", "clear", "clear", "slightly cloudy", "greenish"]),
            "lighting": random.choice(["LED marine", "Blue actinic", "Natural", "UV", "Moonlight", "Coral light"]),
            "filtration_system": random.choice(["Life support system", "Protein skimmer", "Sand filter", "UV sterilizer", "Ozone", "Sump system"]),
            "species_count": random.randint(5, 80),
            "animals_count": random.randint(10, 500),
            "featured_animals": random.sample(self.ANIMAL_TYPES, k=random.randint(2, 5)),
            "feeding_times": random.sample(["09:30", "10:30", "11:00", "12:00", "13:30", "15:00", "16:00", "17:30", "19:00"], k=random.randint(1, 3)),
            "feeding_duration_minutes": random.choice([10, 15, 20, 30]),
            "feeding_show": random.choice([True, True, False]),
            "talk_presentation": random.choice([True, True, False]),
            "diver_show": random.choice([False, False, True]) if "Shark" in exhibit_type else False,
            "touch_experience": "Touch Pool" in exhibit_type or random.choice([False, False, True]),
            "photo_spot": random.choice([True, True, False]),
            "photo_price": round(random.uniform(25, 80), 2) if random.choice([False, True]) else None,
            "capacity_per_hour": random.randint(40, 400),
            "queue_time_minutes": random.randint(0, 45),
            "audio_guide_available": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([True, True, False]),
            "indoor": random.choice([True, True, True, False]),
            "air_conditioned": True,
            "bench_seating": random.choice([True, True, False]),
            "last_cleaned_date": (date.today() - timedelta(days=random.randint(1, 30))).isoformat(),
            "last_water_test_date": (date.today() - timedelta(days=random.randint(0, 3))).isoformat(),
            "maintenance_required": random.choice([False, False, False, True]),
            "maintenance_notes": random.choice([None, None, None, "UV lamp aging", "Skimmer filter clean", "Glass needs polishing", "Tank temperature fluctuation", "Air pump noise"]),
            "status": status or random.choice(["open", "open", "open", "open", "feeding_time", "busy", "maintenance", "closed"]),
            "notes": random.choice(["", "Most popular exhibit", "Great for kids", "Photo spot", "Feeding fun", "Crystal clear water", "Rescue animals"]),
        }

    @keyword("Generate Aquarium Animal")
    def generate_aquarium_animal(self, exhibit=None, animal_type=None, status=None):
        """Generates an aquarium animal record with species, age, size, health, diet, training and status.

        Arguments:
        - ``exhibit`` (default ``None``): Optional exhibit value; the default or a generated value is used when omitted.
        - ``animal_type`` (default ``None``): Optional animal type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``animal_id``, ``animal_code``, ``name``, ``animal_type``, ``species``, ``scientific_name``, ``exhibit_id``, ``exhibit_name``, ``aquarium_name``, ``city``, ``gender``, ``age_years``, ``arrival_date``, ``rescue_animal``, ``origin``, ``weight_kg``, ``length_cm``, ``color``, ``diet_type``, ``diet_details``, ``feedings_per_day``, ``feeding_time_minutes``, ``daily_food_grams``, ``health_status``, ``last_checkup_date``, ``next_checkup_date``, ``veterinarian_name``, ``medical_notes``, ``quarantine_completed``, ``microchip_number``, ``male``, ``conservation_status``, ``is_rescue``, ``rescue_story``, ``training_level``, ``show_participant``, ``released_to_wild``, ``tag``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Aquarium Animal |
        """
        exhibit = exhibit or self.generate_aquarium_exhibit()
        animal_type = animal_type or random.choice(self.ANIMAL_TYPES)
        if animal_type not in self.ANIMAL_TYPES:
            animal_type = "Clownfish"
        age = random.randint(1, 35) if animal_type in ("Penguin", "Dolphin", "Beluga", "Crocodile", "Sea Turtle") else random.randint(1, 10)
        return {
            "animal_id": f"aqan_{secrets.token_hex(4)}",
            "animal_code": f"AN-{random.randint(10000, 99999)}",
            "name": random.choice(self.ANIMAL_NAMES),
            "animal_type": animal_type,
            "species": random.choice(["Amphiprion ocellaris", "Carcharodon carcharias", "Manta birostris", "Chelonia mydas", "Aurelia aurita", "Spheniscus demersus", "Hippocampus kuda", "Octopus vulgaris", "Pterois volitans", "Delphinidae", "Felis catus"]),
            "scientific_name": random.choice(["Amphiprion ocellaris", "Carcharodon carcharias", "Manta birostris", "Chelonia mydas", "Aurelia aurita", "Spheniscus demersus", "Hippocampus kuda", "Octopus vulgaris", "Pterois volitans"]),
            "exhibit_id": exhibit.get("exhibit_id"),
            "exhibit_name": exhibit.get("name"),
            "aquarium_name": exhibit.get("aquarium_name"),
            "city": exhibit.get("city"),
            "gender": random.choice(["Male", "Female", "Unknown"]),
            "age_years": age,
            "arrival_date": (date.today() - timedelta(days=random.randint(30, 3650))).isoformat(),
            "rescue_animal": random.choice([False, False, True]),
            "origin": random.choice(["Bred in aquarium", "Wild rescued", "Transferred from aquarium", "Bred in partner facility", "Confiscated"]),
            "weight_kg": round(random.uniform(0.1, 800), 1) if animal_type in ("Shark", "Dolphin", "Beluga", "Crocodile", "Sea Turtle", "Manta Ray") else round(random.uniform(0.01, 5), 2),
            "length_cm": random.randint(5, 500),
            "color": random.choice(["Orange", "Blue", "Yellow", "Silver", "Grey", "Black", "Red", "Green", "Spotted", "Striped"]),
            "diet_type": random.choice(self.DIET_TYPES),
            "diet_details": random.choice(["Small fish", "Squid and krill", "Plankton", "Seaweed and algae", "Pellets", "Shrimp", "Mussels", "Fruit and vegetables"]),
            "feedings_per_day": random.randint(1, 5),
            "feeding_time_minutes": random.choice([5, 10, 15]),
            "daily_food_grams": random.randint(10, 2500),
            "health_status": random.choice(["excellent", "excellent", "good", "good", "under_treatment", "monitoring"]),
            "last_checkup_date": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "next_checkup_date": (date.today() + timedelta(days=random.randint(1, 90))).isoformat(),
            "veterinarian_name": self._person(),
            "medical_notes": random.choice(["", "", "Minor fin scrape", "Dental check done", "Shell treatment ongoing", "Eye drops course", "Healthy checkup"]),
            "quarantine_completed": random.choice([True, True, True, False]),
            "microchip_number": f"CHIP-{random.randint(1000000, 9999999)}" if random.choice([False, True]) else None,
            "male": random.choice(["Nemo", "Dory", "Bubbles", "Neptune", "Finn"]) if random.choice([False, True]) else None,
            "conservation_status": random.choice(self.CONSERVATION_STATUSES),
            "is_rescue": random.choice([False, False, True]),
            "rescue_story": random.choice(["", "", "Rescued from fishing net", "Confiscated from illegal trade", "Stranded on beach", "Rehabilitated and released"]),
            "training_level": random.choice(["None", "Hand feeding", "Target training", "Enrichment", "Show trained", "Interactive"]) if animal_type in ("Shark", "Manta Ray", "Sea Turtle", "Penguin", "Dolphin", "Beluga") else "None",
            "show_participant": random.choice([False, False, True]) if animal_type in ("Penguin", "Dolphin", "Beluga", "Shark", "Sea Turtle") else False,
            "released_to_wild": False,
            "tag": "Aquarium Resident",
            "notes": random.choice(["", "Loves enrichment", "Curious animal", "Gentle giant", "Feeding time favorite", "New arrival", "Rescue success story"]),
            "status": status or random.choice(["healthy", "healthy", "healthy", "healthy", "feeding", "treatment", "quarantine", "transferred", "deceased", "released"]),
        }

    @keyword("Generate Aquarium Visitor")
    def generate_aquarium_visitor(self, name=None, visitor_type=None, city=None, status=None):
        """Generates an aquarium visitor with type, preferences, history, membership, contacts and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``visitor_type`` (default ``None``): Optional visitor type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``visitor_type``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``school_name``, ``preferred_exhibit``, ``favorite_animal``, ``loves_touch_pool``, ``loves_shark_tunnel``, ``loves_feeding_show``, ``animal_interest``, ``prefers_audio_guide``, ``prefers_stroller``, ``wheelchair_user``, ``sensory_sensitive``, ``visits_count``, ``last_visit_date``, ``has_membership``, ``membership_tier``, ``loyalty_points``, ``birthday``, ``preferred_contact``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Aquarium Visitor |
        """
        name = name or self._person()
        visitor_type = visitor_type or random.choice(self.VISITOR_TYPES)
        if visitor_type not in self.VISITOR_TYPES:
            visitor_type = "Adult"
        city = city or random.choice(self.CITIES)
        age = random.randint(15, 70) if visitor_type == "Adult" else random.randint(3, 70)
        if visitor_type == "Child":
            age = random.randint(4, 12)
        if visitor_type == "Toddler":
            age = random.randint(1, 3)
        return {
            "visitor_id": f"aqvs_{secrets.token_hex(4)}",
            "visitor_number": f"AV-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "visitor_type": visitor_type,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"visitor_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "school_name": random.choice(["Al Noor International School", "Riyadh Schools", "Manarat Al Riyadh", "Jeddah Prep School"]) if visitor_type == "School Group" else None,
            "preferred_exhibit": random.choice(self.EXHIBIT_TYPES),
            "favorite_animal": random.choice(self.ANIMAL_TYPES),
            "loves_touch_pool": random.choice([False, True]),
            "loves_shark_tunnel": random.choice([False, True]),
            "loves_feeding_show": random.choice([False, True]),
            "animal_interest": random.choice(["Sharks", "Jellyfish", "Turtles", "Penguins", "Coral reefs", "Tropical fish", "Deep sea creatures"]),
            "prefers_audio_guide": random.choice([False, False, True]),
            "prefers_stroller": random.choice([False, False, True]),
            "wheelchair_user": random.choice([False, False, False, True]),
            "sensory_sensitive": random.choice([False, False, False, True]),
            "visits_count": random.randint(0, 30),
            "last_visit_date": (date.today() - timedelta(days=random.randint(1, 200))).isoformat(),
            "has_membership": random.choice([False, False, True]),
            "membership_tier": random.choice(self.MEMBERSHIP_TIERS) if random.choice([False, True]) else None,
            "loyalty_points": random.randint(0, 3000),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "Google", "School", "Hotel"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "Loves sharks", "School group organiser", "Family with kids", "Annual pass holder", "First visit", "Photography enthusiast"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
        }

    @keyword("Generate Aquarium Ticket Booking")
    def generate_aquarium_ticket_booking(self, aquarium=None, visitor=None, days_from_now=None, status=None):
        """Generates an aquarium ticket booking with tickets, extras, schedule, pricing, payment and status.

        Arguments:
        - ``aquarium`` (default ``None``): Optional aquarium value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``aquarium_id``, ``aquarium_name``, ``city``, ``visitor_id``, ``visitor_name``, ``visitor_phone``, ``visit_date``, ``time_slot``, ``start_at``, ``ticket_type``, ``adults_count``, ``children_count``, ``toddlers_count``, ``total_guests``, ``adult_price``, ``child_price``, ``toddler_price``, ``ticket_total``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``feeding_experience_booked``, ``audio_guide_booked``, ``dive_show_seat``, ``school_group``, ``birthday_visit``, ``wheelchair_accessible``, ``stroller_rented``, ``locker_number``, ``checked_in``, ``checked_in_at``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Aquarium Ticket Booking |
        """
        aquarium = aquarium or self.generate_aquarium()
        visitor = visitor or self.generate_aquarium_visitor(city=aquarium.get("city"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-3, 0, 0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(9, 19)
        total_guests = random.randint(1, 8)
        adults = random.randint(1, total_guests)
        children = max(0, total_guests - adults)
        toddlers = random.choice([0, 0, 1]) if children > 0 else 0
        child_count = max(0, children - toddlers)
        adult_price = float(aquarium.get("adult_ticket_price", 120))
        child_price = float(aquarium.get("child_ticket_price", 70))
        toddler_price = float(aquarium.get("toddler_ticket_price", 20))
        ticket_total = round(adults * adult_price + child_count * child_price + toddlers * toddler_price, 2)
        extras = []
        for desc, cost in random.sample([("Audio guide", 25), ("Feeding experience", float(aquarium.get("feeding_experience_price", 150))), ("Dive show seat", 75), ("Photo package", 60), ("Souvenir guidebook", 45), ("Locker", 15)], k=random.randint(0, 3)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        subtotal = round(ticket_total + extras_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "booking_id": f"aqbk_{secrets.token_hex(5)}",
            "booking_reference": f"AQB-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "aquarium_id": aquarium.get("aquarium_id"),
            "aquarium_name": aquarium.get("name"),
            "city": aquarium.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "visitor_phone": visitor.get("phone"),
            "visit_date": day.isoformat(),
            "time_slot": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "ticket_type": random.choice(["General Admission", "Family Package", "VIP Experience", "School Group", "Student Ticket", "Senior Ticket"]),
            "adults_count": adults,
            "children_count": child_count,
            "toddlers_count": toddlers,
            "total_guests": total_guests,
            "adult_price": adult_price,
            "child_price": child_price,
            "toddler_price": toddler_price,
            "ticket_total": ticket_total,
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "OCEAN10", "FAMILY15", "STUDENT20"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid"]),
            "booking_channel": random.choice(["Website", "App", "Walk-in", "Hotel Desk", "Group Sales", "Phone"]),
            "feeding_experience_booked": any("Feeding" in e["description"] for e in extras),
            "audio_guide_booked": any("Audio guide" in e["description"] for e in extras),
            "dive_show_seat": any("Dive show" in e["description"] for e in extras),
            "school_group": visitor.get("visitor_type") == "School Group" or random.choice([False, False, False, True]),
            "birthday_visit": random.choice([False, False, True]),
            "wheelchair_accessible": random.choice([True, True, False]) if random.choice([False, True]) else False,
            "stroller_rented": random.choice([False, False, True]),
            "locker_number": f"L-{random.randint(1, 500):03d}" if random.choice([False, True]) else None,
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(minutes=random.randint(5, 45))) if day <= date.today() and random.choice([False, True]) else None,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day <= date.today() else None,
            "notes": random.choice(["", "Family day", "School trip", "Birthday visit", "Feeding experience", "First visit", "Audio guide requested"]),
            "status": status or random.choice(self.TICKET_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Aquarium Membership")
    def generate_aquarium_membership(self, aquarium=None, visitor=None, tier=None, status=None):
        """Generates an aquarium membership with tier, price, benefits, usage, dates and status.

        Arguments:
        - ``aquarium`` (default ``None``): Optional aquarium value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``aquarium_id``, ``aquarium_name``, ``city``, ``visitor_id``, ``visitor_name``, ``phone``, ``tier``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_remaining``, ``auto_renew``, ``free_visits_included``, ``free_visits_used``, ``discount_percent``, ``feeding_experience_discount_percent``, ``gift_shop_discount_percent``, ``cafe_discount_percent``, ``free_audio_guide``, ``priority_entry``, ``free_guest_passes``, ``private_tour_discount``, ``birthday_perk``, ``free_photo``, ``family_members_count``, ``early_access_events``, ``loyalty_points``, ``total_saved``, ``payment_method``, ``payment_status``, ``status``, ``notes``, ``created_at``, ``Basic``, ``Silver``, ``Gold``, ``VIP``, ``Family``, ``Student``, ``Senior``, ``Annual Pass``.

        Example:
        | ${result}= | Generate Aquarium Membership |
        """
        aquarium = aquarium or self.generate_aquarium()
        visitor = visitor or self.generate_aquarium_visitor(city=aquarium.get("city"))
        tier = tier or random.choice(self.MEMBERSHIP_TIERS)
        if tier not in self.MEMBERSHIP_TIERS:
            tier = "Basic"
        price_map = {"Basic": 249, "Silver": 399, "Gold": 599, "VIP": 999, "Family": 899, "Student": 199, "Senior": 179, "Annual Pass": 699}
        price = round(float(price_map.get(tier, 399)) * random.uniform(0.95, 1.08), 2)
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.choice([90, 180, 365]))
        return {
            "membership_id": f"aqms_{secrets.token_hex(5)}",
            "membership_number": f"AQM-{random.randint(100000, 999999)}",
            "aquarium_id": aquarium.get("aquarium_id"),
            "aquarium_name": aquarium.get("name"),
            "city": aquarium.get("city"),
            "visitor_id": visitor.get("visitor_id"),
            "visitor_name": visitor.get("name"),
            "phone": visitor.get("phone"),
            "tier": tier,
            "price": price,
            "currency": "SAR",
            "billing_cycle": random.choice(["Monthly", "Annual", "Annual", "One-time"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "auto_renew": random.choice([True, True, False]),
            "free_visits_included": {"Basic": 2, "Silver": 4, "Gold": 8, "VIP": 999, "Family": 8, "Student": 4, "Senior": 4, "Annual Pass": 999}.get(tier, 4),
            "free_visits_used": random.randint(0, 6),
            "discount_percent": {"Basic": 5, "Silver": 10, "Gold": 15, "VIP": 20, "Family": 15, "Student": 10, "Senior": 10, "Annual Pass": 15}.get(tier, 10),
            "feeding_experience_discount_percent": random.choice([0, 10, 15, 20]),
            "gift_shop_discount_percent": random.choice([0, 5, 10, 15]),
            "cafe_discount_percent": random.choice([0, 5, 10]),
            "free_audio_guide": tier in ("Gold", "VIP", "Family", "Annual Pass") or random.choice([False, True]),
            "priority_entry": tier in ("Gold", "VIP", "Annual Pass"),
            "free_guest_passes": random.randint(0, 4),
            "private_tour_discount": random.choice([0, 10, 20]),
            "birthday_perk": random.choice([True, True, False]),
            "free_photo": random.choice([False, False, True]),
            "family_members_count": random.randint(2, 5) if tier == "Family" else 1,
            "early_access_events": tier in ("VIP", "Annual Pass") or random.choice([False, False, True]),
            "loyalty_points": random.randint(0, 4000),
            "total_saved": round(random.uniform(0, 1500), 2),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "past_due"]),
            "status": status or ("expired" if end < date.today() else random.choice(["active", "active", "active", "paused", "cancelled", "pending"])),
            "notes": random.choice(["", "Loves sharks", "Family membership", "Annual pass holder", "VIP member", "Feeding experience regular", "School teacher"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 200))),
        }

    @keyword("Generate Aquarium Feeding Session")
    def generate_aquarium_feeding_session(self, aquarium=None, exhibit=None, keeper_name=None, days_from_now=None, status=None):
        """Generates an aquarium feeding session with exhibit, keeper, food, schedule, capacity and status.

        Arguments:
        - ``aquarium`` (default ``None``): Optional aquarium value; the default or a generated value is used when omitted.
        - ``exhibit`` (default ``None``): Optional exhibit value; the default or a generated value is used when omitted.
        - ``keeper_name`` (default ``None``): Optional keeper name override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``aquarium_id``, ``aquarium_name``, ``city``, ``exhibit_id``, ``exhibit_name``, ``exhibit_type``, ``keeper_name``, ``keeper_role``, ``session_date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``feeding_type``, ``target_animals``, ``food_type``, ``food_weight_kg``, ``feeding_duration_minutes``, ``diver_in_tank``, ``divers_count``, ``microphone_commentary``, ``audience_capacity``, ``audience_booked``, ``audience_spots_remaining``, ``included_with_admission``, ``premium_price``, ``photos_allowed``, ``flash_photography_allowed``, ``video_recorded``, ``weather_affected``, ``animal_participation_count``, ``keeper_notes``, ``rating``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Aquarium Feeding Session |
        """
        aquarium = aquarium or self.generate_aquarium()
        exhibit = exhibit or self.generate_aquarium_exhibit(aquarium=aquarium)
        keeper_name = keeper_name or self._person()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7]))
        hour = random.choice([9, 10, 11, 12, 13, 14, 15, 16, 17])
        duration = random.choice([10, 15, 20, 30])
        capacity = random.randint(20, 200)
        booked = random.randint(0, capacity)
        start = datetime(day.year, day.month, day.day, hour, 30 if random.choice([False, True]) else 0, tzinfo=timezone.utc)
        return {
            "session_id": f"aqfs_{secrets.token_hex(5)}",
            "session_code": f"AQF-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "aquarium_id": aquarium.get("aquarium_id"),
            "aquarium_name": aquarium.get("name"),
            "city": aquarium.get("city"),
            "exhibit_id": exhibit.get("exhibit_id"),
            "exhibit_name": exhibit.get("name"),
            "exhibit_type": exhibit.get("exhibit_type"),
            "keeper_name": keeper_name,
            "keeper_role": random.choice(["Aquarist", "Senior Aquarist", "Marine Biologist", "Dive Supervisor"]),
            "session_date": day.isoformat(),
            "start_time": start.strftime("%H:%M"),
            "start_at": self._iso(start),
            "end_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "feeding_type": random.choice(["Public feeding show", "Diver feeding", "Surface feeding", "Hand feeding", "Enrichment feeding", "Keeper talk"]),
            "target_animals": random.sample(exhibit.get("featured_animals", self.ANIMAL_TYPES), k=min(len(exhibit.get("featured_animals", self.ANIMAL_TYPES)), random.randint(1, 3))),
            "food_type": random.choice(["Small fish", "Squid", "Krill", "Shrimp", "Pellets", "Algae sheets", "Mussels", "Fruit and vegetables"]),
            "food_weight_kg": round(random.uniform(1, 80), 1),
            "feeding_duration_minutes": random.choice([5, 10, 15, 20]),
            "diver_in_tank": random.choice([False, False, True]),
            "divers_count": random.randint(1, 3) if random.choice([False, True]) else 0,
            "microphone_commentary": random.choice([True, True, False]),
            "audience_capacity": capacity,
            "audience_booked": booked,
            "audience_spots_remaining": capacity - booked,
            "included_with_admission": random.choice([True, True, False]),
            "premium_price": round(random.uniform(50, 250), 2) if random.choice([False, True]) else 0.0,
            "photos_allowed": random.choice([True, True, False]),
            "flash_photography_allowed": False,
            "video_recorded": random.choice([False, False, True]),
            "weather_affected": False,
            "animal_participation_count": random.randint(1, 20),
            "keeper_notes": random.choice(["", "Sharks responded quickly", "Turtles very active", "Feeding went smoothly", "One penguin shy", "Great audience reaction", "Need extra food"]),
            "rating": random.choice([None, None, 4, 5, 5]) if day <= date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Popular feeding show", "Diver feeding", "Great for kids", "Premium experience", "Keeper talk included"]),
        }

    @keyword("Generate Aquarium Event Booking")
    def generate_aquarium_event_booking(self, aquarium=None, host_name=None, event_type=None, days_from_now=None, status=None):
        """Generates an aquarium private event booking with venue, guests, catering, schedule, pricing and status.

        Arguments:
        - ``aquarium`` (default ``None``): Optional aquarium value; the default or a generated value is used when omitted.
        - ``host_name`` (default ``None``): Optional host name override; a realistic value is chosen when omitted.
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``aquarium_id``, ``aquarium_name``, ``city``, ``host_name``, ``host_phone``, ``host_email``, ``event_type``, ``organization``, ``event_date``, ``start_time``, ``start_at``, ``end_time``, ``duration_hours``, ``venue``, ``guests_count``, ``children_count``, ``private_access``, ``exclusive_after_hours``, ``guided_tour``, ``feeding_session_included``, ``animal_meet``, ``cake_allowed``, ``catering_style``, ``catering_total``, ``venue_fee``, ``extras``, ``extras_total``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``event_manager``, ``av_equipment``, ``decorations``, ``photos_allowed``, ``waivers_signed``, ``checked_in``, ``satisfaction_rating``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Aquarium Event Booking |
        """
        aquarium = aquarium or self.generate_aquarium()
        host_name = host_name or self._person()
        event_type = event_type or random.choice(["Birthday Party", "Corporate Dinner", "School Field Trip", "Private Tour", "Wedding Proposal", "Family Reunion", "VIP Reception", "Product Launch", "Sleepover"])
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([1, 2, 3, 5, 7, 14, 21, 30]))
        hour = random.choice([9, 10, 11, 12, 15, 16, 17, 18, 19, 20, 21])
        guests = random.randint(10, 150)
        venue = random.choice(["Shark Tunnel", "Coral Reef Hall", "Jellyfish Gallery", "Underwater Restaurant", "Education Room", "Private Gallery", "Glass Tunnel"])
        duration = random.choice([2, 3, 4, 5])
        base_rate = random.uniform(2000, 15000)
        venue_fee = round(base_rate, 2)
        per_person = round(random.uniform(45, 180), 2)
        catering_total = round(per_person * guests, 2) if event_type not in ("Private Tour", "Sleepover") else 0.0
        extras = []
        for desc, cost in random.sample([("Guide for group", 600), ("Feeding session", 1200), ("Photographer", 1500), ("Decorations", 900), ("Souvenir gift bags", 700), ("Private dive show", 2000), ("AV equipment", 800)], k=random.randint(0, 3)):
            extras.append({"description": desc, "price": float(cost)})
        extras_total = round(sum(e["price"] for e in extras), 2)
        subtotal = round(venue_fee + catering_total + extras_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * random.choice([0.25, 0.5, 1.0]), 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "event_id": f"aqev_{secrets.token_hex(5)}",
            "event_code": f"AQE-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "aquarium_id": aquarium.get("aquarium_id"),
            "aquarium_name": aquarium.get("name"),
            "city": aquarium.get("city"),
            "host_name": host_name,
            "host_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "host_email": f"event_{secrets.token_hex(3)}@example.sa",
            "event_type": event_type,
            "organization": random.choice([None, None, "Gulf Tech", "Saudi Retail Group", "Local School", "University"]) if event_type in ("Corporate Dinner", "School Field Trip", "Product Launch") else None,
            "event_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "end_time": (start + timedelta(hours=duration)).strftime("%H:%M"),
            "duration_hours": duration,
            "venue": venue,
            "guests_count": guests,
            "children_count": random.randint(0, guests) if event_type in ("Birthday Party", "School Field Trip", "Family Reunion") else 0,
            "private_access": random.choice([True, True, False]),
            "exclusive_after_hours": hour >= 20 or random.choice([False, False, True]),
            "guided_tour": random.choice([True, True, False]),
            "feeding_session_included": any("Feeding" in e["description"] for e in extras) or random.choice([False, False, True]),
            "animal_meet": random.choice([False, False, True]),
            "cake_allowed": event_type == "Birthday Party" or random.choice([False, False, True]),
            "catering_style": random.choice(["Buffet", "Set menu", "Finger food", "Canapés", "No catering"]),
            "catering_total": catering_total,
            "venue_fee": venue_fee,
            "extras": extras,
            "extras_total": extras_total,
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": "paid" if deposit >= total else ("partial" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "event_manager": self._person(),
            "av_equipment": any("AV" in e["description"] for e in extras),
            "decorations": any("Decorations" in e["description"] for e in extras),
            "photos_allowed": random.choice([True, True, False]),
            "waivers_signed": random.choice([True, True, False]),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "status": status or ("completed" if day < date.today() else random.choice(["pending", "confirmed", "confirmed", "confirmed", "deposit_paid", "completed", "cancelled"])),
            "notes": random.choice(["", "Birthday party", "Corporate dinner", "Private tour", "Sleepover event", "School field trip", "Catering required"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
        }
