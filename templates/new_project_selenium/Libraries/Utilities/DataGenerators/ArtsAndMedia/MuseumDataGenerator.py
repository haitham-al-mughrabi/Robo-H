import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MuseumDataGenerator:
    """
    Robot Framework library for museum/heritage test data: artifacts, exhibits,
    galleries, loans, restoration records and visitor bookings.

    Examples:
    | ${artifact}= | Generate Artifact |
    | ${exhibit}= | Generate Exhibit |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PERIODS = ["Prehistoric", "Nabataean", "Roman", "Islamic Golden Age", "Ottoman", "Modern", "Contemporary"]
    MATERIALS = ["Stone", "Bronze", "Gold", "Ceramic", "Textile", "Manuscript", "Wood", "Glass", "Oil on Canvas"]
    CATEGORIES = ["Sculpture", "Pottery", "Manuscript", "Jewelry", "Painting", "Coin", "Furniture", "Photograph", "Tool"]
    CONDITIONS = ["excellent", "good", "good", "fair", "poor", "fragile"]
    ARTIFACT_STATUSES = ["in_storage", "on_display", "on_loan", "restoration", "lost", "deaccessioned"]
    GALLERIES = ["Hall of Civilizations", "Nabataean Gallery", "Islamic Art Gallery", "Contemporary Gallery", "Children's Gallery", "Special Exhibitions"]
    MUSEUMS = ["National Museum of Saudi Arabia", "Ithra Museum", "AlUla Museum", "Jeddah Regional Museum", "Riyadh City Museum"]
    TICKET_TYPES = ["Adult", "Child", "Student", "Senior", "Family", "Group"]
    BOOKING_STATUSES = ["confirmed", "confirmed", "pending", "cancelled", "used", "no_show"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Historical Periods")
    def get_historical_periods(self):
        """Returns supported historical periods.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Historical Periods |
        """
        return list(self.PERIODS)

    @keyword("Get Artifact Categories")
    def get_artifact_categories(self):
        """Returns supported artifact categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Artifact Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Generate Artifact")
    def generate_artifact(self, category=None, period=None, condition=None, status=None):
        """Generates a museum artifact catalog record.

        Arguments:
        - ``category`` (default ``None``): Category value override.
        - ``period`` (default ``None``): Optional quota period label; a current period is chosen when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``artifact_id``, ``accession_number``, ``name``, ``category``, ``period``, ``date_range``, ``material``, ``dimensions_cm``, ``weight_kg``, ``provenance``, ``condition``, ``status``, ``insurance_value``, ``currency``, ``acquired_at``, ``height``, ``width``, ``depth``.

        Example:
        | ${result}= | Generate Artifact |
        """
        category = category or random.choice(self.CATEGORIES)
        if category not in self.CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        period = period or random.choice(self.PERIODS)
        if period not in self.PERIODS:
            raise ValueError(f"Unsupported period '{period}'")
        year = random.randint(1900, 2026)
        return {
            "artifact_id": f"art_{secrets.token_hex(5)}",
            "accession_number": f"{year}.{random.randint(1, 999):03d}.{random.randint(1, 99):02d}",
            "name": f"{period} {category} {random.randint(1, 999)}",
            "category": category,
            "period": period,
            "date_range": f"{random.randint(1900, 5000)} BCE - {random.randint(1, 2025)} CE",
            "material": random.choice(self.MATERIALS),
            "dimensions_cm": {
                "height": round(random.uniform(2, 250), 1),
                "width": round(random.uniform(2, 180), 1),
                "depth": round(random.uniform(1, 120), 1),
            },
            "weight_kg": round(random.uniform(0.1, 800), 2),
            "provenance": random.choice(["Excavated in AlUla", "Gift from private collector", "Purchased at auction", "Transferred from ministry", "Found in Riyadh"]),
            "condition": condition or random.choice(self.CONDITIONS),
            "status": status or random.choice(self.ARTIFACT_STATUSES),
            "insurance_value": round(random.uniform(5000, 5000000), 2),
            "currency": "SAR",
            "acquired_at": (date.today() - timedelta(days=random.randint(30, 6000))).isoformat(),
        }

    @keyword("Generate Exhibit")
    def generate_exhibit(self, museum=None, gallery=None, artifact_count=None):
        """Generates a museum exhibit with a list of artifacts and dates.

        Arguments:
        - ``museum`` (default ``None``): Optional museum value; the default or a generated value is used when omitted.
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``artifact_count`` (default ``None``): Optional number of artifact items; randomized when omitted.

        Returns:
        Dictionary with keys: ``exhibit_id``, ``title``, ``museum``, ``gallery``, ``curator``, ``artifact_count``, ``start_date``, ``end_date``, ``status``, ``ticket_required``, ``visitor_capacity_per_day``, ``theme``.

        Example:
        | ${result}= | Generate Exhibit |
        """
        museum = museum or random.choice(self.MUSEUMS)
        gallery = gallery or random.choice(self.GALLERIES)
        count = int(artifact_count) if artifact_count is not None else random.randint(5, 50)
        start = date.today() - timedelta(days=random.randint(0, 60))
        end = start + timedelta(days=random.randint(30, 365))
        return {
            "exhibit_id": f"exh_{secrets.token_hex(4)}",
            "title": f"{random.choice(['Treasures of', 'Stories from', 'Echoes of', 'Discover'])} {gallery}",
            "museum": museum,
            "gallery": gallery,
            "curator": f"cur_{secrets.token_hex(3)}",
            "artifact_count": count,
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "status": random.choice(["planned", "active", "active", "closed", "touring"]),
            "ticket_required": random.choice([True, True, False]),
            "visitor_capacity_per_day": random.randint(100, 5000),
            "theme": random.choice(["Heritage", "Islamic Art", "Modern Art", "Archaeology", "Children", "Technology"]),
        }

    @keyword("Generate Gallery")
    def generate_gallery(self, name=None, floor=None):
        """Generates a museum gallery/room record.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``floor`` (default ``None``): Optional floor value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``gallery_id``, ``name``, ``floor``, ``area_sqm``, ``artifact_capacity``, ``climate_controlled``, ``accessible``, ``status``.

        Example:
        | ${result}= | Generate Gallery |
        """
        floor = int(floor) if floor is not None else random.randint(0, 3)
        return {
            "gallery_id": f"gal_{secrets.token_hex(4)}",
            "name": name or random.choice(self.GALLERIES),
            "floor": floor,
            "area_sqm": round(random.uniform(80, 1500), 1),
            "artifact_capacity": random.randint(20, 300),
            "climate_controlled": random.choice([True, True, False]),
            "accessible": random.choice([True, True, False]),
            "status": random.choice(["open", "open", "open", "closed_for_setup", "maintenance"]),
        }

    @keyword("Generate Artifact Loan")
    def generate_artifact_loan(self, artifact=None, status=None):
        """Generates an inter-museum artifact loan record.

        Arguments:
        - ``artifact`` (default ``None``): Optional artifact value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``loan_id``, ``artifact_id``, ``accession_number``, ``lending_museum``, ``borrowing_institution``, ``purpose``, ``start_date``, ``end_date``, ``status``, ``insurance_value``, ``currency``, ``courier_assigned``, ``transport_method``.

        Example:
        | ${result}= | Generate Artifact Loan |
        """
        artifact = artifact or self.generate_artifact()
        start = date.today() + timedelta(days=random.randint(0, 60))
        end = start + timedelta(days=random.randint(14, 180))
        return {
            "loan_id": f"loan_{secrets.token_hex(4)}",
            "artifact_id": artifact.get("artifact_id"),
            "accession_number": artifact.get("accession_number"),
            "lending_museum": random.choice(self.MUSEUMS),
            "borrowing_institution": random.choice(["Louvre Abu Dhabi", "British Museum", "Smithsonian", "Qatar National Museum", "Jordan Museum", "Ithra Museum"]),
            "purpose": random.choice(["Exhibition", "Research", "Restoration", "Touring exhibition"]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "status": status or random.choice(["requested", "approved", "in_transit", "on_loan", "returned", "overdue"]),
            "insurance_value": artifact.get("insurance_value", 100000.0),
            "currency": "SAR",
            "courier_assigned": random.choice([True, False]),
            "transport_method": random.choice(["climate_truck", "air_freight", "secure_van", "sea_freight"]),
        }

    @keyword("Generate Restoration Record")
    def generate_restoration_record(self, artifact=None, status=None):
        """Generates an artifact conservation/restoration record.

        Arguments:
        - ``artifact`` (default ``None``): Optional artifact value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``restoration_id``, ``artifact_id``, ``conservator``, ``condition_before``, ``condition_after``, ``treatment``, ``started_at``, ``completed_at``, ``status``, ``cost``, ``currency``.

        Example:
        | ${result}= | Generate Restoration Record |
        """
        artifact = artifact or self.generate_artifact()
        started = date.today() - timedelta(days=random.randint(0, 90))
        return {
            "restoration_id": f"rst_{secrets.token_hex(4)}",
            "artifact_id": artifact.get("artifact_id"),
            "conservator": f"cons_{secrets.token_hex(3)}",
            "condition_before": artifact.get("condition", "good"),
            "condition_after": random.choice(["excellent", "good", "fair"]),
            "treatment": random.choice(["Surface cleaning", "Crack consolidation", "Rejoining fragments", "Climate stabilization", "Textile stabilization"]),
            "started_at": started.isoformat(),
            "completed_at": (started + timedelta(days=random.randint(3, 90))).isoformat() if random.random() < 0.6 else None,
            "status": status or random.choice(["assessed", "in_progress", "completed", "on_hold"]),
            "cost": round(random.uniform(500, 80000), 2),
            "currency": "SAR",
        }

    @keyword("Generate Museum Booking")
    def generate_museum_booking(self, exhibit=None, visitor_count=None, status=None):
        """Generates a museum/exhibit visitor booking.

        Arguments:
        - ``exhibit`` (default ``None``): Optional exhibit value; the default or a generated value is used when omitted.
        - ``visitor_count`` (default ``None``): Optional number of visitor items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_reference``, ``exhibit_id``, ``museum``, ``visitor_name``, ``ticket_type``, ``visitor_count``, ``visit_date``, ``time_slot``, ``unit_price``, ``total``, ``currency``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Museum Booking |
        """
        exhibit = exhibit or self.generate_exhibit()
        count = int(visitor_count) if visitor_count is not None else random.randint(1, 8)
        visit_date = date.today() + timedelta(days=random.randint(0, 21))
        ticket_price = random.choice([0.0, 20.0, 30.0, 50.0])
        return {
            "booking_id": f"mbk_{secrets.token_hex(5)}",
            "booking_reference": f"MUS-{secrets.token_hex(4).upper()}",
            "exhibit_id": exhibit.get("exhibit_id"),
            "museum": exhibit.get("museum"),
            "visitor_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "ticket_type": random.choice(self.TICKET_TYPES),
            "visitor_count": count,
            "visit_date": visit_date.isoformat(),
            "time_slot": random.choice(["09:00", "11:00", "13:00", "15:00", "17:00", "19:00"]),
            "unit_price": ticket_price,
            "total": round(ticket_price * count, 2),
            "currency": "SAR",
            "status": status or random.choice(self.BOOKING_STATUSES),
            "created_at": self._iso(self._now()),
        }
