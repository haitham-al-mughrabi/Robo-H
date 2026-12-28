import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class NewspaperDataGenerator:
    """
    Robot Framework library for newspaper/newsroom test data: journalists,
    articles, editions, ad bookings, subscriptions, distribution and comments.

    Examples:
    | ${article}= | Generate News Article | section="Business" |
    | ${edition}= | Generate Newspaper Edition | edition_date=2026-12-28 |
    | ${subscription}= | Generate Newspaper Subscription |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SECTIONS = ["Front Page", "Local News", "Business", "Sports", "Culture", "Opinion", "Technology", "Health", "Education", "World", "Lifestyle", "Travel", "Entertainment", "Investigations"]
    ARTICLE_TYPES = ["News", "Feature", "Opinion", "Analysis", "Interview", "Photo Essay", "Editorial", "Review", "Investigative", "Brief"]
    LANGUAGES = ["Arabic", "English", "Bilingual"]
    EDITIONS = ["Print", "Digital", "Weekend", "Special", "Evening", "Weekly Magazine"]
    AD_CATEGORIES = ["Banking", "Real Estate", "Automotive", "Retail", "Government", "Telecom", "Healthcare", "Education", "Travel", "Events", "FMCG", "Energy"]
    SUBSCRIPTION_PLANS = {"Digital Monthly": (29, "Digital"), "Digital Annual": (290, "Digital"), "Print Daily": (120, "Print"), "Print+Digital": (180, "Bundle"), "Weekend Print": (60, "Print"), "Corporate": (1200, "Bundle")}
    STATUSES = ["draft", "submitted", "editing", "review", "approved", "scheduled", "published", "published", "archived", "rejected", "retracted"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "Abha", "Tabuk"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari"]
    HEADLINES = [
        "Riyadh announces new investment zones", "Saudi tech startups raise record funding", "Jeddah port expansion completed ahead of schedule",
        "New metro line accelerates urban growth", "Economy shows strong Q4 performance", "National football team prepares for regional cup",
        "Cultural festival opens in AlUla", "Healthcare initiative expands across regions", "Tourism sector sees record winter visitors",
        "Universities launch AI research partnership", "Real estate market stabilizes in major cities", "New environmental rules for construction",
        "Startup ecosystem drives job growth", "Art exhibition celebrates local talent", "Energy transition plan unveiled",
    ]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(NewspaperDataGenerator.FIRST_NAMES)} {random.choice(NewspaperDataGenerator.LAST_NAMES)}"

    @keyword("Get News Sections")
    def get_news_sections(self):
        """Returns supported newspaper/news site sections.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get News Sections |
        """
        return list(self.SECTIONS)

    @keyword("Get Article Types")
    def get_article_types(self):
        """Returns supported article/content types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Article Types |
        """
        return list(self.ARTICLE_TYPES)

    @keyword("Generate Journalist")
    def generate_journalist(self, name=None, specialty=None, experience_years=None, city=None, status=None):
        """Generates a journalist profile with beat/specialty, portfolio, articles and employment details.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``journalist_id``, ``employee_number``, ``name``, ``email``, ``phone``, ``city``, ``beat``, ``beats``, ``experience_years``, ``role``, ``languages``, ``education``, ``awards``, ``articles_published``, ``social_followers``, ``twitter_handle``, ``specializations``, ``press_card_number``, ``press_card_expiry``, ``status``, ``joined_date``.

        Example:
        | ${result}= | Generate Journalist |
        """
        specialty = specialty or random.choice(self.SECTIONS)
        if specialty not in self.SECTIONS:
            specialty = random.choice(self.SECTIONS)
        years = int(experience_years) if experience_years is not None else random.randint(1, 30)
        name = name or self._person()
        return {
            "journalist_id": f"jrn_{secrets.token_hex(4)}",
            "employee_number": f"J-{random.randint(1000, 9999)}",
            "name": name,
            "email": f"journalist_{secrets.token_hex(3)}@example.sa",
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "city": city or random.choice(self.CITIES),
            "beat": specialty,
            "beats": list(dict.fromkeys([specialty] + random.sample(self.SECTIONS, k=random.randint(1, 2)))),
            "experience_years": years,
            "role": random.choice(["Reporter", "Senior Reporter", "Correspondent", "Editor", "Columnist", "Photojournalist", "Data Journalist", "Bureau Chief"]),
            "languages": random.sample(["Arabic", "English", "French"], k=random.randint(1, 2)),
            "education": random.choice(["Journalism Degree", "Media Diploma", "Bachelor of Arts", "Master in Communication", "Law + Journalism"]),
            "awards": random.sample(["Best Investigative Report", "Media Excellence Award", "Young Journalist Award", "None"], k=random.randint(1, 2)),
            "articles_published": random.randint(0, 3000),
            "social_followers": random.randint(100, 250000),
            "twitter_handle": f"@{name.split()[0].lower()}{random.randint(1, 99)}",
            "specializations": random.sample(["Investigative", "Data journalism", "Business", "Sports", "Culture", "Technology", "Health", "Local affairs"], k=random.randint(1, 3)),
            "press_card_number": f"PC-{random.randint(100000, 999999)}",
            "press_card_expiry": (date.today() + timedelta(days=random.randint(-30, 730))).isoformat(),
            "status": status or random.choice(["active", "active", "active", "freelance", "on_leave", "inactive"]),
            "joined_date": (date.today() - timedelta(days=random.randint(30, 4000))).isoformat(),
        }

    @keyword("Generate News Article")
    def generate_news_article(self, headline=None, section=None, article_type=None, author=None, publish_days_from_now=None, status=None):
        """Generates a news article with headline, body, author, tags, media and status.

        Arguments:
        - ``headline`` (default ``None``): Optional headline value; the default or a generated value is used when omitted.
        - ``section`` (default ``None``): Optional section value; the default or a generated value is used when omitted.
        - ``article_type`` (default ``None``): Optional article type override; a realistic value is chosen when omitted.
        - ``author`` (default ``None``): Optional author value; the default or a generated value is used when omitted.
        - ``publish_days_from_now`` (default ``None``): Optional day offset/value for publish days from now; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``article_id``, ``article_code``, ``headline``, ``sub_headline``, ``section``, ``article_type``, ``language``, ``author_id``, ``author_name``, ``photographer``, ``editor``, ``summary``, ``body``, ``word_count``, ``reading_minutes``, ``created_at``, ``submitted_at``, ``publish_date``, ``publish_time``, ``edition``, ``page_number``, ``urgency``, ``is_breaking``, ``is_exclusive``, ``is_opinion``, ``is_sponsored``, ``tags``, ``location``, ``featured_image``, ``gallery_images``, ``video_url``, ``sources_count``, ``fact_check_status``, ``comments_enabled``, ``comments_count``, ``views``, ``shares``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate News Article |
        """
        section = section or random.choice(self.SECTIONS)
        if section not in self.SECTIONS:
            section = random.choice(self.SECTIONS)
        article_type = article_type or random.choice(self.ARTICLE_TYPES)
        if article_type not in self.ARTICLE_TYPES:
            article_type = "News"
        author = author or (self.generate_journalist().get("name") if not isinstance(author, dict) else author.get("name"))
        headline = headline or random.choice(self.HEADLINES)
        publish = date.today() + timedelta(days=int(publish_days_from_now) if publish_days_from_now is not None else random.choice([-7, -1, 0, 0, 1, 2, 3]))
        words = random.randint(150, 2500)
        created = publish - timedelta(days=random.randint(0, 3))
        return {
            "article_id": f"art_{secrets.token_hex(5)}",
            "article_code": f"ART-{publish.year}-{random.randint(100000, 999999)}",
            "headline": headline,
            "sub_headline": random.choice(["", "Experts weigh in on the latest developments", "Officials outline next steps", "Local reactions and analysis", "Key figures behind the story"]),
            "section": section,
            "article_type": article_type,
            "language": random.choice(self.LANGUAGES),
            "author_id": author.get("journalist_id") if isinstance(author, dict) else f"jrn_{secrets.token_hex(3)}",
            "author_name": author.get("name") if isinstance(author, dict) else str(author or self._person()),
            "photographer": self._person(),
            "editor": self._person(),
            "summary": f"{headline}. A detailed looks at what it means and what happens next.",
            "body": " ".join([f"This is paragraph {i + 1} of the report covering {headline.lower()} with background, quotes and analysis." for i in range(random.randint(3, 8))]),
            "word_count": words,
            "reading_minutes": max(1, round(words / 220)),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
            "submitted_at": self._iso(self._now() - timedelta(days=(date.today() - created).days)) if publish <= date.today() else None,
            "publish_date": publish.isoformat(),
            "publish_time": random.choice(["06:00", "08:00", "12:00", "15:00", "18:00", "20:00"]),
            "edition": random.choice(self.EDITIONS),
            "page_number": random.randint(1, 48) if random.random() < 0.7 else None,
            "urgency": random.choice(["normal", "normal", "normal", "breaking", "exclusive"]),
            "is_breaking": False,
            "is_exclusive": False,
            "is_opinion": article_type in ("Opinion", "Editorial", "Review"),
            "is_sponsored": random.choice([False, False, False, True]),
            "tags": random.sample(["Riyadh", "Saudi", "Economy", "Investment", "Technology", "Sports", "Culture", "Health", "Education", "Real Estate", "Tourism", "AI"], k=random.randint(2, 5)),
            "location": random.choice(self.CITIES),
            "featured_image": f"https://cdn.news.example.com/images/{secrets.token_hex(4)}.jpg",
            "gallery_images": random.randint(0, 8),
            "video_url": f"https://cdn.news.example.com/video/{secrets.token_hex(3)}.mp4" if random.random() < 0.25 else None,
            "sources_count": random.randint(1, 6),
            "fact_check_status": random.choice(["verified", "verified", "pending", "correction_requested"]),
            "comments_enabled": random.choice([True, True, False]),
            "comments_count": random.randint(0, 500) if publish <= date.today() else 0,
            "views": random.randint(0, 500000) if publish <= date.today() else 0,
            "shares": random.randint(0, 5000) if publish <= date.today() else 0,
            "status": status or random.choice(self.STATUSES),
            "notes": random.choice(["", "Needs legal review", "Sensitive names withheld", "Follow-up planned", "Top story candidate"]),
        }

    @keyword("Generate Newspaper Edition")
    def generate_newspaper_edition(self, edition_name=None, edition_date=None, edition_type=None, pages=None, status=None):
        """Generates a newspaper edition with date, page plan, articles, circulation and budget.

        Arguments:
        - ``edition_name`` (default ``None``): Optional edition name override; a realistic value is chosen when omitted.
        - ``edition_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``edition_type`` (default ``None``): Optional edition type override; a realistic value is chosen when omitted.
        - ``pages`` (default ``None``): Optional pages value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``edition_id``, ``edition_code``, ``name``, ``edition_type``, ``edition_date``, ``day_of_week``, ``total_pages``, ``news_pages``, ``ad_pages``, ``classified_pages``, ``sections``, ``lead_headline``, ``articles``, ``articles_count``, ``photographers``, ``editors_on_duty``, ``print_run``, ``print_copies``, ``copies_sold``, ``returned_copies``, ``digital_readers``, ``subscribers_served``, ``printing_press``, ``deadline``, ``published_at``, ``ad_revenue``, ``print_cost``, ``currency``, ``corrections_count``, ``status``, ``notes``, ``article_id``, ``headline``, ``section``, ``author_name``, ``page_number``.

        Example:
        | ${result}= | Generate Newspaper Edition |
        """
        day = date.fromisoformat(str(edition_date)[:10]) if edition_date else date.today() + timedelta(days=random.choice([-7, 0, 1, 2]))
        edition_type = edition_type or random.choice(self.EDITIONS)
        if edition_type not in self.EDITIONS:
            edition_type = "Print"
        page_count = int(pages) if pages is not None else random.choice([16, 24, 32, 40, 48, 56, 64, 80])
        articles = [self.generate_news_article(section=random.choice(self.SECTIONS)) for _ in range(random.randint(4, 10))]
        ad_pages = int(page_count * random.uniform(0.2, 0.45))
        print_copies = random.randint(20000, 350000)
        return {
            "edition_id": f"edt_{secrets.token_hex(4)}",
            "edition_code": f"ED-{day.strftime('%y%m%d')}-{random.randint(10, 99)}",
            "name": edition_name or f"{random.choice(['Riyadh Daily', 'Al Noor', 'Arab News', 'Saudi Gazette', 'Gulf Times', 'Morning Post'])} {edition_type} Edition",
            "edition_type": edition_type,
            "edition_date": day.isoformat(),
            "day_of_week": day.strftime("%A"),
            "total_pages": page_count,
            "news_pages": page_count - ad_pages - random.randint(1, 4),
            "ad_pages": ad_pages,
            "classified_pages": max(1, page_count - ad_pages - random.randint(10, 25)) if page_count > 32 else 0,
            "sections": random.sample(self.SECTIONS, k=random.randint(4, 8)),
            "lead_headline": articles[0]["headline"] if articles else None,
            "articles": [{"article_id": a["article_id"], "headline": a["headline"], "section": a["section"], "author_name": a["author_name"], "page_number": random.randint(1, page_count)} for a in articles],
            "articles_count": len(articles),
            "photographers": [self._person() for _ in range(random.randint(1, 4))],
            "editors_on_duty": [self._person() for _ in range(random.randint(2, 5))],
            "print_run": print_copies,
            "print_copies": print_copies,
            "copies_sold": random.randint(int(print_copies * 0.4), print_copies),
            "returned_copies": random.randint(0, int(print_copies * 0.2)),
            "digital_readers": random.randint(1000, 400000),
            "subscribers_served": random.randint(500, 80000),
            "printing_press": random.choice(["Press 1", "Press 2", "Outsourced - Al Noor Print", "Outsourced - Gulf Press", "Regional Plant"]),
            "deadline": f"{day.isoformat()}T23:30:00+03:00",
            "published_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))) if day <= date.today() else None,
            "ad_revenue": round(random.uniform(15000, 450000), 2),
            "print_cost": round(print_copies * random.uniform(0.4, 1.5), 2),
            "currency": "SAR",
            "corrections_count": random.randint(0, 3),
            "status": status or random.choice(["planning", "layout", "proofing", "approved", "printing", "published", "published", "archived"]),
            "notes": random.choice(["", "Special weekend supplement", "Election coverage", "Sport finals pullout", "Late ad change"]),
        }

    @keyword("Generate Newspaper Ad Booking")
    def generate_newspaper_ad_booking(self, advertiser=None, category=None, edition=None, size=None, status=None):
        """Generates a print/digital ad booking with size, rate, discount, VAT and placement.

        Arguments:
        - ``advertiser`` (default ``None``): Optional advertiser value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``edition`` (default ``None``): Optional edition value; the default or a generated value is used when omitted.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_number``, ``advertiser``, ``category``, ``agency``, ``edition_id``, ``edition_name``, ``placement``, ``size``, ``color``, ``insertions``, ``start_date``, ``end_date``, ``days``, ``section``, ``rate_per_insertion``, ``gross_amount``, ``discount_percent``, ``discount``, ``net_amount``, ``vat``, ``total``, ``currency``, ``creative_received``, ``creative_deadline``, ``payment_terms``, ``payment_status``, ``account_manager``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Newspaper Ad Booking |
        """
        advertiser = advertiser or f"{random.choice(['Nova', 'Oasis', 'Falcon', 'Gulf', 'Desert', 'Halo'])} {category or random.choice(self.AD_CATEGORIES)}"
        category = category or random.choice(self.AD_CATEGORIES)
        edition = edition or self.generate_newspaper_edition()
        sizes = [("Full Page", 45000), ("Half Page", 24000), ("Quarter Page", 13000), ("Strip", 6500), ("Front Page Strips", 18000), ("Digital Banner", 15000), ("Newsletter Banner", 8000)]
        if size:
            found = next((s for s in sizes if str(size).lower() in s[0].lower()), None) or (str(size), random.uniform(5000, 50000))
            size_name, base_rate = found
        else:
            size_name, base_rate = random.choice(sizes)
        insertions = random.randint(1, 12)
        rate = round(base_rate * random.uniform(0.9, 1.15), 2)
        gross = round(rate * insertions, 2)
        discount_pct = random.choice([0, 0, 5, 10, 15, 20])
        discount = round(gross * discount_pct / 100.0, 2)
        net = round(gross - discount, 2)
        vat = round(net * 0.15, 2)
        start = date.today() + timedelta(days=random.choice([1, 2, 3, 7]))
        return {
            "booking_id": f"adb_{secrets.token_hex(4)}",
            "booking_number": f"AB-{start.year}-{random.randint(10000, 99999)}",
            "advertiser": advertiser,
            "category": category,
            "agency": random.choice(["Direct", "Media Agency A", "Media Agency B", "GroupM", "Publicis", "Omnicom", "Local Agency"]),
            "edition_id": edition.get("edition_id"),
            "edition_name": edition.get("name"),
            "placement": size_name,
            "size": size_name,
            "color": random.choice(["Full Color", "Black & White", "Spot Color", "Front Page Color"]),
            "insertions": insertions,
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=random.randint(1, 30))).isoformat(),
            "days": random.sample(["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], k=random.randint(1, 5)),
            "section": random.choice(self.SECTIONS),
            "rate_per_insertion": rate,
            "gross_amount": gross,
            "discount_percent": discount_pct,
            "discount": discount,
            "net_amount": net,
            "vat": vat,
            "total": round(net + vat, 2),
            "currency": "SAR",
            "creative_received": random.choice([True, True, False]),
            "creative_deadline": (start - timedelta(days=random.choice([1, 2, 3]))).isoformat(),
            "payment_terms": random.choice(["Prepaid", "Net 30", "Net 45", "Agency 60 days"]),
            "payment_status": random.choice(["paid", "paid", "invoiced", "pending", "overdue"]),
            "account_manager": self._person(),
            "status": status or random.choice(["booked", "booked", "confirmed", "creative_pending", "published", "published", "completed", "cancelled"]),
            "notes": random.choice(["", "Premium position required", "Sponsor of sports page", "Needs Arabic creative", "Discount approved"]),
        }

    @keyword("Generate Newspaper Subscription")
    def generate_newspaper_subscription(self, subscriber_name=None, plan=None, start_days_ago=None, city=None, status=None):
        """Generates a print/digital subscription with plan, price, dates, delivery and status.

        Arguments:
        - ``subscriber_name`` (default ``None``): Optional subscriber name override; a realistic value is chosen when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``start_days_ago`` (default ``None``): Optional number of days before today when the record started.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``subscriber_name``, ``subscriber_phone``, ``email``, ``city``, ``delivery_address``, ``plan``, ``channel``, ``price``, ``currency``, ``billing_cycle``, ``start_date``, ``end_date``, ``days_until_expiry``, ``auto_renew``, ``payment_method``, ``payment_status``, ``delivery_days``, ``delivery_time``, ``vacation_hold``, ``digital_access``, ``print_access``, ``renewal_reminders_sent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Newspaper Subscription |
        """
        subscriber_name = subscriber_name or self._person()
        plan = plan or random.choice(list(self.SUBSCRIPTION_PLANS.keys()))
        if plan not in self.SUBSCRIPTION_PLANS:
            plan = "Digital Monthly"
        price, channel = self.SUBSCRIPTION_PLANS[plan]
        start = date.today() - timedelta(days=int(start_days_ago) if start_days_ago is not None else random.randint(0, 300))
        period_days = 365 if "Annual" in plan else (30 if "Monthly" in plan else 30)
        end = start + timedelta(days=period_days)
        days_left = (end - date.today()).days
        return {
            "subscription_id": f"nsub_{secrets.token_hex(4)}",
            "subscription_number": f"NS-{random.randint(100000, 999999)}",
            "subscriber_name": subscriber_name,
            "subscriber_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"reader_{secrets.token_hex(3)}@example.sa",
            "city": city or random.choice(self.CITIES),
            "delivery_address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {city or random.choice(self.CITIES)}",
            "plan": plan,
            "channel": channel,
            "price": float(price),
            "currency": "SAR",
            "billing_cycle": "Monthly" if period_days <= 31 else "Annual",
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "days_until_expiry": days_left,
            "auto_renew": random.choice([True, True, False]),
            "payment_method": random.choice(["Mada", "Apple Pay", "STC Pay", "Credit Card", "Bank Transfer", "Cash"]),
            "payment_status": random.choice(["paid", "paid", "pending", "overdue"]),
            "delivery_days": random.sample(["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], k=random.randint(1, 7)) if channel != "Digital" else [],
            "delivery_time": random.choice(["06:00", "07:00", "08:00"]) if channel != "Digital" else None,
            "vacation_hold": random.choice([False, False, False, True]),
            "digital_access": channel in ("Digital", "Bundle"),
            "print_access": channel in ("Print", "Bundle"),
            "renewal_reminders_sent": random.randint(0, 3),
            "status": status or ("active" if days_left >= 0 else random.choice(["expired", "cancelled", "paused", "pending_payment"])),
            "notes": random.choice(["", "Gift subscription", "Student discount", "Office bulk subscription", "Deliver with Al Noor Daily"]),
        }

    @keyword("Generate Newspaper Distribution Record")
    def generate_newspaper_distribution_record(self, edition=None, city=None, route=None, distributor_name=None, status=None):
        """Generates a newspaper distribution route with copies, drops, returns and status.

        Arguments:
        - ``edition`` (default ``None``): Optional edition value; the default or a generated value is used when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``route`` (default ``None``): Optional route value; the default or a generated value is used when omitted.
        - ``distributor_name`` (default ``None``): Optional distributor name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``distribution_id``, ``distribution_number``, ``edition_id``, ``edition_name``, ``edition_date``, ``city``, ``route``, ``distributor_name``, ``vehicle``, ``copies_loaded``, ``stops_planned``, ``stops_completed``, ``stops``, ``copies_delivered``, ``copies_returned``, ``copies_damaged``, ``subscriber_copies``, ``retail_copies``, ``office_copies``, ``start_time``, ``end_time``, ``distance_km``, ``fuel_cost``, ``currency``, ``complaints``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Newspaper Distribution Record |
        """
        edition = edition or self.generate_newspaper_edition()
        city = city or random.choice(self.CITIES)
        distributor_name = distributor_name or self._person()
        copies = random.randint(200, 12000)
        drops = [{"stop": index + 1, "location": random.choice(["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "King Fahd Road", "Olaya Street"]) + " " + random.choice(["Mart", "Cafe", "Hotel", "Office", "School", "Hospital", "Newsstand"]), "copies": random.randint(5, 300), "delivered": random.choice([True, True, True, False]), "time": f"{random.randint(5, 10):02d}:{random.choice(['00', '15', '30', '45'])}"} for index in range(random.randint(3, 8))]
        delivered = sum(d["copies"] for d in drops if d["delivered"])
        returned = random.randint(0, max(1, delivered // 10))
        return {
            "distribution_id": f"ndst_{secrets.token_hex(4)}",
            "distribution_number": f"DIST-{date.today().strftime('%y%m%d')}-{random.randint(10, 99)}",
            "edition_id": edition.get("edition_id"),
            "edition_name": edition.get("name"),
            "edition_date": edition.get("edition_date"),
            "city": city,
            "route": route or f"Route {random.choice(['A', 'B', 'C', 'D', 'E'])}{random.randint(1, 20)}",
            "distributor_name": distributor_name,
            "vehicle": random.choice(["Van 1", "Van 2", "Pickup 1", "Motorbike 1", "Truck 1"]),
            "copies_loaded": copies,
            "stops_planned": len(drops),
            "stops_completed": sum(1 for d in drops if d["delivered"]),
            "stops": drops,
            "copies_delivered": delivered,
            "copies_returned": returned,
            "copies_damaged": random.randint(0, 20),
            "subscriber_copies": int(copies * random.uniform(0.3, 0.7)),
            "retail_copies": int(copies * random.uniform(0.2, 0.5)),
            "office_copies": int(copies * random.uniform(0.05, 0.2)),
            "start_time": random.choice(["04:30", "05:00", "05:30", "06:00"]),
            "end_time": random.choice(["07:30", "08:00", "09:00", "10:00"]),
            "distance_km": round(random.uniform(5, 120), 1),
            "fuel_cost": round(random.uniform(15, 180), 2),
            "currency": "SAR",
            "complaints": random.randint(0, 5),
            "status": status or random.choice(["planned", "loading", "in_transit", "completed", "completed", "delayed", "cancelled"]),
            "notes": random.choice(["", "Road closure on route", "Extra copies for hotel", "Late press release", "Missing 5 copies at stop 3"]),
        }

    @keyword("Generate Article Comment")
    def generate_article_comment(self, article=None, author_name=None, status=None):
        """Generates a reader comment on an article with moderation status and replies.

        Arguments:
        - ``article`` (default ``None``): Optional article value; the default or a generated value is used when omitted.
        - ``author_name`` (default ``None``): Optional author name override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``comment_id``, ``article_id``, ``article_headline``, ``author_name``, ``email``, ``comment``, ``replies_count``, ``likes``, ``dislikes``, ``reported_count``, ``created_at``, ``moderated_at``, ``moderator_name``, ``moderation_reason``, ``status``.

        Example:
        | ${result}= | Generate Article Comment |
        """
        article = article or self.generate_news_article()
        commenter = author_name or self._person()
        created = self._now() - timedelta(hours=random.randint(1, 240))
        return {
            "comment_id": f"cmt_{secrets.token_hex(4)}",
            "article_id": article.get("article_id"),
            "article_headline": article.get("headline"),
            "author_name": commenter,
            "email": f"reader_{secrets.token_hex(3)}@example.sa",
            "comment": random.choice(["Great reporting, thank you!", "This is an important topic for the region.", "I disagree with some points in this article.", "More details would be helpful.", "Excellent analysis.", "When will there be a follow-up?"]),
            "replies_count": random.randint(0, 12),
            "likes": random.randint(0, 200),
            "dislikes": random.randint(0, 30),
            "reported_count": random.randint(0, 3) if random.random() < 0.2 else 0,
            "created_at": self._iso(created),
            "moderated_at": self._iso(created + timedelta(minutes=random.randint(1, 120))) if random.random() < 0.7 else None,
            "moderator_name": self._person() if random.random() < 0.7 else None,
            "moderation_reason": random.choice(["Clean", "Clean", "Off-topic", "Spam", "Abusive language", "Requires verification"]) if random.random() < 0.8 else None,
            "status": status or random.choice(["published", "published", "published", "pending_moderation", "hidden", "rejected", "removed"]),
        }

    @keyword("Generate Newspaper Delivery Complaint")
    def generate_newspaper_delivery_complaint(self, subscription=None, complaint_type=None, status=None):
        """Generates a newspaper delivery complaint with issue, resolution and compensation.

        Arguments:
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``complaint_type`` (default ``None``): Optional complaint type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``complaint_id``, ``complaint_number``, ``subscription_id``, ``subscription_number``, ``subscriber_name``, ``subscriber_phone``, ``city``, ``complaint_type``, ``description``, ``received_at``, ``channel``, ``priority``, ``assigned_to``, ``resolved``, ``resolved_at``, ``resolution``, ``compensation_amount``, ``currency``, ``escalated``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Newspaper Delivery Complaint |
        """
        subscription = subscription or self.generate_newspaper_subscription()
        complaint_type = complaint_type or random.choice(["Late delivery", "Missing newspaper", "Wrong edition", "Damaged copy", "Delivered to wrong address", "Vacation hold not applied", "Payment issue", "Subscription not activated"])
        received = self._now() - timedelta(hours=random.randint(1, 72))
        resolved = random.choice([True, True, False])
        return {
            "complaint_id": f"ncmpl_{secrets.token_hex(4)}",
            "complaint_number": f"COMP-{received.year}-{random.randint(10000, 99999)}",
            "subscription_id": subscription.get("subscription_id"),
            "subscription_number": subscription.get("subscription_number"),
            "subscriber_name": subscription.get("subscriber_name"),
            "subscriber_phone": subscription.get("subscriber_phone"),
            "city": subscription.get("city"),
            "complaint_type": complaint_type,
            "description": f"{complaint_type} reported for {subscription.get('plan')} subscription.",
            "received_at": self._iso(received),
            "channel": random.choice(["Phone", "WhatsApp", "Email", "Website", "App", "Social Media"]),
            "priority": random.choice(["normal", "normal", "high", "urgent"]),
            "assigned_to": self._person(),
            "resolved": resolved,
            "resolved_at": self._iso(received + timedelta(hours=random.randint(1, 24))) if resolved else None,
            "resolution": random.choice(["Replacement copy delivered", "Delivery time corrected", "Credit applied", "Address updated", "Vacation hold applied", "No issue found", "Pending investigation"]) if resolved else None,
            "compensation_amount": round(random.uniform(0, 150), 2) if resolved and random.random() < 0.4 else 0.0,
            "currency": "SAR",
            "escalated": random.choice([False, False, False, True]),
            "status": status or ("resolved" if resolved else random.choice(["open", "open", "in_progress", "escalated", "closed"])),
            "notes": random.choice(["", "Carrier informed", "Customer satisfied", "Follow up next week"]),
        }
