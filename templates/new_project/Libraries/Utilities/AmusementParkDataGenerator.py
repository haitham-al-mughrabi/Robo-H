import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AmusementParkDataGenerator:
    """
    Robot Framework library for amusement/theme-park test data: parks, rides,
    ride maintenance, operation logs, tickets, bookings, food stalls and
    incidents.

    Examples:
    | ${park}= | Generate Amusement Park | city=Riyadh |
    | ${ride}= | Generate Amusement Ride | park=${park} | ride_type=Roller Coaster |
    | ${ticket}= | Generate Park Ticket | park=${park} | ticket_type=Day Pass |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    RIDE_TYPES = ["Roller Coaster", "Ferris Wheel", "Carousel", "Drop Tower", "Swing Ride", "Bumper Cars", "Log Flume", "Water Slide", "Train Ride", "Haunted House", "Swinging Ship", "Kiddie Coaster", "Simulator", "Observation Tower", "Boat Ride", "Teacups"]
    THRILL_LEVELS = ["kids", "family", "mild", "moderate", "high", "extreme"]
    RIDE_STATUSES = ["operational", "operational", "operational", "operational", "testing", "maintenance", "closed", "weather_hold", "refurbishment"]
    TICKET_TYPES = ["Day Pass", "Half-Day Pass", "Family Pass", "Season Pass", "Fast Track", "Kids Ticket", "Senior Ticket", "Group Pass", "Evening Pass", "Annual Pass"]
    TICKET_STATUSES = ["issued", "issued", "active", "used", "used", "expired", "cancelled", "refunded"]
    BOOKING_STATUSES = ["pending", "confirmed", "confirmed", "checked_in", "completed", "completed", "cancelled", "no_show"]
    INCIDENT_TYPES = ["Ride Malfunction", "Minor Injury", "Slip and Fall", "Lost Child", "Guest Illness", "Weather Evacuation", "Security Incident", "Food Allergy", "Queue Dispute", "Lost Item"]
    SEVERITIES = ["minor", "minor", "minor", "moderate", "major", "critical"]
    STALL_CUISINES = ["Burgers", "Pizza", "Ice Cream", "Popcorn", "Churros", "Shawarma", "Hot Dogs", "Cotton Candy", "Coffee", "Juices", "Funnel Cake", "Nuggets", "Nachos", "Crepes"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    PARK_NAMES = ["Kingdom Fun Park", "Desert Adventure Park", "Riyadh Wonderland", "Gulf Thrill Park", "Oasis Theme Park", "Carnival City", "Skyline Amusement Park", "Sunset Fairground"]
    RIDE_NAMES = ["Dragon's Fury", "Sky Drop", "Ocean Wave", "Thunder Mountain", "Magic Carousel", "Star Flyer", "Wild River", "Cosmic Coaster", "Pirate Ship", "Happy Train", "Rainbow Wheel", "Turbulence", "Moonlight Swing", "Splash Canyon"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(AmusementParkDataGenerator.FIRST_NAMES)} {random.choice(AmusementParkDataGenerator.LAST_NAMES)}"

    @keyword("Get Amusement Ride Types")
    def get_amusement_ride_types(self):
        """Returns supported amusement ride types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Amusement Ride Types |
        """
        return list(self.RIDE_TYPES)

    @keyword("Get Ride Thrill Levels")
    def get_ride_thrill_levels(self):
        """Returns supported ride thrill levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ride Thrill Levels |
        """
        return list(self.THRILL_LEVELS)

    @keyword("Generate Amusement Park")
    def generate_amusement_park(self, name=None, city=None, status=None):
        """Generates an amusement park with size, rides, capacity, facilities, ticket prices and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``park_id``, ``park_code``, ``name``, ``city``, ``district``, ``address``, ``area_sqm``, ``opened_year``, ``owner_company``, ``daily_capacity``, ``annual_visitors``, ``rides_count``, ``thrill_rides_count``, ``family_rides_count``, ``kids_rides_count``, ``water_attractions_count``, ``shows_count``, ``food_stalls_count``, ``gift_shops_count``, ``parking_spaces``, ``opening_hours``, ``closed_days``, ``night_events``, ``seasonal_events``, ``covered_parking``, ``metro_access``, ``hotel_onsite``, ``water_park_included``, ``ticket_price_adult``, ``ticket_price_child``, ``fast_track_price``, ``season_pass_price``, ``currency``, ``safety_certificate_valid``, ``insurance_valid``, ``first_aid_clinics``, ``accessible_rides``, ``guest_rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Amusement Park |
        """
        city = city or random.choice(self.CITIES)
        name = name or random.choice(self.PARK_NAMES)
        area = round(random.uniform(15000, 600000), 0)
        capacity = int(area / random.uniform(2.5, 6.0)) if area else random.randint(2000, 50000)
        return {
            "park_id": f"amp_{secrets.token_hex(4)}",
            "park_code": f"AP-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Highway Exit 12', 'Entertainment Boulevard', 'Corniche Road'])}, {city}",
            "area_sqm": area,
            "opened_year": random.randint(1990, 2024),
            "owner_company": random.choice(["Saudi Entertainment Ventures", "Gulf Parks Group", "Al Noor Leisure", "International Theme Parks", "Municipal Authority", "Private Operator"]),
            "daily_capacity": capacity,
            "annual_visitors": int(capacity * random.uniform(180, 330)),
            "rides_count": random.randint(6, 60),
            "thrill_rides_count": random.randint(1, 15),
            "family_rides_count": random.randint(3, 25),
            "kids_rides_count": random.randint(2, 20),
            "water_attractions_count": random.randint(0, 8),
            "shows_count": random.randint(0, 10),
            "food_stalls_count": random.randint(3, 45),
            "gift_shops_count": random.randint(1, 15),
            "parking_spaces": int(random.uniform(500, 8000)),
            "opening_hours": random.choice(["10:00-23:00", "09:00-22:00", "12:00-00:00", "14:00-23:00", "10:00-20:00"]),
            "closed_days": random.sample(["Monday", "Tuesday", "Wednesday"], k=random.randint(0, 1)),
            "night_events": random.choice([True, True, False]),
            "seasonal_events": random.choice([True, True, False]),
            "covered_parking": random.choice([True, False]),
            "metro_access": random.choice([True, True, False]),
            "hotel_onsite": random.choice([False, False, True]),
            "water_park_included": random.choice([False, False, True]),
            "ticket_price_adult": round(random.uniform(120, 420), 2),
            "ticket_price_child": round(random.uniform(70, 260), 2),
            "fast_track_price": round(random.uniform(80, 350), 2),
            "season_pass_price": round(random.uniform(900, 4000), 2),
            "currency": "SAR",
            "safety_certificate_valid": random.choice([True, True, False]),
            "insurance_valid": random.choice([True, True, False]),
            "first_aid_clinics": random.randint(1, 6),
            "accessible_rides": random.randint(1, max(2, random.randint(2, 20))),
            "guest_rating": round(random.uniform(3.3, 5.0), 1),
            "reviews_count": random.randint(20, 15000),
            "status": status or random.choice(["open", "open", "open", "seasonal", "renovation", "closed"]),
            "notes": random.choice(["", "New roller coaster opening", "Summer event season", "Water park expansion", "Annual maintenance scheduled", "Family-friendly park"]),
        }

    @keyword("Generate Amusement Ride")
    def generate_amusement_ride(self, park=None, ride_type=None, thrill_level=None, status=None):
        """Generates an amusement ride with category, limits, capacity, cycle time, safety and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``ride_type`` (default ``None``): Optional ride type override; a realistic value is chosen when omitted.
        - ``thrill_level`` (default ``None``): Optional thrill level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``ride_id``, ``ride_code``, ``name``, ``park_id``, ``park_name``, ``city``, ``ride_type``, ``thrill_level``, ``manufacturer``, ``model``, ``year_installed``, ``refurbished_year``, ``height_m``, ``max_speed_kmh``, ``track_length_m``, ``ride_duration_seconds``, ``capacity_per_hour``, ``riders_per_vehicle``, ``vehicles_count``, ``min_height_cm``, ``max_height_cm``, ``min_age_years``, ``max_weight_kg``, ``pregnant_restricted``, ``health_restrictions``, ``must_be_accompanied``, ``seat_belt``, ``over_shoulder_restraint``, ``loose_items_forbidden``, ``wheelchair_accessible``, ``photo_ride``, ``on_ride_photo_price``, ``lighting``, ``theme``, ``manufacture_date``, ``last_inspection_date``, ``next_inspection_date``, ``daily_cycles_average``, ``current_wait_minutes``, ``virtual_queue_available``, ``single_rider_line``, ``operator_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Amusement Ride |
        """
        park = park or self.generate_amusement_park()
        ride_type = ride_type or random.choice(self.RIDE_TYPES)
        if ride_type not in self.RIDE_TYPES:
            ride_type = "Carousel"
        thrill_level = thrill_level or random.choice(self.THRILL_LEVELS)
        if thrill_level not in self.THRILL_LEVELS:
            thrill_level = "family"
        min_height = {"kids": random.choice([70, 80, 90, 100]), "family": random.choice([90, 100, 110, 120]), "mild": random.choice([100, 110, 120]), "moderate": random.choice([120, 130, 140]), "high": random.choice([130, 140, 150]), "extreme": random.choice([140, 150, 160])}.get(thrill_level, 100)
        return {
            "ride_id": f"amr_{secrets.token_hex(4)}",
            "ride_code": f"RD-{random.randint(100, 999)}",
            "name": random.choice(self.RIDE_NAMES),
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "ride_type": ride_type,
            "thrill_level": thrill_level,
            "manufacturer": random.choice(["Intamin", "B&M", "Vekoma", "Zamperla", "Mack Rides", "S&S Worldwide", "Fabbri Group", "Moser's Rides", "Local Manufacturer"]),
            "model": f"{ride_type.split()[0]}-{random.randint(100, 999)}",
            "year_installed": random.randint(1995, 2025),
            "refurbished_year": random.choice([None, 2018, 2020, 2022, 2023, 2024, 2025]),
            "height_m": round(random.uniform(3, 90), 1),
            "max_speed_kmh": round(random.uniform(8, 140), 1),
            "track_length_m": random.randint(0, 1800) if "Coaster" in ride_type or "Flume" in ride_type else 0,
            "ride_duration_seconds": random.randint(35, 240),
            "capacity_per_hour": random.randint(120, 2400),
            "riders_per_vehicle": random.randint(2, 40),
            "vehicles_count": random.randint(1, 12),
            "min_height_cm": min_height,
            "max_height_cm": random.choice([None, None, 190, 195, 200]),
            "min_age_years": random.randint(0, 14),
            "max_weight_kg": random.choice([100, 110, 120, 130, None]),
            "pregnant_restricted": thrill_level in ("high", "extreme") or random.choice([True, False]),
            "health_restrictions": random.sample(["Heart conditions", "Back or neck issues", "Recent surgery", "Motion sickness", "Epilepsy", "None"], k=random.randint(1, 3)),
            "must_be_accompanied": thrill_level == "kids" and random.choice([True, True, False]),
            "seat_belt": random.choice([True, True, False]),
            "over_shoulder_restraint": thrill_level in ("high", "extreme") or random.choice([False, False, True]),
            "loose_items_forbidden": random.choice([True, True, False]),
            "wheelchair_accessible": random.choice([False, False, True]),
            "photo_ride": random.choice([True, True, False]),
            "on_ride_photo_price": round(random.uniform(15, 60), 2),
            "lighting": random.choice(["LED", "Spotlights", "Themed", "None"]),
            "theme": random.choice(["Adventure", "Fantasy", "Jungle", "Space", "Ocean", "Desert", "Cartoon", "Horror", "Retro"]),
            "manufacture_date": (date.today() - timedelta(days=random.randint(1000, 9000))).isoformat(),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(0, 120))).isoformat(),
            "next_inspection_date": (date.today() + timedelta(days=random.randint(1, 180))).isoformat(),
            "daily_cycles_average": random.randint(20, 400),
            "current_wait_minutes": random.choice([0, 5, 10, 15, 20, 30, 45, 60, 90]),
            "virtual_queue_available": random.choice([False, False, True]),
            "single_rider_line": random.choice([False, False, True]),
            "operator_count": random.randint(1, 5),
            "status": status or random.choice(self.RIDE_STATUSES),
            "notes": random.choice(["", "Refurbished restraint system", "Popular at night", "Weather sensitive", "New LED lighting", "Inspection due next month"]),
        }

    @keyword("Generate Ride Maintenance")
    def generate_ride_maintenance(self, ride=None, days_from_now=None, status=None):
        """Generates a ride maintenance work order with inspection type, tasks, parts, downtime and status.

        Arguments:
        - ``ride`` (default ``None``): Optional ride value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``maintenance_id``, ``work_order_number``, ``ride_id``, ``ride_name``, ``park_name``, ``ride_type``, ``maintenance_type``, ``scheduled_date``, ``start_time``, ``duration_hours``, ``technician_lead``, ``technicians_count``, ``tasks``, ``tasks_count``, ``inspection_result``, ``parts_used``, ``parts_cost``, ``labor_cost``, ``total_cost``, ``vendor``, ``downtime_hours``, ``ride_closed_during_work``, ``safety_signoff``, ``test_cycles_completed``, ``photos_count``, ``follow_up_required``, ``follow_up_date``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ride Maintenance |
        """
        ride = ride or self.generate_amusement_ride()
        day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, -2, 0, 1, 2, 3, 7, 14]))
        tasks = random.sample(["Daily safety inspection", "Brake system check", "Restraint verification", "Lubrication", "Hydraulic inspection", "Sensor calibration", "Motor inspection", "Chain tension check", "Track inspection", "Seat belt replacement", "Tire replacement", "Control panel test", "Emergency stop test"], k=random.randint(2, 6))
        hours = round(random.uniform(0.5, 10.0), 1)
        parts_cost = round(random.uniform(0, 6500), 2)
        labor_cost = round(hours * random.uniform(120, 450), 2)
        total_cost = round(parts_cost + labor_cost, 2)
        return {
            "maintenance_id": f"amm_{secrets.token_hex(4)}",
            "work_order_number": f"MWO-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "ride_id": ride.get("ride_id"),
            "ride_name": ride.get("name"),
            "park_name": ride.get("park_name"),
            "ride_type": ride.get("ride_type"),
            "maintenance_type": random.choice(["Daily Inspection", "Weekly Inspection", "Monthly Inspection", "Annual Inspection", "Preventive Maintenance", "Corrective Repair", "Emergency Repair", "Refurbishment", "Manufacturer Recall"]),
            "scheduled_date": day.isoformat(),
            "start_time": random.choice(["05:00", "06:00", "07:00", "08:00", "09:00", "10:00", "22:00", "23:00"]),
            "duration_hours": hours,
            "technician_lead": self._person(),
            "technicians_count": random.randint(1, 8),
            "tasks": tasks,
            "tasks_count": len(tasks),
            "inspection_result": random.choice(["passed", "passed", "passed", "passed", "minor_issues", "failed", "pending"]),
            "parts_used": random.sample(["Brake pads", "Seat belts", "Hydraulic oil", "LED lights", "Proximity sensor", "Drive chain", "Wheel bearings", "Restraint harness", "Control relay", "Grease", "Bolts & fasteners"], k=random.randint(0, 4)),
            "parts_cost": parts_cost,
            "labor_cost": labor_cost,
            "total_cost": total_cost,
            "vendor": random.choice(["In-house maintenance", "Manufacturer service", "Third-party specialist", "Local contractor"]),
            "downtime_hours": round(hours * random.uniform(1.0, 1.8), 1),
            "ride_closed_during_work": random.choice([True, True, True, False]),
            "safety_signoff": random.choice([True, True, False]),
            "test_cycles_completed": random.randint(0, 50),
            "photos_count": random.randint(0, 8),
            "follow_up_required": random.choice([False, False, True]),
            "follow_up_date": (day + timedelta(days=random.choice([3, 7, 14, 30]))).isoformat() if random.random() < 0.35 else None,
            "currency": "SAR",
            "status": status or random.choice(["scheduled", "scheduled", "in_progress", "testing", "completed", "completed", "completed", "failed", "overdue", "cancelled"]),
            "notes": random.choice(["", "Parts ordered", "Ride cleared for operation", "Manufacturer advisory applied", "Need second technician", "Complete before park opening"]),
        }

    @keyword("Generate Ride Operation Log")
    def generate_ride_operation_log(self, ride=None, status=None):
        """Generates a ride operation log entry with cycles, riders, downtime, operator and status.

        Arguments:
        - ``ride`` (default ``None``): Optional ride value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``log_id``, ``log_number``, ``ride_id``, ``ride_name``, ``park_name``, ``ride_type``, ``log_date``, ``shift``, ``started_at``, ``ended_at``, ``duration_hours``, ``operator_name``, ``assistant_name``, ``cycles_completed``, ``riders_count``, ``capacity_per_hour``, ``utilization_percent``, ``average_wait_minutes``, ``max_wait_minutes``, ``empty_seats``, ``downtime_minutes``, ``downtime_reason``, ``weather_hold_minutes``, ``temperature_c``, ``inspection_before_start``, ``safety_announcements_played``, ``photo_sales``, ``merch_sales``, ``incidents_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ride Operation Log |
        """
        ride = ride or self.generate_amusement_ride()
        started = self._now() - timedelta(hours=random.randint(1, 12))
        duration_hours = random.choice([1, 2, 4, 6, 8, 10])
        capacity = int(ride.get("capacity_per_hour", 600))
        riders = int(capacity * duration_hours * random.uniform(0.4, 0.95))
        return {
            "log_id": f"amlog_{secrets.token_hex(4)}",
            "log_number": f"OP-{started.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "ride_id": ride.get("ride_id"),
            "ride_name": ride.get("name"),
            "park_name": ride.get("park_name"),
            "ride_type": ride.get("ride_type"),
            "log_date": started.date().isoformat(),
            "shift": random.choice(["Morning", "Afternoon", "Evening", "Night"]),
            "started_at": self._iso(started),
            "ended_at": self._iso(started + timedelta(hours=duration_hours)),
            "duration_hours": duration_hours,
            "operator_name": self._person(),
            "assistant_name": self._person(),
            "cycles_completed": random.randint(10, max(20, int(capacity * duration_hours / 20))),
            "riders_count": riders,
            "capacity_per_hour": capacity,
            "utilization_percent": round(min(100.0, riders * 100.0 / max(1, capacity * duration_hours)), 1),
            "average_wait_minutes": random.randint(0, 60),
            "max_wait_minutes": random.randint(5, 120),
            "empty_seats": random.randint(0, max(1, int(riders * 0.15))),
            "downtime_minutes": random.choice([0, 0, 0, 5, 10, 15, 30, 60]),
            "downtime_reason": random.choice([None, None, None, "Ride stop button pressed", "Guest illness", "Weather hold", "Sensor fault", "Loose item retrieval", "Restraint adjustment", "Power dip"]),
            "weather_hold_minutes": random.choice([0, 0, 0, 0, 15, 30]),
            "temperature_c": round(random.uniform(18, 45), 1),
            "inspection_before_start": random.choice([True, True, True, False]),
            "safety_announcements_played": random.choice([True, True, False]),
            "photo_sales": random.randint(0, int(riders * 0.25)),
            "merch_sales": round(random.uniform(0, 5000), 2),
            "incidents_count": random.choice([0, 0, 0, 0, 1]),
            "status": status or random.choice(["open", "completed", "completed", "completed", "closed_weather", "closed_maintenance", "aborted"]),
            "notes": random.choice(["", "Smooth operation", "Long queue at midday", "Brief weather stop", "Trained new operator", "Guest lost item retrieved"]),
        }

    @keyword("Generate Park Ticket")
    def generate_park_ticket(self, park=None, ticket_type=None, price=None, status=None):
        """Generates an amusement park ticket with type, dates, price, taxes, QR and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``park_id``, ``park_name``, ``city``, ``ticket_type``, ``visitor_name``, ``visitor_email``, ``visitor_phone``, ``visit_date``, ``valid_from``, ``valid_until``, ``valid_days``, ``adults_count``, ``children_count``, ``includes_water_park``, ``includes_meal``, ``price``, ``tax``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``purchase_channel``, ``qr_code``, ``fast_track_addon``, ``locker_rental``, ``stroller_rental``, ``parking_included``, ``discount_code``, ``group_booking``, ``checked_in``, ``checked_in_at``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Park Ticket |
        """
        park = park or self.generate_amusement_park()
        ticket_type = ticket_type or random.choice(self.TICKET_TYPES)
        if ticket_type not in self.TICKET_TYPES:
            ticket_type = "Day Pass"
        base = float(price) if price is not None else float(park.get("ticket_price_adult", 250))
        multiplier = {"Day Pass": 1.0, "Half-Day Pass": 0.65, "Family Pass": 3.2, "Season Pass": 4.5, "Fast Track": 0.8, "Kids Ticket": 0.55, "Senior Ticket": 0.6, "Group Pass": 0.85, "Evening Pass": 0.55, "Annual Pass": 6.0}.get(ticket_type, 1.0)
        ticket_price = round(base * multiplier * random.uniform(0.9, 1.15), 2)
        vat = round(ticket_price * 0.15, 2)
        total = round(ticket_price + vat, 2)
        visit_day = date.today() + timedelta(days=random.choice([-10, 0, 0, 1, 2, 5, 10, 30]))
        valid_days = 365 if "Season" in ticket_type or "Annual" in ticket_type else 1
        ticket_number = f"APT-{random.randint(100000000, 999999999)}"
        return {
            "ticket_id": f"amt_{secrets.token_hex(5)}",
            "ticket_number": ticket_number,
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "ticket_type": ticket_type,
            "visitor_name": self._person(),
            "visitor_email": f"guest_{secrets.token_hex(3)}@example.com",
            "visitor_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "visit_date": visit_day.isoformat(),
            "valid_from": (visit_day if valid_days == 1 else date.today()).isoformat(),
            "valid_until": (visit_day + timedelta(days=valid_days)).isoformat(),
            "valid_days": valid_days,
            "adults_count": random.randint(1, 2) if ticket_type == "Family Pass" else 1,
            "children_count": random.randint(2, 4) if ticket_type == "Family Pass" else 0,
            "includes_water_park": bool(park.get("water_park_included", False)) and random.choice([True, False]),
            "includes_meal": ticket_type in ("Family Pass", "Season Pass", "Annual Pass") and random.choice([True, False]),
            "price": ticket_price,
            "tax": vat,
            "total": total,
            "currency": park.get("currency", "SAR"),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Cash", "Bank Transfer", "Gift Card"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "refunded"]),
            "purchase_channel": random.choice(["Website", "Mobile App", "Ticket Office", "Group Booking", "Travel Agency", "Hotel Desk", "Kiosk"]),
            "qr_code": f"APQR-{secrets.token_hex(5).upper()}",
            "fast_track_addon": ticket_type == "Fast Track" or random.choice([False, False, True]),
            "locker_rental": random.choice([False, False, True]),
            "stroller_rental": random.choice([False, False, True]),
            "parking_included": random.choice([False, True]),
            "discount_code": random.choice([None, None, None, "FAMILY10", "EARLY15", "SUMMER20"]),
            "group_booking": ticket_type == "Group Pass",
            "checked_in": random.choice([True, False]) if visit_day <= date.today() else False,
            "checked_in_at": self._iso(self._now() - timedelta(hours=random.randint(1, 6))) if visit_day == date.today() and random.random() < 0.6 else None,
            "status": status or random.choice(self.TICKET_STATUSES),
            "notes": random.choice(["", "Collect at will call", "Birthday celebration", "Wheelchair access required", "Family with young children", "Group leader will collect"]),
        }

    @keyword("Generate Park Booking")
    def generate_park_booking(self, park=None, ticket=None, visitors_count=None, visit_date=None, status=None):
        """Generates a group/park booking with visit date, visitors, add-ons, pricing, deposit and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``ticket`` (default ``None``): Optional ticket value; the default or a generated value is used when omitted.
        - ``visitors_count`` (default ``None``): Optional number of visitors items; randomized when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``park_id``, ``park_name``, ``city``, ``booking_type``, ``booking_channel``, ``lead_visitor_name``, ``lead_visitor_phone``, ``lead_visitor_email``, ``visit_date``, ``arrival_time``, ``visitors_count``, ``adults_count``, ``children_count``, ``ticket_type``, ``ticket_price``, ``ticket_total``, ``addons``, ``addons_total``, ``subtotal``, ``discount``, ``vat``, ``total``, ``deposit_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``contact_person_on_site``, ``special_requests``, ``weather_forecast``, ``cancellation_allowed``, ``cancellation_policy_hours``, ``checked_in``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Park Booking |
        """
        park = park or self.generate_amusement_park()
        ticket = ticket or self.generate_park_ticket(park=park)
        visitors = int(visitors_count) if visitors_count is not None else random.randint(2, 20)
        visit = date.fromisoformat(str(visit_date)[:10]) if visit_date else date.today() + timedelta(days=random.choice([0, 0, 1, 2, 5, 7, 14, 30]))
        ticket_price = float(ticket.get("price", 250))
        ticket_total = round(ticket_price * visitors, 2)
        addons = []
        addon_total = 0.0
        for addon, cost in random.sample([("Fast Track", 120), ("Meal Voucher", 55), ("Locker", 30), ("Parking", 25), ("Photo Package", 80), ("Birthday Package", 350), ("Character Meet", 70)], k=random.randint(0, 3)):
            addons.append({"addon": addon, "unit_price": float(cost), "quantity": visitors if addon != "Birthday Package" else 1})
            addon_total += cost * (visitors if addon != "Birthday Package" else 1)
        subtotal = round(ticket_total + addon_total, 2)
        discount = round(subtotal * random.choice([0.0, 0.0, 0.05, 0.1, 0.15]), 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        deposit = round(total * random.choice([0.0, 0.25, 0.5, 1.0]), 2)
        return {
            "booking_id": f"amb_{secrets.token_hex(5)}",
            "booking_reference": f"AB-{random.randint(100000, 999999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "booking_type": random.choice(["General Admission", "Group", "Birthday Party", "School Trip", "Corporate Event", "VIP Experience", "Season Pass Holder"]),
            "booking_channel": random.choice(["Website", "Phone", "Group Sales", "Travel Agency", "School Coordinator", "Hotel Desk", "Walk-in"]),
            "lead_visitor_name": self._person(),
            "lead_visitor_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "lead_visitor_email": f"booking_{secrets.token_hex(3)}@example.com",
            "visit_date": visit.isoformat(),
            "arrival_time": random.choice(["09:00", "10:00", "11:00", "12:00", "14:00", "16:00", "18:00"]),
            "visitors_count": visitors,
            "adults_count": random.randint(1, max(1, visitors - 1)),
            "children_count": max(0, visitors - random.randint(1, max(1, visitors - 1))),
            "ticket_type": ticket.get("ticket_type"),
            "ticket_price": ticket_price,
            "ticket_total": ticket_total,
            "addons": addons,
            "addons_total": round(addon_total, 2),
            "subtotal": subtotal,
            "discount": discount,
            "vat": vat,
            "total": total,
            "deposit_paid": deposit,
            "balance_due": round(total - deposit, 2),
            "currency": park.get("currency", "SAR"),
            "payment_method": random.choice(["Mada", "Apple Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": "paid" if deposit >= total else ("deposit_paid" if deposit > 0 else random.choice(["pending", "unpaid"])),
            "contact_person_on_site": self._person(),
            "special_requests": random.sample(["Wheelchair access", "Birthday cake", "Vegetarian meals", "Extra table", "Quiet room", "Bus parking", "VIP escort"], k=random.randint(0, 2)),
            "weather_forecast": random.choice(["Sunny", "Hot", "Partly Cloudy", "Windy", "Possible Rain"]),
            "cancellation_allowed": random.choice([True, True, False]),
            "cancellation_policy_hours": random.choice([24, 48, 72, 168]),
            "checked_in": random.choice([True, False]) if visit <= date.today() else False,
            "status": status or random.choice(self.BOOKING_STATUSES),
            "notes": random.choice(["", "Birthday group", "School trip", "Wheelchair user in group", "Arriving by bus", "Need vegetarian meals"]),
        }

    @keyword("Generate Park Food Stall")
    def generate_park_food_stall(self, park=None, cuisine=None, status=None):
        """Generates a park food stall with cuisine, menu highlights, prices, queue, hygiene and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``cuisine`` (default ``None``): Optional cuisine value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``stall_id``, ``stall_code``, ``stall_name``, ``park_id``, ``park_name``, ``cuisine``, ``location_zone``, ``operated_by``, ``staff_count``, ``seating_capacity``, ``menu_items_count``, ``signature_item``, ``average_price``, ``average_prep_minutes``, ``queue_length_people``, ``average_wait_minutes``, ``accepts_cash``, ``accepts_card``, ``accepts_park_wallet``, ``meal_deal_available``, ``kids_menu``, ``allergen_info_displayed``, ``halal_certified``, ``food_handlers_certified``, ``last_inspection_score``, ``last_inspection_date``, ``waste_separation``, ``opening_hours``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Park Food Stall |
        """
        park = park or self.generate_amusement_park()
        cuisine = cuisine or random.choice(self.STALL_CUISINES)
        if cuisine not in self.STALL_CUISINES:
            cuisine = random.choice(self.STALL_CUISINES)
        return {
            "stall_id": f"amfs_{secrets.token_hex(4)}",
            "stall_code": f"FS-{random.randint(100, 999)}",
            "stall_name": f"{cuisine} {random.choice(['Corner', 'Express', 'House', 'Cart', 'Station', 'Kiosk'])}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "cuisine": cuisine,
            "location_zone": random.choice(["Main Entrance", "Thrill Zone", "Kids Zone", "Water Park", "Food Court", "Central Plaza", "Exit Plaza"]),
            "operated_by": random.choice(["Park-operated", "Franchise", "Leased Vendor", "Partner Brand"]),
            "staff_count": random.randint(2, 10),
            "seating_capacity": random.randint(0, 120),
            "menu_items_count": random.randint(5, 24),
            "signature_item": random.choice(["Classic Burger", "Churros", "Pizza Slice", "Ice Cream Sundae", "Popcorn Bucket", "Shawarma Wrap", "Cotton Candy", "Funnel Cake", "Iced Coffee", "Loaded Nachos"]),
            "average_price": round(random.uniform(15, 85), 2),
            "average_prep_minutes": random.randint(2, 15),
            "queue_length_people": random.randint(0, 40),
            "average_wait_minutes": random.randint(0, 30),
            "accepts_cash": random.choice([True, True, False]),
            "accepts_card": random.choice([True, True, True, False]),
            "accepts_park_wallet": random.choice([True, True, False]),
            "meal_deal_available": random.choice([True, True, False]),
            "kids_menu": random.choice([True, True, False]),
            "allergen_info_displayed": random.choice([True, True, False]),
            "halal_certified": random.choice([True, True, True, False]),
            "food_handlers_certified": random.choice([True, True, False]),
            "last_inspection_score": random.choice([82, 86, 90, 92, 94, 96, 98, 100]),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "waste_separation": random.choice([True, False]),
            "opening_hours": park.get("opening_hours", "10:00-23:00"),
            "status": status or random.choice(["open", "open", "open", "busy", "closing", "closed", "maintenance", "temporarily_closed"]),
            "notes": random.choice(["", "Popular with families", "Long lunch queue", "New menu items", "Cashless only", "Inspection passed"]),
        }

    @keyword("Generate Park Incident")
    def generate_park_incident(self, park=None, ride=None, severity=None, status=None):
        """Generates a park incident report with type, location, injury, response, compensation and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``ride`` (default ``None``): Optional ride value; the default or a generated value is used when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``incident_number``, ``park_id``, ``park_name``, ``city``, ``ride_id``, ``ride_name``, ``incident_type``, ``severity``, ``occurred_at``, ``location``, ``description``, ``guest_name``, ``guest_age``, ``guest_gender``, ``group_size``, ``injured``, ``injury_type``, ``first_aid_given``, ``ambulance_called``, ``hospital_transport``, ``ride_evacuated``, ``ride_closed_minutes``, ``security_responded``, ``response_time_minutes``, ``cctv_reviewed``, ``witnesses_count``, ``witness_names``, ``medical_team_member``, ``police_called``, ``insurance_claim_opened``, ``compensation_offered``, ``currency``, ``report_filed_by``, ``report_filed_at``, ``photos_count``, ``guest_follow_up_required``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Park Incident |
        """
        park = park or self.generate_amusement_park()
        ride = ride or self.generate_amusement_ride(park=park)
        severity = severity or random.choice(self.SEVERITIES)
        if severity not in self.SEVERITIES:
            severity = "minor"
        happened = self._now() - timedelta(hours=random.randint(1, 96))
        injured = random.choice([True, True, False])
        return {
            "incident_id": f"amin_{secrets.token_hex(5)}",
            "incident_number": f"INC-{happened.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "park_id": park.get("park_id"),
            "park_name": park.get("name"),
            "city": park.get("city"),
            "ride_id": ride.get("ride_id"),
            "ride_name": ride.get("name"),
            "incident_type": random.choice(self.INCIDENT_TYPES),
            "severity": severity,
            "occurred_at": self._iso(happened),
            "location": random.choice(["Ride entrance", "Ride exit", "Queue line", "Food court", "Restroom", "Parking lot", "Walkway", "Water park", "Kids zone", "Main gate"]),
            "description": random.choice(["Guest slipped near ride exit.", "Child separated from parents near carousel.", "Ride stopped automatically due to safety sensor.", "Guest felt dizzy after ride.", "Food item spilled on walkway.", "Minor collision between guests in queue.", "Lost wallet reported at food court.", "Guest allergic reaction after meal."]),
            "guest_name": self._person(),
            "guest_age": random.randint(4, 75),
            "guest_gender": random.choice(["male", "female"]),
            "group_size": random.randint(1, 6),
            "injured": injured,
            "injury_type": random.choice(["None", "None", "Scrape", "Sprain", "Bruise", "Cuts", "Allergic reaction", "Heat exhaustion", "Fracture"]),
            "first_aid_given": random.choice([True, True, False]) if injured else random.choice([True, False]),
            "ambulance_called": severity in ("major", "critical") and random.choice([True, False]),
            "hospital_transport": severity == "critical" and random.choice([True, False]),
            "ride_evacuated": ride is not None and "Ride" in random.choice(self.INCIDENT_TYPES) and random.choice([True, False]),
            "ride_closed_minutes": random.randint(0, 240) if random.random() < 0.35 else 0,
            "security_responded": random.choice([True, True, True, False]),
            "response_time_minutes": random.randint(1, 15),
            "cctv_reviewed": random.choice([True, True, False]),
            "witnesses_count": random.randint(0, 6),
            "witness_names": [self._person() for _ in range(random.randint(0, 3))],
            "medical_team_member": self._person(),
            "police_called": severity in ("major", "critical") and random.choice([True, False]),
            "insurance_claim_opened": injured and random.choice([True, False]),
            "compensation_offered": random.choice([0, 0, 0, 100, 250, 500, 1000]) if random.random() < 0.4 else 0.0,
            "currency": "SAR",
            "report_filed_by": self._person(),
            "report_filed_at": self._iso(happened + timedelta(minutes=random.randint(10, 90))),
            "photos_count": random.randint(0, 10),
            "guest_follow_up_required": random.choice([False, True]),
            "status": status or random.choice(["reported", "reported", "investigating", "medical_follow_up", "with_insurance", "closed", "closed", "escalated"]),
            "notes": random.choice(["", "Guest declined medical transport", "Ride inspected and reopened", "Security reviewing CCTV", "Family escorted to first aid", "Guest satisfied with assistance"]),
        }
