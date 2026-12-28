import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class OceanographyDataGenerator:
    """
    Robot Framework library for oceanography/marine-research test data:
    research cruises, buoys, water samples, tide observations, CTD profiles
    and marine species sightings.

    Examples:
    | ${cruise}= | Generate Research Cruise |
    | ${sample}= | Generate Water Sample | cruise=${cruise} |
    | ${buoy}= | Generate Ocean Buoy |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    OCEANS = ["Red Sea", "Arabian Gulf", "Indian Ocean", "Atlantic Ocean", "Pacific Ocean", "Mediterranean Sea"]
    SEAS = ["Red Sea", "Arabian Gulf", "Gulf of Aqaba", "Gulf of Aden", "Arabian Sea", "Coral Sea"]
    VESSELS = ["RV Al-Azizi", "RV Thuwal", "RV Ocean Explorer", "RV Ibn Battuta", "RV Red Sea", "RV Discovery", "RV Gulf Surveyor"]
    INSTITUTIONS = ["King Abdullah University of Science and Technology", "King Fahd University of Petroleum and Minerals", "Saudi National Center for Oceanography", "Woods Hole Oceanographic Institution", "Scripps Institution of Oceanography", "GEOMAR", "CSIRO"]
    SAMPLING_METHODS = ["Niskin Bottle", "CTD Rosette", "Surface Bucket", "Van Dorn Sampler", "Sediment Grab", "Plankton Net", "Water Filter"]
    CRUISE_STATUSES = ["planned", "approved", "in_progress", "completed", "completed", "aborted", "cancelled"]
    BUOY_TYPES = ["Waverider", "Meteorological", "Oceanographic", "Tsunami Detection", "Acoustic", "Coastal Monitoring"]
    BUOY_STATUSES = ["active", "active", "active", "maintenance", "offline", "drifted"]
    SAMPLE_TYPES = ["Surface Water", "Deep Water", "Benthic", "Sediment", "Plankton", "Seawater Filter", "Ice Core"]
    TIDE_TYPES = ["High Tide", "Low Tide", "Spring Tide", "Neap Tide", "Ebb Current", "Flood Current"]
    MOON_PHASES = ["New", "Waxing Crescent", "First Quarter", "Waxing Gibbous", "Full", "Waning Gibbous", "Last Quarter", "Waning Crescent"]
    SPECIES = [
        ("Coral", "Acropora", "Hard Coral"), ("Glassfish", "Atherinomorus", "Fish"), ("Butterflyfish", "Chaetodon", "Fish"),
        ("Dugong", "Dugong dugon", "Marine Mammal"), ("Green Turtle", "Chelonia mydas", "Reptile"),
        ("Whale Shark", "Rhincodon typus", "Shark"), ("Spinner Dolphin", "Stenella longirostris", "Marine Mammal"),
        ("Red Sea Clownfish", "Amphiprion bicinctus", "Fish"), ("Lionfish", "Pterois volitans", "Fish"),
        ("Sea Cucumber", "Holothuria", "Invertebrate"), ("Giant Clam", "Tridacna gigas", "Mollusk"),
        ("Manta Ray", "Mobula birostris", "Shark"), ("Seagrass", "Posidonia oceanica", "Plant"), ("Mangrove", "Avicennia marina", "Plant"),
    ]
    ZONES = ["Coral Reef", "Open Ocean", "Coastal Shelf", "Deep Sea", "Mangrove", "Seagrass Meadow", "Pelagic", "Benthic"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _coordinates(sea=None):
        regions = {
            "Red Sea": (16.0, 28.5, 33.0, 43.5),
            "Arabian Gulf": (24.0, 30.5, 47.5, 56.5),
            "Indian Ocean": (-20.0, 20.0, 50.0, 110.0),
        }
        lat_min, lat_max, lon_min, lon_max = regions.get(sea, (-60.0, 60.0, -180.0, 180.0))
        return round(random.uniform(lat_min, lat_max), 5), round(random.uniform(lon_min, lon_max), 5)

    @keyword("Get Ocean Names")
    def get_ocean_names(self):
        """Returns supported oceans/seas.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ocean Names |
        """
        return list(self.SEAS)

    @keyword("Get Marine Species Names")
    def get_marine_species_names(self):
        """Returns supported marine species with scientific names and categories.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``common_name``, ``scientific_name``, ``group``.

        Example:
        | ${values}= | Get Marine Species Names |
        """
        return [{"common_name": a, "scientific_name": b, "group": c} for a, b, c in self.SPECIES]

    @keyword("Generate Research Cruise")
    def generate_research_cruise(self, vessel=None, sea=None, institution=None, start_date=None, days=None, status=None):
        """Generates a research cruise with port schedule, objectives and scientists.

        Arguments:
        - ``vessel`` (default ``None``): Optional vessel dictionary used to link IDs and ports.
        - ``sea`` (default ``None``): Optional sea value; the default or a generated value is used when omitted.
        - ``institution`` (default ``None``): Optional institution value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``cruise_id``, ``cruise_code``, ``vessel_name``, ``institution``, ``sea``, ``chief_scientist``, ``objective``, ``start_date``, ``end_date``, ``duration_days``, ``departure_port``, ``arrival_port``, ``scientists_count``, ``crew_count``, ``stations_planned``, ``stations_completed``, ``funding_usd``, ``status``, ``weather_allowance_days``, ``equipment``, ``created_at``.

        Example:
        | ${result}= | Generate Research Cruise |
        """
        sea = sea or random.choice(self.SEAS)
        vessel = vessel or random.choice(self.VESSELS)
        institution = institution or random.choice(self.INSTITUTIONS)
        start = date.fromisoformat(str(start_date)[:10]) if start_date else date.today() + timedelta(days=random.randint(-30, 90))
        duration = int(days) if days is not None else random.choice([3, 5, 7, 10, 14, 21, 30])
        objective = random.choice(["Coral reef health assessment", "CTD and water mass study", "Fisheries stock survey", "Deep-sea biodiversity", "Ocean acidification monitoring", "Sediment core analysis", "Plastic pollution survey", "Seagrass mapping"])
        return {
            "cruise_id": f"crs_{secrets.token_hex(5)}",
            "cruise_code": f"CRUISE-{start.year}-{random.randint(10, 99)}",
            "vessel_name": vessel,
            "institution": institution,
            "sea": sea,
            "chief_scientist": f"Dr. {random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Ghamdi'])}",
            "objective": objective,
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=duration)).isoformat(),
            "duration_days": duration,
            "departure_port": random.choice(["Jeddah", "Yanbu", "Jizan", "Dubai", "Muscat", "Dammam", "Thuwal"]),
            "arrival_port": random.choice(["Jeddah", "Yanbu", "Thuwal", "Dubai", "Muscat", "Dammam", "Salalah"]),
            "scientists_count": random.randint(4, 25),
            "crew_count": random.randint(8, 30),
            "stations_planned": random.randint(3, 40),
            "stations_completed": max(0, random.randint(0, 40)) if status in ("completed", "in_progress") else 0,
            "funding_usd": round(random.uniform(25000, 900000), 2),
            "status": status or random.choice(self.CRUISE_STATUSES),
            "weather_allowance_days": random.choice([1, 2, 3, 5]),
            "equipment": random.sample(["CTD rosette", "Multibeam sonar", "ROV", "AUV", "Grab sampler", "Plankton net", "Acoustic profiler", "Sediment corer"], k=random.randint(2, 5)),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 120))),
        }

    @keyword("Generate Ocean Buoy")
    def generate_ocean_buoy(self, buoy_type=None, sea=None, status=None, deployment_days_ago=None):
        """Generates an ocean buoy station with coordinates, sensors and battery status.

        Arguments:
        - ``buoy_type`` (default ``None``): Optional buoy type override; a realistic value is chosen when omitted.
        - ``sea`` (default ``None``): Optional sea value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``deployment_days_ago`` (default ``None``): Optional day offset/value for deployment days ago; derived from today when omitted.

        Returns:
        Dictionary with keys: ``buoy_id``, ``station_code``, ``name``, ``buoy_type``, ``sea``, ``latitude``, ``longitude``, ``water_depth_m``, ``deployment_date``, ``deployment_days_ago``, ``last_maintenance_date``, ``sensors``, ``telemetry_interval_minutes``, ``battery_percent``, ``solar_panel``, ``last_transmission``, ``signal_strength``, ``status``, ``owner``.

        Example:
        | ${result}= | Generate Ocean Buoy |
        """
        sea = sea or random.choice(self.SEAS)
        lat, lon = self._coordinates(sea)
        deployed = date.today() - timedelta(days=int(deployment_days_ago) if deployment_days_ago is not None else random.randint(1, 1800))
        return {
            "buoy_id": f"buy_{secrets.token_hex(4)}",
            "station_code": f"BUOY-{sea[:3].upper()}-{random.randint(100, 999)}",
            "name": f"{sea} {random.choice(self.BUOY_TYPES)} Station {random.randint(1, 20)}",
            "buoy_type": buoy_type or random.choice(self.BUOY_TYPES),
            "sea": sea,
            "latitude": lat,
            "longitude": lon,
            "water_depth_m": random.choice([15, 40, 80, 150, 400, 1200, 2500, 4000]),
            "deployment_date": deployed.isoformat(),
            "deployment_days_ago": (date.today() - deployed).days,
            "last_maintenance_date": (date.today() - timedelta(days=random.randint(1, 365))).isoformat(),
            "sensors": random.sample(["Wave height", "Wave period", "Sea surface temp", "Salinity", "Current speed", "Wind speed", "Air pressure", "Dissolved oxygen", "Chlorophyll", "Turbidity"], k=random.randint(3, 7)),
            "telemetry_interval_minutes": random.choice([10, 15, 30, 60]),
            "battery_percent": random.randint(25, 100),
            "solar_panel": random.choice([True, True, False]),
            "last_transmission": self._iso(self._now() - timedelta(minutes=random.randint(1, 600))),
            "signal_strength": random.choice(["strong", "strong", "moderate", "weak"]),
            "status": status or random.choice(self.BUOY_STATUSES),
            "owner": random.choice(self.INSTITUTIONS),
        }

    @keyword("Generate Water Sample")
    def generate_water_sample(self, cruise=None, station=None, depth_m=None, sample_type=None, sea=None):
        """Generates a seawater sample with depth, temperature, salinity and chemistry.

        Arguments:
        - ``cruise`` (default ``None``): Optional cruise value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``depth_m`` (default ``None``): Optional depth m value; the default or a generated value is used when omitted.
        - ``sample_type`` (default ``None``): Optional sample type override; a realistic value is chosen when omitted.
        - ``sea`` (default ``None``): Optional sea value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``sample_id``, ``bottle_number``, ``cruise_id``, ``cruise_code``, ``station_id``, ``sample_type``, ``sea``, ``latitude``, ``longitude``, ``depth_m``, ``sampling_method``, ``collected_at``, ``temperature_c``, ``salinity_psu``, ``ph``, ``dissolved_oxygen_mg_l``, ``turbidity_ntu``, ``chlorophyll_mg_m3``, ``nitrate_umol_l``, ``phosphate_umol_l``, ``volume_ml``, ``filtered``, ``preserved``, ``container``, ``analyst``, ``status``.

        Example:
        | ${result}= | Generate Water Sample |
        """
        cruise = cruise or self.generate_research_cruise()
        sea = sea or cruise.get("sea", random.choice(self.SEAS))
        lat, lon = self._coordinates(sea)
        depth = float(depth_m) if depth_m is not None else random.choice([0.5, 1, 5, 10, 25, 50, 100, 200, 500, 1000, 2000])
        temp = round(max(-2.0, 30.0 - depth * random.uniform(0.005, 0.025)) + random.uniform(-1.5, 1.5), 2)
        salinity = round(35.0 + random.uniform(-3.0, 4.0) + depth * 0.0005, 2)
        return {
            "sample_id": f"smp_{secrets.token_hex(5)}",
            "bottle_number": f"B-{random.randint(1, 24):02d}",
            "cruise_id": cruise.get("cruise_id"),
            "cruise_code": cruise.get("cruise_code"),
            "station_id": station or f"ST-{random.randint(1, 60):03d}",
            "sample_type": sample_type or random.choice(self.SAMPLE_TYPES),
            "sea": sea,
            "latitude": lat,
            "longitude": lon,
            "depth_m": depth,
            "sampling_method": random.choice(self.SAMPLING_METHODS),
            "collected_at": self._iso(self._now() - timedelta(hours=random.randint(1, 300))),
            "temperature_c": temp,
            "salinity_psu": salinity,
            "ph": round(random.uniform(7.75, 8.25), 2),
            "dissolved_oxygen_mg_l": round(random.uniform(2.0, 9.5), 2),
            "turbidity_ntu": round(random.uniform(0.1, 25.0), 2),
            "chlorophyll_mg_m3": round(random.uniform(0.05, 5.0), 2),
            "nitrate_umol_l": round(random.uniform(0.1, 40.0), 2),
            "phosphate_umol_l": round(random.uniform(0.01, 3.0), 2),
            "volume_ml": random.choice([250, 500, 1000, 2000, 5000]),
            "filtered": random.choice([True, False]),
            "preserved": random.choice([True, True, False]),
            "container": random.choice(["Niskin bottle", "Amber glass bottle", "Plastic carboy", "Filtration flask", "Sediment tube"]),
            "analyst": f"tech_{secrets.token_hex(3)}",
            "status": random.choice(["collected", "collected", "processing", "analyzed", "archived", "lost"]),
        }

    @keyword("Generate CTD Profile")
    def generate_ctd_profile(self, station=None, cast_number=None, max_depth_m=None, sea=None):
        """Generates a CTD cast profile with depth/temperature/salinity layers.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``cast_number`` (default ``None``): Optional cast number value; the default or a generated value is used when omitted.
        - ``max_depth_m`` (default ``None``): Maximum allowed value for max depth m.
        - ``sea`` (default ``None``): Optional sea value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``cast_id``, ``station_id``, ``cast_number``, ``sea``, ``latitude``, ``longitude``, ``max_depth_m``, ``cast_started_at``, ``duration_minutes``, ``instrument``, ``levels``, ``levels_count``, ``water_mass``, ``bottle_fired``, ``quality_flag``, ``operator``.

        Example:
        | ${result}= | Generate CTD Profile |
        """
        station = station or f"ST-{random.randint(1, 60):03d}"
        max_depth = int(max_depth_m) if max_depth_m is not None else random.choice([50, 100, 200, 500, 1000, 2000, 4000])
        levels = []
        for _ in range(random.randint(4, 10)):
            depth = round(random.uniform(0.5, max_depth), 1)
            levels.append({
                "depth_m": depth,
                "pressure_dbar": round(depth * 1.01, 2),
                "temperature_c": round(max(-1.5, 30.0 - depth * random.uniform(0.004, 0.022)) + random.uniform(-0.8, 0.8), 2),
                "salinity_psu": round(34.0 + depth * random.uniform(0.0, 0.002) + random.uniform(-1.0, 2.0), 2),
                "oxygen_mg_l": round(random.uniform(1.5, 9.0), 2),
                "density_kg_m3": round(1023.0 + depth * 0.004 + random.uniform(-1.0, 1.0), 2),
            })
        levels.sort(key=lambda item: item["depth_m"])
        return {
            "cast_id": f"ctd_{secrets.token_hex(4)}",
            "station_id": station,
            "cast_number": int(cast_number) if cast_number is not None else random.randint(1, 5),
            "sea": sea or random.choice(self.SEAS),
            "latitude": self._coordinates(sea)[0],
            "longitude": self._coordinates(sea)[1],
            "max_depth_m": max_depth,
            "cast_started_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
            "duration_minutes": random.randint(5, 120),
            "instrument": random.choice(["SBE 911plus", "SBE 19plus", "RBR Concerto", "Valeport SWiFT", "Idronaut Ocean Seven"]),
            "levels": levels,
            "levels_count": len(levels),
            "water_mass": random.choice(["Red Sea Deep Water", "Gulf Surface Water", "Indian Ocean Central Water", "Atlantic Deep Water", "Mixed Layer", "Thermocline"]),
            "bottle_fired": random.choice([True, True, False]),
            "quality_flag": random.choice(["good", "good", "good", "suspect", "bad"]),
            "operator": f"tech_{secrets.token_hex(3)}",
        }

    @keyword("Generate Tide Observation")
    def generate_tide_observation(self, station=None, tide_type=None, hours_from_now=None, sea=None):
        """Generates a tide observation with height, current, moon phase and pressure.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``tide_type`` (default ``None``): Optional tide type override; a realistic value is chosen when omitted.
        - ``hours_from_now`` (default ``None``): Optional hours from now value; the default or a generated value is used when omitted.
        - ``sea`` (default ``None``): Optional sea value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``observation_id``, ``station_id``, ``station_name``, ``sea``, ``observed_at``, ``tide_type``, ``tide_height_m``, ``datum``, ``current_speed_knots``, ``current_direction_deg``, ``water_temperature_c``, ``air_pressure_hpa``, ``wind_speed_knots``, ``moon_phase``, ``predicted_height_m``, ``surge_m``, ``station_status``.

        Example:
        | ${result}= | Generate Tide Observation |
        """
        station = station or f"TIDE-{random.randint(100, 999)}"
        hours = int(hours_from_now) if hours_from_now is not None else random.randint(0, 24)
        observed = self._now() + timedelta(hours=hours)
        return {
            "observation_id": f"tide_{secrets.token_hex(4)}",
            "station_id": station,
            "station_name": f"{sea or random.choice(self.SEAS)} Tide Gauge {random.randint(1, 15)}",
            "sea": sea or random.choice(self.SEAS),
            "observed_at": self._iso(observed),
            "tide_type": tide_type or random.choice(self.TIDE_TYPES),
            "tide_height_m": round(random.uniform(-0.4, 2.8), 2),
            "datum": "Lowest Astronomical Tide",
            "current_speed_knots": round(random.uniform(0.0, 4.5), 2),
            "current_direction_deg": random.randint(0, 359),
            "water_temperature_c": round(random.uniform(18.0, 34.0), 1),
            "air_pressure_hpa": round(random.uniform(1000.0, 1025.0), 1),
            "wind_speed_knots": round(random.uniform(0.0, 30.0), 1),
            "moon_phase": random.choice(self.MOON_PHASES),
            "predicted_height_m": round(random.uniform(-0.4, 2.8), 2),
            "surge_m": round(random.uniform(-0.4, 0.6), 2),
            "station_status": random.choice(["operational", "operational", "maintenance", "offline"]),
        }

    @keyword("Generate Marine Species Sighting")
    def generate_marine_species_sighting(self, species=None, observer=None, sea=None, count=None):
        """Generates a marine species sighting with location, depth and behavior.

        Arguments:
        - ``species`` (default ``None``): Optional fish species override.
        - ``observer`` (default ``None``): Optional observer value; the default or a generated value is used when omitted.
        - ``sea`` (default ``None``): Optional sea value; the default or a generated value is used when omitted.
        - ``count`` (default ``None``): Number of items to generate or process.

        Returns:
        Dictionary with keys: ``sighting_id``, ``species_common_name``, ``species_scientific_name``, ``species_group``, ``observed_count``, ``count_category``, ``sea``, ``zone``, ``latitude``, ``longitude``, ``depth_m``, ``water_temperature_c``, ``observed_at``, ``observer``, ``observation_method``, ``behavior``, ``life_stage``, ``health``, ``photo_evidence``, ``conservation_status``, ``verified``.

        Example:
        | ${result}= | Generate Marine Species Sighting |
        """
        if species:
            found = next((s for s in self.SPECIES if species in s), None)
            common, scientific, group = found if found else (species, species, "Marine Life")
        else:
            common, scientific, group = random.choice(self.SPECIES)
        sea = sea or random.choice(self.SEAS)
        lat, lon = self._coordinates(sea)
        observed = random.randint(1, 15)
        return {
            "sighting_id": f"sig_{secrets.token_hex(4)}",
            "species_common_name": common,
            "species_scientific_name": scientific,
            "species_group": group,
            "observed_count": int(count) if count is not None else observed,
            "count_category": "single" if (int(count) if count is not None else observed) == 1 else ("few" if observed <= 5 else "many"),
            "sea": sea,
            "zone": random.choice(self.ZONES),
            "latitude": lat,
            "longitude": lon,
            "depth_m": random.choice([1, 3, 5, 10, 18, 30, 60, 120, 300]),
            "water_temperature_c": round(random.uniform(20.0, 33.0), 1),
            "observed_at": self._iso(self._now() - timedelta(days=random.randint(0, 60))),
            "observer": observer or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura'])} {random.choice(['Al-Harbi', 'Al-Qahtani'])}",
            "observation_method": random.choice(["Diver", "Snorkeler", "Boat Survey", "Underwater Photo", "Drone", "Baited Remote Camera", "Fisher Report"]),
            "behavior": random.choice(["Feeding", "Swimming", "Resting", "Mating", "Nesting", "Migrating", "Spawning", "Hiding", "Curious"]),
            "life_stage": random.choice(["Juvenile", "Adult", "Sub-adult", "Unknown"]),
            "health": random.choice(["healthy", "healthy", "healthy", "injured", "unknown"]),
            "photo_evidence": random.choice([True, True, False]),
            "conservation_status": random.choice(["Least Concern", "Vulnerable", "Endangered", "Critically Endangered", "Data Deficient"]),
            "verified": random.choice([True, True, False]),
        }
