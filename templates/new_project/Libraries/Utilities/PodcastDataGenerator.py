import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PodcastDataGenerator:
    """
    Robot Framework library for podcasting test data: shows, episodes, hosts,
    guests, sponsors, analytics, reviews and publishing schedules.

    Examples:
    | ${show}= | Generate Podcast Show | category="Technology" |
    | ${episode}= | Generate Podcast Episode | show=${show} |
    | ${analytics}= | Generate Podcast Analytics | episode=${episode} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CATEGORIES = ["Technology", "Business", "News", "Comedy", "Education", "Health & Fitness", "History", "True Crime", "Sports", "Arts", "Culture", "Society", "Religion", "Kids & Family", "Science", "Music"]
    LANGUAGES = ["Arabic", "English", "Arabic/English", "French", "Spanish"]
    FORMATS = ["Interview", "Solo Commentary", "Co-hosted Discussion", "Narrative Storytelling", "Panel", "Q&A", "News Roundup", "Case Study"]
    PLATFORMS = ["Spotify", "Apple Podcasts", "YouTube", "Google Podcasts", "Anghami", "Deezer", "Podbean", "RSS"]
    SPONSOR_CATEGORIES = ["Telecom", "Bank", "Apparel", "Coffee", "Tech SaaS", "Automotive", "Education", "Health", "E-commerce", "Energy Drink"]
    EPISODE_STATUSES = ["idea", "scripting", "recorded", "editing", "scheduled", "published", "published", "archived"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "Dubai", "Cairo", "Amman", "London"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari"]
    SHOW_NAMES = [
        "The Weekly Signal", "Arab Tech Voices", "Startup Majlis", "Desert Minds", "The Culture Code", "Health Matters",
        "History Unfolded", "Money & Meaning", "Creative Rihla", "Science Simplified", "Business Beyond Borders", "Stories of the Gulf",
    ]
    EPISODE_TITLES = [
        "The Future of AI", "Building a Brand", "Lessons from Failure", "The Founder's Journey", "Digital Transformation",
        "Culture and Identity", "Money Mindset", "Health Habits", "The Creative Process", "Leadership Under Pressure",
        "Why We Sleep", "History Revisited", "The Startup Pitch", "Remote Work Reality", "Community Building",
    ]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(PodcastDataGenerator.FIRST_NAMES)} {random.choice(PodcastDataGenerator.LAST_NAMES)}"

    @keyword("Get Podcast Categories")
    def get_podcast_categories(self):
        """Returns supported podcast categories."""
        return list(self.CATEGORIES)

    @keyword("Get Podcast Platforms")
    def get_podcast_platforms(self):
        """Returns supported podcast distribution platforms."""
        return list(self.PLATFORMS)

    @keyword("Generate Podcast Show")
    def generate_podcast_show(self, name=None, category=None, language=None, host_name=None, status=None):
        """Generates a podcast show with category, hosts, schedule, audience and status."""
        category = category or random.choice(self.CATEGORIES)
        if category not in self.CATEGORIES:
            raise ValueError(f"Unsupported category '{category}'")
        language = language or random.choice(self.LANGUAGES)
        host_name = host_name or self._person()
        episodes = random.randint(0, 300)
        return {
            "show_id": f"pod_{secrets.token_hex(4)}",
            "show_code": f"SH-{random.randint(1000, 9999)}",
            "name": name or random.choice(self.SHOW_NAMES),
            "category": category,
            "sub_category": random.choice(["Interviews", "News", "Education", "Storytelling", "Commentary", "Entertainment"]),
            "language": language,
            "host_name": host_name,
            "co_host_name": self._person() if random.choice([False, True, True]) else None,
            "network": random.choice(["Independent", "Sowt", "Podeo", "iHeart", "Arab Podcast Network", "Local Media Group", "Spotify Exclusive"]),
            "description": f"{category} podcast exploring ideas, stories and conversations from the region and beyond.",
            "explicit": random.choice([False, False, False, True]),
            "format": random.choice(self.FORMATS),
            "average_episode_minutes": random.choice([15, 20, 25, 30, 40, 45, 60, 75, 90]),
            "publish_day": random.choice(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]),
            "publish_time": random.choice(["06:00", "08:00", "12:00", "17:00", "20:00"]),
            "frequency": random.choice(["Weekly", "Weekly", "Bi-Weekly", "Twice Weekly", "Daily", "Monthly"]),
            "launch_date": (date.today() - timedelta(days=random.randint(30, 1500))).isoformat(),
            "episodes_published": episodes,
            "average_listeners": random.randint(100, 250000),
            "subscribers": random.randint(100, 800000),
            "rating": round(random.uniform(3.5, 5.0), 1),
            "reviews_count": random.randint(0, 6000),
            "cover_art_url": f"https://cdn.podcast.example.com/cover/{secrets.token_hex(4)}.jpg",
            "rss_feed": f"https://feeds.example.com/{secrets.token_hex(4)}.xml",
            "website": f"https://{secrets.token_hex(3)}.example.com",
            "platforms": random.sample(self.PLATFORMS, k=random.randint(3, 6)),
            "monetized": random.choice([True, False]),
            "patreon_members": random.randint(0, 15000),
            "status": status or random.choice(["active", "active", "active", "on_hiatus", "ended", "upcoming"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1500))),
        }

    @keyword("Generate Podcast Episode")
    def generate_podcast_episode(self, show=None, title=None, episode_number=None, status=None, publish_days_from_now=None):
        """Generates a podcast episode with number, duration, guests, audio details and status."""
        show = show or self.generate_podcast_show()
        number = int(episode_number) if episode_number is not None else int(show.get("episodes_published", 0)) + random.randint(1, 5)
        title = title or random.choice(self.EPISODE_TITLES)
        status = status or random.choice(self.EPISODE_STATUSES)
        duration_min = int(show.get("average_episode_minutes", 30)) + random.randint(-10, 20)
        duration_seconds = max(300, duration_min * 60 + random.randint(0, 59))
        publish_date = date.today() + timedelta(days=int(publish_days_from_now) if publish_days_from_now is not None else random.choice([-30, -7, 0, 1, 2, 3, 5, 7, 14]))
        guests = [{"name": self._person(), "title": random.choice(["CEO", "Founder", "Author", "Doctor", "Professor", "Journalist", "Artist", "Engineer"]), "company": random.choice(["Tech Co.", "Startup", "University", "Hospital", "Media", "Independent"])} for _ in range(random.randint(0, 3))]
        return {
            "episode_id": f"ep_{secrets.token_hex(4)}",
            "show_id": show.get("show_id"),
            "show_name": show.get("name"),
            "episode_number": number,
            "season_number": random.randint(1, 8),
            "title": title,
            "description": f"In this episode we discuss {title.lower()} with practical insights and real stories.",
            "format": show.get("format", random.choice(self.FORMATS)),
            "language": show.get("language", random.choice(self.LANGUAGES)),
            "host_name": show.get("host_name", self._person()),
            "guests": guests,
            "guests_count": len(guests),
            "recorded_date": (publish_date - timedelta(days=random.randint(1, 14))).isoformat(),
            "publish_date": publish_date.isoformat(),
            "publish_time": show.get("publish_time", random.choice(["06:00", "08:00", "12:00", "17:00", "20:00"])),
            "duration_seconds": duration_seconds,
            "duration_formatted": f"{duration_seconds // 60}:{duration_seconds % 60:02d}",
            "audio_file": f"https://cdn.podcast.example.com/audio/{secrets.token_hex(4)}.mp3",
            "file_size_mb": round(duration_seconds / 60.0 * random.uniform(0.7, 1.2), 1),
            "bitrate_kbps": random.choice([96, 128, 160, 192, 256, 320]),
            "transcript_available": random.choice([True, True, False]),
            "chapters": random.sample(["Intro", "Guest background", "Main topic", "Case study", "Q&A", "Rapid fire questions", "Outro", "Sponsor message"], k=random.randint(2, 5)),
            "explicit": bool(show.get("explicit", False)) and random.choice([False, True]),
            "sponsors": random.sample(["Telecom Co.", "Coffee Brand", "Tech SaaS", "Book Publisher", "Health App", "None"], k=random.randint(0, 2)),
            "cover_art_url": f"https://cdn.podcast.example.com/episodes/{secrets.token_hex(4)}.jpg",
            "downloads": random.randint(0, 120000) if status == "published" else 0,
            "status": status,
            "notes": random.choice(["", "Publish with newsletter", "Clip for social media", "Needs transcript review", "Guest approved" ]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 60))),
        }

    @keyword("Generate Podcast Guest")
    def generate_podcast_guest(self, show=None, episode=None, name=None, expertise=None):
        """Generates a podcast guest with bio, expertise, contact, availability and fee."""
        guest = name or self._person()
        expertise = expertise or random.choice(["Artificial Intelligence", "Entrepreneurship", "History", "Health", "Finance", "Culture", "Education", "Marketing", "Leadership", "Technology", "Sports", "Literature"])
        return {
            "guest_id": f"pgu_{secrets.token_hex(4)}",
            "name": guest,
            "title": random.choice(["CEO", "Founder", "Author", "Professor", "Doctor", "Journalist", "Athlete", "Artist", "Investor"]),
            "company_or_affiliation": random.choice(["Tech Startup", "University", "Hospital", "Media House", "Independent", "Government", "Non-Profit"]),
            "expertise": list(dict.fromkeys([expertise] + random.sample(["Artificial Intelligence", "Entrepreneurship", "History", "Health", "Finance", "Culture", "Education", "Marketing", "Leadership", "Technology"], k=random.randint(0, 2)))),
            "bio": f"{guest} is a {expertise.lower()} expert sharing insights from years of experience.",
            "city": random.choice(self.CITIES),
            "email": f"guest_{secrets.token_hex(3)}@example.com",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "linkedin": f"https://linkedin.example.com/{secrets.token_hex(3)}",
            "website": f"https://{secrets.token_hex(3)}.example.com",
            "show_id": (show or {}).get("show_id"),
            "episode_id": (episode or {}).get("episode_id"),
            "books_published": random.randint(0, 6),
            "speaking_fee": round(random.uniform(0, 4500), 2),
            "currency": "SAR",
            "remote_recording": random.choice([True, True, False]),
            "available_dates": [(date.today() + timedelta(days=random.randint(1, 45))).isoformat() for _ in range(random.randint(1, 3))],
            "media_kit_available": random.choice([True, False]),
            "preferred_language": random.choice(self.LANGUAGES),
            "status": random.choice(["lead", "contacted", "confirmed", "confirmed", "recorded", "published", "declined"]),
            "notes": random.choice(["", "Prefers morning recording", "Needs questions in advance", "Available online only", "Wants episode link"]),
        }

    @keyword("Generate Podcast Sponsor")
    def generate_podcast_sponsor(self, show=None, sponsor_name=None, category=None, amount=None, status=None):
        """Generates a podcast sponsorship deal with tier, fee, deliverables and dates."""
        show = show or self.generate_podcast_show()
        category = category or random.choice(self.SPONSOR_CATEGORIES)
        sponsor_name = sponsor_name or f"{random.choice(['Nova', 'Oasis', 'Pulse', 'Falcon', 'Desert', 'Halo', 'Vista'])} {category}"
        fee = round(float(amount), 2) if amount is not None else round(random.uniform(5000, 250000), 2)
        start = date.today() - timedelta(days=random.randint(0, 60))
        duration = random.choice([30, 90, 180, 365])
        end = start + timedelta(days=duration)
        return {
            "sponsorship_id": f"pspn_{secrets.token_hex(4)}",
            "contract_number": f"SP-{random.randint(100000, 999999)}",
            "show_id": show.get("show_id"),
            "show_name": show.get("name"),
            "sponsor_name": sponsor_name,
            "category": category,
            "tier": random.choice(["Title Sponsor", "Presenting Sponsor", "Segment Sponsor", "Mid-Roll Only", "Newsletter Sponsor", "Feed Partner"]),
            "total_value": fee,
            "payment_terms": random.choice(["Monthly", "Quarterly", "Upfront", "Per Episode"]),
            "episodes_count": random.randint(4, 52),
            "ad_reads_per_episode": random.choice([1, 1, 2]),
            "ad_read_length_seconds": random.choice([15, 30, 45, 60]),
            "host_read": random.choice([True, True, False]),
            "deliverables": random.sample(["Pre-roll ad", "Mid-roll ad", "Host mention", "Newsletter feature", "Instagram story", "YouTube banner", "Discount code", "Event activation"], k=random.randint(2, 5)),
            "promo_code": f"{sponsor_name.split()[0].upper()}{random.randint(10, 99)}",
            "discount_percent": random.choice([10, 15, 20, 25]),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_remaining": (end - date.today()).days,
            "exclusive": random.choice([True, False]),
            "payment_status": random.choice(["paid", "paid", "pending", "partial"]),
            "performance_impressions": random.randint(1000, 800000),
            "performance_clicks": random.randint(10, 30000),
            "performance_conversions": random.randint(0, 500),
            "currency": "SAR",
            "status": status or ("active" if end >= date.today() else random.choice(["completed", "expired", "cancelled", "renewal_pending"])),
            "notes": random.choice(["", "Sponsor happy with CTR", "Needs invoice before start", "Renewal discussion scheduled"]),
        }

    @keyword("Generate Podcast Analytics")
    def generate_podcast_analytics(self, episode=None, show=None, period_days=None, report_date=None):
        """Generates podcast analytics with downloads, listeners, completion and platform mix."""
        episode = episode or self.generate_podcast_episode(show=show)
        show = show or {"show_id": episode.get("show_id"), "name": episode.get("show_name")}
        days = int(period_days) if period_days is not None else random.choice([7, 30, 90])
        end = date.fromisoformat(str(report_date)[:10]) if report_date else date.today()
        start = end - timedelta(days=max(1, days))
        downloads = random.randint(0, max(100, days * 5000))
        listeners = int(downloads * random.uniform(0.65, 0.95))
        platforms = random.sample(self.PLATFORMS, k=min(4, len(self.PLATFORMS)))
        shares = [random.uniform(0.1, 0.6) for _ in platforms]
        total_share = sum(shares)
        platform_data = {platform: round(downloads * share / total_share) for platform, share in zip(platforms, shares)}
        completion = round(random.uniform(45, 92), 1)
        return {
            "analytics_id": f"pan_{secrets.token_hex(4)}",
            "report_number": f"AR-{random.randint(100000, 999999)}",
            "show_id": show.get("show_id"),
            "show_name": show.get("name"),
            "episode_id": episode.get("episode_id"),
            "episode_title": episode.get("title"),
            "episode_number": episode.get("episode_number"),
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "period_days": days,
            "downloads": downloads,
            "unique_listeners": listeners,
            "plays_started": int(downloads * random.uniform(1.0, 1.3)),
            "average_completion_percent": completion,
            "average_listen_minutes": round(float(episode.get("duration_seconds", 1800)) / 60.0 * completion / 100.0, 1),
            "subscribers_gained": random.randint(0, max(1, listeners // 10)),
            "subscribers_lost": random.randint(0, 50),
            "net_subscriber_change": random.randint(-50, max(1, listeners // 15)),
            "platform_downloads": platform_data,
            "top_countries": {country: random.randint(10, max(11, downloads // 3)) for country in random.sample(["Saudi Arabia", "UAE", "Egypt", "Jordan", "USA", "UK", "Kuwait", "Qatar"], k=random.randint(2, 4))},
            "top_cities": random.sample(self.CITIES, k=random.randint(2, 4)),
            "age_groups": {group: random.randint(5, 50) for group in random.sample(["18-24", "25-34", "35-44", "45-54", "55+"], k=random.randint(2, 4))},
            "gender_split": {"male": random.randint(30, 70), "female": random.randint(30, 70)},
            "shares": random.randint(0, max(1, downloads // 20)),
            "comments": random.randint(0, 300),
            "website_clicks": random.randint(0, max(1, downloads // 10)),
            "skip_rate_first_60s": round(random.uniform(5, 35), 1),
            "compared_to_previous_percent": round(random.uniform(-25, 40), 1),
            "currency": "SAR",
            "cpm": round(random.uniform(15, 95), 2),
            "ad_revenue": round(downloads / 1000.0 * random.uniform(15, 95), 2),
            "status": random.choice(["final", "final", "preliminary", "audited"]),
        }

    @keyword("Generate Podcast Review")
    def generate_podcast_review(self, show=None, episode=None, reviewer_name=None, rating=None):
        """Generates a listener review with rating, comment, platform and helpful count."""
        show = show or self.generate_podcast_show()
        rating = int(rating) if rating is not None else random.choice([2, 3, 4, 4, 5, 5, 5])
        comments = {
            1: ["Audio quality poor and content off-topic.", "Too many ads."],
            2: ["Some episodes are good but inconsistent.", "Needs better sound editing."],
            3: ["Solid podcast for the commute.", "Good topics but episodes too long."],
            4: ["Very insightful episodes!", "Great guests and natural conversation.", "Love the host's style."],
            5: ["Best podcast in the region!", "Always look forward to new episodes!", "Life-changing conversations!"],
        }
        return {
            "review_id": f"prv_{secrets.token_hex(4)}",
            "show_id": show.get("show_id"),
            "show_name": show.get("name"),
            "episode_id": (episode or {}).get("episode_id"),
            "episode_title": (episode or {}).get("title"),
            "reviewer_name": reviewer_name or self._person(),
            "rating": rating,
            "content_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "audio_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "host_rating": min(5, max(1, rating + random.choice([-1, 0, 0, 1]))),
            "headline": random.choice(["Must listen", "Great show", "Could be better", "Fantastic guests", "Love it", "Average"]),
            "comment": random.choice(comments.get(rating, comments[4])),
            "platform": random.choice(self.PLATFORMS),
            "recommended": rating >= 4,
            "verified_listener": random.choice([True, True, False]),
            "helpful_count": random.randint(0, 200),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 90))),
            "response_from_show": random.choice([None, None, "Thank you for listening!", "We appreciate your feedback."]),
            "status": random.choice(["published", "published", "pending_moderation", "hidden"]),
        }

    @keyword("Generate Podcast Publishing Schedule")
    def generate_podcast_publishing_schedule(self, show=None, episodes_count=None, start_days_from_now=None, status=None):
        """Generates a podcast publishing calendar with upcoming episodes and tasks."""
        show = show or self.generate_podcast_show()
        count = int(episodes_count) if episodes_count is not None else random.randint(2, 6)
        start = date.today() + timedelta(days=int(start_days_from_now) if start_days_from_now is not None else random.choice([1, 2, 3, 7]))
        interval = {"Weekly": 7, "Bi-Weekly": 14, "Twice Weekly": 3, "Daily": 1, "Monthly": 30}.get(show.get("frequency", "Weekly"), 7)
        slots = []
        next_episode = int(show.get("episodes_published", 0)) + 1
        for index in range(count):
            day = start + timedelta(days=index * interval)
            slots.append({"slot_number": index + 1, "episode_number": next_episode + index, "title": random.choice(self.EPISODE_TITLES), "publish_date": day.isoformat(), "publish_time": show.get("publish_time", random.choice(["06:00", "08:00", "12:00", "17:00", "20:00"])), "record_date": (day - timedelta(days=random.randint(2, 10))).isoformat(), "edit_deadline": (day - timedelta(days=random.randint(1, 3))).isoformat(), "guests_count": random.randint(0, 2), "assets_ready": random.choice([True, False]), "status": random.choice(["planned", "recording_due", "editing_due", "scheduled", "ready"])})
        return {
            "schedule_id": f"psch_{secrets.token_hex(4)}",
            "schedule_number": f"SCH-{random.randint(1000, 9999)}",
            "show_id": show.get("show_id"),
            "show_name": show.get("name"),
            "frequency": show.get("frequency", "Weekly"),
            "interval_days": interval,
            "episodes_planned": len(slots),
            "first_publish_date": slots[0]["publish_date"] if slots else None,
            "last_publish_date": slots[-1]["publish_date"] if slots else None,
            "slots": slots,
            "hosting_confirmed": random.choice([True, True, False]),
            "newsletter_ready": random.choice([True, False]),
            "status": status or random.choice(["draft", "active", "active", "needs_attention", "completed", "paused"]),
            "created_at": self._iso(self._now()),
        }
