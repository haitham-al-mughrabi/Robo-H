import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ArtGalleryDataGenerator:
    """
    Robot Framework library for art-gallery test data: artworks, artists,
    exhibitions, artwork sales, valuations, loans and condition reports.

    Examples:
    | ${artist}= | Generate Artist | nationality="Saudi" |
    | ${artwork}= | Generate Artwork | artist=${artist} |
    | ${exhibition}= | Generate Exhibition | artworks=[${artwork}] |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    MEDIUMS = ["Oil on Canvas", "Acrylic on Canvas", "Watercolor on Paper", "Mixed Media", "Charcoal on Paper", "Photography", "Digital Print", "Bronze Sculpture", "Ceramic", "Calligraphy", "Textile", "Installation"]
    MOVEMENTS = ["Contemporary", "Modern", "Abstract", "Realism", "Impressionism", "Surrealism", "Calligraphy", "Minimalism", "Expressionism", "Traditional", "Conceptual", "Pop Art"]
    STATUSES = ["available", "available", "reserved", "sold", "on_loan", "exhibited", "in_storage", "withdrawn"]
    CONDITIONS = ["Excellent", "Excellent", "Very Good", "Good", "Fair", "Needs Restoration"]
    GALLERIES = ["Noor Art Gallery", "Riyadh Contemporary", "Jeddah Arts Hub", "AlUla Gallery", "Desert Light Gallery", "Gulf Fine Art", "Atelier 21"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "AlUla", "Makkah", "Madinah", "Khobar"]
    NATIONALITIES = ["Saudi", "Saudi", "Egyptian", "Lebanese", "Jordanian", "Syrian", "Iraqi", "Moroccan", "Tunisian", "Emirati", "French", "British", "Italian"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari", "Al-Asiri"]
    TITLES = ["Desert Light", "Silent Oasis", "The Old City", "Golden Dunes", "Night Prayer", "The Palm Grove", "Letters of Sand", "Window to the Sea", "Blue Hour", "Ancestral Echo", "Horizon", "Red Sea Memory", "The Majlis", "Echoes of Home"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ArtGalleryDataGenerator.FIRST_NAMES)} {random.choice(ArtGalleryDataGenerator.LAST_NAMES)}"

    @keyword("Get Art Mediums")
    def get_art_mediums(self):
        """Returns supported artistic mediums.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Art Mediums |
        """
        return list(self.MEDIUMS)

    @keyword("Get Art Movements")
    def get_art_movements(self):
        """Returns supported art movements/styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Art Movements |
        """
        return list(self.MOVEMENTS)

    @keyword("Generate Artist")
    def generate_artist(self, name=None, nationality=None, medium=None, movement=None, status=None):
        """Generates an artist profile with nationality, medium, representation and bio.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``nationality`` (default ``None``): Optional nationality value; the default or a generated value is used when omitted.
        - ``medium`` (default ``None``): Optional medium value; the default or a generated value is used when omitted.
        - ``movement`` (default ``None``): Optional movement value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``artist_id``, ``artist_code``, ``name``, ``nationality``, ``birth_year``, ``birth_date``, ``age``, ``alive``, ``death_year``, ``based_in``, ``nationality_origin``, ``primary_medium``, ``mediums``, ``movement``, ``bio``, ``represented_by``, ``website``, ``instagram_handle``, ``artworks_count``, ``exhibitions_count``, ``awards``, ``rating``, ``contact_email``, ``status``.

        Example:
        | ${result}= | Generate Artist |
        """
        name = name or self._person()
        nationality = nationality or random.choice(self.NATIONALITIES)
        medium = medium or random.choice(self.MEDIUMS)
        if medium not in self.MEDIUMS:
            medium = random.choice(self.MEDIUMS)
        movement = movement or random.choice(self.MOVEMENTS)
        birth_year = random.randint(1945, 2003)
        alive = random.choice([True, True, True, False])
        birth = date.today().replace(year=birth_year) - timedelta(days=random.randint(0, 364))
        return {
            "artist_id": f"art_{secrets.token_hex(4)}",
            "artist_code": f"AR-{random.randint(1000, 9999)}",
            "name": name,
            "nationality": nationality,
            "birth_year": birth_year,
            "birth_date": birth.isoformat(),
            "age": (date.today().year - birth_year) if alive else None,
            "alive": alive,
            "death_year": (birth_year + random.randint(45, 92)) if not alive else None,
            "based_in": random.choice(self.CITIES) if nationality == "Saudi" else random.choice(["Riyadh", "Jeddah", "Cairo", "Beirut", "Amman", "Paris", "London", "Dubai", "New York"]),
            "nationality_origin": nationality,
            "primary_medium": medium,
            "mediums": list(dict.fromkeys([medium] + random.sample(self.MEDIUMS, k=random.randint(1, 3)))),
            "movement": movement,
            "bio": f"{name} is a {nationality} {movement.lower()} artist working primarily in {medium.lower()}.",
            "represented_by": random.choice(self.GALLERIES + ["Independent", None]),
            "website": f"https://artist.example.com/{secrets.token_hex(3)}",
            "instagram_handle": f"@{name.split()[0].lower()}{random.randint(1, 99)}",
            "artworks_count": random.randint(5, 400),
            "exhibitions_count": random.randint(0, 80),
            "awards": random.sample(["Best Emerging Artist", "Riyadh Biennale Prize", "Collector's Choice", "National Arts Award", "None"], k=random.randint(1, 2)),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "contact_email": f"artist_{secrets.token_hex(3)}@example.sa",
            "status": status or random.choice(["active", "active", "active", "emerging", "established", "estate", "inactive"]),
        }

    @keyword("Generate Artwork")
    def generate_artwork(self, artist=None, title=None, medium=None, movement=None, price=None, status=None):
        """Generates an artwork record with dimensions, provenance, valuation and status.

        Arguments:
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``title`` (default ``None``): Optional title override.
        - ``medium`` (default ``None``): Optional medium value; the default or a generated value is used when omitted.
        - ``movement`` (default ``None``): Optional movement value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``artwork_id``, ``catalog_number``, ``title``, ``artist_id``, ``artist_name``, ``artist_nationality``, ``year``, ``medium``, ``movement``, ``series``, ``dimensions_cm``, ``framed``, ``signed``, ``edition_number``, ``edition_total``, ``condition``, ``condition_notes``, ``provenance``, ``certificate_of_authenticity``, ``exhibited``, ``exhibition_history``, ``price``, ``cost``, ``insurance_value``, ``currency``, ``location``, ``arrival_date``, ``status``, ``created_at``, ``width``, ``height``, ``depth``.

        Example:
        | ${result}= | Generate Artwork |
        """
        artist = artist or self.generate_artist()
        title = title or random.choice(self.TITLES)
        medium = medium or artist.get("primary_medium") or random.choice(self.MEDIUMS)
        if medium not in self.MEDIUMS:
            medium = random.choice(self.MEDIUMS)
        movement = movement or artist.get("movement") or random.choice(self.MOVEMENTS)
        width = round(random.uniform(20, 250), 1)
        height = round(random.uniform(20, 300), 1)
        artwork_price = round(float(price), 2) if price is not None else round(random.uniform(800, 180000), 2)
        year = random.randint(max(1950, int(artist.get("birth_year", 1960)) + 18), date.today().year)
        edition_total = random.choice([None, None, 1, 3, 5, 10, 25, 50, 100])
        return {
            "artwork_id": f"aw_{secrets.token_hex(4)}",
            "catalog_number": f"AG-{date.today().year}-{random.randint(1000, 9999)}",
            "title": title,
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("name"),
            "artist_nationality": artist.get("nationality"),
            "year": year,
            "medium": medium,
            "movement": movement,
            "series": random.choice(["Desert Series", "Urban Series", "Memory Series", "Nature Series", "Calligraphy Series", None]),
            "dimensions_cm": {"width": width, "height": height, "depth": round(random.uniform(1, 30), 1) if "Sculpture" in medium or "Installation" in medium else None},
            "framed": random.choice([True, False]),
            "signed": random.choice([True, True, False]),
            "edition_number": random.randint(1, edition_total) if edition_total and edition_total > 1 else (1 if edition_total == 1 else None),
            "edition_total": edition_total,
            "condition": random.choice(self.CONDITIONS),
            "condition_notes": random.choice(["", "", "Minor frame wear", "Small surface scratch", "Restored in 2022", "Excellent original condition"]),
            "provenance": random.choice(["Direct from artist", "Private collection Riyadh", "Previous gallery exhibition", "International collection", "Estate of the artist", "Auction purchase"]),
            "certificate_of_authenticity": random.choice([True, True, False]),
            "exhibited": random.choice([True, False]),
            "exhibition_history": [f"{random.choice(self.GALLERIES)} - {random.randint(2018, 2026)}" for _ in range(random.randint(0, 3))],
            "price": artwork_price,
            "cost": round(artwork_price * random.uniform(0.35, 0.65), 2),
            "insurance_value": round(artwork_price * random.uniform(0.9, 1.3), 2),
            "currency": "SAR",
            "location": random.choice(["Gallery Main Wall", "Gallery Storage", "Client Residence", "On Loan", "Artist Studio", "Vault"]),
            "arrival_date": (date.today() - timedelta(days=random.randint(1, 900))).isoformat(),
            "status": status or random.choice(self.STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Exhibition")
    def generate_exhibition(self, title=None, curator_name=None, gallery=None, city=None, artworks=None, days_ahead=None, duration_days=None, status=None):
        """Generates an art exhibition with dates, curator, artworks, visitors and budget.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``curator_name`` (default ``None``): Optional curator name override; a realistic value is chosen when omitted.
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``artworks`` (default ``None``): Optional artworks value; the default or a generated value is used when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``duration_days`` (default ``None``): Optional trip or billing duration in days.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``exhibition_id``, ``exhibition_code``, ``title``, ``theme``, ``gallery``, ``city``, ``address``, ``curator_name``, ``artists``, ``artists_count``, ``artworks``, ``artworks_count``, ``start_date``, ``end_date``, ``duration_days``, ``opening_reception_date``, ``opening_reception_time``, ``opening_hours``, ``closed_days``, ``ticket_required``, ``ticket_price``, ``expected_visitors``, ``visitors_registered``, ``budget``, ``sponsor``, ``catalog_available``, ``curator_talk``, ``workshops``, ``insurance_total``, ``currency``, ``status``, ``created_at``, ``artwork_id``, ``artist_name``, ``medium``, ``price``, ``insurance_value``.

        Example:
        | ${result}= | Generate Exhibition |
        """
        gallery = gallery or random.choice(self.GALLERIES)
        city = city or random.choice(self.CITIES)
        curator_name = curator_name or self._person()
        if artworks:
            artwork_list = list(artworks)
        else:
            artwork_list = [self.generate_artwork() for _ in range(random.randint(3, 8))]
        start = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([-30, 7, 14, 30, 60, 90]))
        duration = int(duration_days) if duration_days is not None else random.choice([14, 21, 30, 45, 60, 90])
        end = start + timedelta(days=duration)
        theme = random.choice(["Desert Identity", "Contemporary Calligraphy", "Women in Art", "Future Heritage", "Light & Shadow", "Roots & Horizons", "Sacred Geometry", "Urban Reflections"])
        return {
            "exhibition_id": f"exh_{secrets.token_hex(4)}",
            "exhibition_code": f"EX-{start.year}-{random.randint(1000, 9999)}",
            "title": title or f"{theme} - {random.choice(['Group Show', 'Solo Exhibition', 'Retrospective', 'New Works', 'Collection'])}",
            "theme": theme,
            "gallery": gallery,
            "city": city,
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {city}",
            "curator_name": curator_name,
            "artists": list(dict.fromkeys([aw.get("artist_name") for aw in artwork_list if aw.get("artist_name")])),
            "artists_count": len(set(aw.get("artist_name") for aw in artwork_list if aw.get("artist_name"))),
            "artworks": [{"artwork_id": aw.get("artwork_id"), "title": aw.get("title"), "artist_name": aw.get("artist_name"), "medium": aw.get("medium"), "price": aw.get("price"), "insurance_value": aw.get("insurance_value")} for aw in artwork_list],
            "artworks_count": len(artwork_list),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "duration_days": duration,
            "opening_reception_date": (start - timedelta(days=random.choice([0, 1]))).isoformat(),
            "opening_reception_time": random.choice(["18:00", "19:00", "20:00"]),
            "opening_hours": random.choice(["10:00-22:00", "11:00-21:00", "16:00-23:00", "10:00-20:00"]),
            "closed_days": random.sample(["Friday", "Sunday", "Monday"], k=random.randint(0, 1)),
            "ticket_required": random.choice([False, False, True]),
            "ticket_price": round(random.uniform(0, 120), 2),
            "expected_visitors": random.randint(100, 15000),
            "visitors_registered": random.randint(0, 5000),
            "budget": round(random.uniform(15000, 800000), 2),
            "sponsor": random.choice(["Ministry of Culture", "Saudi Arts Council", "Private Collector", "Corporate Sponsor", "None"]),
            "catalog_available": random.choice([True, True, False]),
            "curator_talk": random.choice([True, False]),
            "workshops": random.randint(0, 5),
            "insurance_total": round(sum(float(aw.get("insurance_value", aw.get("price", 0))) for aw in artwork_list), 2),
            "currency": "SAR",
            "status": status or random.choice(["planned", "planning", "installing", "open", "open", "open", "closed", "cancelled"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 120))),
        }

    @keyword("Generate Artwork Sale")
    def generate_artwork_sale(self, artwork=None, buyer_name=None, gallery=None, buyer_type=None, commission_percent=None, status=None):
        """Generates an artwork sale with buyer, price, gallery commission, artist payout and VAT.

        Arguments:
        - ``artwork`` (default ``None``): Optional artwork value; the default or a generated value is used when omitted.
        - ``buyer_name`` (default ``None``): Optional buyer name override; a realistic value is chosen when omitted.
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``buyer_type`` (default ``None``): Optional buyer type override; a realistic value is chosen when omitted.
        - ``commission_percent`` (default ``None``): Optional commission percent value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sale_id``, ``sale_number``, ``artwork_id``, ``catalog_number``, ``title``, ``artist_name``, ``gallery``, ``gallery_commission_percent``, ``buyer_name``, ``buyer_type``, ``buyer_phone``, ``sale_price``, ``commission_amount``, ``commission_vat``, ``artist_payout``, ``payment_terms``, ``payment_status``, ``certificate_issued``, ``invoice_number``, ``sale_date``, ``delivery_date``, ``delivery_method``, ``export_license_required``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Artwork Sale |
        """
        artwork = artwork or self.generate_artwork()
        gallery = gallery or random.choice(self.GALLERIES)
        buyer_type = buyer_type or random.choice(["Collector", "Corporate", "Museum", "Investor", "New Collector", "Interior Designer"])
        buyer_name = buyer_name or (random.choice(["Saudi Art Collection", "Al Noor Group", "Riyadh Museum", "Private Collector", "Gulf Hotel Group", "Desert Holding"]) if buyer_type == "Corporate" else self._person())
        sale_price = round(float(artwork.get("price", 10000)) * random.uniform(0.85, 1.15), 2)
        commission = float(commission_percent) if commission_percent is not None else random.choice([15, 20, 25, 30, 35, 40])
        commission_amount = round(sale_price * commission / 100.0, 2)
        artist_payout = round(sale_price - commission_amount, 2)
        vat = round(commission_amount * 0.15, 2)
        sold = date.today() - timedelta(days=random.randint(0, 90))
        return {
            "sale_id": f"asl_{secrets.token_hex(4)}",
            "sale_number": f"AS-{sold.year}-{random.randint(10000, 99999)}",
            "artwork_id": artwork.get("artwork_id"),
            "catalog_number": artwork.get("catalog_number"),
            "title": artwork.get("title"),
            "artist_name": artwork.get("artist_name"),
            "gallery": gallery,
            "gallery_commission_percent": commission,
            "buyer_name": buyer_name,
            "buyer_type": buyer_type,
            "buyer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "sale_price": sale_price,
            "commission_amount": commission_amount,
            "commission_vat": vat,
            "artist_payout": artist_payout,
            "payment_terms": random.choice(["Full payment on sale", "50% deposit, 50% on delivery", "Net 30", "Installments"]),
            "payment_status": random.choice(["paid", "paid", "partial", "pending"]),
            "certificate_issued": random.choice([True, True, False]),
            "invoice_number": f"AI-{sold.year}-{random.randint(100000, 999999)}",
            "sale_date": sold.isoformat(),
            "delivery_date": (sold + timedelta(days=random.choice([1, 3, 7, 14, 30]))).isoformat(),
            "delivery_method": random.choice(["Gallery pickup", "Art courier", "Insured shipping", "Buyer arranges transport"]),
            "export_license_required": random.choice([True, False]),
            "currency": "SAR",
            "status": status or random.choice(["reserved", "completed", "completed", "delivered", "cancelled", "refunded"]),
            "notes": random.choice(["", "Buyer requested framing", "Collector negotiated 5% discount", "Include certificate", "Loan-back agreed"]),
        }

    @keyword("Generate Art Valuation")
    def generate_art_valuation(self, artwork=None, appraiser_name=None, purpose=None, status=None):
        """Generates an artwork valuation with market/insurance values and auction estimate.

        Arguments:
        - ``artwork`` (default ``None``): Optional artwork value; the default or a generated value is used when omitted.
        - ``appraiser_name`` (default ``None``): Optional appraiser name override; a realistic value is chosen when omitted.
        - ``purpose`` (default ``None``): Optional purpose value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``valuation_id``, ``valuation_number``, ``artwork_id``, ``catalog_number``, ``title``, ``artist_name``, ``purpose``, ``valuation_date``, ``appraiser_name``, ``appraiser_credentials``, ``method``, ``market_value``, ``insurance_value``, ``forced_sale_value``, ``auction_estimate_low``, ``auction_estimate_high``, ``comparable_sales_count``, ``condition_considered``, ``provenance_verified``, ``certificate_verified``, ``currency``, ``valid_until``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Art Valuation |
        """
        artwork = artwork or self.generate_artwork()
        purpose = purpose or random.choice(["Insurance", "Sale", "Estate", "Tax", "Loan Collateral", "Donation"])
        appraiser_name = appraiser_name or self._person()
        market = round(float(artwork.get("price", 10000)) * random.uniform(0.9, 1.3), 2)
        low = round(market * random.uniform(0.6, 0.8), 2)
        high = round(low * random.uniform(1.3, 1.7), 2)
        today = date.today()
        return {
            "valuation_id": f"avl_{secrets.token_hex(4)}",
            "valuation_number": f"VAL-{today.year}-{random.randint(10000, 99999)}",
            "artwork_id": artwork.get("artwork_id"),
            "catalog_number": artwork.get("catalog_number"),
            "title": artwork.get("title"),
            "artist_name": artwork.get("artist_name"),
            "purpose": purpose,
            "valuation_date": today.isoformat(),
            "appraiser_name": appraiser_name,
            "appraiser_credentials": random.choice(["ASA Accredited", "RICS Member", "Fine Art Appraiser", "Gallery Specialist", "Auction House Expert"]),
            "method": random.choice(["Comparative Sales", "Income Approach", "Cost Approach", "Market Analysis"]),
            "market_value": market,
            "insurance_value": round(market * random.uniform(1.05, 1.35), 2),
            "forced_sale_value": round(market * 0.55, 2),
            "auction_estimate_low": low,
            "auction_estimate_high": high,
            "comparable_sales_count": random.randint(2, 15),
            "condition_considered": random.choice(["Excellent", "Very Good", "Good", "Fair"]),
            "provenance_verified": random.choice([True, True, False]),
            "certificate_verified": bool(artwork.get("certificate_of_authenticity", True)) and random.choice([True, False]),
            "currency": "SAR",
            "valid_until": (today + timedelta(days=365)).isoformat(),
            "status": status or random.choice(["draft", "completed", "completed", "reviewed", "expired"]),
            "notes": random.choice(["", "Strong comparable sales", "Artist demand rising", "Frame condition noted", "Authentication recommended"]),
        }

    @keyword("Generate Art Loan")
    def generate_art_loan(self, artwork=None, exhibition=None, borrower=None, days_ahead=None, duration_days=None, status=None):
        """Generates an artwork loan agreement with dates, insurance, transport and condition.

        Arguments:
        - ``artwork`` (default ``None``): Optional artwork value; the default or a generated value is used when omitted.
        - ``exhibition`` (default ``None``): Optional exhibition value; the default or a generated value is used when omitted.
        - ``borrower`` (default ``None``): Optional borrower value; the default or a generated value is used when omitted.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``duration_days`` (default ``None``): Optional trip or billing duration in days.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``loan_id``, ``loan_number``, ``agreement_date``, ``artwork_id``, ``catalog_number``, ``title``, ``artist_name``, ``lender``, ``borrower``, ``exhibition_id``, ``exhibition_title``, ``start_date``, ``end_date``, ``duration_days``, ``insurance_value``, ``borrower_insurance``, ``transport_method``, ``transport_cost``, ``courier_name``, ``condition_report_before``, ``condition_report_after``, ``packing_crate``, ``climate_control_required``, ``security_required``, ``publicity_credit``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Art Loan |
        """
        artwork = artwork or self.generate_artwork()
        exhibition = exhibition or self.generate_exhibition(artworks=[artwork])
        borrower = borrower or (exhibition or {}).get("gallery") or random.choice(self.GALLERIES)
        start = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([1, 7, 14, 30, 60]))
        duration = int(duration_days) if duration_days is not None else random.choice([14, 30, 45, 60, 90])
        end = start + timedelta(days=duration)
        return {
            "loan_id": f"alo_{secrets.token_hex(4)}",
            "loan_number": f"LOAN-{start.year}-{random.randint(1000, 9999)}",
            "agreement_date": (date.today() - timedelta(days=random.randint(0, 20))).isoformat(),
            "artwork_id": artwork.get("artwork_id"),
            "catalog_number": artwork.get("catalog_number"),
            "title": artwork.get("title"),
            "artist_name": artwork.get("artist_name"),
            "lender": random.choice(["Private Collector", "Gallery", "Artist Estate", "Museum", "Corporate Collection"]),
            "borrower": borrower,
            "exhibition_id": (exhibition or {}).get("exhibition_id"),
            "exhibition_title": (exhibition or {}).get("title"),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "duration_days": duration,
            "insurance_value": float(artwork.get("insurance_value", artwork.get("price", 10000))),
            "borrower_insurance": random.choice([True, True, False]),
            "transport_method": random.choice(["Art courier", "Fine art truck", "Insured air freight", "Hand carry", "Gallery van"]),
            "transport_cost": round(random.uniform(500, 25000), 2),
            "courier_name": self._person(),
            "condition_report_before": random.choice(["attached", "attached", "pending"]),
            "condition_report_after": random.choice([None, "attached", "pending"]),
            "packing_crate": random.choice(["Climate crate", "Travel frame", "Soft wrap", "Custom crate"]),
            "climate_control_required": random.choice([True, True, False]),
            "security_required": random.choice([True, True, False]),
            "publicity_credit": random.choice(["Credit lender on label", "Anonymous", "Credit lender in catalog"]),
            "currency": "SAR",
            "status": status or random.choice(["draft", "submitted", "approved", "in_transit", "on_loan", "returned", "overdue", "cancelled"]),
            "notes": random.choice(["", "Installation must be supervised", "No photography", "Return via same courier", "Check condition before return"]),
        }

    @keyword("Generate Artwork Condition Report")
    def generate_artwork_condition_report(self, artwork=None, inspector_name=None, condition_grade=None, status=None):
        """Generates a condition report with grade, issues, photos, recommendations and signature.

        Arguments:
        - ``artwork`` (default ``None``): Optional artwork value; the default or a generated value is used when omitted.
        - ``inspector_name`` (default ``None``): Optional inspector name override.
        - ``condition_grade`` (default ``None``): Optional condition grade value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_number``, ``artwork_id``, ``catalog_number``, ``title``, ``artist_name``, ``condition_grade``, ``examined_date``, ``inspector_name``, ``inspector_role``, ``location``, ``lighting``, ``issues``, ``issues_count``, ``frame_condition``, ``surface_condition``, ``previous_treatments``, ``photos_count``, ``requires_treatment``, ``recommendations``, ``handling_instructions``, ``approved_by``, ``next_inspection_date``, ``status``.

        Example:
        | ${result}= | Generate Artwork Condition Report |
        """
        artwork = artwork or self.generate_artwork()
        grade = condition_grade or random.choice(self.CONDITIONS)
        if grade not in self.CONDITIONS:
            grade = "Very Good"
        issues = random.sample(["Minor surface dust", "Small scratch lower right", "Frame corner wear", "Slight canvas sag", "Varnish yellowing", "No visible issues", "Previous repair visible"], k=random.randint(1, 3))
        examined = date.today() - timedelta(days=random.randint(0, 60))
        return {
            "report_id": f"acr_{secrets.token_hex(4)}",
            "report_number": f"CR-{examined.year}-{random.randint(10000, 99999)}",
            "artwork_id": artwork.get("artwork_id"),
            "catalog_number": artwork.get("catalog_number"),
            "title": artwork.get("title"),
            "artist_name": artwork.get("artist_name"),
            "condition_grade": grade,
            "examined_date": examined.isoformat(),
            "inspector_name": inspector_name or self._person(),
            "inspector_role": random.choice(["Conservator", "Gallery Registrar", "Appraiser", "Exhibition Technician"]),
            "location": random.choice(["Gallery Main Wall", "Storage", "On Loan", "Artist Studio", "Transit"]),
            "lighting": random.choice(["Daylight", "Gallery lighting", "Raking light", "UV inspection", "Studio light"]),
            "issues": issues,
            "issues_count": len(issues),
            "frame_condition": random.choice(["Excellent", "Good", "Minor wear", "Damaged", "Not framed"]),
            "surface_condition": random.choice(["Excellent", "Very Good", "Good", "Fair", "Requires treatment"]),
            "previous_treatments": random.choice(["None", "Cleaned 2022", "Varnish refreshed 2021", "Frame replaced 2023", "Minor tear repaired"]),
            "photos_count": random.randint(2, 20),
            "requires_treatment": "Needs Restoration" in grade or random.choice([False, False, True]),
            "recommendations": random.sample(["Maintain climate 20-22C / 50% RH", "Avoid direct sunlight", "Handle with gloves", "Reframe recommended", "No treatment required", "Monitor annually"], k=random.randint(2, 4)),
            "handling_instructions": random.choice(["Do not touch painted surface", "Carry by frame only", "Keep upright", "Use gloves and support base"]),
            "approved_by": self._person(),
            "next_inspection_date": (examined + timedelta(days=random.choice([180, 365, 730]))).isoformat(),
            "status": status or random.choice(["draft", "completed", "completed", "approved", "signed", "archived"]),
        }
