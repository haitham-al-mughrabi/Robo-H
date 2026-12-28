import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class FishingDataGenerator:
    """
    Robot Framework library for commercial/recreational fishing test data:
    vessels, licenses, fishing trips, catches, quotas and fish landings/auctions.

    Examples:
    | ${vessel}= | Generate Fishing Vessel | vessel_type="Trawler" |
    | ${trip}= | Generate Fishing Trip | vessel=${vessel} |
    | ${catch}= | Generate Fish Catch | trip=${trip} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    VESSEL_TYPES = ["Trawler", "Purse Seiner", "Longliner", "Gillnetter", "Handline Boat", "Dhow", "Recreational Boat", "Support Vessel", "Fish Carrier"]
    SPECIES = ["Hamour (Grouper)", "Red Snapper", "Sea Bream", "Tilapia", "Kingfish", "Mackerel", "Sardine", "Tuna", "Shrimp", "Lobster", "Crab", "Squid", "Mullet", "Barracuda", "Emperor Fish"]
    GEAR_TYPES = ["Trawl Net", "Purse Seine", "Longline", "Gillnet", "Handline", "Traps", "Cast Net", "Hook and Line", "Pots"]
    PORTS = ["Jeddah Islamic Port", "Yanbu Port", "Jazan Port", "Al Lith Port", "Dammam Port", "Ras Tanura", "Umluj Port", "Duba Port", "Salalah Port", "Fujairah Port"]
    REGIONS = ["Red Sea", "Arabian Gulf", "Gulf of Aden", "Arabian Sea", "Indian Ocean"]
    VESSEL_STATUSES = ["active", "active", "active", "in_port", "maintenance", "dry_dock", "suspended", "decommissioned"]
    TRIP_STATUSES = ["planned", "sailing", "fishing", "returning", "completed", "completed", "aborted", "cancelled"]
    GRADES = ["A", "A", "B", "C", "Premium", "Processing"]
    CITIES = ["Jeddah", "Dammam", "Yanbu", "Jazan", "Al Lith", "Duba", "Umluj", "Khobar"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    VESSEL_NAMES = ["Sea Falcon", "Red Sea Star", "Al Noor", "Wave Rider", "Gulf Pearl", "Blue Horizon", "Sindbad", "Al Bahr", "Coral Queen", "Coastal Pride"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(FishingDataGenerator.FIRST_NAMES)} {random.choice(FishingDataGenerator.LAST_NAMES)}"

    @keyword("Get Fishing Vessel Types")
    def get_fishing_vessel_types(self):
        """Returns supported fishing vessel types.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Fishing Vessel Types |
        """
        return list(self.VESSEL_TYPES)

    @keyword("Get Fish Species")
    def get_fish_species(self):
        """Returns supported commercial fish/shellfish species.

        Arguments:
        No arguments.

        Returns:
        List of supported values described above.

        Example:
        | ${values}= | Get Fish Species |
        """
        return list(self.SPECIES)

    @keyword("Generate Fishing Vessel")
    def generate_fishing_vessel(self, name=None, vessel_type=None, port=None, owner_name=None, status=None):
        """Generates a fishing vessel with registration, capacity, gear, crew and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``vessel_type`` (default ``None``): Optional vessel type override; must be one of ``Get Fishing Vessel Types``.
        - ``port`` (default ``None``): Optional port override.
        - ``owner_name`` (default ``None``): Optional owner name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``vessel_id``, ``registration_number``, ``name``, ``vessel_type``, ``call_sign``, ``imo_number``, ``owner_name``, ``owner_company``, ``operator``, ``captain_name``, ``port``, ``home_port``, ``region``, ``year_built``, ``hull_material``, ``length_m``, ``beam_m``, ``gross_tonnage``, ``engine_power_hp``, ``engine_make``, ``cruising_speed_knots``, ``fuel_capacity_liters``, ``hold_capacity_tons``, ``crew_capacity``, ``crew_count``, ``gear_types``, ``fishing_license``, ``license_expiry``, ``fishing_days_used``, ``fishing_days_quota``, ``quota_remaining_percent``, ``tracking_system``, ``cold_storage``, ``ice_machine``, ``safety_equipment``, ``insurance_valid``, ``last_inspection_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fishing Vessel |
        """
        vessel_type = vessel_type or random.choice(self.VESSEL_TYPES)
        if vessel_type not in self.VESSEL_TYPES:
            raise ValueError(f"Unsupported vessel_type '{vessel_type}'")
        port = port or random.choice(self.PORTS)
        year_built = random.randint(1985, 2024)
        length = round(random.uniform(6, 55), 1)
        return {
            "vessel_id": f"fsv_{secrets.token_hex(4)}",
            "registration_number": f"SA-FSH-{random.randint(10000, 99999)}",
            "name": name or random.choice(self.VESSEL_NAMES),
            "vessel_type": vessel_type,
            "call_sign": f"{secrets.token_hex(2).upper()}{random.randint(1000, 9999)}",
            "imo_number": f"{random.randint(7000000, 7999999)}" if length > 24 else None,
            "owner_name": owner_name or self._person(),
            "owner_company": random.choice(["Saudi Fishing Co.", "Red Sea Fisheries", "Gulf Marine Harvest", "Al Noor Fishing", "Private Owner", "Cooperative"]),
            "operator": random.choice(["Owner", "Charter Company", "Family Crew", "Fishing Cooperative"]),
            "captain_name": self._person(),
            "port": port,
            "home_port": port,
            "region": random.choice(self.REGIONS),
            "year_built": year_built,
            "hull_material": random.choice(["Steel", "Fiberglass", "Wood", "Aluminum", "Composite"]),
            "length_m": length,
            "beam_m": round(length * random.uniform(0.2, 0.35), 1),
            "gross_tonnage": round(length * random.uniform(1.5, 4.5), 1),
            "engine_power_hp": random.randint(80, 3500),
            "engine_make": random.choice(["Caterpillar", "Cummins", "Yanmar", "Volvo Penta", "Mitsubishi", "Isuzu"]),
            "cruising_speed_knots": round(random.uniform(6, 16), 1),
            "fuel_capacity_liters": random.randint(500, 80000),
            "hold_capacity_tons": round(random.uniform(1, 250), 1),
            "crew_capacity": random.randint(2, 30),
            "crew_count": random.randint(1, 28),
            "gear_types": random.sample(self.GEAR_TYPES, k=random.randint(1, 3)),
            "fishing_license": f"FL-{random.randint(100000, 999999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(-30, 900))).isoformat(),
            "fishing_days_used": random.randint(0, 300),
            "fishing_days_quota": random.choice([120, 180, 240, 300, 365]),
            "quota_remaining_percent": round(random.uniform(0, 100), 1),
            "tracking_system": random.choice(["VMS", "AIS", "VMS + AIS", "None"]),
            "cold_storage": random.choice([True, True, False]),
            "ice_machine": random.choice([True, False]),
            "safety_equipment": random.sample(["Life jackets", "Life raft", "EPIRB", "Fire extinguishers", "First aid kit", "Radio", "Flares"], k=random.randint(4, 7)),
            "insurance_valid": random.choice([True, True, False]),
            "last_inspection_date": (date.today() - timedelta(days=random.randint(1, 365))).isoformat(),
            "status": status or random.choice(self.VESSEL_STATUSES),
            "notes": random.choice(["", "Family owned", "New engine 2024", "License renewal pending", "Quota transfer requested"]),
        }

    @keyword("Generate Fishing License")
    def generate_fishing_license(self, holder_name=None, vessel=None, species=None, status=None):
        """Generates a fishing license/permit with species quota, area, gear and validity.

        Arguments:
        - ``holder_name`` (default ``None``): Optional license holder name override.
        - ``vessel`` (default ``None``): Optional vessel dictionary used to link IDs and ports.
        - ``species`` (default ``None``): Optional fish species override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``license_id``, ``license_number``, ``holder_name``, ``holder_id``, ``license_type``, ``vessel_id``, ``vessel_name``, ``vessel_registration``, ``allowed_species``, ``primary_species``, ``quota_kg``, ``annual_quota_tons``, ``quota_used_kg``, ``fishing_area``, ``distance_limit_nm``, ``allowed_gear``, ``closed_season_dates``, ``min_size_limit_cm``, ``rules``, ``issued_date``, ``expiry_date``, ``days_until_expiry``, ``fee``, ``currency``, ``authority``, ``renewal_required``, ``violations_count``, ``suspension``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fishing License |
        """
        vessel = vessel or self.generate_fishing_vessel()
        holder_name = holder_name or vessel.get("owner_name", self._person())
        species = species or random.choice(self.SPECIES)
        if species not in self.SPECIES:
            species = random.choice(self.SPECIES)
        issued = date.today() - timedelta(days=random.randint(10, 365))
        validity_years = random.choice([1, 1, 2, 3])
        expiry = issued + timedelta(days=validity_years * 365)
        return {
            "license_id": f"flc_{secrets.token_hex(4)}",
            "license_number": f"LIC-{random.randint(100000, 999999)}",
            "holder_name": holder_name,
            "holder_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "license_type": random.choice(["Commercial Fishing", "Recreational", "Small-Scale Fisher", "Coastal Fishing", "Deep Sea Fishing", "Aquaculture Collection", "Research Permit"]),
            "vessel_id": vessel.get("vessel_id"),
            "vessel_name": vessel.get("name"),
            "vessel_registration": vessel.get("registration_number"),
            "allowed_species": list(dict.fromkeys([species] + random.sample(self.SPECIES, k=random.randint(0, 4)))),
            "primary_species": species,
            "quota_kg": round(random.uniform(500, 80000), 1),
            "annual_quota_tons": round(random.uniform(0.5, 80), 2),
            "quota_used_kg": round(random.uniform(0, 50000), 1),
            "fishing_area": random.choice(["Red Sea Territorial Waters", "Gulf of Aqaba", "Arabian Gulf", "Red Sea South", "Red Sea North", "Coastal Zone 6nm", "Exclusive Economic Zone"]),
            "distance_limit_nm": random.choice([6, 12, 24, 50, 200]),
            "allowed_gear": random.sample(self.GEAR_TYPES, k=random.randint(1, 3)),
            "closed_season_dates": f"{random.choice(['Apr', 'May', 'Jun'])} - {random.choice(['Jul', 'Aug', 'Sep'])}",
            "min_size_limit_cm": random.choice([15, 18, 20, 25, 30, 35, 40]),
            "rules": random.sample(["No fishing in protected areas", "No juvenile catch", "Log book mandatory", "VMS tracking required", "No undersized fish", "Catch report within 24h"], k=random.randint(2, 4)),
            "issued_date": issued.isoformat(),
            "expiry_date": expiry.isoformat(),
            "days_until_expiry": (expiry - date.today()).days,
            "fee": round(random.uniform(100, 25000), 2),
            "currency": "SAR",
            "authority": random.choice(["Ministry of Environment, Water and Agriculture", "Saudi Wildlife Authority", "Coastal Guard", "Fisheries Directorate", "Regional Authority"]),
            "renewal_required": expiry <= date.today() + timedelta(days=30),
            "violations_count": random.randint(0, 3),
            "suspension": random.choice([False, False, False, True]),
            "status": status or ("valid" if expiry >= date.today() and not random.random() < 0.1 else random.choice(["expired", "pending_renewal", "suspended", "revoked", "under_review"])),
            "notes": random.choice(["", "Quota review scheduled", "New vessel added", "Renewal application submitted", "Inspector visit required"]),
        }

    @keyword("Generate Fishing Trip")
    def generate_fishing_trip(self, vessel=None, days_from_now=None, duration_days=None, crew_size=None, status=None):
        """Generates a fishing trip with dates, crew, fuel, catch target, cost and status.

        Arguments:
        - ``vessel`` (default ``None``): Optional vessel dictionary used to link IDs and ports.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``duration_days`` (default ``None``): Optional trip or billing duration in days.
        - ``crew_size`` (default ``None``): Optional number of crew members.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``trip_id``, ``trip_code``, ``vessel_id``, ``vessel_name``, ``vessel_type``, ``registration_number``, ``captain_name``, ``crew_size``, ``crew_names``, ``fishing_area``, ``departure_port``, ``departure_date``, ``departure_time``, ``return_date``, ``duration_days``, ``status``, ``gear_used``, ``target_species``, ``catch_target_kg``, ``fuel_loaded_liters``, ``fuel_cost``, ``ice_loaded_kg``, ``bait_cost``, ``food_supplies_cost``, ``crew_share_percent``, ``license_verified``, ``vms_active``, ``weather_forecast``, ``sea_state``, ``estimated_cost``, ``currency``, ``status_note``, ``notes``.

        Example:
        | ${result}= | Generate Fishing Trip |
        """
        vessel = vessel or self.generate_fishing_vessel()
        start = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-14, -7, 0, 1, 2, 3, 5, 10]))
        days = int(duration_days) if duration_days is not None else random.choice([1, 1, 2, 3, 5, 7, 10, 14, 21])
        end = start + timedelta(days=days)
        crew = int(crew_size) if crew_size is not None else random.randint(2, int(vessel.get("crew_capacity", 8)))
        fuel_liters = random.randint(100, int(max(200, vessel.get("fuel_capacity_liters", 5000))))
        fuel_cost = round(fuel_liters * random.uniform(1.2, 2.5), 2)
        catch_target = round(random.uniform(100, 12000), 1)
        return {
            "trip_id": f"ftr_{secrets.token_hex(4)}",
            "trip_code": f"TRIP-{start.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "vessel_id": vessel.get("vessel_id"),
            "vessel_name": vessel.get("name"),
            "vessel_type": vessel.get("vessel_type"),
            "registration_number": vessel.get("registration_number"),
            "captain_name": vessel.get("captain_name") or self._person(),
            "crew_size": crew,
            "crew_names": [self._person() for _ in range(min(crew, 5))],
            "fishing_area": random.choice(vessel.get("region", random.choice(self.REGIONS)) == "Red Sea" and ["Red Sea North", "Red Sea Central", "Red Sea South", "Farasan Banks", "Al Lith Shelf"] or ["Arabian Gulf North", "Gulf of Salwah", "Offshore Reefs", "Coastal Waters", "Open Gulf"]),
            "departure_port": vessel.get("port", random.choice(self.PORTS)),
            "departure_date": start.isoformat(),
            "departure_time": random.choice(["04:00", "05:00", "05:30", "06:00", "16:00", "17:00"]),
            "return_date": end.isoformat(),
            "duration_days": days,
            "status": status or random.choice(self.TRIP_STATUSES),
            "gear_used": random.sample(vessel.get("gear_types", self.GEAR_TYPES), k=random.randint(1, min(2, len(vessel.get("gear_types", self.GEAR_TYPES))))),
            "target_species": random.sample(self.SPECIES, k=random.randint(1, 4)),
            "catch_target_kg": catch_target,
            "fuel_loaded_liters": fuel_liters,
            "fuel_cost": fuel_cost,
            "ice_loaded_kg": random.randint(100, 5000),
            "bait_cost": round(random.uniform(50, 3000), 2),
            "food_supplies_cost": round(random.uniform(100, 4000), 2),
            "crew_share_percent": random.choice([30, 35, 40, 45, 50]),
            "license_verified": random.choice([True, True, True, False]),
            "vms_active": bool(vessel.get("tracking_system") != "None"),
            "weather_forecast": random.choice(["Calm", "Moderate wind", "Rough", "Hot", "Dusty", "Clear"]),
            "sea_state": random.choice(["Calm", "Slight", "Moderate", "Rough"]),
            "estimated_cost": round(fuel_cost + random.uniform(500, 15000), 2),
            "currency": "SAR",
            "status_note": random.choice(["", "Waiting for weather window", "Ice loaded", "Crew confirmed", "Port authority notified"]),
            "notes": random.choice(["", "Target hamour grounds", "Night fishing planned", "Inspect nets before departure", "Return early if weather worsens"]),
        }

    @keyword("Generate Fish Catch")
    def generate_fish_catch(self, trip=None, vessel=None, species=None, weight_kg=None, catch_date=None):
        """Generates a fish catch record with species, weight, grade, price and revenue.

        Arguments:
        - ``trip`` (default ``None``): Optional trip dictionary used to link vessel and dates.
        - ``vessel`` (default ``None``): Optional vessel dictionary used to link IDs and ports.
        - ``species`` (default ``None``): Optional fish species override.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``catch_date`` (default ``None``): Optional catch date override (ISO date).

        Returns:
        Dictionary with keys: ``catch_id``, ``catch_number``, ``trip_id``, ``trip_code``, ``vessel_id``, ``vessel_name``, ``registration_number``, ``catch_date``, ``catch_time``, ``fishing_area``, ``species``, ``weight_kg``, ``pieces_count``, ``average_weight_kg``, ``size_range_cm``, ``grade``, ``freshness``, ``gear_used``, ``depth_m``, ``water_temp_c``, ``kept_or_released``, ``undersized_discard_count``, ``price_per_kg``, ``total_value``, ``currency``, ``cold_chain_temp_c``, ``ice_added``, ``destination``, ``buyer_name``, ``quota_deducted``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fish Catch |
        """
        trip = trip or self.generate_fishing_trip(vessel=vessel)
        vessel = vessel or {"vessel_id": trip.get("vessel_id"), "name": trip.get("vessel_name"), "registration_number": trip.get("registration_number")}
        species = species or random.choice(self.SPECIES)
        if species not in self.SPECIES:
            species = random.choice(self.SPECIES)
        weight = round(float(weight_kg), 2) if weight_kg is not None else round(random.uniform(20, 2500), 2)
        day = date.fromisoformat(str(catch_date)[:10]) if catch_date else date.fromisoformat(str(trip.get("departure_date", date.today().isoformat()))[:10]) + timedelta(days=random.randint(0, max(1, int(trip.get("duration_days", 1)) - 1)))
        price_per_kg = round(random.uniform(12, 95) * (1.3 if "Hamour" in species or "Shrimp" in species or "Lobster" in species else 1.0), 2)
        return {
            "catch_id": f"fct_{secrets.token_hex(4)}",
            "catch_number": f"CT-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "trip_id": trip.get("trip_id"),
            "trip_code": trip.get("trip_code"),
            "vessel_id": vessel.get("vessel_id"),
            "vessel_name": vessel.get("name"),
            "registration_number": vessel.get("registration_number"),
            "catch_date": day.isoformat(),
            "catch_time": random.choice(["06:00", "08:00", "10:00", "13:00", "16:00", "19:00"]),
            "fishing_area": trip.get("fishing_area", random.choice(["Red Sea North", "Red Sea Central", "Arabian Gulf", "Coastal Waters"])),
            "species": species,
            "weight_kg": weight,
            "pieces_count": max(1, int(weight * random.uniform(2, 12))),
            "average_weight_kg": round(weight / max(1, int(weight * random.uniform(2, 12))), 2),
            "size_range_cm": f"{random.randint(15, 40)}-{random.randint(45, 120)}",
            "grade": random.choice(self.GRADES),
            "freshness": random.choice(["Very Fresh", "Fresh", "Fresh", "Chilled", "Good"]),
            "gear_used": random.choice(trip.get("gear_used", self.GEAR_TYPES)),
            "depth_m": random.choice([10, 20, 35, 50, 80, 120, 200, 400]),
            "water_temp_c": round(random.uniform(22, 33), 1),
            "kept_or_released": random.choice(["Kept", "Kept", "Kept", "Released"]),
            "undersized_discard_count": random.randint(0, 10),
            "price_per_kg": price_per_kg,
            "total_value": round(weight * price_per_kg, 2),
            "currency": "SAR",
            "cold_chain_temp_c": round(random.uniform(-1, 4), 1),
            "ice_added": random.choice([True, True, False]),
            "destination": random.choice(["Fish auction", "Processing plant", "Local market", "Restaurant", "Export", "Cold storage"]),
            "buyer_name": random.choice(["Central Fish Market", "Gulf Seafood Co.", "Hotel Group", "Export Buyer", "Local Wholesaler", None]),
            "quota_deducted": random.choice([True, False]),
            "status": random.choice(["landed", "landed", "sold", "sold", "processing", "exported", "cold_storage", "discarded"]),
            "notes": random.choice(["", "High quality catch", "Sold at auction", "Sample retained for testing", "Reef area catch"]),
        }

    @keyword("Generate Quota Usage")
    def generate_quota_usage(self, license=None, vessel=None, species=None, quota_kg=None, period=None):
        """Generates species quota usage with caught weight, remaining quota, compliance and status.

        Arguments:
        - ``license`` (default ``None``): Optional fishing license dictionary used to link quota fields.
        - ``vessel`` (default ``None``): Optional vessel dictionary used to link IDs and ports.
        - ``species`` (default ``None``): Optional fish species override.
        - ``quota_kg`` (default ``None``): Optional quota weight in kilograms.
        - ``period`` (default ``None``): Optional quota period label; a current period is chosen when omitted.

        Returns:
        Dictionary with keys: ``usage_id``, ``license_id``, ``license_number``, ``vessel_id``, ``vessel_name``, ``species``, ``period``, ``quota_kg``, ``caught_kg``, ``remaining_kg``, ``used_percent``, ``quota_exceeded``, ``exceeded_by_kg``, ``trip_count``, ``average_catch_per_trip_kg``, ``landings_recorded``, ``unreported_estimate_kg``, ``closed_season_violation``, ``undersized_fish_percent``, ``bycatch_percent``, ``protected_species_incidents``, ``status``, ``action_required``, ``notes``.

        Example:
        | ${result}= | Generate Quota Usage |
        """
        license = license or self.generate_fishing_license(vessel=vessel)
        vessel = vessel or {"vessel_id": license.get("vessel_id"), "name": license.get("vessel_name")}
        species = species or license.get("primary_species", random.choice(self.SPECIES))
        if species not in self.SPECIES:
            species = random.choice(self.SPECIES)
        quota = float(quota_kg) if quota_kg is not None else float(license.get("quota_kg", random.uniform(1000, 50000)))
        caught = round(quota * random.uniform(0.1, 1.05), 1)
        remaining = round(max(0.0, quota - caught), 1)
        used_percent = round(caught * 100.0 / max(1.0, quota), 1)
        period = period or f"{date.today().year}"
        return {
            "usage_id": f"fqu_{secrets.token_hex(4)}",
            "license_id": license.get("license_id"),
            "license_number": license.get("license_number"),
            "vessel_id": vessel.get("vessel_id"),
            "vessel_name": vessel.get("name"),
            "species": species,
            "period": period,
            "quota_kg": round(quota, 1),
            "caught_kg": caught,
            "remaining_kg": remaining,
            "used_percent": used_percent,
            "quota_exceeded": caught > quota,
            "exceeded_by_kg": round(max(0.0, caught - quota), 1),
            "trip_count": random.randint(1, 40),
            "average_catch_per_trip_kg": round(caught / max(1, random.randint(1, 40)), 1),
            "landings_recorded": random.randint(1, 40),
            "unreported_estimate_kg": round(random.uniform(0, 500), 1) if random.random() < 0.2 else 0.0,
            "closed_season_violation": random.choice([False, False, False, True]),
            "undersized_fish_percent": round(random.uniform(0, 8), 1),
            "bycatch_percent": round(random.uniform(1, 18), 1),
            "protected_species_incidents": random.randint(0, 1) if random.random() < 0.1 else 0,
            "status": random.choice(["within_quota", "within_quota", "within_quota", "near_limit", "exceeded", "under_review"]),
            "action_required": random.choice(["None", "None", "Monitor closely", "Quota adjustment requested", "Stop fishing for species", "Warning letter"]),
            "notes": random.choice(["", "Compliance visit completed", "Catch logs submitted", "Requesting quota transfer", "Seasonal closure reminder"]),
        }

    @keyword("Generate Fish Landing")
    def generate_fish_landing(self, vessel=None, trip=None, port=None, landing_date=None, status=None):
        """Generates a fish landing record at port with species lots, weight, auction and value.

        Arguments:
        - ``vessel`` (default ``None``): Optional vessel dictionary used to link IDs and ports.
        - ``trip`` (default ``None``): Optional trip dictionary used to link vessel and dates.
        - ``port`` (default ``None``): Optional port override.
        - ``landing_date`` (default ``None``): Optional landing date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``landing_id``, ``landing_number``, ``trip_id``, ``vessel_id``, ``vessel_name``, ``registration_number``, ``port``, ``landing_date``, ``landing_time``, ``days_at_sea``, ``lots``, ``lots_count``, ``total_weight_kg``, ``total_value``, ``currency``, ``auction_held``, ``auction_house``, ``buyer_count``, ``sold_weight_kg``, ``unsold_weight_kg``, ``commission_percent``, ``commission_amount``, ``ice_used_kg``, ``cold_chain_ok``, ``inspector_name``, ``quota_checked``, ``license_checked``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fish Landing |
        """
        vessel = vessel or self.generate_fishing_vessel()
        trip = trip or self.generate_fishing_trip(vessel=vessel)
        port = port or vessel.get("port", random.choice(self.PORTS))
        day = date.fromisoformat(str(landing_date)[:10]) if landing_date else date.today() - timedelta(days=random.randint(0, 14))
        lots = []
        total_weight = 0.0
        total_value = 0.0
        for species in random.sample(self.SPECIES, k=random.randint(1, 4)):
            weight = round(random.uniform(50, 1800), 2)
            price = round(random.uniform(15, 95) * (1.3 if "Hamour" in species or "Shrimp" in species else 1.0), 2)
            value = round(weight * price, 2)
            total_weight += weight
            total_value += value
            lots.append({"species": species, "weight_kg": weight, "grade": random.choice(self.GRADES), "price_per_kg": price, "value": value, "boxes_count": max(1, int(weight / random.uniform(10, 40)))})
        total_weight = round(total_weight, 2)
        total_value = round(total_value, 2)
        return {
            "landing_id": f"fld_{secrets.token_hex(4)}",
            "landing_number": f"LAND-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "trip_id": trip.get("trip_id"),
            "vessel_id": vessel.get("vessel_id"),
            "vessel_name": vessel.get("name"),
            "registration_number": vessel.get("registration_number"),
            "port": port,
            "landing_date": day.isoformat(),
            "landing_time": random.choice(["04:30", "05:00", "05:30", "06:00", "07:00", "08:00", "15:00"]),
            "days_at_sea": int(trip.get("duration_days", 1)),
            "lots": lots,
            "lots_count": len(lots),
            "total_weight_kg": total_weight,
            "total_value": total_value,
            "currency": "SAR",
            "auction_held": random.choice([True, True, False]),
            "auction_house": random.choice(["Central Fish Auction", "Port Auction Hall", "Direct Sale", "Cooperative Market"]),
            "buyer_count": random.randint(0, 25),
            "sold_weight_kg": round(total_weight * random.uniform(0.6, 1.0), 2),
            "unsold_weight_kg": round(total_weight * random.uniform(0.0, 0.15), 2),
            "commission_percent": random.choice([5, 7, 8, 10]),
            "commission_amount": round(total_value * random.choice([0.05, 0.07, 0.08, 0.10]), 2),
            "ice_used_kg": random.randint(50, 3000),
            "cold_chain_ok": random.choice([True, True, True, False]),
            "inspector_name": self._person(),
            "quota_checked": random.choice([True, True, False]),
            "license_checked": random.choice([True, True, False]),
            "status": status or random.choice(["arrived", "unloading", "auction", "sold", "sold", "completed", "completed", "held", "rejected"]),
            "notes": random.choice(["", "Good prices at auction", "Two boxes rejected for quality", "Buyer requested export certificate", "High demand for hamour"]),
        }

    @keyword("Generate Fishing Violation")
    def generate_fishing_violation(self, vessel=None, violation_type=None, fine=None, status=None):
        """Generates a fisheries violation record with type, location, fine, evidence and status.

        Arguments:
        - ``vessel`` (default ``None``): Optional vessel dictionary used to link IDs and ports.
        - ``violation_type`` (default ``None``): Optional fishing violation type override.
        - ``fine`` (default ``None``): Optional violation fine amount (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``violation_id``, ``violation_number``, ``vessel_id``, ``vessel_name``, ``registration_number``, ``captain_name``, ``violation_type``, ``description``, ``occurred_date``, ``location``, ``latitude``, ``longitude``, ``detected_by``, ``inspector_name``, ``evidence``, ``catch_involved_kg``, ``protected_species_involved``, ``gear_seized``, ``fine_amount``, ``currency``, ``vessel_detained``, ``license_suspension_days``, ``appeal_filed``, ``paid``, ``paid_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fishing Violation |
        """
        vessel = vessel or self.generate_fishing_vessel()
        violation_type = violation_type or random.choice(["Fishing in protected area", "Closed season fishing", "Undersized catch", "No valid license", "Quota exceeded", "Illegal gear", "No VMS tracking", "Unreported catch", "Fishing in restricted zone", "Catch of protected species"])
        fine = round(float(fine), 2) if fine is not None else round(random.uniform(500, 50000), 2)
        occurred = date.today() - timedelta(days=random.randint(0, 90))
        return {
            "violation_id": f"fvio_{secrets.token_hex(4)}",
            "violation_number": f"FV-{occurred.year}-{random.randint(10000, 99999)}",
            "vessel_id": vessel.get("vessel_id"),
            "vessel_name": vessel.get("name"),
            "registration_number": vessel.get("registration_number"),
            "captain_name": vessel.get("captain_name", self._person()),
            "violation_type": violation_type,
            "description": f"{violation_type} observed during patrol/inspection.",
            "occurred_date": occurred.isoformat(),
            "location": random.choice(["Red Sea Protected Area", "Farasan Islands Reserve", "Coastal Zone 6nm", "Closed Season Zone", "Offshore Reef", "Gulf Restricted Zone", "Port Approach"]),
            "latitude": round(random.uniform(16.0, 30.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "detected_by": random.choice(["Coast Guard Patrol", "Fisheries Inspector", "VMS Monitoring", "Port Authority", "Aerial Surveillance", "Public Report"]),
            "inspector_name": self._person(),
            "evidence": random.sample(["Photos", "VMS track", "Catch sample", "Video", "Witness statement", "Logbook copy"], k=random.randint(1, 4)),
            "catch_involved_kg": round(random.uniform(0, 1500), 1),
            "protected_species_involved": random.choice([False, False, False, True]),
            "gear_seized": random.choice([True, False]),
            "fine_amount": fine,
            "currency": "SAR",
            "vessel_detained": random.choice([False, False, False, True]),
            "license_suspension_days": random.choice([0, 0, 7, 15, 30, 60, 180]),
            "appeal_filed": random.choice([False, False, False, True]),
            "paid": random.choice([True, True, False]),
            "paid_date": (occurred + timedelta(days=random.randint(5, 30))).isoformat() if random.random() < 0.6 else None,
            "status": status or random.choice(["reported", "under_investigation", "decided", "fine_issued", "paid", "appealed", "closed", "dismissed"]),
            "notes": random.choice(["", "Captain admitted violation", "Repeat offender", "Vessel cooperated with inspection", "Case referred to legal department"]),
        }
