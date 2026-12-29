import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ArtGalleryDataGenerator:
    """
    Robot Framework library for art-gallery test data: galleries, curators,
    artists, artworks, exhibitions, artwork sales, valuations, memberships,
    exhibition ticket orders and invoices.

    Generators are dynamic, derive commissions and artist shares, ticket
    revenue, valuation fees, membership totals and invoice totals from linked
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${gallery}= | Generate Art Gallery | city=Riyadh |
    | ${artwork}= | Generate Gallery Artwork | art_style=Abstract |
    | ${sale}= | Generate Gallery Artwork Sale | price=12000 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ART_STYLES = ["Contemporary", "Impressionist", "Abstract", "Calligraphy", "Photography", "Sculpture", "Digital Art", "Realism", "Surrealism", "Modern", "Minimalism", "Expressionism"]
    ARTWORK_TYPES = ["Painting", "Sculpture", "Print", "Photography", "Ceramic", "Textile", "Digital", "Mixed Media", "Calligraphy", "Installation"]
    MEMBERSHIP_TIERS = {"Friend": 600.0, "Patron": 2400.0, "Collector": 6500.0, "Benefactor": 18000.0}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    GALLERY_NAMES = ["Al Noor Gallery", "White Cube Riyadh", "Desert Art Space", "Modern Frame", "Gallery 21", "Horizon Art", "Mosaic Gallery", "Crescent Gallery"]

    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self, dt): return dt.isoformat().replace("+00:00", "Z")
    @staticmethod
    def _person(): return f"{random.choice(ArtGalleryDataGenerator.FIRST_NAMES)} {random.choice(ArtGalleryDataGenerator.LAST_NAMES)}"
    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self, days_from_now):
        return self._now().date() + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Art Gallery Art Styles")
    def get_art_gallery_art_styles(self):
        """Returns supported art styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Art Gallery Art Styles |
        """
        return list(self.ART_STYLES)

    @keyword("Get Art Gallery Artwork Types")
    def get_art_gallery_artwork_types(self):
        """Returns supported artwork types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Art Gallery Artwork Types |
        """
        return list(self.ARTWORK_TYPES)

    @keyword("Generate Art Gallery")
    def generate_art_gallery(self, name=None, city=None, status=None, overrides=None):
        """Generates an art gallery with rooms, artists, collections, services, tiers and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``gallery_id``, ``gallery_code``, ``name``, ``owner_name``, ``chief_curator``, ``gallery_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``rooms_count``, ``exhibition_space_sqm``, ``collection_size``, ``art_styles``, ``artwork_types``, ``artists_count``, ``curators_count``, ``members_count``, ``membership_tiers``, ``exhibitions_per_year``, ``art_fairs_per_year``, ``gallery_shop``, ``cafe``, ``art_advisory``, ``art_valuation``, ``art_rental``, ``education_programs``, ``storage_available``, ``climate_controlled``, ``wheelchair_accessible``, ``commission_percent``, ``valuation_fee``, ``ticket_price``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Art Gallery |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.GALLERY_NAMES)} {city}"
        record = {
            "gallery_id": f"art_{secrets.token_hex(4)}", "gallery_code": f"ART-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name, "owner_name": self._person(), "chief_curator": self._person(), "gallery_manager": self._person(),
            "city": city, "district": random.choice(self.DISTRICTS), "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}", "email": f"info_{secrets.token_hex(3)}@gallery.example.sa",
            "website": f"https://www.gallery_{secrets.token_hex(2)}.example.sa",
            "rooms_count": random.randint(2, 14), "exhibition_space_sqm": random.randint(100, 2500), "collection_size": random.randint(20, 800),
            "art_styles": random.sample(self.ART_STYLES, k=random.randint(5, 9)), "artwork_types": random.sample(self.ARTWORK_TYPES, k=random.randint(4, 8)),
            "artists_count": random.randint(5, 120), "curators_count": random.randint(1, 12), "members_count": random.randint(50, 1500),
            "membership_tiers": list(self.MEMBERSHIP_TIERS.keys()), "exhibitions_per_year": random.randint(3, 18),
            "art_fairs_per_year": random.randint(0, 8), "gallery_shop": random.choice([True, True, False]), "cafe": random.choice([True, True, False]),
            "art_advisory": random.choice([True, True, False]), "art_valuation": random.choice([True, True, False]),
            "art_rental": random.choice([True, False]), "education_programs": random.choice([True, True, False]),
            "storage_available": random.choice([True, True, False]), "climate_controlled": True, "wheelchair_accessible": random.choice([True, True, False]),
            "commission_percent": random.choice([30, 35, 40, 45, 50]), "valuation_fee": round(random.uniform(300, 1200), 2),
            "ticket_price": round(random.uniform(0, 80), 2), "opening_hours": random.choice(["10:00-21:00", "11:00-22:00", "09:00-20:00", "Sun-Thu 10:00-20:00"]),
            "staff_count": random.randint(5, 60), "rating": round(random.uniform(4.0, 4.9), 1), "reviews_count": random.randint(10, 1200),
            "currency": "SAR", "status": status or random.choice(["open", "open", "open", "exhibition_day", "installation", "maintenance", "closed"]),
            "notes": random.choice(["", "Contemporary collection", "Art advisory service", "Private viewings", "Gallery shop on site"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Gallery Curator")
    def generate_gallery_curator(self, gallery=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a gallery curator with specialty, certifications, experience, languages and status.

        Arguments:
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``curator_id``, ``curator_code``, ``gallery_id``, ``gallery_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``exhibitions_curated``, ``languages``, ``collection_specialty``, ``publications_count``, ``rating``, ``gallery``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Gallery Curator |
        """
        gallery = gallery or self.generate_art_gallery()
        name = name or self._person()
        record = {
            "curator_id": f"artcur_{secrets.token_hex(4)}", "curator_code": f"CUR-{random.randint(10000, 99999)}",
            "gallery_id": gallery.get("gallery_id"), "gallery_name": gallery.get("name"), "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@curator.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Contemporary Art", "Middle Eastern Art", "Saudi Artists", "Calligraphy", "Sculpture", "Digital Art", "Photography", "Modern Art", "Collection Management"]),
            "certifications": random.sample(["Curatorial Studies", "Art History MA", "Museum Management", "Art Appraisal", "Conservation", "First Aid"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 25), "exhibitions_curated": random.randint(5, 300),
            "languages": random.sample(["Arabic", "English", "French", "Italian", "Mandarin"], k=random.randint(1, 3)),
            "collection_specialty": random.choice(gallery.get("art_styles", self.ART_STYLES)),
            "publications_count": random.randint(0, 30), "rating": round(random.uniform(4.1, 5.0), 1),
            "gallery": gallery, "currency": gallery.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "curating", "on_leave", "researching", "inactive"]),
            "notes": random.choice(["", "Contemporary specialist", "Saudi artists focus", "Bilingual", "Collection advisor"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Gallery Artist")
    def generate_gallery_artist(self, gallery=None, name=None, art_style=None, status=None, overrides=None):
        """Generates an artist with style, medium, representation, signature works, experience and status.

        Arguments:
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``art_style`` (default ``None``): Optional art style value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``artist_id``, ``artist_code``, ``gallery_id``, ``represented_by``, ``name``, ``email``, ``phone``, ``art_style``, ``primary_medium``, ``nationality``, ``birth_year``, ``career_years``, ``artworks_count``, ``exhibitions_count``, ``awards_count``, ``represented``, ``studio_city``, ``statement_available``, ``website``, ``gallery``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Gallery Artist |
        """
        gallery = gallery or self.generate_art_gallery()
        name = name or self._person()
        record = {
            "artist_id": f"artst_{secrets.token_hex(4)}", "artist_code": f"ART-{random.randint(10000, 99999)}",
            "gallery_id": gallery.get("gallery_id"), "represented_by": gallery.get("name"), "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@artist.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "art_style": art_style or random.choice(gallery.get("art_styles", self.ART_STYLES)),
            "primary_medium": random.choice(gallery.get("artwork_types", self.ARTWORK_TYPES)),
            "nationality": random.choice(["Saudi", "Saudi", "Saudi", "Egyptian", "Lebanese", "Jordanian", "Emirati", "French", "British"]),
            "birth_year": random.randint(1945, 2001), "career_years": random.randint(1, 45),
            "artworks_count": random.randint(5, 600), "exhibitions_count": random.randint(0, 120), "awards_count": random.randint(0, 15),
            "represented": random.choice([True, True, False]), "studio_city": random.choice(self.CITIES),
            "statement_available": random.choice([True, True, True]), "website": f"https://www.artist_{secrets.token_hex(2)}.example.sa",
            "gallery": gallery, "currency": gallery.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "exhibiting", "creating", "inactive"]),
            "notes": random.choice(["", "Emerging talent", "Award-winning", "Saudi artist", "Large-scale works"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Gallery Artwork")
    def generate_gallery_artwork(self, gallery=None, artist=None, title=None, art_style=None, artwork_type=None, price=None, status=None, overrides=None):
        """Generates an artwork with style, type, dimensions, edition, price, commission and artist share.

        Arguments:
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``title`` (default ``None``): Optional title override.
        - ``art_style`` (default ``None``): Optional art style value; the default or a generated value is used when omitted.
        - ``artwork_type`` (default ``None``): Optional artwork type override; a realistic value is chosen when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``artwork_id``, ``artwork_code``, ``gallery_id``, ``gallery_name``, ``artist_id``, ``artist_name``, ``title``, ``art_style``, ``artwork_type``, ``year_created``, ``medium``, ``width_cm``, ``height_cm``, ``depth_cm``, ``signed``, ``edition_size``, ``is_unique``, ``framed``, ``price``, ``insurance_value``, ``commission_percent``, ``gallery_commission_amount``, ``artist_share``, ``provenance``, ``certificate_of_authenticity``, ``condition_report``, ``storage_location``, ``gallery``, ``artist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Gallery Artwork |
        """
        gallery = gallery or self.generate_art_gallery()
        artist = artist or self.generate_gallery_artist(gallery=gallery)
        art_style = art_style or artist.get("art_style") or random.choice(gallery.get("art_styles", self.ART_STYLES))
        artwork_type = artwork_type or random.choice(gallery.get("artwork_types", self.ARTWORK_TYPES))
        title = title or f"{random.choice(['Silent', 'Golden', 'Desert', 'Modern', 'Inner', 'Echo', 'Blue', 'Crimson'])} {random.choice(['Horizon', 'Dream', 'Light', 'Voices', 'Journey', 'Garden', 'Memory', 'Form'])}"
        value = float(price) if price is not None else round(random.uniform(1500, 85000), 2)
        commission_pct = int(gallery.get("commission_percent", 40) or 40)
        commission = round(value * commission_pct / 100.0, 2)
        record = {
            "artwork_id": f"artw_{secrets.token_hex(4)}", "artwork_code": f"AW-{random.randint(10000, 99999)}",
            "gallery_id": gallery.get("gallery_id"), "gallery_name": gallery.get("name"), "artist_id": artist.get("artist_id"), "artist_name": artist.get("name"),
            "title": title, "art_style": art_style, "artwork_type": artwork_type,
            "year_created": random.randint(1990, self._now().year), "medium": random.choice(["Acrylic on canvas", "Oil on canvas", "Mixed media", "Bronze", "Wood", "Ceramic", "Archival print", "Digital", "Ink on paper", "Textile"]),
            "width_cm": round(random.uniform(20, 300), 1), "height_cm": round(random.uniform(20, 300), 1), "depth_cm": round(random.uniform(0, 80), 1),
            "signed": random.choice([True, True, True]), "edition_size": random.choice([1, 1, 1, 5, 10, 25, 50, 100]),
            "is_unique": random.choice([True, True, False]), "framed": random.choice([True, False]),
            "price": value, "insurance_value": round(value * random.uniform(1.0, 1.4), 2), "commission_percent": commission_pct,
            "gallery_commission_amount": commission, "artist_share": round(value - commission, 2),
            "provenance": random.choice(["Direct from artist", "Private collection", "Gallery inventory", "Estate", "Acquired at fair"]),
            "certificate_of_authenticity": random.choice([True, True, False]), "condition_report": random.choice([True, True, False]),
            "storage_location": random.choice(["Main Vault", "Room 1", "Room 2", "Storage A", "Artist Studio", "On Display"]),
            "gallery": gallery, "artist": artist, "currency": gallery.get("currency", "SAR"),
            "status": status or random.choice(["available", "available", "available", "reserved", "on_loan", "sold", "sold", "returned"]),
            "notes": random.choice(["", "Featured work", "Museum quality", "New acquisition", "Collector interest"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Gallery Exhibition")
    def generate_gallery_exhibition(self, gallery=None, curator=None, title=None, start_date=None, days=None, artworks_count=None, status=None, overrides=None):
        """Generates an exhibition with dates, artwork count, ticket price, visitor forecast and expected revenue.

        Arguments:
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``curator`` (default ``None``): Optional curator value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``artworks_count`` (default ``None``): Optional number of artworks items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``exhibition_id``, ``exhibition_code``, ``gallery_id``, ``gallery_name``, ``curator_id``, ``curator_name``, ``title``, ``theme``, ``start_date``, ``end_date``, ``days``, ``artworks_count``, ``artists_count``, ``rooms_used``, ``ticket_price``, ``expected_visitors``, ``expected_ticket_revenue``, ``opening_reception``, ``guided_tours``, ``catalogue_published``, ``catalogue_price``, ``works_for_sale``, ``loan_works``, ``sponsor_name``, ``budget``, ``curator``, ``gallery``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Gallery Exhibition |
        """
        gallery = gallery or self.generate_art_gallery()
        curator = curator or self.generate_gallery_curator(gallery=gallery)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None)
        duration = int(days) if days is not None else random.choice([14, 21, 30, 45, 60, 90])
        count = int(artworks_count) if artworks_count is not None else random.randint(10, 120)
        ticket = float(gallery.get("ticket_price", 50.0))
        visitors = random.randint(200, 8000)
        record = {
            "exhibition_id": f"artex_{secrets.token_hex(4)}", "exhibition_code": f"EXH-{day.strftime('%Y%m%d')}-{random.randint(10, 99)}",
            "gallery_id": gallery.get("gallery_id"), "gallery_name": gallery.get("name"), "curator_id": curator.get("curator_id"), "curator_name": curator.get("name"),
            "title": title or f"{random.choice(['Visions of', 'Echoes of', 'Faces of', 'Colors of', 'Stories of'])} {random.choice(['Desert', 'Light', 'Tomorrow', 'Home', 'Silence', 'Motion'])}",
            "theme": random.choice(["Identity", "Nature", "Heritage", "Future", "Urban Life", "Spirituality", "Women", "Youth"]),
            "start_date": day.isoformat(), "end_date": (day + timedelta(days=duration - 1)).isoformat(), "days": duration,
            "artworks_count": count, "artists_count": random.randint(1, 30), "rooms_used": random.randint(1, max(2, int(gallery.get("rooms_count", 2) or 2))),
            "ticket_price": ticket, "expected_visitors": visitors, "expected_ticket_revenue": round(ticket * visitors, 2),
            "opening_reception": random.choice([True, True, False]), "guided_tours": random.choice([True, True, False]),
            "catalogue_published": random.choice([True, True, False]), "catalogue_price": round(random.uniform(40, 240), 2),
            "works_for_sale": random.choice([True, True, False]), "loan_works": random.choice([True, False]), "sponsor_name": random.choice([None, "Al Noor Bank", "Gulf Arts", "City Mall", "Saudi Culture Fund"]),
            "budget": round(random.uniform(10000, 250000), 2), "curator": curator, "gallery": gallery, "currency": gallery.get("currency", "SAR"),
            "status": status or random.choice(["planned", "installing", "open", "open", "closed", "closed", "cancelled"]),
            "notes": random.choice(["", "Opening night event", "Guided tours weekly", "Catalogue available", "Sponsor supported"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Gallery Artwork Sale")
    def generate_gallery_artwork_sale(self, gallery=None, artwork=None, buyer_name=None, sale_date=None, discount_percent=None, status=None, overrides=None):
        """Generates an artwork sale with discount, VAT, total, gallery revenue and artist share.

        Arguments:
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``artwork`` (default ``None``): Optional artwork value; the default or a generated value is used when omitted.
        - ``buyer_name`` (default ``None``): Optional buyer name override; a realistic value is chosen when omitted.
        - ``sale_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``sale_id``, ``sale_number``, ``gallery_id``, ``artwork_id``, ``artwork_title``, ``artist_id``, ``artist_name``, ``buyer_name``, ``buyer_email``, ``date``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``net_price``, ``commission_percent``, ``gallery_revenue``, ``artist_share``, ``vat_percent``, ``vat_amount``, ``total``, ``payment_method``, ``paid``, ``buyer_type``, ``certificate_issued``, ``delivery_method``, ``insurance_in_transit``, ``invoice_required``, ``gallery``, ``artwork``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Gallery Artwork Sale |
        """
        gallery = gallery or self.generate_art_gallery()
        artwork = artwork or self.generate_gallery_artwork(gallery=gallery)
        buyer_name = buyer_name or self._person()
        day = date.fromisoformat(str(sale_date)) if sale_date else self._date_from_days(0)
        subtotal = float(artwork.get("price", 5000.0))
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 0, 5, 10])
        discount = round(subtotal * discount_pct / 100.0, 2)
        net_price = round(subtotal - discount, 2)
        commission_pct = int(artwork.get("commission_percent", gallery.get("commission_percent", 40)) or 40)
        gallery_revenue = round(net_price * commission_pct / 100.0, 2)
        artist_share = round(net_price - gallery_revenue, 2)
        vat = round(net_price * 0.15, 2)
        record = {
            "sale_id": f"arts_{secrets.token_hex(4)}", "sale_number": f"SALE-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "gallery_id": gallery.get("gallery_id"), "artwork_id": artwork.get("artwork_id"), "artwork_title": artwork.get("title"),
            "artist_id": artwork.get("artist_id"), "artist_name": artwork.get("artist_name"), "buyer_name": buyer_name,
            "buyer_email": f"{buyer_name.lower().replace(' ', '.')}_{random.randint(10, 99)}@collector.example.sa",
            "date": day.isoformat(), "subtotal": subtotal, "discount_percent": discount_pct, "discount_amount": discount,
            "net_price": net_price, "commission_percent": commission_pct, "gallery_revenue": gallery_revenue, "artist_share": artist_share,
            "vat_percent": 15.0, "vat_amount": vat, "total": round(net_price + vat, 2),
            "payment_method": random.choice(["Bank Transfer", "Card", "Cheque", "Bank Transfer"]), "paid": random.choice([True, True, False]),
            "buyer_type": random.choice(["Private Collector", "Private Collector", "Corporate", "Museum", "Interior Designer"]),
            "certificate_issued": random.choice([True, True, False]), "delivery_method": random.choice(["Collector pickup", "Gallery delivery", "Art shipping", "Storage"]),
            "insurance_in_transit": random.choice([True, True, False]), "invoice_required": random.choice([True, True, False]),
            "gallery": gallery, "artwork": artwork, "currency": gallery.get("currency", "SAR"),
            "status": status or random.choice(["reserved", "reserved", "paid", "paid", "delivered", "delivered", "cancelled"]),
            "notes": random.choice(["", "Collector requested provenance", "Framing included", "Shipping arranged", "Certificate issued"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Gallery Artwork Valuation")
    def generate_gallery_artwork_valuation(self, gallery=None, artwork=None, appraiser=None, valuation_date=None, market_value=None, status=None, overrides=None):
        """Generates an artwork valuation with market value, replacement value, fee, VAT and total.

        Arguments:
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``artwork`` (default ``None``): Optional artwork value; the default or a generated value is used when omitted.
        - ``appraiser`` (default ``None``): Optional appraiser value; the default or a generated value is used when omitted.
        - ``valuation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``market_value`` (default ``None``): Optional market value override; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``valuation_id``, ``valuation_code``, ``gallery_id``, ``artwork_id``, ``artwork_title``, ``artist_name``, ``appraiser_name``, ``date``, ``purpose``, ``market_value``, ``replacement_value``, ``liquidation_value``, ``condition``, ``provenance_verified``, ``authenticity_verified``, ``comparable_sales_count``, ``market_demand``, ``valuation_valid_until``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``report_sent``, ``gallery``, ``artwork``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Gallery Artwork Valuation |
        """
        gallery = gallery or self.generate_art_gallery()
        artwork = artwork or self.generate_gallery_artwork(gallery=gallery)
        appraiser = appraiser or self._person()
        day = date.fromisoformat(str(valuation_date)) if valuation_date else self._date_from_days(0)
        market = float(market_value) if market_value is not None else round(float(artwork.get("price", 5000.0)) * random.uniform(0.85, 1.35), 2)
        fee = float(gallery.get("valuation_fee", 600.0))
        vat = round(fee * 0.15, 2)
        record = {
            "valuation_id": f"artv_{secrets.token_hex(4)}", "valuation_code": f"VAL-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "gallery_id": gallery.get("gallery_id"), "artwork_id": artwork.get("artwork_id"), "artwork_title": artwork.get("title"),
            "artist_name": artwork.get("artist_name"), "appraiser_name": appraiser, "date": day.isoformat(),
            "purpose": random.choice(["Insurance", "Sale Preparation", "Estate", "Collection Review", "Loan Collateral", "Donation"]),
            "market_value": market, "replacement_value": round(market * random.uniform(1.1, 1.5), 2),
            "liquidation_value": round(market * random.uniform(0.5, 0.8), 2),
            "condition": random.choice(["Excellent", "Excellent", "Good", "Fair"]), "provenance_verified": random.choice([True, True, False]),
            "authenticity_verified": random.choice([True, True, False]), "comparable_sales_count": random.randint(2, 15),
            "market_demand": random.choice(["Low", "Medium", "High", "Very High"]), "valuation_valid_until": (day + timedelta(days=365)).isoformat(),
            "fee": fee, "vat_percent": 15.0, "vat_amount": vat, "total": round(fee + vat, 2),
            "report_sent": random.choice([True, True, False]), "gallery": gallery, "artwork": artwork,
            "currency": gallery.get("currency", "SAR"), "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "delivered"]),
            "notes": random.choice(["", "Report issued", "Provenance verified", "Insurance valuation", "Collector requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Gallery Membership")
    def generate_gallery_membership(self, gallery=None, member_name=None, tier=None, months=None, start_date=None, status=None, overrides=None):
        """Generates a gallery membership with tier, fees, benefits, discount, VAT, total and validity.

        Arguments:
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``gallery_id``, ``gallery_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``free_visits_monthly``, ``private_viewings_monthly``, ``guest_passes``, ``artwork_discount_percent``, ``catalogue_discount_percent``, ``gallery``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Gallery Membership |
        """
        gallery = gallery or self.generate_art_gallery()
        member_name = member_name or self._person()
        tier = tier if tier in self.MEMBERSHIP_TIERS else random.choice(list(self.MEMBERSHIP_TIERS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        annual = self.MEMBERSHIP_TIERS[tier]
        monthly = round(annual / 12.0, 2)
        subtotal = round(monthly * duration, 2)
        discount_pct = 15 if duration >= 12 else (5 if duration >= 6 else 0)
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "membership_id": f"artm_{secrets.token_hex(4)}", "membership_number": f"ARTM-{random.randint(100000, 999999)}",
            "gallery_id": gallery.get("gallery_id"), "gallery_name": gallery.get("name"), "member_name": member_name, "tier": tier,
            "start_date": day.isoformat(), "end_date": (day + timedelta(days=duration * 30)).isoformat(), "months": duration,
            "monthly_fee": monthly, "subtotal": subtotal, "discount_percent": discount_pct, "discount_amount": discount,
            "vat_amount": vat, "total": round(subtotal - discount + vat, 2),
            "free_visits_monthly": {"Friend": 2, "Patron": 4, "Collector": 8, "Benefactor": 12}.get(tier, 2),
            "private_viewings_monthly": {"Friend": 0, "Patron": 1, "Collector": 2, "Benefactor": 4}.get(tier, 0),
            "guest_passes": {"Friend": 2, "Patron": 4, "Collector": 8, "Benefactor": 12}.get(tier, 2),
            "artwork_discount_percent": {"Friend": 0, "Patron": 5, "Collector": 10, "Benefactor": 15}.get(tier, 0),
            "catalogue_discount_percent": {"Friend": 5, "Patron": 10, "Collector": 15, "Benefactor": 20}.get(tier, 5),
            "gallery": gallery, "currency": gallery.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "pending", "expiring", "expired", "cancelled"]),
            "notes": random.choice(["", "Private viewing access", "Artwork discount", "Renewal reminder set", "Collector circle"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Gallery Exhibition Ticket Order")
    def generate_gallery_exhibition_ticket_order(self, gallery=None, exhibition=None, visitor_name=None, tickets=None, visit_date=None, status=None, overrides=None):
        """Generates an exhibition ticket order with ticket count, discount, VAT and total.

        Arguments:
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``exhibition`` (default ``None``): Optional exhibition value; the default or a generated value is used when omitted.
        - ``visitor_name`` (default ``None``): Optional visitor name override.
        - ``tickets`` (default ``None``): Optional tickets value; the default or a generated value is used when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_order_id``, ``order_number``, ``gallery_id``, ``exhibition_id``, ``exhibition_title``, ``visitor_name``, ``visitor_email``, ``visit_date``, ``visit_time``, ``tickets``, ``ticket_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``ticket_type``, ``guided_tour_language``, ``catalogue_added``, ``payment_method``, ``paid``, ``qr_sent``, ``gallery``, ``exhibition``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Gallery Exhibition Ticket Order |
        """
        gallery = gallery or self.generate_art_gallery()
        exhibition = exhibition or self.generate_gallery_exhibition(gallery=gallery)
        visitor_name = visitor_name or self._person()
        day = date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0)
        qty = int(tickets) if tickets is not None else random.randint(1, 8)
        unit = float(exhibition.get("ticket_price", 50.0))
        subtotal = round(unit * qty, 2)
        discount_pct = 10 if qty >= 5 else 0
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "ticket_order_id": f"artt_{secrets.token_hex(4)}", "order_number": f"TKT-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "gallery_id": gallery.get("gallery_id"), "exhibition_id": exhibition.get("exhibition_id"), "exhibition_title": exhibition.get("title"),
            "visitor_name": visitor_name, "visitor_email": f"{visitor_name.lower().replace(' ', '.')}_{random.randint(10, 99)}@visitor.example.sa",
            "visit_date": day.isoformat(), "visit_time": random.choice(["10:00", "11:00", "13:00", "15:00", "17:00", "19:00"]),
            "tickets": qty, "ticket_price": unit, "subtotal": subtotal, "discount_percent": discount_pct, "discount_amount": discount,
            "vat_percent": 15.0, "vat_amount": vat, "total": round(subtotal - discount + vat, 2),
            "ticket_type": random.choice(["General Admission", "Guided Tour", "Opening Night", "Student", "Senior", "Family"]),
            "guided_tour_language": random.choice(["Arabic", "English", "Bilingual"]), "catalogue_added": random.choice([True, False]),
            "payment_method": random.choice(["Card", "Apple Pay", "Online", "Cash"]), "paid": random.choice([True, True, False]),
            "qr_sent": random.choice([True, True, False]), "gallery": gallery, "exhibition": exhibition,
            "currency": gallery.get("currency", "SAR"),
            "status": status or random.choice(["booked", "booked", "confirmed", "checked_in", "completed", "cancelled", "no_show"]),
            "notes": random.choice(["", "Guided tour booked", "Family visit", "Opening night", "Catalogue requested"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Art Gallery Invoice")
    def generate_art_gallery_invoice(self, gallery=None, artwork_sale=None, exhibition_ticket_order=None, valuation=None, membership=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled gallery invoice from artwork sales, ticket orders, valuations and memberships.

        Arguments:
        - ``gallery`` (default ``None``): Optional gallery value; the default or a generated value is used when omitted.
        - ``artwork_sale`` (default ``None``): Optional artwork sale value; the default or a generated value is used when omitted.
        - ``exhibition_ticket_order`` (default ``None``): Optional exhibition ticket order value; the default or a generated value is used when omitted.
        - ``valuation`` (default ``None``): Optional valuation value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``gallery_id``, ``gallery_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``gallery``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Art Gallery Invoice |
        """
        gallery = gallery or self.generate_art_gallery()
        items = []
        if artwork_sale:
            items.append({"description": f"Artwork sale: {artwork_sale.get('artwork_title', '')}", "quantity": 1, "unit_price": float(artwork_sale.get("subtotal", 0.0))})
        if exhibition_ticket_order:
            items.append({"description": f"Exhibition tickets: {exhibition_ticket_order.get('exhibition_title', '')} x {exhibition_ticket_order.get('tickets', 0)}", "quantity": 1, "unit_price": float(exhibition_ticket_order.get("subtotal", 0.0))})
        if valuation:
            items.append({"description": f"Artwork valuation: {valuation.get('artwork_title', '')}", "quantity": 1, "unit_price": float(valuation.get("fee", 0.0))})
        if membership:
            items.append({"description": f"{membership.get('tier', '')} gallery membership ({membership.get('months', 1)} months)", "quantity": 1, "unit_price": float(membership.get("subtotal", 0.0))})
        if not items:
            items.append({"description": "Gallery admission", "quantity": 1, "unit_price": float(gallery.get("ticket_price", 50.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"arti_{secrets.token_hex(4)}", "invoice_number": f"INV-ART-{random.randint(100000, 999999)}",
            "gallery_id": gallery.get("gallery_id"), "gallery_name": gallery.get("name"), "line_items": items, "subtotal": subtotal,
            "discount_percent": extra_pct, "discount_amount": discount, "vat_percent": 15.0, "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2), "currency": gallery.get("currency", "SAR"),
            "issued_at": self._iso(self._now()), "due_date": (self._now().date() + timedelta(days=14)).isoformat(),
            "payment_method": random.choice(["Bank Transfer", "Card", "Cash", "Cheque"]), "gallery": gallery,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Artwork sale included", "Membership included", "Valuation included"]),
        }
        return self._merge_overrides(record, overrides)
