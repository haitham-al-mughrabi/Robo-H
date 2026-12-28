import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ZooDataGenerator:
    """
    Robot Framework library for zoo/wildlife-park test data: animals, enclosures,
    feeding schedules, veterinary checks, tickets, visitor feedback and keeper
    shifts.

    Examples:
    | ${animal}= | Generate Zoo Animal | species="Lion" |
    | ${enclosure}= | Generate Animal Enclosure | enclosure_type="Savanna" |
    | ${feeding}= | Generate Feeding Schedule | animal=${animal} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ANIMAL_GROUPS = ["Mammal", "Bird", "Reptile", "Amphibian", "Fish", "Invertebrate"]
    ENCLOSURE_TYPES = ["Savanna", "Rainforest", "Desert", "Aviary", "Aquarium", "Reptile House", "Primate Island", "Big Cat Habitat", "Petting Zoo", "Night House", "Arctic Zone"]
    ANIMALS = [
        ("Lion", "Panthera leo", "Mammal"), ("African Elephant", "Loxodonta africana", "Mammal"),
        ("Giraffe", "Giraffa camelopardalis", "Mammal"), ("Zebra", "Equus quagga", "Mammal"),
        ("Arabian Oryx", "Oryx leucoryx", "Mammal"), ("Cheetah", "Acinonyx jubatus", "Mammal"),
        ("Flamingo", "Phoenicopterus roseus", "Bird"), ("Macaw", "Ara ararauna", "Bird"),
        ("Peacock", "Pavo cristatus", "Bird"), ("Nile Crocodile", "Crocodylus niloticus", "Reptile"),
        ("Desert Monitor", "Varanus griseus", "Reptile"), ("Green Iguana", "Iguana iguana", "Reptile"),
        ("Desert Hedgehog", "Paraechinus aethiopicus", "Mammal"), ("Sand Cat", "Felis margarita", "Mammal"),
        ("Sea Turtle", "Chelonia mydas", "Reptile"), ("Clownfish", "Amphiprion bicinctus", "Fish"),
        ("Dromedary Camel", "Camelus dromedarius", "Mammal"), ("Ostrich", "Struthio camelus", "Bird"),
        ("Chimpanzee", "Pan troglodytes", "Mammal"), ("Meerkat", "Suricata suricatta", "Mammal"),
    ]
    DIETS = ["Carnivore", "Herbivore", "Omnivore", "Insectivore", "Frugivore", "Piscivore"]
    FOODS = ["Beef", "Chicken", "Fish", "Hay", "Fruits", "Vegetables", "Leaves", "Pellets", "Insects", "Bamboo", "Seeds", "Milk formula"]
    CONSERVATION_STATUSES = ["Least Concern", "Near Threatened", "Vulnerable", "Endangered", "Critically Endangered", "Extinct in the Wild", "Data Deficient"]
    TICKET_TYPES = {"Adult": 60, "Child": 30, "Senior": 30, "Family": 180, "Student": 40, "VIP": 250, "Annual Pass": 350}
    TICKET_STATUSES = ["issued", "issued", "validated", "used", "expired", "cancelled", "refunded"]
    KEEPER_SECTIONS = ["Savanna", "Big Cats", "Aviary", "Aquarium", "Reptile House", "Primates", "Petting Zoo", "Nursery", "Night House"]
    SHIFTS = ["Morning", "Afternoon", "Night"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "AlUla", "Makkah", "Madinah"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani"]
    ANIMAL_NAMES = ["Simba", "Nala", "Leo", "Luna", "Milo", "Zara", "Kofi", "Sahara", "Majed", "Noor", "Sultan", "Layla", "Rocky", "Daisy", "Pasha"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ZooDataGenerator.FIRST_NAMES)} {random.choice(ZooDataGenerator.LAST_NAMES)}"

    @keyword("Get Zoo Animal Groups")
    def get_zoo_animal_groups(self):
        """Returns supported animal groups.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Zoo Animal Groups |
        """
        return list(self.ANIMAL_GROUPS)

    @keyword("Get Enclosure Types")
    def get_enclosure_types(self):
        """Returns supported enclosure types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Enclosure Types |
        """
        return list(self.ENCLOSURE_TYPES)

    @keyword("Generate Zoo Animal")
    def generate_zoo_animal(self, name=None, species=None, group=None, age_years=None, sex=None, enclosure=None):
        """Generates a zoo animal record with species, age, diet, origin and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``species`` (default ``None``): Optional fish species override.
        - ``group`` (default ``None``): Optional group value; the default or a generated value is used when omitted.
        - ``age_years`` (default ``None``): Optional duration/value for age years; generated when omitted.
        - ``sex`` (default ``None``): Optional sex value; the default or a generated value is used when omitted.
        - ``enclosure`` (default ``None``): Optional enclosure value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``animal_id``, ``animal_code``, ``name``, ``species``, ``scientific_name``, ``group``, ``sex``, ``birth_date``, ``age_years``, ``age_months``, ``weight_kg``, ``height_cm``, ``color``, ``origin``, ``birth_location``, ``arrival_date``, ``enclosure_id``, ``enclosure_type``, ``diet_type``, ``fed_per_day``, ``microchip``, ``ring_number``, ``identifying_marks``, ``conservation_status``, ``protected_species``, ``temperament``, ``trainable``, ``on_public_display``, ``health_status``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Zoo Animal |
        """
        if species:
            found = next((a for a in self.ANIMALS if species.lower() in a[0].lower() or species.lower() == a[1].lower()), None)
            if found:
                common, scientific, animal_group = found
            else:
                common, scientific, animal_group = species, species, group or random.choice(self.ANIMAL_GROUPS)
        else:
            common, scientific, animal_group = random.choice(self.ANIMALS)
        years = int(age_years) if age_years is not None else random.choice([1, 2, 3, 5, 8, 12, 18, 25])
        birth = date.today() - timedelta(days=years * 365 + random.randint(0, 300))
        sex = sex or random.choice(["male", "female"])
        enclosure = enclosure or random.choice(self.ENCLOSURE_TYPES)
        diet = {"Lion": "Carnivore", "Cheetah": "Carnivore", "Nile Crocodile": "Carnivore", "Sea Turtle": "Omnivore", "Clownfish": "Omnivore", "Giraffe": "Herbivore", "Zebra": "Herbivore", "Arabian Oryx": "Herbivore"}.get(common, random.choice(self.DIETS))
        return {
            "animal_id": f"zoo_{secrets.token_hex(4)}",
            "animal_code": f"Z-{random.randint(10000, 99999)}",
            "name": name or random.choice(self.ANIMAL_NAMES),
            "species": common,
            "scientific_name": scientific,
            "group": animal_group,
            "sex": sex,
            "birth_date": birth.isoformat(),
            "age_years": years,
            "age_months": years * 12 + random.randint(0, 11),
            "weight_kg": round(random.uniform(0.2, 4500), 2),
            "height_cm": round(random.uniform(15, 520), 1),
            "color": random.choice(["Golden", "Brown", "Black", "White", "Grey", "Spotted", "Striped", "Green", "Orange"]),
            "origin": random.choice(["Wild caught", "Captive born", "Born in zoo", "Rescued", "Transferred", "Loaned"]),
            "birth_location": random.choice(["Riyadh Zoo", "Jeddah Zoo", "Wild", "Partner Zoo", "Conservation Center", "Unknown"]),
            "arrival_date": (date.today() - timedelta(days=random.randint(30, 4000))).isoformat(),
            "enclosure_id": f"enc_{secrets.token_hex(3)}",
            "enclosure_type": enclosure,
            "diet_type": diet,
            "fed_per_day": random.choice([1, 2, 2, 3]),
            "microchip": f"CHIP-{random.randint(100000000000, 999999999999)}" if animal_group == "Mammal" else None,
            "ring_number": f"RING-{random.randint(10000, 99999)}" if animal_group == "Bird" else None,
            "identifying_marks": random.choice(["None", "Notch on left ear", "White patch on chest", "Scar on tail", "Radio collar"]),
            "conservation_status": random.choice(self.CONSERVATION_STATUSES),
            "protected_species": random.choice([True, False]),
            "temperament": random.choice(["calm", "calm", "playful", "shy", "aggressive", "curious", "territorial"]),
            "trainable": random.choice([True, False]),
            "on_public_display": random.choice([True, True, True, False]),
            "health_status": random.choice(["healthy", "healthy", "healthy", "under_treatment", "monitoring", "quarantined"]),
            "status": random.choice(["active", "active", "active", "on_loan", "retired", "transferred", "deceased"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1500))),
        }

    @keyword("Generate Animal Enclosure")
    def generate_animal_enclosure(self, name=None, enclosure_type=None, area_sqm=None, capacity=None, status=None):
        """Generates an animal enclosure with size, climate, features, capacity and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``enclosure_type`` (default ``None``): Optional enclosure type override; a realistic value is chosen when omitted.
        - ``area_sqm`` (default ``None``): Optional area in square metres.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``enclosure_id``, ``enclosure_code``, ``name``, ``enclosure_type``, ``zone``, ``area_sqm``, ``volume_m3``, ``water_volume_liters``, ``capacity``, ``current_animals``, ``temperature_c``, ``humidity_percent``, ``water_temperature_c``, ``lighting``, ``barriers``, ``visitor_viewing``, ``features``, ``enrichment_items``, ``accessible``, ``last_inspection_date``, ``next_inspection_date``, ``cleaner``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Animal Enclosure |
        """
        enclosure_type = enclosure_type or random.choice(self.ENCLOSURE_TYPES)
        if enclosure_type not in self.ENCLOSURE_TYPES:
            raise ValueError(f"Unsupported enclosure_type '{enclosure_type}'")
        area = float(area_sqm) if area_sqm is not None else round(random.uniform(50, 8000), 1)
        cap = int(capacity) if capacity is not None else max(1, int(area / random.uniform(25, 200)))
        water_based = enclosure_type in ("Aquarium", "Rainforest") and random.choice([True, False])
        return {
            "enclosure_id": f"enc_{secrets.token_hex(4)}",
            "enclosure_code": f"EN-{random.randint(100, 999)}",
            "name": name or f"{enclosure_type} {random.choice(['Zone', 'Habitat', 'House', 'Island', 'Valley', 'Reserve'])} {random.randint(1, 20)}",
            "enclosure_type": enclosure_type,
            "zone": random.choice(["North Area", "South Area", "Central Area", "Kids Area", "Indoor Pavilion", "Outdoor Area"]),
            "area_sqm": area,
            "volume_m3": round(area * random.uniform(3, 12), 1) if water_based else None,
            "water_volume_liters": round(area * random.uniform(50, 400), 0) if water_based else None,
            "capacity": cap,
            "current_animals": random.randint(0, cap),
            "temperature_c": random.randint(10, 34),
            "humidity_percent": random.randint(35, 90),
            "water_temperature_c": round(random.uniform(18, 28), 1) if water_based else None,
            "lighting": random.choice(["Natural", "Natural + UV", "Artificial day/night", "Heated lamp", "LED"]),
            "barriers": random.choice(["Glass", "Moats", "Fencing", "Mesh", "Acrylic tunnel", "Mixed"]),
            "visitor_viewing": random.choice(["Glass panels", "Viewing deck", "Underwater tunnel", "Walk-through aviary", "Elevated walkway", "Fence"]),
            "features": random.sample(["Pool", "Climbing structures", "Shelter", "Heating rocks", "Nesting boxes", "Shade trees", "Feeding station", "Misting system"], k=random.randint(2, 5)),
            "enrichment_items": random.sample(["Hanging feeders", "Puzzle boxes", "Mirrors", "Scent trails", "Balls", "Perches", "Digging area"], k=random.randint(1, 4)),
            "accessible": random.choice([True, True, False]),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(1, 60))).isoformat(),
            "next_inspection_date": (date.today() + timedelta(days=random.randint(1, 45))).isoformat(),
            "cleaner": self._person(),
            "status": status or random.choice(["operational", "operational", "operational", "maintenance", "cleaning", "closed"]),
            "notes": random.choice(["", "Needs shade repair", "Pool filter replaced", "New enrichment added", "Security camera installed"]),
        }

    @keyword("Generate Feeding Schedule")
    def generate_feeding_schedule(self, animal=None, keeper_name=None, feed_date=None, status=None):
        """Generates a feeding schedule with food items, amounts, times and status.

        Arguments:
        - ``animal`` (default ``None``): Optional animal value; the default or a generated value is used when omitted.
        - ``keeper_name`` (default ``None``): Optional keeper name override; a realistic value is chosen when omitted.
        - ``feed_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``feeding_id``, ``schedule_number``, ``animal_id``, ``animal_name``, ``species``, ``enclosure_id``, ``enclosure_type``, ``feeding_date``, ``diet_type``, ``food_items``, ``total_food_kg``, ``total_calories``, ``feeds_planned``, ``feeds``, ``feeds_completed``, ``supplements``, ``feeding_method``, ``keeper_name``, ``veterinary_approval``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Feeding Schedule |
        """
        animal = animal or self.generate_zoo_animal()
        keeper_name = keeper_name or self._person()
        day = date.fromisoformat(str(feed_date)[:10]) if feed_date else date.today()
        diet = animal.get("diet_type", "Herbivore")
        if diet == "Carnivore":
            foods = random.sample(["Beef", "Chicken", "Fish"], k=random.randint(1, 2))
        elif diet == "Herbivore":
            foods = random.sample(["Hay", "Fruits", "Vegetables", "Leaves", "Pellets"], k=random.randint(2, 4))
        else:
            foods = random.sample(self.FOODS, k=random.randint(2, 4))
        items = []
        total_kg = 0.0
        for food in foods:
            kg = round(random.uniform(0.2, 12.0) * (0.3 if animal.get("weight_kg", 10) < 5 else 1.0), 2)
            total_kg += kg
            items.append({"food": food, "quantity_kg": kg, "calories": int(kg * random.uniform(900, 2500))})
        feeds = []
        for feed_time in random.sample(["07:00", "09:00", "11:30", "14:00", "16:30", "18:00"], k=min(int(animal.get("fed_per_day", 2)), 3)):
            feeds.append({"time": feed_time, "fed": random.choice([True, True, False]), "keeper": keeper_name, "notes": random.choice(["", "Ate well", "Left some food", "Supplements added"])})
        return {
            "feeding_id": f"fed_{secrets.token_hex(4)}",
            "schedule_number": f"FS-{day.year}-{random.randint(1000, 9999)}",
            "animal_id": animal.get("animal_id"),
            "animal_name": animal.get("name"),
            "species": animal.get("species"),
            "enclosure_id": animal.get("enclosure_id"),
            "enclosure_type": animal.get("enclosure_type"),
            "feeding_date": day.isoformat(),
            "diet_type": diet,
            "food_items": items,
            "total_food_kg": round(total_kg, 2),
            "total_calories": sum(item["calories"] for item in items),
            "feeds_planned": len(feeds),
            "feeds": feeds,
            "feeds_completed": sum(1 for feed in feeds if feed["fed"]),
            "supplements": random.sample(["Vitamin supplement", "Calcium", "Omega 3", "Probiotic", "None"], k=random.randint(1, 2)),
            "feeding_method": random.choice(["Scatter feeding", "Puzzle feeder", "Hand feeding", "Station feeding", "Enrichment ball"]),
            "keeper_name": keeper_name,
            "veterinary_approval": random.choice([True, True, False]),
            "status": status or random.choice(["planned", "in_progress", "completed", "completed", "partially_completed", "missed"]),
            "notes": random.choice(["", "Monitor appetite", "New diet trial", "Feed before public opening", "Reduce portion due to weight"]),
        }

    @keyword("Generate Veterinary Check")
    def generate_veterinary_check(self, animal=None, vet_name=None, check_date=None, status=None):
        """Generates a zoo veterinary check with vitals, condition score and follow-up.

        Arguments:
        - ``animal`` (default ``None``): Optional animal value; the default or a generated value is used when omitted.
        - ``vet_name`` (default ``None``): Optional vet name override; a realistic value is chosen when omitted.
        - ``check_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``check_id``, ``check_number``, ``animal_id``, ``animal_name``, ``species``, ``enclosure_id``, ``check_date``, ``vet_name``, ``check_type``, ``weight_kg``, ``temperature_c``, ``heart_rate_bpm``, ``respiratory_rate``, ``body_condition_score``, ``hydration``, ``eyes``, ``coat_feathers``, ``dental``, ``mobility``, ``behavior``, ``findings``, ``treatment``, ``medication``, ``isolation_required``, ``next_check_date``, ``next_check_reason``, ``cleared_for_transfer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Veterinary Check |
        """
        animal = animal or self.generate_zoo_animal()
        day = date.fromisoformat(str(check_date)[:10]) if check_date else date.today() - timedelta(days=random.randint(0, 30))
        weight = round(float(animal.get("weight_kg", 50)) * random.uniform(0.95, 1.05), 2)
        score = random.choice([3, 4, 4, 4, 5])
        issue = random.choice(["None", "None", "None", "Mild dehydration", "Dental wear", "Skin infection", "Lameness", "Respiratory infection", "Eye discharge", "Overweight"])
        treatment = "None" if issue == "None" else random.choice(["Antibiotics course", "Wound cleaning and dressing", "Fluid therapy", "Dental treatment", "Isolation for 7 days", "Pain relief", "Supplement added to diet", "Special feeding plan"])
        next_days = random.choice([7, 14, 30, 90, 180])
        return {
            "check_id": f"vet_{secrets.token_hex(4)}",
            "check_number": f"VC-{day.year}-{random.randint(1000, 9999)}",
            "animal_id": animal.get("animal_id"),
            "animal_name": animal.get("name"),
            "species": animal.get("species"),
            "enclosure_id": animal.get("enclosure_id"),
            "check_date": day.isoformat(),
            "vet_name": vet_name or f"Dr. {self._person()}",
            "check_type": random.choice(["Routine Check", "Annual Exam", "Vaccination", "Injury Follow-Up", "Pre-Transfer Exam", "Enrichment Assessment", "Dental Check"]),
            "weight_kg": weight,
            "temperature_c": round(random.uniform(36.0, 39.5), 1),
            "heart_rate_bpm": random.randint(40, 160),
            "respiratory_rate": random.randint(12, 50),
            "body_condition_score": score,
            "hydration": random.choice(["normal", "normal", "normal", "mild dehydration"]),
            "eyes": random.choice(["clear", "clear", "mild discharge"]),
            "coat_feathers": random.choice(["good", "good", "poor", "moulting"]),
            "dental": random.choice(["good", "good", "mild wear", "needs cleaning"]),
            "mobility": random.choice(["normal", "normal", "mild stiffness", "limping"]),
            "behavior": random.choice(["calm", "calm", "alert", "stress", "cooperative", "difficult"]),
            "findings": issue,
            "treatment": treatment,
            "medication": random.choice(["", "", "Antibiotic injection", "Topical ointment", "Oral tablets", "Eye drops"]),
            "isolation_required": issue in ("Respiratory infection", "Skin infection") or random.choice([False, False]),
            "next_check_date": (day + timedelta(days=next_days)).isoformat(),
            "next_check_reason": random.choice(["Follow-up", "Annual check", "Vaccination booster", "Weight monitoring"]),
            "cleared_for_transfer": issue == "None" and random.choice([True, False]),
            "status": status or ("healthy" if issue == "None" else random.choice(["treatment_required", "monitoring", "follow_up", "closed"])),
            "notes": random.choice(["", "Improving", "Continue monitoring", "Keep separate from group", "Diet adjusted"]),
        }

    @keyword("Generate Zoo Ticket")
    def generate_zoo_ticket(self, visitor_name=None, ticket_type=None, quantity=None, visit_date=None, status=None):
        """Generates a zoo ticket order with ticket type, quantity, total and QR.

        Arguments:
        - ``visitor_name`` (default ``None``): Optional visitor name override.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``order_number``, ``visitor_name``, ``visitor_phone``, ``ticket_type``, ``quantity``, ``adults``, ``children``, ``visit_date``, ``entry_time``, ``valid_until``, ``unit_price``, ``subtotal``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``qr_code``, ``gate``, ``includes_parking``, ``includes_guide``, ``add_ons``, ``status``, ``purchased_at``, ``notes``.

        Example:
        | ${result}= | Generate Zoo Ticket |
        """
        ticket_type = ticket_type or random.choice(list(self.TICKET_TYPES.keys()))
        if ticket_type not in self.TICKET_TYPES:
            ticket_type = "Adult"
        qty = int(quantity) if quantity is not None else random.choice([1, 2, 2, 3, 4, 5, 8, 10])
        day = date.fromisoformat(str(visit_date)[:10]) if visit_date else date.today() + timedelta(days=random.choice([0, 0, 1, 2, 3, 5, 7]))
        unit = float(self.TICKET_TYPES[ticket_type])
        subtotal = round(unit * qty, 2)
        vat = round(subtotal * 0.15, 2)
        return {
            "ticket_id": f"ztk_{secrets.token_hex(5)}",
            "order_number": f"ZOO-{day.year}-{random.randint(100000, 999999)}",
            "visitor_name": visitor_name or self._person(),
            "visitor_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "ticket_type": ticket_type,
            "quantity": qty,
            "adults": qty if ticket_type == "Adult" else (2 if ticket_type == "Family" else 1),
            "children": max(0, qty - 1) if ticket_type == "Family" else 0,
            "visit_date": day.isoformat(),
            "entry_time": random.choice(["08:30", "09:00", "10:00", "11:00", "14:00", "15:30"]),
            "valid_until": f"{day.isoformat()}T18:00:00+03:00",
            "unit_price": unit,
            "subtotal": subtotal,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Cash", "Credit Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending"]),
            "qr_code": f"ZQR-{secrets.token_hex(6).upper()}",
            "gate": random.choice(["Main Gate", "North Gate", "Group Gate", "VIP Entrance"]),
            "includes_parking": random.choice([True, False]),
            "includes_guide": ticket_type == "VIP" or random.choice([False, False, True]),
            "add_ons": random.sample(["Animal feeding experience", "Train ride", "Souvenir map", "Lunch voucher", "Giraffe encounter", "Behind-the-scenes tour"], k=random.randint(0, 2)),
            "status": status or random.choice(self.TICKET_STATUSES),
            "purchased_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
            "notes": random.choice(["", "School group", "Birthday party", "Wheelchair user in group", "Stroller needed"]),
        }

    @keyword("Generate Zoo Visitor Feedback")
    def generate_zoo_visitor_feedback(self, visitor_name=None, rating=None, ticket=None):
        """Generates visitor feedback with overall and category ratings, comments and response.

        Arguments:
        - ``visitor_name`` (default ``None``): Optional visitor name override.
        - ``rating`` (default ``None``): Optional review/test rating override.
        - ``ticket`` (default ``None``): Optional ticket value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``feedback_id``, ``visitor_name``, ``ticket_id``, ``visit_date``, ``rating``, ``animals_rating``, ``cleanliness_rating``, ``staff_rating``, ``value_rating``, ``facilities_rating``, ``favorite_exhibit``, ``comment``, ``recommended``, ``would_visit_again``, ``visited_with_children``, ``group_size``, ``wait_time_minutes``, ``submitted_at``, ``response_from_zoo``, ``status``.

        Example:
        | ${result}= | Generate Zoo Visitor Feedback |
        """
        rating = int(rating) if rating is not None else random.choice([2, 3, 4, 4, 5, 5, 5])
        ticket = ticket or self.generate_zoo_ticket()
        verdicts = {
            1: ["Very disappointed with the visit.", "Most exhibits were closed and staff were unhelpful."],
            2: ["Some exhibits were nice but queues were long.", "Needs better signage and more food options."],
            3: ["Nice day out with the family.", "Good variety of animals but a bit crowded."],
            4: ["Great experience for the kids!", "Loved the enclosures and the staff were friendly."],
            5: ["Absolutely amazing visit!", "The animals look well cared for and the park is beautiful."],
        }
        return {
            "feedback_id": f"zfb_{secrets.token_hex(4)}",
            "visitor_name": visitor_name or ticket.get("visitor_name"),
            "ticket_id": ticket.get("ticket_id"),
            "visit_date": ticket.get("visit_date", date.today().isoformat()),
            "rating": rating,
            "animals_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "cleanliness_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "staff_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "value_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "facilities_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "favorite_exhibit": random.choice(["Lion Habitat", "Giraffe Feeding", "Aquarium", "Aviary", "Reptile House", "Petting Zoo", "Elephant Zone", "Arabian Oryx"]),
            "comment": random.choice(verdicts.get(rating, verdicts[4])),
            "recommended": rating >= 4,
            "would_visit_again": rating >= 3,
            "visited_with_children": random.choice([True, True, False]),
            "group_size": random.randint(1, 8),
            "wait_time_minutes": random.randint(0, 45),
            "submitted_at": self._iso(self._now() - timedelta(days=random.randint(0, 15))),
            "response_from_zoo": random.choice([None, None, "Thank you for visiting!", "We appreciate your feedback and will share it with the team.", "We are sorry to hear this, please contact us."]),
            "status": random.choice(["published", "published", "pending_review", "hidden"]),
        }

    @keyword("Generate Zookeeper Shift")
    def generate_zookeeper_shift(self, keeper_name=None, section=None, shift_date=None, shift=None, status=None):
        """Generates a zookeeper shift with section, duties, animals and status.

        Arguments:
        - ``keeper_name`` (default ``None``): Optional keeper name override; a realistic value is chosen when omitted.
        - ``section`` (default ``None``): Optional section value; the default or a generated value is used when omitted.
        - ``shift_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``shift`` (default ``None``): Optional shift value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``shift_id``, ``keeper_name``, ``employee_number``, ``section``, ``shift_date``, ``day_of_week``, ``shift``, ``start_time``, ``end_time``, ``break_minutes``, ``animals_assigned``, ``duties``, ``enrichment_scheduled``, ``vet_support_needed``, ``visitor_talk``, ``radio_checked``, ``safety_briefing_done``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Zookeeper Shift |
        """
        section = section or random.choice(self.KEEPER_SECTIONS)
        day = date.fromisoformat(str(shift_date)[:10]) if shift_date else date.today() + timedelta(days=random.randint(0, 14))
        shift = shift or random.choice(self.SHIFTS)
        hours = {"Morning": (6, 14), "Afternoon": (14, 22), "Night": (22, 6)}.get(shift, (6, 14))
        return {
            "shift_id": f"zkp_{secrets.token_hex(4)}",
            "keeper_name": keeper_name or self._person(),
            "employee_number": f"ZP-{random.randint(1000, 9999)}",
            "section": section,
            "shift_date": day.isoformat(),
            "day_of_week": day.strftime("%A"),
            "shift": shift,
            "start_time": f"{hours[0]:02d}:00",
            "end_time": f"{hours[1]:02d}:00",
            "break_minutes": random.choice([30, 45, 60]),
            "animals_assigned": random.randint(2, 20),
            "duties": random.sample(["Feeding", "Cleaning enclosures", "Health observation", "Enrichment", "Visitor talk", "Record keeping", "Training session", "Water quality check", "Security patrol"], k=random.randint(3, 6)),
            "enrichment_scheduled": random.choice([True, True, False]),
            "vet_support_needed": random.choice([False, False, True]),
            "visitor_talk": random.choice([False, False, True]),
            "radio_checked": random.choice([True, True, False]),
            "safety_briefing_done": random.choice([True, True, True, False]),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "in_progress", "completed", "completed", "absent", "swapped"]),
            "notes": random.choice(["", "New keeper shadowing", "Focus on night house", "Check water filters", "Prepare for school visit"]),
        }
