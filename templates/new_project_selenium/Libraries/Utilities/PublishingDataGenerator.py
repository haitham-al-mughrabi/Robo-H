import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class PublishingDataGenerator:
    """
    Robot Framework library for publishing/media test data: publications,
    articles, authors, issues, subscriptions and comments.

    Examples:
    | ${article}= | Generate Article |
    | ${issue}= | Generate Publication Issue |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PUBLICATION_TYPES = ["Newspaper", "Magazine", "Journal", "Blog", "Newsletter", "Book Series"]
    CATEGORIES = ["News", "Business", "Technology", "Sports", "Culture", "Health", "Politics", "Science", "Lifestyle"]
    LANGUAGES = ["Arabic", "English", "French"]
    ARTICLE_STATUSES = ["draft", "review", "scheduled", "published", "published", "archived", "rejected"]
    SUBSCRIPTION_PLANS = ["Digital Monthly", "Digital Annual", "Print Monthly", "Print Annual", "Premium Bundle"]
    SUBSCRIPTION_STATUSES = ["active", "active", "active", "trial", "past_due", "cancelled", "expired"]
    COMMENT_STATUSES = ["pending", "approved", "approved", "approved", "rejected", "flagged"]
    FIRST = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Huda"]
    LAST = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Dosari", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    def _author(self):
        return f"{random.choice(self.FIRST)} {random.choice(self.LAST)}"

    @keyword("Get Publication Types")
    def get_publication_types(self):
        """Returns supported publication types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Publication Types |
        """
        return list(self.PUBLICATION_TYPES)

    @keyword("Get Publishing Categories")
    def get_publishing_categories(self):
        """Returns supported content categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Publishing Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Generate Publication")
    def generate_publication(self, name=None, publication_type=None, category=None, language=None):
        """Generates a publication title record.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``publication_type`` (default ``None``): Optional publication type override; a realistic value is chosen when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``language`` (default ``None``): Optional movie language override.

        Returns:
        Dictionary with keys: ``publication_id``, ``name``, ``publication_type``, ``category``, ``language``, ``frequency``, ``publisher``, ``issn``, ``founded_year``, ``editor_in_chief``, ``status``, ``website``.

        Example:
        | ${result}= | Generate Publication |
        """
        publication_type = publication_type or random.choice(self.PUBLICATION_TYPES)
        if publication_type not in self.PUBLICATION_TYPES:
            raise ValueError(f"Unsupported publication_type '{publication_type}'")
        category = category or random.choice(self.CATEGORIES)
        return {
            "publication_id": f"pub_{secrets.token_hex(4)}",
            "name": name or f"{random.choice(['Al Riyadh', 'Gulf Times', 'Tech Weekly', 'Business Today', 'Desert Journal', 'Culture Review'])} {random.choice(['Daily', 'Weekly', 'Monthly', 'Review'])}",
            "publication_type": publication_type,
            "category": category,
            "language": language or random.choice(self.LANGUAGES),
            "frequency": random.choice(["daily", "weekly", "monthly", "quarterly"]),
            "publisher": random.choice(["Saudi Research and Media", "Gulf Publishing Group", "Al Noor Media", "Riyadh Press"]),
            "issn": f"{random.randint(1000, 9999)}-{random.randint(1000, 9999)}",
            "founded_year": random.randint(1970, 2024),
            "editor_in_chief": self._author(),
            "status": random.choice(["active", "active", "active", "paused", "closed"]),
            "website": f"https://www.{secrets.token_hex(3)}.example.com",
        }

    @keyword("Generate Author")
    def generate_author(self, name=None, publication=None):
        """Generates an author/contributor profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``publication`` (default ``None``): Optional publication value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``author_id``, ``name``, ``email``, ``publication_id``, ``role``, ``specialties``, ``languages``, ``articles_written``, ``joined_at``, ``status``.

        Example:
        | ${result}= | Generate Author |
        """
        publication = publication or self.generate_publication()
        return {
            "author_id": f"auth_{secrets.token_hex(4)}",
            "name": name or self._author(),
            "email": f"author_{secrets.token_hex(3)}@example.com",
            "publication_id": publication.get("publication_id"),
            "role": random.choice(["Staff Writer", "Columnist", "Editor", "Contributor", "Correspondent", "Photographer"]),
            "specialties": random.sample(self.CATEGORIES, k=random.randint(1, 3)),
            "languages": random.sample(self.LANGUAGES, k=random.randint(1, 2)),
            "articles_written": random.randint(0, 2000),
            "joined_at": (date.today() - timedelta(days=random.randint(30, 4000))).isoformat(),
            "status": random.choice(["active", "active", "active", "freelance", "inactive"]),
        }

    @keyword("Generate Article")
    def generate_article(self, publication=None, author=None, category=None, status=None):
        """Generates an article with metadata, word count and publish date.

        Arguments:
        - ``publication`` (default ``None``): Optional publication value; the default or a generated value is used when omitted.
        - ``author`` (default ``None``): Optional author value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``article_id``, ``publication_id``, ``author_id``, ``title``, ``slug``, ``category``, ``tags``, ``summary``, ``word_count``, ``reading_minutes``, ``language``, ``status``, ``published_at``, ``updated_at``, ``view_count``, ``is_premium``, ``featured_image``.

        Example:
        | ${result}= | Generate Article |
        """
        publication = publication or self.generate_publication()
        author = author or self.generate_author(publication=publication)
        category = category or random.choice(self.CATEGORIES)
        words = random.randint(250, 3500)
        published_at = self._now() - timedelta(hours=random.randint(1, 720))
        return {
            "article_id": f"art_{secrets.token_hex(5)}",
            "publication_id": publication.get("publication_id"),
            "author_id": author.get("author_id"),
            "title": random.choice([
                "Saudi Economy Shows Strong Growth",
                "New Technology Hub Opens in Riyadh",
                "How AI Is Changing Retail",
                "Inside the Region's Startup Boom",
                "Climate Action Summit Highlights",
                "Weekend Guide: Events Across the Kingdom",
            ]),
            "slug": f"{secrets.token_hex(4)}-article",
            "category": category,
            "tags": random.sample(self.CATEGORIES, k=random.randint(1, 3)),
            "summary": "A short summary of the article content for preview cards.",
            "word_count": words,
            "reading_minutes": max(1, words // 200),
            "language": publication.get("language", "English"),
            "status": status or random.choice(self.ARTICLE_STATUSES),
            "published_at": self._iso(published_at),
            "updated_at": self._iso(self._now()),
            "view_count": random.randint(0, 250000),
            "is_premium": random.choice([True, False]),
            "featured_image": f"https://cdn.example.com/img/{secrets.token_hex(4)}.jpg",
        }

    @keyword("Generate Publication Issue")
    def generate_publication_issue(self, publication=None, issue_number=None):
        """Generates a publication issue with article list.

        Arguments:
        - ``publication`` (default ``None``): Optional publication value; the default or a generated value is used when omitted.
        - ``issue_number`` (default ``None``): Optional issue number value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``issue_id``, ``publication_id``, ``issue_number``, ``volume``, ``title``, ``issue_date``, ``article_count``, ``page_count``, ``cover_image``, ``status``, ``pdf_url``.

        Example:
        | ${result}= | Generate Publication Issue |
        """
        publication = publication or self.generate_publication()
        number = int(issue_number) if issue_number is not None else random.randint(1, 500)
        article_count = random.randint(3, 20)
        issue_date = date.today() - timedelta(days=random.randint(0, 60))
        return {
            "issue_id": f"iss_{secrets.token_hex(4)}",
            "publication_id": publication.get("publication_id"),
            "issue_number": number,
            "volume": random.randint(1, 60),
            "title": f"{publication.get('name', 'Publication')} Issue {number}",
            "issue_date": issue_date.isoformat(),
            "article_count": article_count,
            "page_count": random.randint(8, 120),
            "cover_image": f"https://cdn.example.com/covers/{secrets.token_hex(4)}.jpg",
            "status": random.choice(["planned", "published", "published", "archived"]),
            "pdf_url": f"https://cdn.example.com/issues/{secrets.token_hex(4)}.pdf",
        }

    @keyword("Generate Publishing Subscription")
    def generate_publishing_subscription(self, publication=None, plan=None, status=None):
        """Generates a reader subscription with pricing and renewal date.

        Arguments:
        - ``publication`` (default ``None``): Optional publication value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``publication_id``, ``subscriber_name``, ``subscriber_email``, ``plan``, ``price``, ``currency``, ``status``, ``start_date``, ``renewal_date``, ``auto_renew``, ``payment_method``.

        Example:
        | ${result}= | Generate Publishing Subscription |
        """
        publication = publication or self.generate_publication()
        plan = plan or random.choice(self.SUBSCRIPTION_PLANS)
        prices = {"Digital Monthly": 29.0, "Digital Annual": 290.0, "Print Monthly": 49.0, "Print Annual": 490.0, "Premium Bundle": 69.0}
        start = date.today() - timedelta(days=random.randint(0, 180))
        months = 12 if "Annual" in plan else 1
        return {
            "subscription_id": f"psub_{secrets.token_hex(5)}",
            "publication_id": publication.get("publication_id"),
            "subscriber_name": self._author(),
            "subscriber_email": f"reader_{secrets.token_hex(3)}@example.com",
            "plan": plan,
            "price": prices.get(plan, 29.0),
            "currency": "SAR",
            "status": status or random.choice(self.SUBSCRIPTION_STATUSES),
            "start_date": start.isoformat(),
            "renewal_date": (start + timedelta(days=30 * months)).isoformat(),
            "auto_renew": random.choice([True, False]),
            "payment_method": random.choice(["card", "mada", "apple_pay", "bank_transfer"]),
        }

    @keyword("Generate Comment")
    def generate_comment(self, article=None, status=None):
        """Generates a reader comment on an article.

        Arguments:
        - ``article`` (default ``None``): Optional article value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``comment_id``, ``article_id``, ``article_title``, ``author_name``, ``author_email``, ``body``, ``status``, ``likes``, ``replies``, ``created_at``.

        Example:
        | ${result}= | Generate Comment |
        """
        article = article or self.generate_article()
        return {
            "comment_id": f"cmt_{secrets.token_hex(5)}",
            "article_id": article.get("article_id"),
            "article_title": article.get("title"),
            "author_name": self._author(),
            "author_email": f"commenter_{secrets.token_hex(3)}@example.com",
            "body": random.choice([
                "Great article, very informative.",
                "Thanks for sharing this update.",
                "I disagree with some points but good read.",
                "Looking forward to more coverage on this topic.",
                "Well written and balanced.",
            ]),
            "status": status or random.choice(self.COMMENT_STATUSES),
            "likes": random.randint(0, 500),
            "replies": random.randint(0, 20),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 240))),
        }
