import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MusicDataGenerator:
    """
    Robot Framework library for music-industry test data: artists, albums,
    tracks, concerts, tickets, royalties and playlists.

    Examples:
    | ${artist}= | Generate Music Artist | genre="Arabic Pop" |
    | ${album}= | Generate Album | artist=${artist} |
    | ${concert}= | Generate Concert | artist=${artist} | days_ahead=30 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    GENRES = ["Arabic Pop", "Khaleeji", "Tarrab", "Rock", "Hip-Hop", "Jazz", "Classical", "Electronic", "Lo-Fi", "Indie", "Metal", "R&B", "Folk", "Quranic"]
    INSTRUMENTS = ["Oud", "Qanun", "Ney", "Violin", "Piano", "Guitar", "Drums", "Bass", "Synthesizer", "Tabla", "Darbuka", "Saxophone"]
    RELEASE_TYPES = ["Single", "EP", "Album", "Live Album", "Compilation", "Soundtrack", "Mixtape"]
    LABELS = ["Rotana", "Sawt Al Jazeera", "Mazzika", "Universal Music MENA", "Sony Music Middle East", "Warner Music", "Independent", "Desert Beats Records"]
    VENUES = ["Riyadh Boulevard Arena", "Jeddah Al Faisaliah Hall", "King Fahd Cultural Center", "Jeddah Superdome", "Dammam Conference Hall", "AlUla Maraya", "Riyadh Front"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "AlUla", "Makkah", "Madinah", "Khobar"]
    CONCERT_STATUSES = ["announced", "on_sale", "on_sale", "sold_out", "live", "completed", "cancelled"]
    TICKET_TIERS = {"General": 150, "Silver": 350, "Gold": 650, "Platinum": 1200, "VIP": 2500}
    STREAMING_PLATFORMS = ["Spotify", "Apple Music", "Anghami", "Deezer", "YouTube Music", "TikTok", "SoundCloud", "Tidal"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Music Genres")
    def get_music_genres(self):
        """Returns supported music genres.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Music Genres |
        """
        return list(self.GENRES)

    @keyword("Get Instrument Types")
    def get_instrument_types(self):
        """Returns supported musical instruments.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Instrument Types |
        """
        return list(self.INSTRUMENTS)

    @keyword("Generate Music Artist")
    def generate_music_artist(self, name=None, genre=None, country=None, status=None):
        """Generates a music artist profile with label, listeners and socials.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``genre`` (default ``None``): Optional movie genre override.
        - ``country`` (default ``None``): Country name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``artist_id``, ``artist_name``, ``stage_name``, ``genre``, ``sub_genre``, ``country``, ``city``, ``artist_type``, ``members_count``, ``label``, ``debut_year``, ``albums_count``, ``monthly_listeners``, ``total_streams``, ``verified``, ``instruments``, ``website``, ``social_followers``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Music Artist |
        """
        genre = genre or random.choice(self.GENRES)
        if genre not in self.GENRES:
            raise ValueError(f"Unsupported genre '{genre}'")
        artist_name = name or f"{random.choice(['Ahmed', 'Layla', 'Faisal', 'Noura', 'Khalid', 'Reem', 'Omar', 'Sara', 'Majid', 'Hessa'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Ghamdi', 'Al-Zahrani', 'Al-Dosari'])}"
        return {
            "artist_id": f"art_{secrets.token_hex(4)}",
            "artist_name": artist_name,
            "stage_name": random.choice([artist_name, f"DJ {artist_name.split()[0]}", f"{artist_name.split()[0]} Music", f"The {artist_name.split()[-1]}"]),
            "genre": genre,
            "sub_genre": random.choice(["Contemporary", "Traditional", "Fusion", "Acoustic", "Experimental", "Commercial"]),
            "country": country or random.choice(["Saudi Arabia", "UAE", "Egypt", "Lebanon", "Jordan", "Kuwait", "Morocco"]),
            "city": random.choice(self.CITIES),
            "artist_type": random.choice(["Solo", "Band", "Duo", "Orchestra", "Producer"]),
            "members_count": 1 if random.random() < 0.6 else random.randint(2, 8),
            "label": random.choice(self.LABELS),
            "debut_year": random.randint(1995, 2025),
            "albums_count": random.randint(0, 18),
            "monthly_listeners": random.randint(1000, 25000000),
            "total_streams": random.randint(5000, 900000000),
            "verified": random.choice([True, True, False]),
            "instruments": random.sample(self.INSTRUMENTS, k=random.randint(1, 3)),
            "website": f"https://{secrets.token_hex(3)}.example.com",
            "social_followers": random.randint(500, 15000000),
            "status": status or random.choice(["active", "active", "active", "on_tour", "hiatus", "retired"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(30, 2500))),
        }

    @keyword("Generate Album")
    def generate_album(self, artist=None, title=None, track_count=None, release_type=None, status=None):
        """Generates an album with release date, label, track count and stream totals.

        Arguments:
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``title`` (default ``None``): Optional title override.
        - ``track_count`` (default ``None``): Optional number of track items; randomized when omitted.
        - ``release_type`` (default ``None``): Optional release type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``album_id``, ``album_title``, ``artist_id``, ``artist_name``, ``genre``, ``release_type``, ``release_date``, ``release_year``, ``label``, ``track_count``, ``duration_minutes``, ``format``, ``upc``, ``isrc_prefix``, ``catalog_number``, ``cover_artist``, ``producer``, ``streams``, ``physical_copies_sold``, ``certification``, ``explicit``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Album |
        """
        artist = artist or self.generate_music_artist()
        release_type = release_type or random.choice(self.RELEASE_TYPES)
        if release_type not in self.RELEASE_TYPES:
            raise ValueError(f"Unsupported release_type '{release_type}'")
        count = int(track_count) if track_count is not None else random.randint(1, 18)
        release = date.today() - timedelta(days=random.randint(0, 2500)) if random.random() < 0.8 else date.today() + timedelta(days=random.randint(7, 180))
        duration = count * random.randint(165, 275)
        album_title = title or f"{random.choice(['Desert', 'Nights', 'Echoes', 'Golden', 'Riyadh', 'Horizon', 'Moonlight', 'Journey', 'Dreams', 'Legacy'])} {random.choice(['Sessions', 'Stories', 'Volume', 'Collection', 'Tapes', 'Chapter'])}"
        return {
            "album_id": f"alb_{secrets.token_hex(4)}",
            "album_title": album_title,
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("artist_name"),
            "genre": artist.get("genre", random.choice(self.GENRES)),
            "release_type": release_type,
            "release_date": release.isoformat(),
            "release_year": release.year,
            "label": random.choice(self.LABELS),
            "track_count": count,
            "duration_minutes": round(duration / 60.0, 1),
            "format": random.choice(["Digital", "CD", "Vinyl", "Vinyl + Digital", "Limited Edition"]),
            "upc": f"{random.randint(100000000000, 999999999999)}",
            "isrc_prefix": f"S{random.choice(['A', 'E', 'A'])}{secrets.token_hex(2).upper()}",
            "catalog_number": f"CAT-{random.randint(10000, 99999)}",
            "cover_artist": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "producer": f"{random.choice(['Ahmed', 'Faisal', 'Khalid', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani'])}",
            "streams": random.randint(0, 500000000),
            "physical_copies_sold": random.randint(0, 200000),
            "certification": random.choice(["None", "None", "Gold", "Platinum", "Multi-Platinum"]),
            "explicit": random.choice([False, False, False, True]),
            "status": status or ("released" if release <= date.today() else random.choice(["planned", "recording", "mixing", "announced"])),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Track")
    def generate_track(self, album=None, title=None, track_number=None, duration_seconds=None):
        """Generates a track with ISRC, duration, BPM, key, writers and stream count.

        Arguments:
        - ``album`` (default ``None``): Optional album value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``track_number`` (default ``None``): Optional track number value; the default or a generated value is used when omitted.
        - ``duration_seconds`` (default ``None``): Optional duration seconds value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``track_id``, ``isrc``, ``track_title``, ``album_id``, ``album_title``, ``artist_name``, ``genre``, ``track_number``, ``disc_number``, ``duration_seconds``, ``duration_formatted``, ``bpm``, ``musical_key``, ``mood``, ``language``, ``writers``, ``producers``, ``featured_artists``, ``explicit``, ``preview_start_seconds``, ``streams``, ``downloads``, ``radio_plays``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Track |
        """
        album = album or self.generate_album()
        number = int(track_number) if track_number is not None else random.randint(1, int(album.get("track_count", 10)))
        duration = int(duration_seconds) if duration_seconds is not None else random.randint(120, 360)
        keys = ["C Major", "G Major", "D Major", "A Minor", "E Minor", "B Minor", "F Major", "Bb Major", "F# Minor"]
        title_value = title or f"{random.choice(['Ya', 'Habibi', 'Noor', 'Layali', 'Shams', 'Qamar', 'Rihla', 'Echo', 'Dream', 'Fire'])} {random.choice(['Al Layl', 'Al Shams', 'Al Watan', 'Al Qalb', 'Al Hayat', 'Al Amal'])}"
        return {
            "track_id": f"trk_{secrets.token_hex(5)}",
            "isrc": f"SA{random.choice(['A0', 'B1', 'C2'])}{secrets.token_hex(3).upper()}{random.randint(10000, 99999)}",
            "track_title": title_value,
            "album_id": album.get("album_id"),
            "album_title": album.get("album_title"),
            "artist_name": album.get("artist_name"),
            "genre": album.get("genre", random.choice(self.GENRES)),
            "track_number": number,
            "disc_number": 1,
            "duration_seconds": duration,
            "duration_formatted": f"{duration // 60}:{duration % 60:02d}",
            "bpm": random.randint(60, 180),
            "musical_key": random.choice(keys),
            "mood": random.choice(["Happy", "Sad", "Energetic", "Calm", "Romantic", "Epic", "Dark"]),
            "language": random.choice(["Arabic", "English", "Arabic/English", "Instrumental"]),
            "writers": [f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Faisal'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}" for _ in range(random.randint(1, 3))],
            "producers": random.sample(["Ahmed Al-Harbi", "Faisal Al-Qahtani", "Noura Studio", "DJ Oasis", "Desert Sound"], k=random.randint(1, 2)),
            "featured_artists": random.sample(["Reem", "Omar", "Layla", "Hessa", "Majid"], k=random.randint(0, 2)),
            "explicit": bool(album.get("explicit", False)) and random.choice([False, True]),
            "preview_start_seconds": random.randint(15, 45),
            "streams": random.randint(0, 80000000),
            "downloads": random.randint(0, 5000000),
            "radio_plays": random.randint(0, 200000),
            "status": random.choice(["released", "released", "released", "unreleased", "removed"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1000))),
        }

    @keyword("Generate Concert")
    def generate_concert(self, artist=None, venue=None, city=None, days_ahead=None, status=None):
        """Generates a concert event with date, venue capacity, ticket sales and pricing.

        Arguments:
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``days_ahead`` (default ``None``): Optional days ahead value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``concert_id``, ``concert_name``, ``tour_name``, ``artist_id``, ``artist_name``, ``genre``, ``venue``, ``city``, ``country``, ``concert_date``, ``doors_open_time``, ``start_time``, ``duration_minutes``, ``capacity``, ``tickets_sold``, ``tickets_available``, ``sell_percent``, ``base_ticket_price``, ``vip_price``, ``currency``, ``promoter``, ``supporting_acts``, ``indoor``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Concert |
        """
        artist = artist or self.generate_music_artist()
        city = city or random.choice(self.CITIES)
        venue = venue or random.choice(self.VENUES)
        day = date.today() + timedelta(days=int(days_ahead) if days_ahead is not None else random.choice([-30, 7, 14, 30, 60, 90]))
        capacity = random.choice([1500, 3000, 5000, 8000, 12000, 20000, 35000])
        sold = min(capacity, int(capacity * random.uniform(0.2, 1.0)))
        base_price = round(random.uniform(120, 950), 2)
        return {
            "concert_id": f"cnc_{secrets.token_hex(4)}",
            "concert_name": f"{artist.get('artist_name')} Live in {city}",
            "tour_name": f"{random.choice(['Desert', 'Golden', 'Echoes', 'Voices', ' Nights', 'Legacy'])} Tour {day.year}",
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("artist_name"),
            "genre": artist.get("genre", random.choice(self.GENRES)),
            "venue": venue,
            "city": city,
            "country": "Saudi Arabia",
            "concert_date": day.isoformat(),
            "doors_open_time": random.choice(["18:00", "19:00", "19:30", "20:00"]),
            "start_time": random.choice(["20:00", "20:30", "21:00", "21:30"]),
            "duration_minutes": random.randint(90, 210),
            "capacity": capacity,
            "tickets_sold": sold,
            "tickets_available": max(0, capacity - sold),
            "sell_percent": round(sold * 100.0 / capacity, 1),
            "base_ticket_price": base_price,
            "vip_price": round(base_price * random.uniform(2.5, 4.5), 2),
            "currency": "SAR",
            "promoter": random.choice(["Live Nation Middle East", "Rotana Events", "Riyadh Season", "Benchmark Events", "MBC Events"]),
            "supporting_acts": random.sample(["DJ Oasis", "Layla Band", "The Desert Sessions", "Noura", "Ahmed Trio"], k=random.randint(0, 2)),
            "indoor": random.choice([True, False]),
            "status": status or random.choice(self.CONCERT_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 120))),
        }

    @keyword("Generate Music Ticket")
    def generate_music_ticket(self, concert=None, customer_name=None, tier=None, quantity=None, status=None):
        """Generates a concert ticket order with tier pricing, fees, VAT and QR code.

        Arguments:
        - ``concert`` (default ``None``): Optional concert value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``order_number``, ``concert_id``, ``concert_name``, ``artist_name``, ``venue``, ``city``, ``concert_date``, ``customer_name``, ``customer_email``, ``tier``, ``quantity``, ``section``, ``row``, ``seats``, ``unit_price``, ``subtotal``, ``service_fee``, ``vat``, ``total``, ``currency``, ``payment_method``, ``payment_status``, ``qr_code``, ``barcode``, ``status``, ``purchased_at``.

        Example:
        | ${result}= | Generate Music Ticket |
        """
        concert = concert or self.generate_concert()
        tier = tier or random.choice(list(self.TICKET_TIERS))
        if tier not in self.TICKET_TIERS:
            tier = "General"
        qty = int(quantity) if quantity is not None else random.randint(1, 4)
        base = max(float(self.TICKET_TIERS[tier]), float(concert.get("base_ticket_price", 150)) * (self.TICKET_TIERS[tier] / 150.0))
        unit = round(base, 2)
        subtotal = round(unit * qty, 2)
        fees = round(subtotal * 0.05, 2)
        vat = round((subtotal + fees) * 0.15, 2)
        return {
            "ticket_id": f"mtk_{secrets.token_hex(5)}",
            "order_number": f"TK-{date.today().year}-{random.randint(100000, 999999)}",
            "concert_id": concert.get("concert_id"),
            "concert_name": concert.get("concert_name"),
            "artist_name": concert.get("artist_name"),
            "venue": concert.get("venue"),
            "city": concert.get("city"),
            "concert_date": concert.get("concert_date"),
            "customer_name": customer_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar', 'Layla'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "customer_email": f"fan_{secrets.token_hex(3)}@example.sa",
            "tier": tier,
            "quantity": qty,
            "section": random.choice(["A", "B", "C", "D", "Floor", "Balcony", "VIP"]),
            "row": random.randint(1, 40),
            "seats": [f"{random.randint(1, 50)}" for _ in range(qty)],
            "unit_price": unit,
            "subtotal": subtotal,
            "service_fee": fees,
            "vat": vat,
            "total": round(subtotal + fees + vat, 2),
            "currency": "SAR",
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Credit Card", "Bank Transfer"]),
            "payment_status": random.choice(["paid", "paid", "paid", "pending", "failed", "refunded"]),
            "qr_code": f"QR-{secrets.token_hex(6).upper()}",
            "barcode": f"{random.randint(1000000000000, 9999999999999)}",
            "status": status or random.choice(["issued", "issued", "issued", "checked_in", "cancelled", "refunded", "transferred"]),
            "purchased_at": self._iso(self._now() - timedelta(days=random.randint(1, 60))),
        }

    @keyword("Generate Royalty Statement")
    def generate_royalty_statement(self, artist=None, album=None, period=None, streams=None):
        """Generates a music royalty statement with revenue sources and artist split.

        Arguments:
        - ``artist`` (default ``None``): Optional tattoo artist dictionary used to link fields.
        - ``album`` (default ``None``): Optional album value; the default or a generated value is used when omitted.
        - ``period`` (default ``None``): Optional quota period label; a current period is chosen when omitted.
        - ``streams`` (default ``None``): Optional streams value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``royalty_id``, ``statement_number``, ``period``, ``artist_id``, ``artist_name``, ``album_id``, ``album_title``, ``label``, ``streaming_platforms``, ``total_streams``, ``streaming_rate``, ``revenue_breakdown``, ``total_revenue``, ``artist_percent``, ``artist_share``, ``label_share``, ``publisher_share``, ``currency``, ``payment_date``, ``paid``, ``status``, ``payment_method``, ``generated_at``, ``notes``, ``streaming``, ``downloads``, ``sync_licensing``, ``radio``, ``mechanical``.

        Example:
        | ${result}= | Generate Royalty Statement |
        """
        artist = artist or self.generate_music_artist()
        album = album or self.generate_album(artist)
        today = date.today()
        period_value = period or f"{today.year}-{today.month:02d}"
        total_streams = int(streams) if streams is not None else random.randint(10000, 5000000)
        streaming_per_stream = round(random.uniform(0.002, 0.008), 5)
        streaming_rev = round(total_streams * streaming_per_stream, 2)
        downloads_rev = round(random.randint(0, 50000) * random.uniform(0.5, 1.2), 2)
        sync_rev = round(random.uniform(0, 15000), 2)
        radio_rev = round(random.uniform(0, 8000), 2)
        mechanical_rev = round(random.uniform(0, 5000), 2)
        total = round(streaming_rev + downloads_rev + sync_rev + radio_rev + mechanical_rev, 2)
        artist_percent = random.choice([50, 60, 70, 80, 85])
        artist_share = round(total * artist_percent / 100.0, 2)
        paid_day = today + timedelta(days=random.choice([-15, 0, 15, 30]))
        return {
            "royalty_id": f"roy_{secrets.token_hex(4)}",
            "statement_number": f"RS-{today.year}-{random.randint(100000, 999999)}",
            "period": period_value,
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("artist_name"),
            "album_id": album.get("album_id"),
            "album_title": album.get("album_title"),
            "label": album.get("label", artist.get("label")),
            "streaming_platforms": random.sample(self.STREAMING_PLATFORMS, k=random.randint(2, 5)),
            "total_streams": total_streams,
            "streaming_rate": streaming_per_stream,
            "revenue_breakdown": {
                "streaming": streaming_rev,
                "downloads": downloads_rev,
                "sync_licensing": sync_rev,
                "radio": radio_rev,
                "mechanical": mechanical_rev,
            },
            "total_revenue": total,
            "artist_percent": artist_percent,
            "artist_share": artist_share,
            "label_share": round(total - artist_share, 2),
            "publisher_share": round(total * 0.0, 2),
            "currency": "USD",
            "payment_date": paid_day.isoformat(),
            "paid": paid_day <= today,
            "status": "paid" if paid_day <= today else random.choice(["pending", "processing", "on_hold"]),
            "payment_method": random.choice(["Bank Transfer", "Wire", "Cheque", "PayPal"]),
            "generated_at": self._iso(self._now()),
            "notes": random.choice(["", "Adjusted for returns", "Includes sync bonus", "Carry-over balance next period"]),
        }

    @keyword("Generate Playlist")
    def generate_playlist(self, curator_name=None, genre=None, track_count=None, platform=None):
        """Generates a playlist with track count, followers, duration and visibility.

        Arguments:
        - ``curator_name`` (default ``None``): Optional curator name override; a realistic value is chosen when omitted.
        - ``genre`` (default ``None``): Optional movie genre override.
        - ``track_count`` (default ``None``): Optional number of track items; randomized when omitted.
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``playlist_id``, ``playlist_name``, ``curator_name``, ``platform``, ``genre``, ``description``, ``track_count``, ``total_duration_minutes``, ``followers``, ``public``, ``collaborative``, ``cover_image``, ``created_at``, ``updated_at``, ``status``, ``sample_tracks``, ``track_title``, ``artist``, ``duration_seconds``.

        Example:
        | ${result}= | Generate Playlist |
        """
        genre = genre or random.choice(self.GENRES)
        count = int(track_count) if track_count is not None else random.randint(5, 100)
        total_seconds = sum(random.randint(130, 320) for _ in range(count))
        return {
            "playlist_id": f"pl_{secrets.token_hex(4)}",
            "playlist_name": f"{random.choice(['Best of', 'Chill', 'Late Night', 'Discover', 'Top', 'Golden', 'Road Trip'])} {genre}",
            "curator_name": curator_name or f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi'])}",
            "platform": platform or random.choice(self.STREAMING_PLATFORMS),
            "genre": genre,
            "description": f"Curated collection of {genre.lower()} tracks for every mood.",
            "track_count": count,
            "total_duration_minutes": round(total_seconds / 60.0, 1),
            "followers": random.randint(10, 2500000),
            "public": random.choice([True, True, False]),
            "collaborative": random.choice([False, False, True]),
            "cover_image": f"https://cdn.music.example.com/{secrets.token_hex(4)}.jpg",
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1200))),
            "updated_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
            "status": random.choice(["published", "published", "draft", "private", "deleted"]),
            "sample_tracks": [
                {"track_title": f"{random.choice(['Afterglow', 'Night Drive', 'Sunset', 'Echoes', 'Mirage'])} {index + 1}", "artist": f"{random.choice(['Reem', 'Omar', 'Layla', 'Ahmed'])} {random.choice(['Band', 'Music', 'Project'])}", "duration_seconds": random.randint(140, 300)}
                for index in range(min(3, count))
            ],
        }
