import random
import secrets
from datetime import date, datetime, timedelta, timezone
from urllib.parse import urlencode, urlparse, urlunparse, parse_qsl
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class MarketingDataGenerator:
    """
    Robot Framework library for marketing/campaign test data: UTM URLs,
    campaigns, ad clicks, leads, segments and email campaign metrics.

    Examples:
    | ${url}= | Generate UTM URL | base_url=https://shop.example.com |
    | ${campaign}= | Generate Campaign | channel=email |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CHANNELS = ["google", "facebook", "instagram", "linkedin", "x", "email", "tiktok", "snapchat"]
    OBJECTIVES = ["awareness", "traffic", "conversion", "retargeting", "lead_generation"]
    LEAD_STATUSES = ["new", "new", "contacted", "qualified", "converted", "lost"]
    MEDIUMS = {"email": "email", "google": "cpc", "facebook": "social", "instagram": "social", "linkedin": "social", "x": "social", "tiktok": "social", "snapchat": "social"}
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Huda"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Dosari", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    def _slug(self, text):
        return "".join(ch.lower() if ch.isalnum() else "-" for ch in str(text)).strip("-").replace("--", "-")

    @keyword("Get Marketing Channels")
    def get_marketing_channels(self):
        """Returns supported marketing channels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Marketing Channels |
        """
        return list(self.CHANNELS)

    @keyword("Generate UTM URL")
    def generate_utm_url(
        self,
        base_url="https://example.com",
        source=None,
        medium=None,
        campaign=None,
        term=None,
        content=None,
    ):
        """Builds a URL with UTM query parameters (existing params are preserved).

        Arguments:
        - ``base_url`` (default ``'https://example.com'``): Optional base url value; the default or a generated value is used when omitted.
        - ``source`` (default ``None``): Optional source value; the default or a generated value is used when omitted.
        - ``medium`` (default ``None``): Optional medium value; the default or a generated value is used when omitted.
        - ``campaign`` (default ``None``): Optional campaign value; the default or a generated value is used when omitted.
        - ``term`` (default ``None``): Optional term value; the default or a generated value is used when omitted.
        - ``content`` (default ``None``): Optional content value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate UTM URL |
        """
        channel = source or random.choice(self.CHANNELS)
        campaign = campaign or f"{random.choice(['spring', 'summer', 'winter', 'launch', 'retention'])}-{random.randint(2024, 2030)}"
        params = parse_qsl(urlparse(str(base_url)).query)
        utm = {
            "utm_source": channel,
            "utm_medium": medium or self.MEDIUMS.get(channel, "cpc"),
            "utm_campaign": campaign,
        }
        if term is not None:
            utm["utm_term"] = term
        if content is not None:
            utm["utm_content"] = content
        merged = dict(params)
        merged.update(utm)
        rebuilt = urlparse(str(base_url))._replace(query=urlencode(merged))
        return urlunparse(rebuilt)

    @keyword("Generate Campaign")
    def generate_campaign(self, name=None, channel=None, objective=None, budget=None, currency="SAR"):
        """Generates a marketing campaign dictionary with UTM metadata.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``channel`` (default ``None``): Optional channel value; the default or a generated value is used when omitted.
        - ``objective`` (default ``None``): Optional objective value; the default or a generated value is used when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).

        Returns:
        Dictionary with keys: ``campaign_id``, ``name``, ``channel``, ``objective``, ``status``, ``budget``, ``currency``, ``start_date``, ``end_date``, ``utm_campaign``, ``utm_source``, ``utm_medium``, ``target_segment``.

        Example:
        | ${result}= | Generate Campaign |
        """
        channel = channel or random.choice(self.CHANNELS)
        if channel not in self.CHANNELS:
            raise ValueError(f"Unsupported channel '{channel}'")
        objective = objective or random.choice(self.OBJECTIVES)
        start = date.today() - timedelta(days=random.randint(0, 20))
        end = start + timedelta(days=random.randint(7, 60))
        budget = round(float(budget), 2) if budget is not None else round(random.uniform(1000, 100000), 2)
        campaign_name = name or f"{objective.title()} {channel.title()} {start.year}-{random.randint(10, 99)}"
        return {
            "campaign_id": f"cmp_{secrets.token_hex(5)}",
            "name": campaign_name,
            "channel": channel,
            "objective": objective,
            "status": random.choice(["draft", "active", "active", "paused", "completed"]),
            "budget": budget,
            "currency": currency,
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "utm_campaign": self._slug(campaign_name),
            "utm_source": channel,
            "utm_medium": self.MEDIUMS.get(channel, "cpc"),
            "target_segment": random.choice(["new_customers", "returning_customers", "high_value", "cart_abandoners", "all"]),
        }

    @keyword("Generate Ad Click Event")
    def generate_ad_click_event(self, campaign=None):
        """Generates an ad click event optionally linked to a campaign dictionary.

        Arguments:
        - ``campaign`` (default ``None``): Optional campaign value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``click_id``, ``campaign_id``, ``timestamp``, ``source``, ``medium``, ``campaign``, ``ad_id``, ``creative_id``, ``device``, ``os``, ``country``, ``city``, ``cost``, ``currency``, ``landing_page``.

        Example:
        | ${result}= | Generate Ad Click Event |
        """
        campaign = campaign or self.generate_campaign()
        return {
            "click_id": f"clk_{secrets.token_hex(8)}",
            "campaign_id": campaign.get("campaign_id"),
            "timestamp": self._iso(self._now()),
            "source": campaign.get("utm_source"),
            "medium": campaign.get("utm_medium"),
            "campaign": campaign.get("utm_campaign"),
            "ad_id": f"ad_{secrets.token_hex(4)}",
            "creative_id": f"cr_{secrets.token_hex(3)}",
            "device": random.choice(["mobile", "mobile", "desktop", "tablet"]),
            "os": random.choice(["iOS", "Android", "Windows", "macOS", "Linux"]),
            "country": random.choice(["Saudi Arabia", "Saudi Arabia", "UAE", "Bahrain", "Kuwait"]),
            "city": random.choice(["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina"]),
            "cost": round(random.uniform(0.1, 12.0), 2),
            "currency": campaign.get("currency", "SAR"),
            "landing_page": random.choice(["/", "/pricing", "/products", "/signup", "/offers"]),
        }

    @keyword("Generate Lead")
    def generate_lead(self, campaign=None, status=None, score=None):
        """Generates a marketing lead with contact and attribution details.

        Arguments:
        - ``campaign`` (default ``None``): Optional campaign value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``score`` (default ``None``): Optional score value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``lead_id``, ``campaign_id``, ``name``, ``email``, ``phone``, ``source``, ``medium``, ``status``, ``score``, ``created_at``.

        Example:
        | ${result}= | Generate Lead |
        """
        campaign = campaign or self.generate_campaign()
        first = random.choice(self.FIRST_NAMES)
        last = random.choice(self.LAST_NAMES)
        email = f"{first.lower()}.{last.lower().replace('-', '')}@{random.choice(['example.com', 'mail.test', 'inbox.test'])}"
        return {
            "lead_id": f"led_{secrets.token_hex(6)}",
            "campaign_id": campaign.get("campaign_id"),
            "name": f"{first} {last}",
            "email": email,
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "source": campaign.get("utm_source"),
            "medium": campaign.get("utm_medium"),
            "status": status or random.choice(self.LEAD_STATUSES),
            "score": int(score) if score is not None else random.randint(0, 100),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Email Campaign Stats")
    def generate_email_campaign_stats(self, campaign=None, recipients=None):
        """Generates email campaign metrics where all rates reconcile.

        Arguments:
        - ``campaign`` (default ``None``): Optional campaign value; the default or a generated value is used when omitted.
        - ``recipients`` (default ``None``): Optional recipients value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``campaign_id``, ``recipients``, ``delivered``, ``bounces``, ``opens``, ``unique_opens``, ``clicks``, ``unique_clicks``, ``unsubscribes``, ``open_rate``, ``click_rate``, ``unsubscribe_rate``.

        Example:
        | ${result}= | Generate Email Campaign Stats |
        """
        campaign = campaign or self.generate_campaign(channel="email")
        recipients = int(recipients) if recipients is not None else random.randint(500, 25000)
        delivered = int(recipients * random.uniform(0.92, 0.99))
        bounces = recipients - delivered
        opens = int(delivered * random.uniform(0.12, 0.48))
        unique_opens = int(opens * random.uniform(0.55, 0.85))
        clicks = int(opens * random.uniform(0.08, 0.32))
        unique_clicks = int(clicks * random.uniform(0.6, 0.9))
        unsubscribes = int(delivered * random.uniform(0.001, 0.012))
        return {
            "campaign_id": campaign.get("campaign_id"),
            "recipients": recipients,
            "delivered": delivered,
            "bounces": bounces,
            "opens": opens,
            "unique_opens": unique_opens,
            "clicks": clicks,
            "unique_clicks": unique_clicks,
            "unsubscribes": unsubscribes,
            "open_rate": round(unique_opens / delivered * 100, 2) if delivered else 0.0,
            "click_rate": round(unique_clicks / delivered * 100, 2) if delivered else 0.0,
            "unsubscribe_rate": round(unsubscribes / delivered * 100, 2) if delivered else 0.0,
        }

    @keyword("Generate Segment")
    def generate_segment(self, name=None, size=None):
        """Generates an audience segment with simple criteria.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``size`` (default ``None``): Optional size override or crew size depending on the keyword.

        Returns:
        Dictionary with keys: ``segment_id``, ``name``, ``size``, ``criteria``, ``created_at``, ``field``, ``operator``, ``value``.

        Example:
        | ${result}= | Generate Segment |
        """
        name = name or random.choice(["VIP Customers", "New Signups", "Cart Abandoners", "Inactive 90 Days", "Saudi Mobile Users"])
        return {
            "segment_id": f"seg_{secrets.token_hex(5)}",
            "name": name,
            "size": int(size) if size is not None else random.randint(100, 50000),
            "criteria": [
                {"field": "country", "operator": "=", "value": "SA"},
                {"field": "last_active_days", "operator": "<=", "value": random.randint(7, 90)},
            ],
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Lead Batch")
    def generate_lead_batch(self, count=3, campaign=None):
        """Generates multiple leads attributed to one campaign.

        Arguments:
        - ``count`` (default ``3``): Number of items to generate or process.
        - ``campaign`` (default ``None``): Optional campaign value; the default or a generated value is used when omitted.

        Returns:
        List of generated values.

        Example:
        | ${result}= | Generate Lead Batch |
        """
        campaign = campaign or self.generate_campaign()
        return [self.generate_lead(campaign=campaign) for _ in range(int(count))]
