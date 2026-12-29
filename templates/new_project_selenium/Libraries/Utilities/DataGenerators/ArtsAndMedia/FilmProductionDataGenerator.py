import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FilmProductionDataGenerator:
    """
    Robot Framework library for film/TV production test data: projects, scenes,
    cast, shooting schedules, location permits, equipment orders and releases.

    Examples:
    | ${project}= | Generate Film Project | genre="Drama" |
    | ${scene}= | Generate Film Scene | project=${project} |
    | ${schedule}= | Generate Shooting Schedule | project=${project} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GENRES = ["Drama", "Action", "Comedy", "Thriller", "Documentary", "Horror", "Romance", "Sci-Fi", "Historical", "Animation", "Family", "Crime"]
    CREW_ROLES = ["Director", "Producer", "Cinematographer", "Sound Mixer", "Gaffer", "Grip", "Hair & Makeup Artist", "Costume Designer", "Production Designer", "Script Supervisor", "Location Manager", "Assistant Director", "VFX Supervisor", "Editor"]
    CAST_ROLES = ["Lead", "Lead", "Supporting", "Supporting", "Guest", "Extra", "Stunt Double", "Voice Actor"]
    SHOOT_LOCATIONS = ["Riyadh Old Town", "AlUla Heritage Site", "Jeddah Historic Corniche", "Edge of the World", "Dammam Waterfront", "Studio City Riyadh", "Red Sea Coast", "Diriyah", "Empty Quarter", "Asir Mountains"]
    TIME_OF_DAY = ["Day", "Night", "Dawn", "Dusk", "Morning", "Afternoon"]
    INT_EXT = ["INT", "EXT", "INT/EXT"]
    PROJECT_STATUSES = ["development", "pre_production", "filming", "post_production", "completed", "released", "on_hold", "cancelled"]
    EQUIPMENT_CATEGORIES = ["Camera", "Lenses", "Lighting", "Grip", "Sound", "Electric", "Drones", "Vehicles", "Stages", "Costumes"]
    STAGES = ["Production", "Principal Photography", "Editing", "Sound Design", "Color Grading", "VFX", "Music Score", "Delivery", "Marketing"]
    CITIES = ["Riyadh", "Jeddah", "AlUla", "Dammam", "Makkah", "Madinah", "Abha", "Tabuk"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Ziad", "Huda"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari", "Al-Shammari"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(FilmProductionDataGenerator.FIRST_NAMES)} {random.choice(FilmProductionDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _project_dates(project=None, days_ahead=None):
        if project and project.get("start_date"):
            start = date.fromisoformat(str(project["start_date"])[:10])
        elif days_ahead is not None:
            start = date.today() + timedelta(days=int(days_ahead))
        else:
            start = date.today() + timedelta(days=random.randint(-60, 120))
        return start

    @keyword("Get Film Genres")
    def get_film_genres(self):
        """Returns supported film genres.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Film Genres |
        """
        return list(self.GENRES)

    @keyword("Get Film Crew Roles")
    def get_film_crew_roles(self):
        """Returns supported film crew roles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Film Crew Roles |
        """
        return list(self.CREW_ROLES)

    @keyword("Generate Film Project")
    def generate_film_project(self, title=None, genre=None, director=None, budget=None, status=None):
        """Generates a film project with genre, budget, dates, locations and script stats.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``genre`` (default ``None``): Optional movie genre override.
        - ``director`` (default ``None``): Optional director value; the default or a generated value is used when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``production_id``, ``project_code``, ``title``, ``genre``, ``logline``, ``director``, ``producer``, ``studio``, ``distributor``, ``budget``, ``currency``, ``funding_secured``, ``start_date``, ``end_date``, ``shooting_start_date``, ``shooting_end_date``, ``shoot_days``, ``prep_weeks``, ``post_weeks``, ``script_pages``, ``script_draft``, ``scenes_count``, ``cast_count``, ``crew_count``, ``locations``, ``primary_location``, ``target_runtime_minutes``, ``rating_target``, ``language``, ``subtitles_languages``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Film Project |
        """
        genre = genre or random.choice(self.GENRES)
        if genre not in self.GENRES:
            raise ValueError(f"Unsupported genre '{genre}'")
        title_value = title or f"{random.choice(['The Last', 'Silent', 'Golden', 'Hidden', 'Broken', 'Eternal', 'Desert', 'Distant', 'Forgotten', 'Rising'])} {random.choice(['Oasis', 'Horizon', 'Promise', 'Kingdom', 'Road', 'Shadow', 'Voice', 'Journey', 'Sea', 'City'])}"
        start = date.today() + timedelta(days=random.randint(-90, 180))
        shoot_days = random.randint(20, 120)
        total_budget = round(float(budget), 2) if budget is not None else round(random.uniform(250000, 25000000), 2)
        duration = random.randint(80, 150)
        return {
            "production_id": f"flm_{secrets.token_hex(5)}",
            "project_code": f"FILM-{start.year}-{random.randint(100, 999)}",
            "title": title_value,
            "genre": genre,
            "logline": f"A {genre.lower()} story set in {random.choice(self.CITIES)} where an unexpected discovery changes everything.",
            "director": director or self._person(),
            "producer": self._person(),
            "studio": random.choice(["Saudi Film Studio", "Red Sea Productions", "MBC Studios", "AlUla Film", "Desert Pictures", "Independent"]),
            "distributor": random.choice(["Front Row Filmed Entertainment", "Empire Entertainment", "Netflix MENA", "Local Distribution", "Undecided"]),
            "budget": total_budget,
            "currency": "USD",
            "funding_secured": round(total_budget * random.uniform(0.4, 1.0), 2),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=shoot_days + random.randint(30, 120))).isoformat(),
            "shooting_start_date": start.isoformat(),
            "shooting_end_date": (start + timedelta(days=shoot_days)).isoformat(),
            "shoot_days": shoot_days,
            "prep_weeks": random.randint(4, 20),
            "post_weeks": random.randint(8, 32),
            "script_pages": random.randint(85, 130),
            "script_draft": f"Draft {random.randint(1, 6)}",
            "scenes_count": random.randint(40, 160),
            "cast_count": random.randint(5, 50),
            "crew_count": random.randint(15, 120),
            "locations": random.sample(self.SHOOT_LOCATIONS, k=random.randint(2, 5)),
            "primary_location": random.choice(self.SHOOT_LOCATIONS),
            "target_runtime_minutes": duration,
            "rating_target": random.choice(["G", "PG", "PG-13", "R", "PG-12", "Unrated"]),
            "language": random.choice(["Arabic", "Arabic/English", "English", "Arabic/French"]),
            "subtitles_languages": random.sample(["English", "Arabic", "French", "Spanish", "Turkish"], k=random.randint(1, 3)),
            "status": status or random.choice(self.PROJECT_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 300))),
        }

    @keyword("Generate Film Scene")
    def generate_film_scene(self, project=None, scene_number=None, location=None, int_ext=None, time_of_day=None, status=None):
        """Generates a film scene with location, time, pages, cast, props and duration.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``scene_number`` (default ``None``): Optional scene number value; the default or a generated value is used when omitted.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``int_ext`` (default ``None``): Optional int ext value; the default or a generated value is used when omitted.
        - ``time_of_day`` (default ``None``): Optional time of day value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``scene_id``, ``production_id``, ``project_title``, ``scene_number``, ``scene_heading``, ``int_ext``, ``location``, ``set_description``, ``time_of_day``, ``synopsis``, ``script_pages``, ``estimated_shoot_minutes``, ``cast_required``, ``background_extras``, ``stunts_required``, ``vfx_required``, ``props``, ``costumes``, ``shoot_date``, ``call_time``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Film Scene |
        """
        project = project or self.generate_film_project()
        number = int(scene_number) if scene_number is not None else random.randint(1, int(project.get("scenes_count", 80)))
        location = location or project.get("primary_location") or random.choice(self.SHOOT_LOCATIONS)
        int_ext = int_ext or random.choice(self.INT_EXT)
        time_of_day = time_of_day or random.choice(self.TIME_OF_DAY)
        pages = round(random.uniform(0.5, 6.0), 2)
        shoot_day = self._project_dates(project) + timedelta(days=random.randint(0, max(1, int(project.get("shoot_days", 40)) - 1)))
        return {
            "scene_id": f"scn_{secrets.token_hex(4)}",
            "production_id": project.get("production_id"),
            "project_title": project.get("title"),
            "scene_number": number,
            "scene_heading": f"{int_ext}. {location.upper()} - {time_of_day.upper()}",
            "int_ext": int_ext,
            "location": location,
            "set_description": random.choice(["Living room interior", "Street at night", "Desert road", "Rooftop", "Old market alley", "Hospital corridor", "Coffee shop", "Government office", "Beach at sunset"]),
            "time_of_day": time_of_day,
            "synopsis": random.choice(["Characters discover a hidden document.", "A tense confrontation takes place.", "A chase through the market.", "A quiet conversation reveals the truth.", "The protagonist arrives for the first time.", "A celebration turns emotional."]),
            "script_pages": pages,
            "estimated_shoot_minutes": int(pages * random.uniform(35, 65)),
            "cast_required": random.sample(["Lead Actor", "Lead Actress", "Supporting Actor", "Supporting Actress", "Child Actor", "Crowd"], k=random.randint(1, 4)),
            "background_extras": random.randint(0, 60),
            "stunts_required": random.choice([False, False, False, True]),
            "vfx_required": random.choice([False, False, True]),
            "props": random.sample(["Old letter", "Car", "Suitcase", "Mobile phone", "Sword", "Coffee cups", "Photographs", "Keys", "Ledger"], k=random.randint(1, 4)),
            "costumes": random.sample(["Traditional thobe", "Business suit", "Casual wear", "Evening dress", "Uniform", "Historical robe"], k=random.randint(1, 3)),
            "shoot_date": shoot_day.isoformat(),
            "call_time": f"{random.randint(5, 10):02d}:00",
            "status": status or random.choice(["draft", "scheduled", "scheduled", "shot", "rewrite", "cut"]),
            "notes": random.choice(["", "Golden hour shot", "Permit required", "Weather dependent", "Needs drone shot", "Pickup shot"]),
        }

    @keyword("Generate Film Cast Member")
    def generate_film_cast_member(self, project=None, role_type=None, actor_name=None, character_name=None):
        """Generates a cast member with role, character, agent, fee and availability.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``role_type`` (default ``None``): Optional role type override; a realistic value is chosen when omitted.
        - ``actor_name`` (default ``None``): Optional actor name override; a realistic value is chosen when omitted.
        - ``character_name`` (default ``None``): Optional character name override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``cast_id``, ``production_id``, ``project_title``, ``actor_name``, ``stage_name``, ``role_type``, ``character_name``, ``age_range``, ``gender``, ``nationality``, ``agent``, ``agent_phone``, ``fee``, ``currency``, ``contract_status``, ``shoot_start_date``, ``shoot_days_required``, ``scenes_count``, ``dialogue_days``, ``availability_confirmed``, ``travel_required``, ``accommodation_required``, ``notes``.

        Example:
        | ${result}= | Generate Film Cast Member |
        """
        project = project or self.generate_film_project()
        role_type = role_type or random.choice(self.CAST_ROLES)
        actor = actor_name or self._person()
        character = character_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla', 'Faisal', 'Reem'])} {random.choice(['the Detective', 'the Engineer', 'the Mother', 'the Captain', 'the Journalist', 'the Stranger', 'the King', 'the Doctor'])}"
        fee = round(random.uniform(500, 250000), 2) if role_type not in ("Extra", "Voice Actor") else round(random.uniform(50, 2500), 2)
        start = self._project_dates(project)
        shoot_days = random.randint(1, int(project.get("shoot_days", 40)))
        return {
            "cast_id": f"cast_{secrets.token_hex(4)}",
            "production_id": project.get("production_id"),
            "project_title": project.get("title"),
            "actor_name": actor,
            "stage_name": random.choice([actor, actor.split()[0], f"{actor.split()[0]} Al{random.choice(['Harbi', 'Qahtani'])}"]),
            "role_type": role_type,
            "character_name": character,
            "age_range": random.choice(["18-25", "25-35", "35-45", "45-60", "60+", "Child"]),
            "gender": random.choice(["male", "female"]),
            "nationality": random.choice(["Saudi", "Saudi", "Egyptian", "Jordanian", "Lebanese", "Syrian", "Sudanese", "UAE"]),
            "agent": random.choice(["Talent House KSA", "Cream Agency", "Studio Talent", "Independent", None]),
            "agent_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "fee": fee,
            "currency": "USD",
            "contract_status": random.choice(["signed", "signed", "negotiating", "offer_sent", "declined"]),
            "shoot_start_date": (start + timedelta(days=random.randint(0, max(1, int(project.get("shoot_days", 40)) - 1)))).isoformat(),
            "shoot_days_required": shoot_days,
            "scenes_count": random.randint(1, 25),
            "dialogue_days": random.randint(1, 12),
            "availability_confirmed": random.choice([True, True, False]),
            "travel_required": random.choice([True, False]),
            "accommodation_required": random.choice([True, False]),
            "notes": random.choice(["", "Available from next month", "Needs dialect coach", "Stunt training completed", "Voice approval pending"]),
        }

    @keyword("Generate Shooting Schedule")
    def generate_shooting_schedule(self, project=None, scenes=None, shoot_date=None, location=None, status=None):
        """Generates a daily shooting schedule with call times, scenes, crew and weather.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``scenes`` (default ``None``): Optional scenes value; the default or a generated value is used when omitted.
        - ``shoot_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``schedule_id``, ``schedule_number``, ``production_id``, ``project_title``, ``shoot_date``, ``day_number``, ``location``, ``city``, ``call_time``, ``crew_call_time``, ``shooting_start_time``, ``estimated_wrap_time``, ``lunch_start``, ``lunch_minutes``, ``scenes``, ``scenes_count``, ``total_pages``, ``cast_called``, ``extras_called``, ``crew_size``, ``sunrise``, ``sunset``, ``weather_forecast``, ``temperature_c``, ``equipment_required``, ``permit_required``, ``status``, ``notes``, ``scene_id``, ``scene_number``, ``heading``, ``pages``.

        Example:
        | ${result}= | Generate Shooting Schedule |
        """
        project = project or self.generate_film_project()
        if scenes:
            scene_list = list(scenes)
        else:
            scene_list = [self.generate_film_scene(project) for _ in range(random.randint(1, 5))]
        day = date.fromisoformat(str(shoot_date)[:10]) if shoot_date else self._project_dates(project) + timedelta(days=random.randint(0, max(1, int(project.get("shoot_days", 40)) - 1)))
        call = f"{random.randint(5, 8):02d}:00"
        wrap_hour = random.randint(17, 23)
        return {
            "schedule_id": f"sch_{secrets.token_hex(4)}",
            "schedule_number": f"SH-{day.year}-{random.randint(100, 999)}",
            "production_id": project.get("production_id"),
            "project_title": project.get("title"),
            "shoot_date": day.isoformat(),
            "day_number": random.randint(1, int(project.get("shoot_days", 40))),
            "location": location or project.get("primary_location") or random.choice(self.SHOOT_LOCATIONS),
            "city": random.choice(self.CITIES),
            "call_time": call,
            "crew_call_time": f"{max(3, int(call[:2]) - 1):02d}:30",
            "shooting_start_time": f"{int(call[:2]) + 1:02d}:00",
            "estimated_wrap_time": f"{wrap_hour:02d}:00",
            "lunch_start": f"{random.randint(12, 14):02d}:00",
            "lunch_minutes": random.choice([30, 45, 60]),
            "scenes": [
                {"scene_id": scene.get("scene_id"), "scene_number": scene.get("scene_number"), "heading": scene.get("scene_heading"), "pages": scene.get("script_pages")}
                for scene in scene_list
            ],
            "scenes_count": len(scene_list),
            "total_pages": round(sum(float(scene.get("script_pages", 1)) for scene in scene_list), 2),
            "cast_called": random.sample(["Lead Actor", "Lead Actress", "Supporting Actor", "Supporting Actress", "Child Actor"], k=random.randint(1, 5)),
            "extras_called": random.randint(0, 50),
            "crew_size": random.randint(15, 70),
            "sunrise": random.choice(["05:33", "05:45", "06:02"]),
            "sunset": random.choice(["17:48", "18:05", "18:22"]),
            "weather_forecast": random.choice(["Clear", "Sunny", "Partly cloudy", "Windy", "Dusty", "Hot", "Cool"]),
            "temperature_c": random.randint(12, 44),
            "equipment_required": random.sample(["Camera A", "Camera B", "Drone", "Crane", "Steadicam", "Lighting truck", "Generator", "Sound cart"], k=random.randint(2, 5)),
            "permit_required": random.choice([True, False]),
            "status": status or random.choice(["draft", "draft", "confirmed", "in_progress", "completed", "cancelled", "rescheduled"]),
            "notes": random.choice(["", "Night shoot", "Weather backup plan required", "Special effects scene", "Road closure requested"]),
        }

    @keyword("Generate Location Permit")
    def generate_location_permit(self, project=None, location=None, authority=None, status=None):
        """Generates a filming location permit with dates, fees, requirements and status.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``authority`` (default ``None``): Optional permit authority override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``production_id``, ``project_title``, ``authority``, ``location``, ``city``, ``permit_type``, ``start_date``, ``end_date``, ``days``, ``application_date``, ``fee``, ``currency``, ``insurance_required``, ``insurance_amount``, ``requirements``, ``conditions``, ``submitted_by``, ``status``, ``approval_date``.

        Example:
        | ${result}= | Generate Location Permit |
        """
        project = project or self.generate_film_project()
        location = location or project.get("primary_location") or random.choice(self.SHOOT_LOCATIONS)
        authority = authority or random.choice(["Film Commission", "Municipality", "Heritage Authority", "National Park Authority", "Ministry of Interior", "Royal Commission for AlUla", "Port Authority"])
        start = self._project_dates(project) + timedelta(days=random.randint(0, 10))
        days = random.randint(1, 15)
        fee = round(random.uniform(0, 25000), 2)
        return {
            "permit_id": f"prm_{secrets.token_hex(4)}",
            "permit_number": f"FILM-{random.randint(100000, 999999)}",
            "production_id": project.get("production_id"),
            "project_title": project.get("title"),
            "authority": authority,
            "location": location,
            "city": random.choice(self.CITIES),
            "permit_type": random.choice(["Filming Permit", "Commercial Filming", "Drone Permit", "Road Closure Permit", "Heritage Site Access", "Park Access"]),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=days)).isoformat(),
            "days": days,
            "application_date": (start - timedelta(days=random.randint(7, 30))).isoformat(),
            "fee": fee,
            "currency": "SAR",
            "insurance_required": random.choice([True, True, False]),
            "insurance_amount": round(random.uniform(100000, 5000000), 2) if random.random() < 0.7 else 0.0,
            "requirements": random.sample(["Traffic management plan", "Security personnel", "Restoration deposit", "Site representative", "Drone operator license", "Noise limit", "Environmental assessment", "Power generator approval"], k=random.randint(2, 5)),
            "conditions": random.choice(["", "No filming on Fridays", "Permit must be displayed on set", "Restore site after wrap", "Notify local police", "Hours limited to 07:00-22:00"]),
            "submitted_by": self._person(),
            "status": status or random.choice(["draft", "submitted", "under_review", "approved", "approved", "rejected", "expired"]),
            "approval_date": (start - timedelta(days=random.randint(1, 7))).isoformat() if random.random() < 0.7 else None,
        }

    @keyword("Generate Production Equipment Order")
    def generate_production_equipment_order(self, project=None, supplier=None, rental_days=None, items=None):
        """Generates an equipment rental order with itemized prices, deposit and total.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``supplier`` (default ``None``): Optional supplier value; the default or a generated value is used when omitted.
        - ``rental_days`` (default ``None``): Optional day offset/value for rental days; derived from today when omitted.
        - ``items`` (default ``None``): List of item texts/values to process.

        Returns:
        Dictionary with keys: ``order_id``, ``order_number``, ``production_id``, ``project_title``, ``supplier``, ``supplier_contact``, ``items``, ``items_count``, ``rental_start_date``, ``rental_end_date``, ``rental_days``, ``delivery_date``, ``pickup_date``, ``delivery_address``, ``subtotal``, ``deposit``, ``vat``, ``total``, ``balance_due``, ``currency``, ``insurance_included``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Production Equipment Order |
        """
        project = project or self.generate_film_project()
        supplier = supplier or random.choice(["Gulf Cameras", "Cine Rental KSA", "Desert Light & Grip", "Pro Sound Arabia", "Media House Rentals", "AlUla Film Services"])
        days = int(rental_days) if rental_days is not None else random.randint(1, int(project.get("shoot_days", 40)))
        if items:
            item_names = list(items)
        else:
            item_names = [
                ("ARRI Alexa Mini", 850), ("RED Komodo", 650), ("Sony FX9", 400),
                ("Cinema Lens Set", 500), ("LED Light Panel", 120), ("HMI 12K", 900),
                ("Dolly System", 450), ("Crane", 1200), ("Sound Recorder", 250),
                ("Wireless Mic Kit", 150), ("Drone", 700), ("Generator", 300),
            ]
        selected = random.sample(item_names, k=min(random.randint(2, 5), len(item_names)))
        line_items = []
        subtotal = 0.0
        for item in selected:
            if isinstance(item, (list, tuple)):
                name, daily = item[0], float(item[1])
            else:
                name, daily = str(item), round(random.uniform(80, 900), 2)
            qty = random.randint(1, 3)
            total_line = round(daily * qty * days, 2)
            subtotal += total_line
            line_items.append({"item_name": name, "category": random.choice(self.EQUIPMENT_CATEGORIES), "quantity": qty, "daily_rate": daily, "days": days, "line_total": total_line})
        subtotal = round(subtotal, 2)
        deposit = round(subtotal * 0.25, 2)
        vat = round(subtotal * 0.15, 2)
        start = self._project_dates(project)
        return {
            "order_id": f"eqo_{secrets.token_hex(4)}",
            "order_number": f"EQ-{start.year}-{random.randint(1000, 9999)}",
            "production_id": project.get("production_id"),
            "project_title": project.get("title"),
            "supplier": supplier,
            "supplier_contact": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "items": line_items,
            "items_count": len(line_items),
            "rental_start_date": start.isoformat(),
            "rental_end_date": (start + timedelta(days=days)).isoformat(),
            "rental_days": days,
            "delivery_date": (start - timedelta(days=random.choice([0, 1, 2]))).isoformat(),
            "pickup_date": (start + timedelta(days=days + 1)).isoformat(),
            "delivery_address": project.get("primary_location"),
            "subtotal": subtotal,
            "deposit": deposit,
            "vat": vat,
            "total": round(subtotal + vat, 2),
            "balance_due": round(subtotal + vat - deposit, 2),
            "currency": "SAR",
            "insurance_included": random.choice([True, True, False]),
            "status": random.choice(["draft", "confirmed", "confirmed", "delivered", "returned", "damaged", "cancelled"]),
            "notes": random.choice(["", "Backup camera requested", "Deliver to unit base by 05:00", "Late return penalty applies", "Operator included"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 45))),
        }

    @keyword("Generate Post Production Task")
    def generate_post_production_task(self, project=None, stage=None, title=None, status=None):
        """Generates a post-production task with deliverable, deadline, vendor and progress.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``stage`` (default ``None``): Optional stage value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``task_id``, ``task_number``, ``production_id``, ``project_title``, ``stage``, ``title``, ``deliverable``, ``assigned_to``, ``start_date``, ``deadline``, ``days_remaining``, ``estimated_hours``, ``hours_spent``, ``progress_percent``, ``priority``, ``review_rounds``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Post Production Task |
        """
        project = project or self.generate_film_project()
        stage = stage or random.choice(self.STAGES)
        if stage not in self.STAGES:
            stage = random.choice(self.STAGES)
        days = random.choice([3, 7, 14, 21, 30, 60])
        deadline = date.today() + timedelta(days=days)
        return {
            "task_id": f"ppt_{secrets.token_hex(4)}",
            "task_number": f"POST-{random.randint(100000, 999999)}",
            "production_id": project.get("production_id"),
            "project_title": project.get("title"),
            "stage": stage,
            "title": title or f"{stage} - {random.choice(['Reel 1', 'Reel 2', 'Final Cut', 'Dialogue Pass', 'Music Cue', 'VFX Shot 12', 'Color Pass', 'Master Delivery'])}",
            "deliverable": random.choice(["Locked cut", "Stereo mix", "5.1 surround mix", "Final color master", "DCP", "Subtitled master", "Promo trailer", "Broadcast master"]),
            "assigned_to": random.choice(["In-house team", "Post House Riyadh", "CinePost Jeddah", "Sound Lab", "VFX Studio", "Freelance editor"]),
            "start_date": (date.today() - timedelta(days=random.randint(0, 20))).isoformat(),
            "deadline": deadline.isoformat(),
            "days_remaining": days,
            "estimated_hours": random.choice([8, 16, 24, 40, 80, 120, 200]),
            "hours_spent": random.randint(0, 150),
            "progress_percent": random.choice([0, 0, 10, 25, 50, 75, 90, 100]),
            "priority": random.choice(["low", "normal", "normal", "high", "urgent"]),
            "review_rounds": random.randint(0, 5),
            "status": status or random.choice(["not_started", "in_progress", "in_progress", "review", "approved", "completed", "blocked"]),
            "notes": random.choice(["", "Awaiting director notes", "Client revision requested", "Final review pending", "Deliver to festival deadline"]),
        }

    @keyword("Generate Film Release")
    def generate_film_release(self, project=None, release_date=None, platforms=None, territory=None, status=None):
        """Generates a film release plan with date, platforms, countries, rating and box office.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``release_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``platforms`` (default ``None``): Optional platforms value; the default or a generated value is used when omitted.
        - ``territory`` (default ``None``): Optional territory value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``release_id``, ``release_code``, ``production_id``, ``film_title``, ``genre``, ``release_date``, ``days_until_release``, ``release_type``, ``platforms``, ``territories``, ``primary_territory``, ``rating``, ``marketing_budget``, ``marketing_channels``, ``box_office``, ``currency``, ``opening_weekend``, ``awards_submitted``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Film Release |
        """
        project = project or self.generate_film_project()
        if release_date:
            day = date.fromisoformat(str(release_date)[:10])
        else:
            day = date.today() + timedelta(days=random.choice([-180, -30, 14, 30, 90, 180, 365]))
        platforms = platforms or random.sample(["Cinemas", "Netflix", "Shahid", "Prime Video", "OSN+", "Airline", "TV", "DVD/Blu-ray"], k=random.randint(1, 4))
        countries = random.sample(["Saudi Arabia", "UAE", "Egypt", "Kuwait", "Qatar", "Bahrain", "Oman", "Jordan", "UK", "USA", "France"], k=random.randint(1, 6))
        box_office = round(random.uniform(0, 30000000), 2) if day <= date.today() and "Cinemas" in platforms else 0.0
        return {
            "release_id": f"rel_{secrets.token_hex(4)}",
            "release_code": f"REL-{day.year}-{random.randint(100, 999)}",
            "production_id": project.get("production_id"),
            "film_title": project.get("title"),
            "genre": project.get("genre"),
            "release_date": day.isoformat(),
            "days_until_release": (day - date.today()).days,
            "release_type": random.choice(["Theatrical", "Streaming", "Hybrid", "Festival Premiere", "TV Broadcast", "Digital Only"]),
            "platforms": platforms,
            "territories": countries,
            "primary_territory": territory or countries[0],
            "rating": project.get("rating_target", random.choice(["PG", "PG-13", "R", "PG-12"])),
            "marketing_budget": round(random.uniform(50000, 5000000), 2),
            "marketing_channels": random.sample(["Social Media", "Billboards", "TV Spots", "Cinema Trailers", "Influencers", "Press Junket", "Festival Screening"], k=random.randint(1, 4)),
            "box_office": box_office,
            "currency": "USD",
            "opening_weekend": round(box_office * random.uniform(0.2, 0.5), 2) if box_office else 0.0,
            "awards_submitted": random.sample(["Oscars", "BAFTA", "Cannes", "Venice", "Red Sea Film Festival", "Local Film Awards"], k=random.randint(0, 2)),
            "status": status or random.choice(["planned", "planned", "announced", "released", "released", "delayed", "cancelled"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 200))),
        }
