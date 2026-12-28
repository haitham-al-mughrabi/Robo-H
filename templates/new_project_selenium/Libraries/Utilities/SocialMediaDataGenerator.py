import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SocialMediaDataGenerator:
    """
    Robot Framework library for social-media test data: posts, comments,
    reactions, hashtags, mentions and stories.

    Examples:
    | ${post}= | Generate Social Post |
    | ${comment}= | Generate Social Comment | post=${post} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PLATFORMS = ["X", "Instagram", "TikTok", "LinkedIn", "Facebook", "YouTube", "Snapchat", "Threads"]
    POST_TYPES = ["Text", "Image", "Video", "Carousel", "Reel", "Story", "Live", "Poll"]
    LANGUAGES = ["ar", "en"]
    SENTIMENTS = ["positive", "positive", "neutral", "neutral", "negative"]
    VISIBILITIES = ["public", "public", "public", "followers", "private"]
    REACTION_TYPES = ["like", "love", "laugh", "wow", "sad", "angry", "share", "save"]
    STATUSES = ["draft", "scheduled", "published", "published", "archived", "deleted", "flagged"]
    HASHTAGS = ["#Saudi", "#Riyadh", "#Vision2030", "#Tech", "#Travel", "#Food", "#Sports", "#Business", "#AI", "#Culture"]
    TOPICS = ["New product launch", "Behind the scenes", "Customer story", "Weekly tips", "Event highlights", "Company update", "Giveaway"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Social Platforms")
    def get_social_platforms(self):
        """Returns supported social platforms.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Social Platforms |
        """
        return list(self.PLATFORMS)

    @keyword("Get Post Types")
    def get_post_types(self):
        """Returns supported post types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Post Types |
        """
        return list(self.POST_TYPES)

    @keyword("Generate Social Post")
    def generate_social_post(self, platform=None, post_type=None, status=None, author_id=None):
        """Generates a social post with content, hashtags and engagement metrics.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``post_type`` (default ``None``): Optional post type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``author_id`` (default ``None``): Optional author identifier; generated when omitted.

        Returns:
        Dictionary with keys: ``post_id``, ``platform``, ``post_type``, ``author_id``, ``text``, ``language``, ``hashtags``, ``mentions``, ``media_urls``, ``visibility``, ``status``, ``scheduled_at``, ``published_at``, ``impressions``, ``likes``, ``comments_count``, ``shares``, ``saves``, ``engagement_rate_percent``.

        Example:
        | ${result}= | Generate Social Post |
        """
        platform = platform or random.choice(self.PLATFORMS)
        if platform not in self.PLATFORMS:
            raise ValueError(f"Unsupported platform '{platform}'")
        post_type = post_type or random.choice(self.POST_TYPES)
        if post_type not in self.POST_TYPES:
            raise ValueError(f"Unsupported post_type '{post_type}'")
        topic = random.choice(self.TOPICS)
        language = random.choice(self.LANGUAGES)
        text = f"{topic} #{' #'.join(tag.lstrip('#') for tag in random.sample(self.HASHTAGS, k=random.randint(1, 3)))}"
        published = self._now() - timedelta(hours=random.randint(1, 720))
        impressions = random.randint(100, 500000)
        return {
            "post_id": f"pst_{secrets.token_hex(5)}",
            "platform": platform,
            "post_type": post_type,
            "author_id": author_id or f"acc_{secrets.token_hex(4)}",
            "text": text,
            "language": language,
            "hashtags": random.sample(self.HASHTAGS, k=random.randint(1, 3)),
            "mentions": [f"@user_{secrets.token_hex(2)}" for _ in range(random.randint(0, 2))],
            "media_urls": [f"https://cdn.social.example.com/{secrets.token_hex(4)}.jpg"] if post_type in ("Image", "Video", "Carousel", "Reel", "Story") else [],
            "visibility": random.choice(self.VISIBILITIES),
            "status": status or random.choice(self.STATUSES),
            "scheduled_at": self._iso(self._now() + timedelta(hours=random.randint(1, 72))) if status == "scheduled" else None,
            "published_at": self._iso(published) if status in (None, "published") else None,
            "impressions": impressions,
            "likes": int(impressions * random.uniform(0.01, 0.12)),
            "comments_count": int(impressions * random.uniform(0.001, 0.03)),
            "shares": int(impressions * random.uniform(0.0005, 0.02)),
            "saves": int(impressions * random.uniform(0.0005, 0.015)),
            "engagement_rate_percent": round(random.uniform(0.5, 12.0), 2),
        }

    @keyword("Generate Social Comment")
    def generate_social_comment(self, post=None, sentiment=None):
        """Generates a comment on a social post.

        Arguments:
        - ``post`` (default ``None``): Optional post value; the default or a generated value is used when omitted.
        - ``sentiment`` (default ``None``): Optional sentiment value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``comment_id``, ``post_id``, ``platform``, ``author_id``, ``text``, ``language``, ``sentiment``, ``likes``, ``reply_count``, ``is_reply``, ``created_at``, ``status``.

        Example:
        | ${result}= | Generate Social Comment |
        """
        post = post or self.generate_social_post()
        return {
            "comment_id": f"cmt_{secrets.token_hex(5)}",
            "post_id": post.get("post_id"),
            "platform": post.get("platform"),
            "author_id": f"acc_{secrets.token_hex(4)}",
            "text": random.choice([
                "Great post, thanks for sharing!",
                "This is really helpful.",
                "Where can I learn more?",
                "Amazing initiative!",
                "Not sure I agree with this.",
                "Love the design.",
            ]),
            "language": post.get("language", "en"),
            "sentiment": sentiment or random.choice(self.SENTIMENTS),
            "likes": random.randint(0, 500),
            "reply_count": random.randint(0, 30),
            "is_reply": random.choice([False, False, False, True]),
            "created_at": self._iso(self._now() - timedelta(hours=random.randint(1, 300))),
            "status": random.choice(["published", "published", "published", "hidden", "flagged"]),
        }

    @keyword("Generate Reaction Summary")
    def generate_reaction_summary(self, post=None):
        """Generates a reaction breakdown for a post.

        Arguments:
        - ``post`` (default ``None``): Optional post value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``reaction_id``, ``post_id``, ``platform``, ``total_reactions``, ``breakdown``, ``sentiment``, ``captured_at``.

        Example:
        | ${result}= | Generate Reaction Summary |
        """
        post = post or self.generate_social_post()
        total = int(post.get("likes", random.randint(10, 5000)))
        weights = [random.random() for _ in self.REACTION_TYPES]
        total_weight = sum(weights) or 1.0
        breakdown = {kind: int(total * weight / total_weight) for kind, weight in zip(self.REACTION_TYPES, weights)}
        return {
            "reaction_id": f"rea_{secrets.token_hex(4)}",
            "post_id": post.get("post_id"),
            "platform": post.get("platform"),
            "total_reactions": sum(breakdown.values()),
            "breakdown": breakdown,
            "sentiment": random.choice(self.SENTIMENTS),
            "captured_at": self._iso(self._now()),
        }

    @keyword("Generate Hashtag Trend")
    def generate_hashtag_trend(self, hashtag=None, platform=None):
        """Generates a hashtag trend snapshot.

        Arguments:
        - ``hashtag`` (default ``None``): Optional hashtag value; the default or a generated value is used when omitted.
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``trend_id``, ``hashtag``, ``platform``, ``mentions_24h``, ``mentions_7d``, ``growth_percent``, ``sentiment``, ``top_countries``, ``is_trending``, ``captured_at``.

        Example:
        | ${result}= | Generate Hashtag Trend |
        """
        tag = hashtag or random.choice(self.HASHTAGS)
        if not str(tag).startswith("#"):
            tag = "#" + str(tag)
        return {
            "trend_id": f"trd_{secrets.token_hex(4)}",
            "hashtag": tag,
            "platform": platform or random.choice(self.PLATFORMS),
            "mentions_24h": random.randint(10, 500000),
            "mentions_7d": random.randint(100, 3000000),
            "growth_percent": round(random.uniform(-30, 250), 1),
            "sentiment": random.choice(self.SENTIMENTS),
            "top_countries": random.sample(["Saudi Arabia", "UAE", "Egypt", "USA", "UK", "Japan"], k=random.randint(1, 3)),
            "is_trending": random.choice([True, False]),
            "captured_at": self._iso(self._now()),
        }

    @keyword("Generate Social Mention")
    def generate_social_mention(self, brand="Al Noor", platform=None, sentiment=None):
        """Generates a brand mention record.

        Arguments:
        - ``brand`` (default ``'Al Noor'``): Optional brand override.
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``sentiment`` (default ``None``): Optional sentiment value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``mention_id``, ``brand``, ``platform``, ``author_handle``, ``text``, ``language``, ``sentiment``, ``reach``, ``is_verified_author``, ``mentioned_at``, ``requires_response``.

        Example:
        | ${result}= | Generate Social Mention |
        """
        return {
            "mention_id": f"mnt_{secrets.token_hex(5)}",
            "brand": brand,
            "platform": platform or random.choice(self.PLATFORMS),
            "author_handle": f"@user_{secrets.token_hex(3)}",
            "text": f"Just tried {brand} and it was a great experience. #{' #'.join(tag.lstrip('#') for tag in random.sample(self.HASHTAGS, k=1))}",
            "language": random.choice(self.LANGUAGES),
            "sentiment": sentiment or random.choice(self.SENTIMENTS),
            "reach": random.randint(100, 1000000),
            "is_verified_author": random.choice([True, False]),
            "mentioned_at": self._iso(self._now() - timedelta(hours=random.randint(1, 200))),
            "requires_response": random.choice([True, False]),
        }

    @keyword("Generate Story")
    def generate_story(self, platform=None, author_id=None):
        """Generates a social story with expiry and view metrics.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``author_id`` (default ``None``): Optional author identifier; generated when omitted.

        Returns:
        Dictionary with keys: ``story_id``, ``platform``, ``author_id``, ``media_type``, ``media_url``, ``caption``, ``created_at``, ``expires_at``, ``views``, ``replies``, ``taps_forward``, ``taps_back``, ``exits``, ``status``.

        Example:
        | ${result}= | Generate Story |
        """
        platform = platform or random.choice(self.PLATFORMS)
        created = self._now() - timedelta(hours=random.randint(1, 20))
        return {
            "story_id": f"sto_{secrets.token_hex(5)}",
            "platform": platform,
            "author_id": author_id or f"acc_{secrets.token_hex(4)}",
            "media_type": random.choice(["Image", "Video", "Poll", "Link"]),
            "media_url": f"https://cdn.social.example.com/stories/{secrets.token_hex(4)}.jpg",
            "caption": random.choice(["", "Check this out!", "Swipe up", "Today's update", "Behind the scenes"]),
            "created_at": self._iso(created),
            "expires_at": self._iso(created + timedelta(hours=24)),
            "views": random.randint(10, 100000),
            "replies": random.randint(0, 500),
            "taps_forward": random.randint(0, 1000),
            "taps_back": random.randint(0, 200),
            "exits": random.randint(0, 300),
            "status": random.choice(["active", "active", "expired"]),
        }
