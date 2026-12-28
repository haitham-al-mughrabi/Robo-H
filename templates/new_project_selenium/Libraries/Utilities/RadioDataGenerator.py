import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class RadioDataGenerator:
    """
    Robot Framework library for radio-broadcast test data: stations, shows,
    presenters, playlists, ad campaigns, listener metrics and schedule slots.

    Examples:
    | ${station}= | Generate Radio Station | city="Riyadh" |
    | ${show}= | Generate Radio Show | station=${station} |
    | ${campaign}= | Generate Radio Ad Campaign |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    STATION_TYPES = ["News/Talk", "Music FM", "Quran", "Sports", "Business", "Culture", "Kids", "Pop", "Arabic Classic", "Community", "Online Radio"]
    GENRES = ["Arabic Pop", "Khaleeji", "Classical Arabic", "Quran Recitation", "Talk", "News", "Sports", "Rock", "Jazz", "Electronic", "Oldies", "Kids"]
    LANGUAGES = ["Arabic", "English", "Arabic/English", "French", "Urdu"]
    FREQUENCIES = ["88.1 FM", "89.5 FM", "90.0 FM", "91.7 FM", "92.5 FM", "93.4 FM", "94.6 FM", "95.9 FM", "96.3 FM", "97.8 FM", "98.5 FM", "99.0 FM", "100.2 FM", "101.4 FM", "102.8 FM", "103.5 FM", "104.9 FM", "105.2 FM", "106.7 FM", "107.1 FM", "AM 630", "AM 760", "AM 1020"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "Abha", "Tabuk"]
    COUNTRIES = ["Saudi Arabia", "UAE", "Qatar", "Bahrain", "Kuwait", "Oman", "Jordan", "Egypt"]
    SHOW_TYPES = ["Breakfast Show", "Morning Show", "Midday Show", "Afternoon Drive", "Evening Show", "Night Show", "Weekend Show", "Special Program", "News Bulletin", "Sports Show", "Cultural Program", "Kids Show", "Call-in Show", "Music Countdown"]
    AD_CATEGORIES = ["Telecom", "Automotive", "Banking", "Real Estate", "Food Delivery", "Retail", "Government", "Healthcare", "Education", "Travel", "Entertainment", "Energy"]
    CITIES_AR = ["الرياض", "جدة", "الدمام", "مكة المكرمة", "المدينة المنورة", "الخبر", "أبها", "تبوك"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari"]
    STATION_NAMES = ["Radio Riyadh", "Al Noor FM", "Sawt Al Khaleej", "FM 96.3", "Gulf Wave", "Desert FM", "Jeddah FM", "Kingdom Radio", "Saudi Talk", "Nova FM"]
    SHOW_NAMES = [
        "Good Morning Riyadh", "The Drive Home", "Soundtrack of Arabia", "The Week in News", "Culture Tonight",
        "Night Vibes", "Sports Extra", "Your Call Live", "Classic Arabic Hour", "Business Pulse", "Kids Corner",
        "Friday Chill", "The Acoustic Hour", "Morning Coffee",
    ]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(RadioDataGenerator.FIRST_NAMES)} {random.choice(RadioDataGenerator.LAST_NAMES)}"

    @keyword("Get Radio Station Types")
    def get_radio_station_types(self):
        """Returns supported radio station formats/types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Radio Station Types |
        """
        return list(self.STATION_TYPES)

    @keyword("Get Radio Show Types")
    def get_radio_show_types(self):
        """Returns supported radio show types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Radio Show Types |
        """
        return list(self.SHOW_TYPES)

    @keyword("Generate Radio Station")
    def generate_radio_station(self, name=None, station_type=None, city=None, frequency=None, status=None):
        """Generates a radio station with frequency, format, staff, reach and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``station_type`` (default ``None``): Optional station type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``frequency`` (default ``None``): Optional frequency value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``station_id``, ``station_code``, ``name``, ``station_type``, ``frequency``, ``band``, ``city``, ``country``, ``language``, ``genre``, ``owner``, ``established_year``, ``broadcast_hours_per_day``, ``office_address``, ``transmitter_location``, ``transmitter_power_kw``, ``signal_reach_km``, ``daily_listeners``, ``market_share_percent``, ``digital_streaming``, ``podcast_available``, ``web_url``, ``stream_url``, ``staff_count``, ``studios_count``, ``rating``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Radio Station |
        """
        station_type = station_type or random.choice(self.STATION_TYPES)
        if station_type not in self.STATION_TYPES:
            raise ValueError(f"Unsupported station_type '{station_type}'")
        city = city or random.choice(self.CITIES)
        frequency = frequency or random.choice(self.FREQUENCIES)
        return {
            "station_id": f"rstd_{secrets.token_hex(4)}",
            "station_code": f"RAD-{random.randint(100, 999)}",
            "name": name or random.choice(self.STATION_NAMES),
            "station_type": station_type,
            "frequency": frequency,
            "band": "FM" if "FM" in frequency else "AM",
            "city": city,
            "country": random.choice(self.COUNTRIES[:1] + self.COUNTRIES[:1] + self.COUNTRIES),
            "language": random.choice(self.LANGUAGES),
            "genre": random.choice(self.GENRES),
            "owner": random.choice(["Saudi Broadcasting Authority", "MBC Group", "Rotana Media", "Gulf Radio Holdings", "Independent", "University Radio", "Community Trust"]),
            "established_year": random.randint(1965, 2024),
            "broadcast_hours_per_day": random.choice([12, 18, 24, 24, 24]),
            "office_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {city}",
            "transmitter_location": random.choice(["City Tower", "Mountain Repeater", "Coastal Tower", "Studio Complex", "Satellite"]),
            "transmitter_power_kw": random.choice([1, 2, 5, 10, 25, 50, 100]),
            "signal_reach_km": random.randint(20, 250),
            "daily_listeners": random.randint(5000, 900000),
            "market_share_percent": round(random.uniform(2, 35), 1),
            "digital_streaming": random.choice([True, True, False]),
            "podcast_available": random.choice([True, False]),
            "web_url": f"https://{secrets.token_hex(3)}.example.sa",
            "stream_url": f"https://stream.example.sa/{secrets.token_hex(3)}",
            "staff_count": random.randint(10, 300),
            "studios_count": random.randint(1, 8),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "status": status or random.choice(["on_air", "on_air", "on_air", "maintenance", "off_air", "planned"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1200))),
        }

    @keyword("Generate Radio Show")
    def generate_radio_show(self, station=None, name=None, show_type=None, presenter_name=None, status=None):
        """Generates a radio show with schedule, host, duration, format and sponsors.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``show_type`` (default ``None``): Optional show type override; a realistic value is chosen when omitted.
        - ``presenter_name`` (default ``None``): Optional presenter name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``show_id``, ``show_code``, ``name``, ``station_id``, ``station_name``, ``station_frequency``, ``show_type``, ``genre``, ``language``, ``presenter_name``, ``co_presenter_name``, ``producer_name``, ``days``, ``start_time``, ``end_time``, ``duration_hours``, ``live``, ``recorded``, ``studio``, ``format``, ``phone_in_segment``, ``guests_per_show``, ``music_tracks_per_hour``, ``ad_breaks_per_hour``, ``target_audience``, ``average_listeners``, ``rating_percent``, ``sponsors``, ``stream_available``, ``social_media_handles``, ``launch_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radio Show |
        """
        station = station or self.generate_radio_station()
        show_type = show_type or random.choice(self.SHOW_TYPES)
        if show_type not in self.SHOW_TYPES:
            show_type = random.choice(self.SHOW_TYPES)
        presenter_name = presenter_name or self._person()
        hour = random.randint(6, 21)
        duration = random.choice([1, 2, 2, 2, 3, 4])
        days = random.sample(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], k=random.randint(1, 5))
        return {
            "show_id": f"rshw_{secrets.token_hex(4)}",
            "show_code": f"RS-{random.randint(1000, 9999)}",
            "name": name or random.choice(self.SHOW_NAMES),
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "station_frequency": station.get("frequency"),
            "show_type": show_type,
            "genre": station.get("genre", random.choice(self.GENRES)),
            "language": station.get("language", random.choice(self.LANGUAGES)),
            "presenter_name": presenter_name,
            "co_presenter_name": self._person() if random.choice([False, True]) else None,
            "producer_name": self._person(),
            "days": days,
            "start_time": f"{hour:02d}:00",
            "end_time": f"{(hour + duration) % 24:02d}:00",
            "duration_hours": duration,
            "live": random.choice([True, True, False]),
            "recorded": random.choice([True, False]),
            "studio": random.choice(["Studio 1", "Studio 2", "Studio 3", "News Studio", "Remote Broadcast"]),
            "format": random.choice(["Music + Talk", "Talk Only", "Music Only", "News + Talk", "Call-in", "Magazine"]),
            "phone_in_segment": show_type in ("Call-in Show", "Morning Show") or random.choice([False, False, True]),
            "guests_per_show": random.randint(0, 4),
            "music_tracks_per_hour": random.randint(0, 14),
            "ad_breaks_per_hour": random.choice([2, 3, 4, 5, 6]),
            "target_audience": random.choice(["18-25", "25-35", "25-45", "35-50", "All Ages", "Families", "Youth", "Professionals"]),
            "average_listeners": random.randint(500, 120000),
            "rating_percent": round(random.uniform(1, 25), 1),
            "sponsors": random.sample(["Telecom Co.", "Bank", "Coffee Brand", "Auto Dealer", "Retail Chain", "None"], k=random.randint(0, 2)),
            "stream_available": random.choice([True, True, False]),
            "social_media_handles": f"@{show_type.lower().replace(' ', '')}{random.randint(1, 99)}",
            "launch_date": (date.today() - timedelta(days=random.randint(30, 1500))).isoformat(),
            "status": status or random.choice(["on_air", "on_air", "on_air", "rerun", "on_hold", "ended", "cancelled"]),
            "notes": random.choice(["", "Special Ramadan schedule", "New sponsor segment", "Live from event", "Summer schedule change"]),
        }

    @keyword("Generate Radio Playlist")
    def generate_radio_playlist(self, station=None, show=None, tracks_count=None, created_date=None):
        """Generates a radio playlist with ordered tracks, artists, durations and rotation.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``show`` (default ``None``): Optional show value; the default or a generated value is used when omitted.
        - ``tracks_count`` (default ``None``): Optional number of tracks items; randomized when omitted.
        - ``created_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.

        Returns:
        Dictionary with keys: ``playlist_id``, ``playlist_code``, ``name``, ``station_id``, ``station_name``, ``show_id``, ``show_name``, ``playlist_date``, ``tracks``, ``tracks_count``, ``total_duration_seconds``, ``total_duration_minutes``, ``local_content_percent``, ``saudi_content_percent``, ``new_releases_count``, ``listener_requests_count``, ``created_by``, ``approved``, ``status``.

        Example:
        | ${result}= | Generate Radio Playlist |
        """
        station = station or self.generate_radio_station()
        count = int(tracks_count) if tracks_count is not None else random.randint(5, 20)
        day = date.fromisoformat(str(created_date)[:10]) if created_date else date.today()
        tracks = []
        total_seconds = 0
        for index in range(count):
            seconds = random.randint(150, 330)
            total_seconds += seconds
            tracks.append({
                "track_number": index + 1,
                "title": random.choice(["Layali", "Noor", "Habibi", "Shams", "Rihla", "Aina", "Al Layl", "Ya Balad", "Salam", "Echoes", "Golden Hour", "The Road", "Midnight"]),
                "artist": random.choice(["Ahmed Al-Harbi", "Layla Band", "Noura", "The Desert Project", "Majid", "Reem", "Omar Trio", "Classic Ensemble"]),
                "duration_seconds": seconds,
                "duration_formatted": f"{seconds // 60}:{seconds % 60:02d}",
                "genre": show.get("genre") if show and show.get("genre") else random.choice(self.GENRES),
                "language": station.get("language", random.choice(self.LANGUAGES)),
                "isrc": f"SA{random.choice(['A0', 'B1', 'C2'])}{secrets.token_hex(3).upper()}{random.randint(10000, 99999)}",
                "release_year": random.randint(1980, 2026),
                "is_saudi_artist": random.choice([False, False, True]),
                "is_new_release": random.choice([False, False, True]),
                "requested_by_listener": random.choice([False, False, False, True]),
                "cue_start": index * 10,
            })
        return {
            "playlist_id": f"rpl_{secrets.token_hex(4)}",
            "playlist_code": f"PL-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": f"{show.get('name') if show else station.get('name')} Playlist {day.isoformat()}",
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "show_id": (show or {}).get("show_id"),
            "show_name": (show or {}).get("name"),
            "playlist_date": day.isoformat(),
            "tracks": tracks,
            "tracks_count": len(tracks),
            "total_duration_seconds": total_seconds,
            "total_duration_minutes": round(total_seconds / 60.0, 2),
            "local_content_percent": round(random.uniform(10, 80), 1),
            "saudi_content_percent": round(random.uniform(10, 60), 1),
            "new_releases_count": sum(1 for t in tracks if t["is_new_release"]),
            "listener_requests_count": sum(1 for t in tracks if t["requested_by_listener"]),
            "created_by": self._person(),
            "approved": random.choice([True, True, False]),
            "status": random.choice(["draft", "scheduled", "approved", "on_air", "completed", "archived"]),
        }

    @keyword("Generate Radio Ad Campaign")
    def generate_radio_ad_campaign(self, advertiser=None, category=None, station=None, spots_count=None, status=None):
        """Generates a radio advertising campaign with creative, spots, pricing and results.

        Arguments:
        - ``advertiser`` (default ``None``): Optional advertiser value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``spots_count`` (default ``None``): Optional number of spots items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``campaign_id``, ``campaign_code``, ``advertiser``, ``category``, ``station_id``, ``station_name``, ``campaign_name``, ``status``, ``spots_count``, ``spot_length_seconds``, ``spot_rate``, ``gross_cost``, ``discount``, ``net_cost``, ``agency_commission_percent``, ``currency``, ``start_date``, ``end_date``, ``time_slots``, ``days``, ``programs``, ``creative_script``, ``voice_talent``, ``music_bed``, ``production_included``, ``production_cost``, ``listener_impressions``, ``response_calls``, ``promo_code``, ``promo_redemptions``, ``payment_status``, ``notes``.

        Example:
        | ${result}= | Generate Radio Ad Campaign |
        """
        station = station or self.generate_radio_station()
        category = category or random.choice(self.AD_CATEGORIES)
        advertiser = advertiser or f"{random.choice(['Nova', 'Oasis', 'Falcon', 'Desert', 'Gulf', 'Halo'])} {category}"
        spots = int(spots_count) if spots_count is not None else random.choice([10, 20, 30, 50, 80, 120])
        spot_rate = round(random.uniform(250, 2500), 2)
        gross = round(spots * spot_rate, 2)
        discount = round(gross * random.choice([0.0, 0.05, 0.1, 0.15]), 2)
        net = round(gross - discount, 2)
        start = date.today() - timedelta(days=random.randint(0, 20))
        end = start + timedelta(days=random.choice([7, 14, 30, 60]))
        return {
            "campaign_id": f"radc_{secrets.token_hex(4)}",
            "campaign_code": f"RA-{random.randint(1000, 9999)}",
            "advertiser": advertiser,
            "category": category,
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "campaign_name": f"{advertiser} {random.choice(['Summer', 'Ramadan', 'Eid', 'Winter', 'Grand Opening', 'Launch', 'Road Safety'])} Campaign",
            "status": status or random.choice(["draft", "booked", "running", "running", "completed", "completed", "paused", "cancelled"]),
            "spots_count": spots,
            "spot_length_seconds": random.choice([15, 20, 30, 45, 60]),
            "spot_rate": spot_rate,
            "gross_cost": gross,
            "discount": discount,
            "net_cost": net,
            "agency_commission_percent": random.choice([0, 10, 15]),
            "currency": "SAR",
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "time_slots": random.sample(["06:00-10:00", "10:00-14:00", "14:00-18:00", "18:00-22:00", "22:00-02:00"], k=random.randint(1, 3)),
            "days": random.sample(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], k=random.randint(2, 7)),
            "programs": random.sample(["Breakfast Show", "Morning Show", "Drive Show", "Evening Show", "Sports Extra", "News Bulletins"], k=random.randint(1, 3)),
            "creative_script": f"Tune in to {advertiser} for exclusive offers this season. Visit your nearest branch today!",
            "voice_talent": random.choice(["Male - Warm", "Female - Energetic", "Dialect Arabic", "Classical Arabic", "English", "Two voices"]),
            "music_bed": random.choice(["Upbeat", "Corporate", "Arabic Oud", "Ambient", "None"]),
            "production_included": random.choice([True, True, False]),
            "production_cost": round(random.uniform(0, 4000), 2),
            "listener_impressions": random.randint(10000, 2500000),
            "response_calls": random.randint(0, 2500),
            "promo_code": f"{advertiser.split()[0].upper()}{random.randint(10, 99)}",
            "promo_redemptions": random.randint(0, 800),
            "payment_status": random.choice(["paid", "paid", "invoiced", "pending"]),
            "notes": random.choice(["", "Sponsor read by host", "Live read 3 times/day", "Run in morning and drive", "Needs copy approval"]),
        }

    @keyword("Generate Radio Presenter")
    def generate_radio_presenter(self, name=None, specialty=None, experience_years=None, city=None, status=None):
        """Generates a radio presenter with on-air specialties, shift, following and salary.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``presenter_id``, ``employee_number``, ``name``, ``stage_name``, ``specialty``, ``languages``, ``experience_years``, ``city``, ``phone``, ``email``, ``shift``, ``on_air_days``, ``monthly_salary``, ``freelance_rate_hour``, ``currency``, ``agency_represented``, ``social_followers``, ``rating``, ``awards``, ``voice_style``, ``vo_talent``, ``status``.

        Example:
        | ${result}= | Generate Radio Presenter |
        """
        specialty = specialty or random.choice(["Breakfast Radio", "Drive Time", "News", "Sports", "Culture", "Music", "Talk/Call-in", "Kids", "Late Night"])
        years = int(experience_years) if experience_years is not None else random.randint(1, 25)
        name = name or self._person()
        return {
            "presenter_id": f"rprs_{secrets.token_hex(4)}",
            "employee_number": f"PR-{random.randint(1000, 9999)}",
            "name": name,
            "stage_name": random.choice([name, name.split()[0], f"{name.split()[0]} FM", f"DJ {name.split()[0]}"]),
            "specialty": specialty,
            "languages": random.sample(["Arabic", "English", "French", "Urdu"], k=random.randint(1, 2)),
            "experience_years": years,
            "city": city or random.choice(self.CITIES),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"presenter_{secrets.token_hex(3)}@example.sa",
            "shift": random.choice(["Morning", "Midday", "Afternoon", "Evening", "Night", "Weekend"]),
            "on_air_days": random.sample(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], k=random.randint(3, 6)),
            "monthly_salary": round(random.uniform(6000, 45000), 2),
            "freelance_rate_hour": round(random.uniform(300, 2500), 2),
            "currency": "SAR",
            "agency_represented": random.choice([True, False]),
            "social_followers": random.randint(500, 2500000),
            "rating": round(random.uniform(3.8, 5.0), 1),
            "awards": random.sample(["Best Radio Host", "Arab Media Award", "Youth Choice Award", "None"], k=random.randint(1, 2)),
            "voice_style": random.choice(["Warm", "Energetic", "Calm", "Authoritative", "Humorous", "Youthful"]),
            "vo_talent": random.choice([True, False]),
            "status": status or random.choice(["active", "active", "active", "on_leave", "freelance", "inactive"]),
        }

    @keyword("Generate Radio Listener Metrics")
    def generate_radio_listener_metrics(self, station=None, show=None, period_days=None, report_date=None):
        """Generates radio audience metrics with reach, share, age groups and time-of-day listening.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``show`` (default ``None``): Optional show value; the default or a generated value is used when omitted.
        - ``period_days`` (default ``None``): Optional number of days covered by the report.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).

        Returns:
        Dictionary with keys: ``metrics_id``, ``report_number``, ``station_id``, ``station_name``, ``station_frequency``, ``show_id``, ``show_name``, ``period_start``, ``period_end``, ``period_days``, ``daily_reach``, ``weekly_reach``, ``monthly_reach``, ``average_listeners_per_hour``, ``market_share_percent``, ``rating_percent``, ``average_listening_minutes``, ``time_spent_per_listener_minutes``, ``listening_by_time_of_day_percent``, ``age_groups_percent``, ``gender_split``, ``top_cities``, ``digital_stream_listeners``, ``podcast_downloads``, ``social_engagement``, ``compared_to_previous_period_percent``, ``ad_slots_sold_percent``, ``status``, ``male``, ``female``.

        Example:
        | ${result}= | Generate Radio Listener Metrics |
        """
        station = station or self.generate_radio_station()
        days = int(period_days) if period_days is not None else random.choice([1, 7, 30, 90])
        end = date.fromisoformat(str(report_date)[:10]) if report_date else date.today()
        start = end - timedelta(days=max(1, days))
        listeners = random.randint(10000, 800000)
        hours = {}
        for block in ["00-06", "06-10", "10-14", "14-18", "18-22", "22-24"]:
            hours[block] = round(random.uniform(2, 25), 1)
        total_hours = sum(hours.values())
        hours = {key: round(value * 100.0 / total_hours, 1) for key, value in hours.items()}
        return {
            "metrics_id": f"rlm_{secrets.token_hex(4)}",
            "report_number": f"RPT-{end.year}-{random.randint(10000, 99999)}",
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "station_frequency": station.get("frequency"),
            "show_id": (show or {}).get("show_id"),
            "show_name": (show or {}).get("name"),
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "period_days": days,
            "daily_reach": listeners,
            "weekly_reach": int(listeners * random.uniform(1.2, 3.0)),
            "monthly_reach": int(listeners * random.uniform(2.5, 6.0)),
            "average_listeners_per_hour": int(listeners / 24.0 * random.uniform(0.5, 1.5)),
            "market_share_percent": round(random.uniform(2, 35), 1),
            "rating_percent": round(random.uniform(1, 25), 1),
            "average_listening_minutes": random.randint(30, 220),
            "time_spent_per_listener_minutes": random.randint(40, 180),
            "listening_by_time_of_day_percent": hours,
            "age_groups_percent": {group: random.randint(5, 40) for group in random.sample(["15-24", "25-34", "35-44", "45-54", "55-64", "65+"], k=random.randint(3, 5))},
            "gender_split": {"male": random.randint(35, 65), "female": random.randint(35, 65)},
            "top_cities": random.sample(self.CITIES, k=random.randint(2, 4)),
            "digital_stream_listeners": int(listeners * random.uniform(0.05, 0.4)),
            "podcast_downloads": random.randint(0, int(listeners * 0.2)),
            "social_engagement": random.randint(0, 50000),
            "compared_to_previous_period_percent": round(random.uniform(-20, 30), 1),
            "ad_slots_sold_percent": round(random.uniform(50, 100), 1),
            "status": random.choice(["final", "final", "preliminary", "audited"]),
        }

    @keyword("Generate Radio Schedule Slot")
    def generate_radio_schedule_slot(self, station=None, show=None, slot_date=None, status=None):
        """Generates a daily radio schedule slot with show, presenter, ads and status.

        Arguments:
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``show`` (default ``None``): Optional show value; the default or a generated value is used when omitted.
        - ``slot_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``slot_id``, ``slot_number``, ``station_id``, ``station_name``, ``show_id``, ``show_name``, ``presenter_name``, ``slot_date``, ``start_time``, ``end_time``, ``duration_minutes``, ``live``, ``studio``, ``music_minutes``, ``ad_breaks``, ``ad_spot_count``, ``news_bulletins``, ``traffic_updates``, ``guests_scheduled``, ``phone_lines_open``, ``producer_on_duty``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radio Schedule Slot |
        """
        station = station or self.generate_radio_station()
        show = show or self.generate_radio_show(station=station)
        day = date.fromisoformat(str(slot_date)[:10]) if slot_date else date.today() + timedelta(days=random.randint(0, 14))
        start_hour = random.randint(6, 21)
        duration = int(show.get("duration_hours", 2))
        total_minutes = duration * 60
        ad_breaks = int(show.get("ad_breaks_per_hour", 4)) * duration
        return {
            "slot_id": f"rsl_{secrets.token_hex(4)}",
            "slot_number": f"SLOT-{day.strftime('%y%m%d')}-{random.randint(100, 999)}",
            "station_id": station.get("station_id"),
            "station_name": station.get("name"),
            "show_id": show.get("show_id"),
            "show_name": show.get("name"),
            "presenter_name": show.get("presenter_name"),
            "slot_date": day.isoformat(),
            "start_time": f"{start_hour:02d}:00",
            "end_time": f"{(start_hour + duration) % 24:02d}:00",
            "duration_minutes": total_minutes,
            "live": bool(show.get("live", True)),
            "studio": show.get("studio", "Studio 1"),
            "music_minutes": total_minutes - ad_breaks * random.choice([1, 2]) - random.randint(10, 40),
            "ad_breaks": ad_breaks,
            "ad_spot_count": ad_breaks * random.randint(1, 3),
            "news_bulletins": duration * random.choice([1, 1, 2]),
            "traffic_updates": duration * random.choice([1, 2, 3]),
            "guests_scheduled": [self._person() for _ in range(random.randint(0, 2))],
            "phone_lines_open": bool(show.get("phone_in_segment", False)) and random.choice([True, False]),
            "producer_on_duty": self._person(),
            "status": status or random.choice(["scheduled", "scheduled", "confirmed", "on_air", "completed", "completed", "cancelled", "preempted"]),
            "notes": random.choice(["", "Live interview at 08:30", "Sports live cut-in", "News special", "Sponsor read required"]),
        }
