import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class HauntedHouseDataGenerator:
    """
    Robot Framework library for haunted-house test data: attractions, rooms,
    guests, ticket bookings, scare actors, event nights, group bookings and
    reviews.

    Examples:
    | ${house}= | Generate Haunted House | city=Riyadh |
    | ${room}= | Generate Haunted House Room | house=${house} |
    | ${booking}= | Generate Haunted House Ticket Booking | house=${house} | guest=${guest} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    THEMES = ["Haunted Asylum", "Zombie Apocalypse", "Vampire Castle", "Ghost Ship", "Abandoned Hospital", "Clown Carnival", "Ancient Tomb", "Witch's Forest", "Doll Factory", "Pirate's Curse", "Alien Invasion", "Circus of Horrors", "Creepy Hotel", "Monster Mansion"]
    ROOM_TYPES = ["Entrance Hall", "Spooky Corridor", "Mirror Maze", "Hospital Ward", "Dolls Room", "Butcher's Kitchen", "Graveyard Scene", "Haunted Nursery", "Séance Room", "Finale Room", "Jump Scare Alley", "Crawl Tunnel", "Laser Room", "Interactive Room"]
    ROOM_THEMES = ["Bloody Bathroom", "Cursed Portrait", "Zombie Lab", "Ghost Bride", "Clown Room", "Spider Cave", "Prison Cell", "Morgue", "Attic of Dolls", "Boiler Room", "Forest of Shadows", "Torture Chamber"]
    TICKET_TYPES = ["General Admission", "Skip the Line", "VIP Experience", "Behind the Scenes", "Lights On Tour", "Group Ticket", "Couple Ticket", "Season Pass"]
    GUEST_TYPES = ["Adult", "Teen", "Youth", "Family", "Group", "VIP", "Press", "Influencer"]
    SCARE_STYLES = ["Jump scare", "Atmospheric", "Psychological", "Gore", "Chase", "Interactive", "Creepy", "Loud"]
    AGE_POLICIES = ["12+", "14+", "16+", "18+", "Family Friendly", "Lights On"]
    TICKET_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "inside", "completed", "completed", "cancelled", "no_show"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    HOUSE_NAMES = ["House of Terror", "Nightmare Mansion", "The Haunted Asylum", "Ghostly Manor", "Dark Hollow", "Cursed Chambers", "The Scream Factory", "Haunted Kingdom"]
    ACTOR_NAMES = ["The Butcher", "Ghost Bride", "Zombie Doctor", "Creepy Clown", "The Doll", "Vampire Lord", "Faceless Girl", "The Reaper", "Asylum Nurse", "Shadow Stalker"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(HauntedHouseDataGenerator.FIRST_NAMES)} {random.choice(HauntedHouseDataGenerator.LAST_NAMES)}"

    @keyword("Get Haunted House Themes")
    def get_haunted_house_themes(self):
        """Returns supported haunted house themes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Haunted House Themes |
        """
        return list(self.THEMES)

    @keyword("Get Haunted House Room Types")
    def get_haunted_house_room_types(self):
        """Returns supported haunted house room types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Haunted House Room Types |
        """
        return list(self.ROOM_TYPES)

    @keyword("Generate Haunted House")
    def generate_haunted_house(self, name=None, city=None, status=None):
        """Generates a haunted house attraction with theme, rooms, actors, scare level, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``house_id``, ``house_code``, ``name``, ``owner_name``, ``attraction_manager``, ``creative_director``, ``city``, ``district``, ``address``, ``phone``, ``whatsapp``, ``email``, ``website``, ``theme``, ``secondary_theme``, ``season``, ``area_sqm``, ``rooms_count``, ``room_types``, ``walkthrough_minutes``, ``guest_capacity_per_hour``, ``actors_count``, ``makeup_artists``, ``special_effects``, ``scare_level``, ``jump_scare_count``, ``theatrical_makeup``, ``costumes_quality``, ``age_policy``, ``pregnant_women_warning``, ``heart_condition_warning``, ``no_touch_policy``, ``security_staff_count``, ``emergency_exits``, ``cctv_rooms``, ``wheelchair_accessible``, ``lights_on_session``, ``sensory_friendly_hour``, ``scare_actor_meet_greet``, ``photo_booth``, ``escape_room_attached``, ``horror_cafe``, ``gift_shop``, ``general_ticket_price``, ``skip_line_price``, ``vip_ticket_price``, ``group_price_per_person``, ``lights_on_price``, ``behind_scenes_price``, ``season_pass_price``, ``currency``, ``online_booking``, ``walk_ins_welcome``, ``card_accepted``, ``parking_spaces``, ``staff_count``, ``rating``, ``reviews_count``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Haunted House |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.HOUSE_NAMES)} {city}"
        return {
            "house_id": f"hau_hex_{secrets.token_hex(3)}",
            "house_code": f"HH-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "attraction_manager": self._person(),
            "creative_director": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "whatsapp": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"scream_{secrets.token_hex(3)}@haunted.example.sa",
            "website": f"https://www.haunted_{secrets.token_hex(2)}.example.sa",
            "theme": random.choice(self.THEMES),
            "secondary_theme": random.choice([None, None, random.choice(self.THEMES)]),
            "season": random.choice(["Halloween", "Year-round", "Winter Nights", "Weekends Only", "Holiday Special"]),
            "area_sqm": round(random.uniform(200, 3000), 1),
            "rooms_count": random.randint(5, 25),
            "room_types": random.sample(self.ROOM_TYPES, k=random.randint(4, 9)),
            "walkthrough_minutes": random.choice([10, 15, 20, 25, 30, 45]),
            "guest_capacity_per_hour": random.randint(40, 400),
            "actors_count": random.randint(5, 45),
            "makeup_artists": random.randint(1, 8),
            "special_effects": random.sample(["Fog machines", "Strobe lights", "Animatronics", "Air blasts", "Smell effects", "Sound effects", "Laser projections", "Water spray", "Moving floors", "Lightning", "Falling props"], k=random.randint(3, 7)),
            "scare_level": random.choice(["Low", "Medium", "Medium", "High", "Extreme"]),
            "jump_scare_count": random.randint(5, 30),
            "theatrical_makeup": random.choice([True, True, False]),
            "costumes_quality": random.choice(["High", "High", "Movie quality", "Theatrical"]),
            "age_policy": random.choice(self.AGE_POLICIES),
            "pregnant_women_warning": True,
            "heart_condition_warning": True,
            "no_touch_policy": True,
            "security_staff_count": random.randint(2, 15),
            "emergency_exits": random.randint(2, 8),
            "cctv_rooms": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([False, False, True]),
            "lights_on_session": random.choice([False, False, True]),
            "sensory_friendly_hour": random.choice([False, False, True]),
            "scare_actor_meet_greet": random.choice([True, True, False]),
            "photo_booth": random.choice([True, True, False]),
            "escape_room_attached": random.choice([False, False, True]),
            "horror_cafe": random.choice([False, False, True]),
            "gift_shop": random.choice([True, True, False]),
            "general_ticket_price": round(random.uniform(75, 160), 2),
            "skip_line_price": round(random.uniform(130, 260), 2),
            "vip_ticket_price": round(random.uniform(220, 450), 2),
            "group_price_per_person": round(random.uniform(55, 110), 2),
            "lights_on_price": round(random.uniform(50, 100), 2),
            "behind_scenes_price": round(random.uniform(180, 350), 2),
            "season_pass_price": round(random.uniform(400, 900), 2),
            "currency": "SAR",
            "online_booking": random.choice([True, True, False]),
            "walk_ins_welcome": random.choice([True, True, False]),
            "card_accepted": random.choice([True, True, False]),
            "parking_spaces": random.randint(20, 300),
            "staff_count": random.randint(10, 80),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 3000),
            "opening_hours": random.choice(["16:00-23:00", "17:00-00:00", "18:00-01:00", "15:00-22:00", "19:00-02:00"]),
            "status": status or random.choice(["open", "open", "open", "seasonal", "busy", "sold_out", "renovation", "closed"]),
            "notes": random.choice(["", "Extreme scare level", "Great set design", "Staff favorite", "Lights-on sessions available", "Sensory-friendly hour", "VIP behind the scenes"]),
        }

    @keyword("Generate Haunted House Room")
    def generate_haunted_house_room(self, house=None, room_type=None, status=None):
        """Generates a haunted house room with theme, scare elements, effects, lighting, floor plan and status.

        Arguments:
        - ``house`` (default ``None``): Optional house value; the default or a generated value is used when omitted.
        - ``room_type`` (default ``None``): Optional room type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``room_id``, ``room_code``, ``room_number``, ``room_type``, ``room_theme``, ``house_id``, ``house_name``, ``city``, ``floor``, ``area_sqm``, ``length_m``, ``walktime_seconds``, ``capacity_per_group``, ``spacing_seconds``, ``lighting``, ``sound_level_db``, ``audio_effects``, ``animatronics``, ``special_effects``, ``actors_in_room``, ``scare_style``, ``jump_scare_count``, ``emergency_exit``, ``fire_extinguisher``, ``cctv_camera``, ``door_type``, ``floor_type``, ``hazard_notes``, ``accessibility``, ``capacity_remaining``, ``last_safety_check``, ``next_safety_check``, ``maintenance_required``, ``maintenance_notes``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Haunted House Room |
        """
        house = house or self.generate_haunted_house()
        room_type = room_type or random.choice(house.get("room_types", self.ROOM_TYPES))
        if room_type not in self.ROOM_TYPES:
            room_type = "Spooky Corridor"
        number = random.randint(1, int(house.get("rooms_count", 12) or 12))
        return {
            "room_id": f"hau_rm_{secrets.token_hex(3)}",
            "room_code": f"R-{number:02d}",
            "room_number": number,
            "room_type": room_type,
            "room_theme": random.choice(self.ROOM_THEMES),
            "house_id": house.get("house_id"),
            "house_name": house.get("name"),
            "city": house.get("city"),
            "floor": random.choice(["Basement", "Ground Floor", "First Floor", "Attic", "Outdoor Trail"]),
            "area_sqm": round(random.uniform(15, 120), 1),
            "length_m": round(random.uniform(4, 20), 1),
            "walktime_seconds": random.randint(20, 120),
            "capacity_per_group": random.randint(2, 10),
            "spacing_seconds": random.randint(30, 120),
            "lighting": random.choice(["Strobe", "Dim flicker", "UV blacklight", "Total darkness", "Red glow", "Laser", "Candlelight", "Fog + strobe"]),
            "sound_level_db": random.randint(50, 105),
            "audio_effects": random.sample(["Screams", "Creaky floor", "Whispers", "Heartbeat", "Thunder", "Child laughter", "Chains", "Organ music", "Breathing", "Growls"], k=random.randint(2, 5)),
            "animatronics": random.sample(["Moving coffin", "Flying ghost", "Crawling zombie", "Rocking chair", "Hanging body", "Spider drop", "Moving walls", "Swinging pendulum", "Pop-up mannequin"], k=random.randint(0, 3)),
            "special_effects": random.sample(["Fog", "Smoke", "Air jet", "Water spray", "Lightning flash", "Floor vibration", "Loud door slam", "Strobe burst", "Scent machine"], k=random.randint(2, 5)),
            "actors_in_room": random.randint(0, 3),
            "scare_style": random.choice(self.SCARE_STYLES),
            "jump_scare_count": random.randint(0, 4),
            "emergency_exit": random.choice([True, True, False]),
            "fire_extinguisher": True,
            "cctv_camera": random.choice([True, True, False]),
            "door_type": random.choice(["Hidden wall", "Creaking wooden door", "Metal door", "Curtain", "Crawl tunnel", "Mirror door"]),
            "floor_type": random.choice(["Wood", "Concrete", "Dirt", "Tiles", "Gravel", "Squeaky boards"]),
            "hazard_notes": random.choice([None, None, None, "Low door frame", "Uneven floor", "Strobe light warning", "Tight corridor", "Fog low visibility"]),
            "accessibility": random.choice(["Accessible", "Stairs only", "Narrow path", "Alternative route available"]),
            "capacity_remaining": random.randint(0, 40),
            "last_safety_check": (date.today() - timedelta(days=random.randint(1, 14))).isoformat(),
            "next_safety_check": (date.today() + timedelta(days=random.randint(1, 14))).isoformat(),
            "maintenance_required": random.choice([False, False, False, True]),
            "maintenance_notes": random.choice([None, None, None, "Animatronic timing off", "Strobe flickers", "Fog machine leaking", "Door hinge loose", "Speaker static"]),
            "status": status or random.choice(["open", "open", "open", "open", "active", "closed", "maintenance", "seasonal"]),
            "notes": random.choice(["", "Guest favorite", "Scariest room", "Great jump scare", "Sensory-friendly room", "Long corridor", "Lots of smoke"]),
        }

    @keyword("Generate Haunted House Guest")
    def generate_haunted_house_guest(self, name=None, guest_type=None, city=None, status=None):
        """Generates a haunted house guest with age, fear tolerance, preferences, contacts and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``guest_type`` (default ``None``): Optional guest type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``guest_id``, ``guest_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``guest_type``, ``phone``, ``email``, ``city``, ``district``, ``guardian_name``, ``guardian_phone``, ``fear_tolerance``, ``horror_experience``, ``preferred_scare_level``, ``prefers_lights_on``, ``sensory_sensitive``, ``claustrophobic``, ``scared_of_clowns``, ``scared_of_dark``, ``heart_condition``, ``pregnant``, ``medical_alert``, ``will_scream``, ``loves_jump_scares``, ``wants_photo_booth``, ``wants_meet_actor``, ``brings_group``, ``group_size``, ``preferred_date``, ``has_season_pass``, ``visits_count``, ``favorite_room_theme``, ``favorite_scare_style``, ``loyalty_points``, ``birthday``, ``preferred_contact``, ``referral_source``, ``currency``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Haunted House Guest |
        """
        name = name or self._person()
        guest_type = guest_type or random.choice(self.GUEST_TYPES)
        if guest_type not in self.GUEST_TYPES:
            guest_type = "Adult"
        city = city or random.choice(self.CITIES)
        age = random.randint(7, 65)
        return {
            "guest_id": f"hau_gs_{secrets.token_hex(3)}",
            "guest_number": f"HG-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": age,
            "date_of_birth": (date.today() - timedelta(days=age * 365 + random.randint(0, 360))).isoformat(),
            "guest_type": guest_type,
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"guest_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "guardian_name": self._person() if age < 16 else None,
            "guardian_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}" if age < 16 else None,
            "fear_tolerance": random.choice(["Low", "Low", "Medium", "Medium", "High", "Loves horror"]),
            "horror_experience": random.choice(["First time", "Occasional", "Experienced", "Horror fanatic"]),
            "preferred_scare_level": random.choice(["Lights On", "Low", "Medium", "High", "Extreme"]),
            "prefers_lights_on": random.choice([False, False, False, True]),
            "sensory_sensitive": random.choice([False, False, False, True]),
            "claustrophobic": random.choice([False, False, False, True]),
            "scared_of_clowns": random.choice([False, False, False, True]),
            "scared_of_dark": random.choice([False, True]),
            "heart_condition": random.choice([False, False, False, True]),
            "pregnant": random.choice([False, False, False, True]),
            "medical_alert": random.choice(["None", "None", "Asthma", "Epilepsy", "Heart condition", "Panic attacks"]),
            "will_scream": random.choice([True, True, False]),
            "loves_jump_scares": random.choice([False, True]),
            "wants_photo_booth": random.choice([True, True, False]),
            "wants_meet_actor": random.choice([False, False, True]),
            "brings_group": random.choice([False, True]),
            "group_size": random.randint(1, 8),
            "preferred_date": random.choice(["Weekend", "Weekday", "Halloween", "Evening", "Late Night"]),
            "has_season_pass": random.choice([False, False, True]),
            "visits_count": random.randint(0, 20),
            "favorite_room_theme": random.choice(self.ROOM_THEMES),
            "favorite_scare_style": random.choice(self.SCARE_STYLES),
            "loyalty_points": random.randint(0, 2000),
            "birthday": (date.today() - timedelta(days=random.randint(0, 365))).isoformat(),
            "preferred_contact": random.choice(["WhatsApp", "SMS", "Email", "Phone"]),
            "referral_source": random.choice(["Walk-in", "Friend", "Instagram", "TikTok", "Google", "Group event"]),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "new", "inactive"]),
            "notes": random.choice(["", "Loves jump scares", "Prefers lights on", "First haunted house", "Halloween regular", "Sensory sensitive", "Brings friends"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 800))),
        }

    @keyword("Generate Haunted House Ticket Booking")
    def generate_haunted_house_ticket_booking(self, house=None, guest=None, days_from_now=None, status=None):
        """Generates a haunted house ticket booking with ticket type, time slot, guests, pricing and status.

        Arguments:
        - ``house`` (default ``None``): Optional house value; the default or a generated value is used when omitted.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``house_id``, ``house_name``, ``city``, ``guest_id``, ``guest_name``, ``guest_phone``, ``ticket_type``, ``visit_date``, ``time_slot``, ``start_at``, ``walkthrough_minutes``, ``guests_count``, ``adults_count``, ``minors_count``, ``group_name``, ``age_requirement_met``, ``waiver_signed``, ``guardian_present``, ``skip_line``, ``vip_lounge``, ``meet_actor``, ``photo_package``, ``photo_package_fee``, ``merchandise_purchased``, ``merchandise_fee``, ``unit_price``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``booking_channel``, ``fast_track``, ``queued_minutes``, ``checked_in``, ``inside``, ``exited_early``, ``scared_reaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Haunted House Ticket Booking |
        """
        house = house or self.generate_haunted_house()
        guest = guest or self.generate_haunted_house_guest(city=house.get("city"))
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(16, 23)
        ticket_type = random.choice(self.TICKET_TYPES)
        if ticket_type not in self.TICKET_TYPES:
            ticket_type = "General Admission"
        guests_count = random.randint(1, 6)
        price_map = {"General Admission": float(house.get("general_ticket_price", 110)), "Skip the Line": float(house.get("skip_line_price", 180)), "VIP Experience": float(house.get("vip_ticket_price", 300)), "Behind the Scenes": float(house.get("behind_scenes_price", 250)), "Lights On Tour": float(house.get("lights_on_price", 75)), "Group Ticket": float(house.get("group_price_per_person", 85)), "Couple Ticket": float(house.get("general_ticket_price", 110)) * 1.8, "Season Pass": float(house.get("season_pass_price", 600))}
        unit = round(price_map.get(ticket_type, 110), 2)
        if ticket_type in ("Couple Ticket", "Season Pass"):
            unit_total = unit
        else:
            unit_total = round(unit * guests_count, 2)
        subtotal = round(unit_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        start = datetime(day.year, day.month, day.day, hour, random.choice([0, 15, 30, 45]), tzinfo=timezone.utc)
        return {
            "booking_id": f"hau_bk_{secrets.token_hex(3)}",
            "booking_reference": f"HH-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "house_id": house.get("house_id"),
            "house_name": house.get("name"),
            "city": house.get("city"),
            "guest_id": guest.get("guest_id"),
            "guest_name": guest.get("name"),
            "guest_phone": guest.get("phone"),
            "ticket_type": ticket_type,
            "visit_date": day.isoformat(),
            "time_slot": f"{hour:02d}:{start.minute:02d}",
            "start_at": self._iso(start),
            "walkthrough_minutes": int(house.get("walkthrough_minutes", 20) or 20),
            "guests_count": guests_count,
            "adults_count": random.randint(1, guests_count),
            "minors_count": random.randint(0, min(2, max(0, guests_count - 1))),
            "group_name": random.choice([None, None, "Family Night", "Friends Group", "Birthday Squad", "Office Team"]),
            "age_requirement_met": random.choice([True, True, True, False]),
            "waiver_signed": random.choice([True, True, True, False]),
            "guardian_present": random.choice([True, False]) if random.choice([False, True]) else True,
            "skip_line": ticket_type == "Skip the Line" or random.choice([False, False, True]),
            "vip_lounge": ticket_type == "VIP Experience",
            "meet_actor": ticket_type in ("VIP Experience", "Behind the Scenes") or random.choice([False, True]),
            "photo_package": random.choice([False, False, True]),
            "photo_package_fee": round(random.uniform(40, 90), 2) if random.choice([False, True]) else 0.0,
            "merchandise_purchased": random.choice([False, True]),
            "merchandise_fee": round(random.uniform(40, 180), 2) if random.choice([False, True]) else 0.0,
            "unit_price": unit,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "BOO10", "SCREAM15"]),
            "vat": vat,
            "total": total,
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Cash", "Credit Card", "STC Pay", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "unpaid"]),
            "booking_channel": random.choice(["Website", "App", "Walk-in", "Phone", "WhatsApp", "Group Sales"]),
            "fast_track": random.choice([False, False, True]),
            "queued_minutes": random.randint(0, 60),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "inside": random.choice([True, False]) if day == date.today() and random.choice([False, True]) else None,
            "exited_early": random.choice([False, False, False, True]),
            "scared_reaction_rating": random.choice([None, None, 4, 5, 5]) if day <= date.today() else None,
            "notes": random.choice(["", "First haunted house", "Loves extreme scares", "Prefers lights on", "Group booking", "VIP experience", "Birthday group"]),
            "status": status or random.choice(self.TICKET_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
        }

    @keyword("Generate Haunted House Actor")
    def generate_haunted_house_actor(self, house=None, name=None, role=None, status=None):
        """Generates a scare actor with character, makeup, room assignment, performance stats and status.

        Arguments:
        - ``house`` (default ``None``): Optional house value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``actor_id``, ``actor_code``, ``name``, ``stage_name``, ``gender``, ``age``, ``house_id``, ``house_name``, ``city``, ``phone``, ``email``, ``character_name``, ``character_type``, ``room_assignment``, ``scare_style``, ``makeup_required_minutes``, ``costume_type``, ``prosthetics``, ``voice_training``, ``stunt_training``, ``improv_skills``, ``character_voice``, ``energy_level``, ``experience_years``, ``shows_per_night``, ``guests_scared_percent``, ``best_scare_review``, ``staff_rating``, ``work_days``, ``shift``, ``hourly_rate``, ``availability``, ``languages``, ``emergency_contact``, ``emergency_phone``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Haunted House Actor |
        """
        house = house or self.generate_haunted_house()
        name = name or self._person()
        role = role or random.choice(self.ACTOR_NAMES)
        return {
            "actor_id": f"hau_ac_{secrets.token_hex(3)}",
            "actor_code": f"ACT-{random.randint(100, 999)}",
            "name": name,
            "stage_name": role,
            "gender": random.choice(["male", "male", "female", "female"]),
            "age": random.randint(18, 48),
            "house_id": house.get("house_id"),
            "house_name": house.get("name"),
            "city": house.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"actor_{secrets.token_hex(3)}@haunted.example.sa",
            "character_name": role,
            "character_type": random.choice(["Zombie", "Vampire", "Ghost", "Clown", "Monster", "Nurse", "Butcher", "Doll", "Reaper", "Werewolf", "Witch"]),
            "room_assignment": random.choice(house.get("room_types", self.ROOM_TYPES)),
            "scare_style": random.choice(self.SCARE_STYLES),
            "makeup_required_minutes": random.randint(15, 90),
            "costume_type": random.choice(["Full monster costume", "Torn clothes", "Hospital gown", "Vintage dress", "Clown suit", "Armor", "Mummy wraps", "Victorian ghost"]),
            "prosthetics": random.choice([True, True, False]),
            "voice_training": random.choice([True, True, False]),
            "stunt_training": random.choice([False, False, True]),
            "improv_skills": random.choice([True, True, False]),
            "character_voice": random.choice(["Growl", "Whisper", "High-pitched", "Brutal shout", "Mocking laugh", "Silent", "Child voice"]),
            "energy_level": random.choice(["Medium", "High", "High", "Intense"]),
            "experience_years": random.randint(0, 12),
            "shows_per_night": random.randint(4, 20),
            "guests_scared_percent": round(random.uniform(40, 95), 1),
            "best_scare_review": random.choice(["Made a grown man scream", "Perfect timing", "Guests ran out", "Amazing character acting", "Loved by guests"]),
            "staff_rating": round(random.uniform(4.0, 5.0), 1),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(2, 5)),
            "shift": random.choice(["Evening", "Late night", "Weekend", "Holiday", "On-call"]),
            "hourly_rate": round(random.uniform(60, 180), 2),
            "availability": random.choice(["available", "available", "scheduled", "on_break", "off_duty"]),
            "languages": random.sample(["Arabic", "English", "Filipino", "Urdu"], k=random.randint(1, 2)),
            "emergency_contact": self._person(),
            "emergency_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "active", "on_break", "rehearsal", "on_leave", "inactive"]),
            "notes": random.choice(["", "Amazing jump scare timing", "Veteran actor", "New this season", "Great with kids event", "Strong character", "Potential team lead"]),
        }

    @keyword("Generate Haunted House Event Night")
    def generate_haunted_house_event_night(self, house=None, event_date=None, theme=None, status=None):
        """Generates a haunted house event night with sessions, actors, capacity, tickets, revenue and status.

        Arguments:
        - ``house`` (default ``None``): Optional house value; the default or a generated value is used when omitted.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``theme`` (default ``None``): Optional theme value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``name``, ``house_id``, ``house_name``, ``city``, ``event_date``, ``event_theme``, ``doors_open_time``, ``last_entry_time``, ``sessions_count``, ``capacity``, ``tickets_sold``, ``tickets_remaining``, ``sold_out``, ``walk_ins_estimate``, ``actors_scheduled``, ``security_scheduled``, ``volunteers_scheduled``, ``lights_on_hour``, ``sensory_friendly``, ``extreme_mode``, ``vip_event``, ``special_guest_actor``, ``live_dj``, ``food_trucks``, ``merch_booth_open``, ``photo_booth_open``, ``average_ticket_price``, ``ticket_revenue``, ``food_revenue``, ``merch_revenue``, ``total_revenue``, ``currency``, ``weather``, ``temperature_c``, ``incidents_count``, ``incident_notes``, ``average_rating``, ``reviews_count``, ``photos_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Haunted House Event Night |
        """
        house = house or self.generate_haunted_house()
        day = date.fromisoformat(str(event_date)[:10]) if event_date else date.today() + timedelta(days=random.choice([0, 0, 1, 2, 3, 5, 7, 14]))
        capacity = int(house.get("guest_capacity_per_hour", 150) or 150) * random.randint(4, 8)
        tickets_sold = random.randint(0, capacity)
        avg_price = float(house.get("general_ticket_price", 110))
        theme = theme or random.choice(["Halloween Special", "Friday the 13th", "Lights On Family Hour", "Extreme Night", "VIP Night", "Sensory Friendly", "Opening Night", "Closing Night"])
        return {
            "event_id": f"hau_ev_{secrets.token_hex(3)}",
            "event_code": f"HHE-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{house.get('name')} - {theme}",
            "house_id": house.get("house_id"),
            "house_name": house.get("name"),
            "city": house.get("city"),
            "event_date": day.isoformat(),
            "event_theme": theme,
            "doors_open_time": random.choice(["16:00", "17:00", "18:00", "19:00"]),
            "last_entry_time": random.choice(["22:00", "23:00", "00:00", "01:00"]),
            "sessions_count": random.randint(4, 10),
            "capacity": capacity,
            "tickets_sold": tickets_sold,
            "tickets_remaining": capacity - tickets_sold,
            "sold_out": tickets_sold >= capacity,
            "walk_ins_estimate": random.randint(0, 150),
            "actors_scheduled": random.randint(5, int(house.get("actors_count", 20) or 20)),
            "security_scheduled": random.randint(2, int(house.get("security_staff_count", 6) or 6)),
            "volunteers_scheduled": random.randint(0, 10),
            "lights_on_hour": "Lights On" in theme or "Family" in theme,
            "sensory_friendly": "Sensory" in theme or random.choice([False, False, True]),
            "extreme_mode": "Extreme" in theme,
            "vip_event": theme == "VIP Night",
            "special_guest_actor": self._person() if random.choice([False, False, True]) else None,
            "live_dj": random.choice([False, False, True]),
            "food_trucks": random.randint(0, 4),
            "merch_booth_open": random.choice([True, True, False]),
            "photo_booth_open": random.choice([True, True, False]),
            "average_ticket_price": round(avg_price, 2),
            "ticket_revenue": round(tickets_sold * avg_price, 2),
            "food_revenue": round(random.uniform(0, 25000), 2),
            "merch_revenue": round(random.uniform(0, 12000), 2),
            "total_revenue": round(tickets_sold * avg_price + random.uniform(0, 30000), 2),
            "currency": "SAR",
            "weather": random.choice(["Clear", "Cool", "Windy", "Rainy", "Hot", "Indoor"]),
            "temperature_c": round(random.uniform(18, 35), 1),
            "incidents_count": random.randint(0, 2),
            "incident_notes": random.choice([None, None, None, "Guest fainted at entrance", "Actor minor injury", "Fire alarm false trigger", "Guest needed exit", "Lost child reunited"]),
            "average_rating": round(random.uniform(4.0, 5.0), 1) if day <= date.today() else None,
            "reviews_count": random.randint(0, 150) if day <= date.today() else 0,
            "photos_count": random.randint(0, 60) if day <= date.today() else 0,
            "status": status or ("completed" if day < date.today() else random.choice(["scheduled", "scheduled", "tickets_open", "tickets_open", "sold_out", "in_progress", "completed", "cancelled"])),
            "notes": random.choice(["", "Busy night", "Great actor lineup", "Lights-on hour popular", "VIP section booked", "Weather affected walk-ins", "Special guest actor"]),
        }

    @keyword("Generate Haunted House Group Booking")
    def generate_haunted_house_group_booking(self, house=None, organizer_name=None, group_size=None, days_from_now=None, status=None):
        """Generates a haunted house group booking with group size, tickets, private slot, add-ons, pricing and status.

        Arguments:
        - ``house`` (default ``None``): Optional house value; the default or a generated value is used when omitted.
        - ``organizer_name`` (default ``None``): Optional organizer name override; a realistic value is chosen when omitted.
        - ``group_size`` (default ``None``): Optional group size value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``group_booking_id``, ``booking_reference``, ``house_id``, ``house_name``, ``city``, ``organizer_name``, ``organizer_phone``, ``organizer_email``, ``group_type``, ``organization_name``, ``visit_date``, ``start_time``, ``start_at``, ``walkthrough_minutes``, ``group_size``, ``age_min_in_group``, ``private_slot``, ``private_fee``, ``tickets_total``, ``addons``, ``addons_total``, ``subtotal``, ``discount``, ``promo_code``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``waivers_signed``, ``guests_list_received``, ``birthday_celebration``, ``birthday_person_name``, ``dedicated_host``, ``scare_level``, ``checked_in``, ``satisfaction_rating``, ``notes``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Haunted House Group Booking |
        """
        house = house or self.generate_haunted_house()
        organizer_name = organizer_name or self._person()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([0, 1, 2, 3, 5, 7, 14]))
        hour = random.randint(17, 22)
        group_size = int(group_size) if group_size is not None else random.randint(8, 40)
        unit = float(house.get("group_price_per_person", 85))
        ticket_total = round(unit * group_size, 2)
        private_slot = random.choice([False, False, True])
        private_fee = round(random.uniform(500, 1500), 2) if private_slot else 0.0
        addons = []
        for desc, cost in random.sample([("Private actor meet & greet", 450), ("Photo package", 300), ("Horror cafe snacks", 400), ("Souvenir T-shirts", 500), ("Lights-on first 15 min", 250), ("Dedicated host", 350)], k=random.randint(0, 3)):
            addons.append({"description": desc, "price": float(cost)})
        addons_total = round(sum(a["price"] for a in addons), 2)
        subtotal = round(ticket_total + private_fee + addons_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * random.choice([0.25, 0.5, 1.0]), 2)
        start = datetime(day.year, day.month, day.day, hour, 0, tzinfo=timezone.utc)
        return {
            "group_booking_id": f"hau_gb_{secrets.token_hex(3)}",
            "booking_reference": f"HHG-{day.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "house_id": house.get("house_id"),
            "house_name": house.get("name"),
            "city": house.get("city"),
            "organizer_name": organizer_name,
            "organizer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "organizer_email": f"group_{secrets.token_hex(3)}@example.sa",
            "group_type": random.choice(["Friends", "Family", "Corporate", "Birthday", "School", "Horror Fan Club", "Tour Group"]),
            "organization_name": random.choice([None, None, "Gulf Tech", "Saudi Retail Group", "Local School", "University Club"]),
            "visit_date": day.isoformat(),
            "start_time": f"{hour:02d}:00",
            "start_at": self._iso(start),
            "walkthrough_minutes": int(house.get("walkthrough_minutes", 20) or 20),
            "group_size": group_size,
            "age_min_in_group": random.choice([12, 14, 16, 18]),
            "private_slot": private_slot,
            "private_fee": private_fee,
            "tickets_total": ticket_total,
            "addons": addons,
            "addons_total": addons_total,
            "subtotal": subtotal,
            "discount": discount,
            "promo_code": random.choice([None, None, None, "GROUP10", "SCAREGROUP15"]),
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": "paid" if deposit >= total else ("partial" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "waivers_signed": random.choice([True, True, False]),
            "guests_list_received": random.choice([True, True, False]),
            "birthday_celebration": random.choice([False, False, True]),
            "birthday_person_name": self._person() if random.choice([False, True]) else None,
            "dedicated_host": any("host" in a["description"].lower() for a in addons),
            "scare_level": house.get("scare_level", "High"),
            "checked_in": random.choice([True, False]) if day <= date.today() else False,
            "satisfaction_rating": random.choice([None, None, 4, 5, 5]) if day < date.today() else None,
            "notes": random.choice(["", "Corporate group", "Birthday party", "First time guests", "Private slot requested", "Needs lights-on option", "Large group"]),
            "status": status or ("completed" if day < date.today() else random.choice(["pending", "confirmed", "confirmed", "confirmed", "deposit_paid", "completed", "cancelled"])),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 20))),
        }

    @keyword("Generate Haunted House Review")
    def generate_haunted_house_review(self, house=None, booking=None, rating=None):
        """Generates a haunted house review with ratings, scare factor, actors, effects, comment and status.

        Arguments:
        - ``house`` (default ``None``): Optional house value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``rating`` (default ``None``): Optional review/test rating override.

        Returns:
        Dictionary with keys: ``review_id``, ``house_id``, ``house_name``, ``city``, ``booking_id``, ``booking_reference``, ``reviewer_name``, ``rating``, ``scare_rating``, ``acting_rating``, ``sets_rating``, ``effects_rating``, ``value_rating``, ``queue_rating``, ``comment``, ``would_recommend``, ``would_return``, ``scariest_room``, ``favorite_actor``, ``visited_with``, ``lights_on_session``, ``group_size``, ``photos_shared``, ``verified_booking``, ``helpful_count``, ``house_response``, ``created_at``, ``status``.

        Example:
        | ${result}= | Generate Haunted House Review |
        """
        house = house or self.generate_haunted_house()
        booking = booking or self.generate_haunted_house_ticket_booking(house=house)
        rating = int(rating) if rating is not None else random.choice([2, 3, 4, 4, 5, 5, 5])
        comments = {
            1: ["Way too scary for our group, we left early.", "Long queues and actors were not visible."],
            2: ["Set was okay but too dark and confusing.", "Not scary enough for the price."],
            3: ["Fun night but lines were long.", "Good actors but a couple of rooms felt empty."],
            4: ["Really fun and scary! Actors were great.", "Great sets and good jump scares.", "Awesome experience with friends."],
            5: ["Best haunted house in the city! Very scary!", "Incredible actors and effects - loved it!", "We screamed the whole way through!"],
        }
        return {
            "review_id": f"hau_rv_{secrets.token_hex(3)}",
            "house_id": house.get("house_id"),
            "house_name": house.get("name"),
            "city": house.get("city"),
            "booking_id": booking.get("booking_id"),
            "booking_reference": booking.get("booking_reference"),
            "reviewer_name": self._person(),
            "rating": rating,
            "scare_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "acting_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "sets_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "effects_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "value_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "queue_rating": min(5, max(1, rating + random.choice([-2, -1, 0, 1]))),
            "comment": random.choice(comments.get(rating, comments[4])),
            "would_recommend": rating >= 4,
            "would_return": rating >= 3,
            "scariest_room": random.choice(self.ROOM_THEMES),
            "favorite_actor": random.choice(self.ACTOR_NAMES),
            "visited_with": random.choice(["Friends", "Family", "Partner", "Group", "Solo"]),
            "lights_on_session": booking.get("ticket_type") == "Lights On Tour" or random.choice([False, False, True]),
            "group_size": booking.get("guests_count"),
            "photos_shared": random.randint(0, 6),
            "verified_booking": random.choice([True, True, False]),
            "helpful_count": random.randint(0, 150),
            "house_response": random.choice([None, None, "Thank you for visiting - stay scared!", "We are glad you survived!", "We are sorry to hear this - please contact us."]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 90))),
            "status": random.choice(["published", "published", "published", "pending_moderation", "hidden"]),
        }
