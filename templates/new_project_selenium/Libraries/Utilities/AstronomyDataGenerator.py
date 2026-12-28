import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class AstronomyDataGenerator:
    """
    Robot Framework library for astronomy/observatory test data: celestial
    objects, observatories, telescopes, observation runs, proposals and sky conditions.

    Examples:
    | ${object}= | Generate Celestial Object |
    | ${run}= | Generate Observation Run | target=${object} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    OBJECT_TYPES = ["Star", "Galaxy", "Planet", "Exoplanet", "Nebula", "Asteroid", "Comet", "Star Cluster", "Quasar"]
    CONSTELLATIONS = ["Orion", "Ursa Major", "Cassiopeia", "Scorpius", "Leo", "Pegasus", "Cygnus", "Taurus", "Lyra", "Draco"]
    SPECTRAL_TYPES = ["O", "B", "A", "F", "G", "K", "M"]
    OBSERVATORIES = ["Riyadh Observatory", "AlUla Dark Sky Observatory", "Mauna Kea", "Paranal Observatory", "La Palma", "Siding Spring"]
    TELESCOPE_TYPES = ["Optical Reflector", "Radio Dish", "Infrared", "Ultraviolet", "Schmidt Camera", "Interferometer"]
    TELESCOPE_DIAMETERS = [0.4, 1.0, 2.0, 3.5, 4.2, 6.5, 8.2, 10.4, 39.0]
    FILTERS = ["U", "B", "V", "R", "I", "H-alpha", "OIII", "J", "H", "K"]
    PROPOSAL_STATUSES = ["draft", "submitted", "under_review", "approved", "approved", "rejected", "withdrawn"]
    RUN_STATUSES = ["scheduled", "in_progress", "completed", "completed", "failed", "cancelled", "weather_lost"]
    WEATHER_STATUSES = ["clear", "clear", "partly_cloudy", "cloudy", "overcast", "rain", "dust_storm"]
    MOON_PHASES = ["new", "waxing_crescent", "first_quarter", "waxing_gibbous", "full", "waning_gibbous", "last_quarter", "waning_crescent"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Object Types")
    def get_object_types(self):
        """Returns supported celestial object types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Object Types |
        """
        return list(self.OBJECT_TYPES)

    @keyword("Get Constellation Names")
    def get_constellation_names(self):
        """Returns supported constellation names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Constellation Names |
        """
        return list(self.CONSTELLATIONS)

    @keyword("Generate Celestial Object")
    def generate_celestial_object(self, name=None, object_type=None, constellation=None):
        """Generates a catalog entry for a celestial object.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``object_type`` (default ``None``): Optional object type override; a realistic value is chosen when omitted.
        - ``constellation`` (default ``None``): Optional constellation value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``object_id``, ``catalog_id``, ``name``, ``object_type``, ``constellation``, ``ra_deg``, ``dec_deg``, ``magnitude``, ``distance_light_years``, ``spectral_type``, ``discovered_by``, ``discovered_year``, ``tags``.

        Example:
        | ${result}= | Generate Celestial Object |
        """
        object_type = object_type or random.choice(self.OBJECT_TYPES)
        if object_type not in self.OBJECT_TYPES:
            raise ValueError(f"Unsupported object_type '{object_type}'")
        return {
            "object_id": f"obj_{secrets.token_hex(4)}",
            "catalog_id": f"{random.choice(['NGC', 'IC', 'M', 'HIP', 'HD'])}{random.randint(1, 99999)}",
            "name": name or f"{random.choice(['Noor', 'Falak', 'Desert', 'Atlas', 'Vega', 'Orion'])} {random.randint(1, 999)}",
            "object_type": object_type,
            "constellation": constellation or random.choice(self.CONSTELLATIONS),
            "ra_deg": round(random.uniform(0, 360), 4),
            "dec_deg": round(random.uniform(-90, 90), 4),
            "magnitude": round(random.uniform(-2.0, 20.0), 2),
            "distance_light_years": round(random.uniform(4, 500000000), 2),
            "spectral_type": random.choice(self.SPECTRAL_TYPES) if object_type == "Star" else None,
            "discovered_by": random.choice(["Galileo", "Messier", "Hubble", "Tycho Brahe", "Modern Survey"]),
            "discovered_year": random.randint(1600, 2025),
            "tags": random.sample(["variable", "eclipsing", "transit", "deep-sky", "target"], k=random.randint(0, 2)),
        }

    @keyword("Generate Observatory")
    def generate_observatory(self, name=None, country=None):
        """Generates an observatory site record.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``country`` (default ``None``): Country name override.

        Returns:
        Dictionary with keys: ``observatory_id``, ``name``, ``country``, ``altitude_m``, ``latitude``, ``longitude``, ``timezone``, ``average_seeing_arcsec``, ``dark_sky_hours_per_year``, ``status``.

        Example:
        | ${result}= | Generate Observatory |
        """
        name = name or random.choice(self.OBSERVATORIES)
        return {
            "observatory_id": f"obs_{secrets.token_hex(4)}",
            "name": name,
            "country": country or random.choice(["Saudi Arabia", "USA", "Chile", "Spain", "Australia", "UAE"]),
            "altitude_m": random.randint(200, 4500),
            "latitude": round(random.uniform(-60, 60), 4),
            "longitude": round(random.uniform(-180, 180), 4),
            "timezone": random.choice(["Asia/Riyadh", "UTC", "America/Santiago", "Atlantic/Canary", "Australia/Sydney"]),
            "average_seeing_arcsec": round(random.uniform(0.4, 2.5), 2),
            "dark_sky_hours_per_year": random.randint(1200, 3200),
            "status": random.choice(["operational", "operational", "operational", "maintenance", "closed"]),
        }

    @keyword("Generate Telescope")
    def generate_telescope(self, observatory=None, telescope_type=None):
        """Generates a telescope/instrument record.

        Arguments:
        - ``observatory`` (default ``None``): Optional observatory value; the default or a generated value is used when omitted.
        - ``telescope_type`` (default ``None``): Optional telescope type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``telescope_id``, ``name``, ``observatory_id``, ``telescope_type``, ``aperture_m``, ``focal_length_m``, ``mount_type``, ``field_of_view_deg``, ``filters``, ``status``.

        Example:
        | ${result}= | Generate Telescope |
        """
        observatory = observatory or self.generate_observatory()
        telescope_type = telescope_type or random.choice(self.TELESCOPE_TYPES)
        if telescope_type not in self.TELESCOPE_TYPES:
            raise ValueError(f"Unsupported telescope_type '{telescope_type}'")
        return {
            "telescope_id": f"tel_{secrets.token_hex(4)}",
            "name": f"{observatory.get('name', 'Observatory')} {random.choice(['Prime', 'Deep', 'Wide', 'Spectro'])} {random.choice(['Scope', 'Dish', 'Camera'])}",
            "observatory_id": observatory.get("observatory_id"),
            "telescope_type": telescope_type,
            "aperture_m": random.choice(self.TELESCOPE_DIAMETERS),
            "focal_length_m": round(random.uniform(1, 120), 2),
            "mount_type": random.choice(["Equatorial", "Alt-Azimuth", "Fork", "Fixed"]),
            "field_of_view_deg": round(random.uniform(0.01, 5.0), 3),
            "filters": random.sample(self.FILTERS, k=random.randint(2, 5)),
            "status": random.choice(["available", "available", "in_use", "maintenance", "offline"]),
        }

    @keyword("Generate Observation Proposal")
    def generate_observation_proposal(self, title=None, observatory=None, scientist=None):
        """Generates a telescope-time proposal.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``observatory`` (default ``None``): Optional observatory value; the default or a generated value is used when omitted.
        - ``scientist`` (default ``None``): Optional scientist value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``proposal_id``, ``title``, ``observatory_id``, ``observatory_name``, ``principal_investigator``, ``institution``, ``requested_hours``, ``allocated_hours``, ``status``, ``submitted_at``, ``scientific_priority``, ``target_count``.

        Example:
        | ${result}= | Generate Observation Proposal |
        """
        observatory = observatory or self.generate_observatory()
        requested_hours = random.choice([2, 4, 8, 12, 24, 48, 100])
        return {
            "proposal_id": f"prop_{secrets.token_hex(5)}",
            "title": title or f"Study of {random.choice(['Transiting Exoplanets', 'Variable Stars', 'Galaxy Evolution', 'Asteroid Rotation', 'Nebula Spectroscopy'])}",
            "observatory_id": observatory.get("observatory_id"),
            "observatory_name": observatory.get("name"),
            "principal_investigator": scientist or f"Dr. {random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "institution": random.choice(["King Saud University", "KAUST", "NASA", "ESA", "University of Oxford"]),
            "requested_hours": requested_hours,
            "allocated_hours": random.choice([0, requested_hours // 2, requested_hours]) if random.random() < 0.7 else None,
            "status": random.choice(self.PROPOSAL_STATUSES),
            "submitted_at": self._iso(self._now() - timedelta(days=random.randint(1, 180))),
            "scientific_priority": random.choice(["A", "B", "C", "D"]),
            "target_count": random.randint(1, 200),
        }

    @keyword("Generate Observation Run")
    def generate_observation_run(self, target=None, telescope=None, status=None):
        """Generates an observation run/block with exposure details.

        Arguments:
        - ``target`` (default ``None``): Optional target value; the default or a generated value is used when omitted.
        - ``telescope`` (default ``None``): Optional telescope value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``run_id``, ``target_id``, ``target_name``, ``telescope_id``, ``observatory_id``, ``started_at``, ``ended_at``, ``duration_minutes``, ``filter``, ``exposure_seconds``, ``exposure_count``, ``airmass``, ``seeing_arcsec``, ``status``, ``data_quality``, ``frames_usable``, ``data_path``.

        Example:
        | ${result}= | Generate Observation Run |
        """
        target = target or self.generate_celestial_object()
        telescope = telescope or self.generate_telescope()
        start = self._now() - timedelta(hours=random.randint(1, 72))
        duration = random.randint(15, 480)
        status = status or random.choice(self.RUN_STATUSES)
        return {
            "run_id": f"run_{secrets.token_hex(5)}",
            "target_id": target.get("object_id"),
            "target_name": target.get("name"),
            "telescope_id": telescope.get("telescope_id"),
            "observatory_id": telescope.get("observatory_id"),
            "started_at": self._iso(start),
            "ended_at": self._iso(start + timedelta(minutes=duration)),
            "duration_minutes": duration,
            "filter": random.choice(telescope.get("filters", self.FILTERS)),
            "exposure_seconds": random.choice([30, 60, 120, 300, 600, 900]),
            "exposure_count": random.randint(1, 60),
            "airmass": round(random.uniform(1.0, 2.5), 2),
            "seeing_arcsec": round(random.uniform(0.5, 2.5), 2),
            "status": status,
            "data_quality": random.choice(["good", "good", "good", "fair", "poor"]),
            "frames_usable": random.randint(0, 60),
            "data_path": f"s3://observatory-archive/{secrets.token_hex(4)}/",
        }

    @keyword("Generate Sky Conditions")
    def generate_sky_conditions(self, observatory=None):
        """Generates a night-sky/weather conditions snapshot for observing.

        Arguments:
        - ``observatory`` (default ``None``): Optional observatory value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``conditions_id``, ``observatory_id``, ``observatory_name``, ``observed_at``, ``weather``, ``cloud_cover_percent``, ``moon_phase``, ``moon_illumination_percent``, ``seeing_arcsec``, ``transparency``, ``temperature_c``, ``humidity_percent``, ``wind_speed_kmh``, ``observing_possible``.

        Example:
        | ${result}= | Generate Sky Conditions |
        """
        observatory = observatory or self.generate_observatory()
        weather = random.choice(self.WEATHER_STATUSES)
        return {
            "conditions_id": f"sky_{secrets.token_hex(4)}",
            "observatory_id": observatory.get("observatory_id"),
            "observatory_name": observatory.get("name"),
            "observed_at": self._iso(self._now()),
            "weather": weather,
            "cloud_cover_percent": random.randint(0, 100) if weather != "clear" else random.randint(0, 10),
            "moon_phase": random.choice(self.MOON_PHASES),
            "moon_illumination_percent": random.randint(0, 100),
            "seeing_arcsec": round(random.uniform(0.4, 3.0), 2),
            "transparency": random.choice(["excellent", "good", "fair", "poor"]),
            "temperature_c": round(random.uniform(0, 38), 1),
            "humidity_percent": random.randint(5, 95),
            "wind_speed_kmh": round(random.uniform(0, 60), 1),
            "observing_possible": weather in ("clear", "partly_cloudy"),
        }
