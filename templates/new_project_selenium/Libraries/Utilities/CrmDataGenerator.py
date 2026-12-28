import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CrmDataGenerator:
    """
    Robot Framework library for CRM/sales test data: accounts, contacts,
    opportunities, interactions, quotes and sales pipeline summaries.

    Examples:
    | ${account}= | Generate CRM Account |
    | ${opp}= | Generate Opportunity | account=${account} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    INDUSTRIES = ["Technology", "Retail", "Healthcare", "Finance", "Logistics", "Manufacturing", "Education", "Government"]
    ACCOUNT_TYPES = ["Prospect", "Customer", "Partner", "Vendor"]
    ACCOUNT_STATUSES = ["active", "active", "active", "inactive", "churned"]
    OPPORTUNITY_STAGES = ["qualification", "needs_analysis", "proposal", "negotiation", "closed_won", "closed_lost"]
    INTERACTION_TYPES = ["call", "email", "meeting", "demo", "support", "visit"]
    SOURCES = ["web", "referral", "event", "cold_call", "partner", "social"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Mecca", "Medina", "Dubai", "Doha"]
    COMPANY_PREFIX = ["Al Noor", "Gulf", "Desert", "Saudi", "Riyadh", "Jeddah", "Arab"]
    COMPANY_SUFFIX = ["Trading", "Tech", "Logistics", "Holdings", "Solutions", "Industries"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Opportunity Stages")
    def get_opportunity_stages(self):
        """Returns the CRM opportunity pipeline stages.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Opportunity Stages |
        """
        return list(self.OPPORTUNITY_STAGES)

    @keyword("Get Interaction Types")
    def get_interaction_types(self):
        """Returns supported CRM interaction types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Interaction Types |
        """
        return list(self.INTERACTION_TYPES)

    @keyword("Generate CRM Account")
    def generate_crm_account(self, name=None, industry=None, account_type=None, status=None):
        """Generates a CRM account/company profile.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``industry`` (default ``None``): Optional industry value; the default or a generated value is used when omitted.
        - ``account_type`` (default ``None``): Optional account type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``account_id``, ``name``, ``industry``, ``account_type``, ``status``, ``website``, ``phone``, ``employees``, ``annual_revenue``, ``currency``, ``city``, ``country``, ``owner_id``, ``created_at``.

        Example:
        | ${result}= | Generate CRM Account |
        """
        industry = industry or random.choice(self.INDUSTRIES)
        if industry not in self.INDUSTRIES:
            raise ValueError(f"Unsupported industry '{industry}'")
        return {
            "account_id": f"acc_{secrets.token_hex(5)}",
            "name": name or f"{random.choice(self.COMPANY_PREFIX)} {random.choice(self.COMPANY_SUFFIX)}",
            "industry": industry,
            "account_type": account_type or random.choice(self.ACCOUNT_TYPES),
            "status": status or random.choice(self.ACCOUNT_STATUSES),
            "website": f"https://www.{secrets.token_hex(3)}.example.com",
            "phone": f"+966{random.randint(11, 59)}{random.randint(1000000, 9999999)}",
            "employees": random.choice([10, 50, 200, 500, 1000, 5000]),
            "annual_revenue": round(random.uniform(100000, 500000000), 2),
            "currency": "SAR",
            "city": random.choice(self.CITIES),
            "country": random.choice(["Saudi Arabia", "Saudi Arabia", "UAE", "Qatar"]),
            "owner_id": f"usr_{secrets.token_hex(4)}",
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 900))),
        }

    @keyword("Generate Contact")
    def generate_contact(self, account=None, title=None):
        """Generates a CRM contact linked to an account.

        Arguments:
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.

        Returns:
        Dictionary with keys: ``contact_id``, ``account_id``, ``first_name``, ``last_name``, ``full_name``, ``email``, ``phone``, ``title``, ``department``, ``is_primary``, ``created_at``.

        Example:
        | ${result}= | Generate Contact |
        """
        account = account or self.generate_crm_account()
        first = random.choice(["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Huda"])
        last = random.choice(["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Dosari", "Al-Ghamdi"])
        return {
            "contact_id": f"con_{secrets.token_hex(5)}",
            "account_id": account.get("account_id"),
            "first_name": first,
            "last_name": last,
            "full_name": f"{first} {last}",
            "email": f"{first.lower()}.{last.lower().replace('-', '')}@example.com",
            "phone": f"+9665{''.join(random.choices('0123456789', k=8))}",
            "title": title or random.choice(["CEO", "CTO", "Procurement Manager", "Operations Director", "IT Manager", "Marketing Lead"]),
            "department": random.choice(["Executive", "IT", "Procurement", "Operations", "Marketing", "Finance"]),
            "is_primary": random.choice([True, False]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 500))),
        }

    @keyword("Generate Opportunity")
    def generate_opportunity(self, account=None, contact=None, stage=None, amount=None):
        """Generates a sales opportunity with stage-weighted probability.

        Arguments:
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``contact`` (default ``None``): Optional contact value; the default or a generated value is used when omitted.
        - ``stage`` (default ``None``): Optional stage value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).

        Returns:
        Dictionary with keys: ``opportunity_id``, ``account_id``, ``contact_id``, ``name``, ``stage``, ``amount``, ``currency``, ``probability``, ``weighted_amount``, ``expected_close_date``, ``source``, ``owner_id``, ``created_at``.

        Example:
        | ${result}= | Generate Opportunity |
        """
        account = account or self.generate_crm_account()
        contact = contact or self.generate_contact(account)
        stage = stage or random.choice(self.OPPORTUNITY_STAGES)
        if stage not in self.OPPORTUNITY_STAGES:
            raise ValueError(f"Unsupported stage '{stage}'")
        probabilities = {
            "qualification": 0.15, "needs_analysis": 0.30, "proposal": 0.50,
            "negotiation": 0.70, "closed_won": 1.0, "closed_lost": 0.0,
        }
        amount = round(float(amount), 2) if amount is not None else round(random.uniform(5000, 2000000), 2)
        close = date.today() + timedelta(days=random.randint(-10, 90))
        probability = probabilities[stage]
        return {
            "opportunity_id": f"opp_{secrets.token_hex(5)}",
            "account_id": account.get("account_id"),
            "contact_id": contact.get("contact_id"),
            "name": random.choice(["Annual License Renewal", "ERP Implementation", "Cloud Migration", "Support Contract", "Hardware Upgrade", "Security Assessment"]),
            "stage": stage,
            "amount": amount,
            "currency": account.get("currency", "SAR"),
            "probability": probability,
            "weighted_amount": round(amount * probability, 2),
            "expected_close_date": close.isoformat(),
            "source": random.choice(self.SOURCES),
            "owner_id": account.get("owner_id", f"usr_{secrets.token_hex(4)}"),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 180))),
        }

    @keyword("Generate Interaction")
    def generate_interaction(self, account=None, contact=None, interaction_type=None):
        """Generates a logged CRM interaction/activity.

        Arguments:
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``contact`` (default ``None``): Optional contact value; the default or a generated value is used when omitted.
        - ``interaction_type`` (default ``None``): Optional interaction type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``interaction_id``, ``account_id``, ``contact_id``, ``type``, ``subject``, ``notes``, ``occurred_at``, ``duration_minutes``, ``outcome``, ``owner_id``.

        Example:
        | ${result}= | Generate Interaction |
        """
        account = account or self.generate_crm_account()
        contact = contact or self.generate_contact(account)
        interaction_type = interaction_type or random.choice(self.INTERACTION_TYPES)
        started = self._now() - timedelta(hours=random.randint(1, 300))
        duration = random.randint(5, 120)
        return {
            "interaction_id": f"int_{secrets.token_hex(5)}",
            "account_id": account.get("account_id"),
            "contact_id": contact.get("contact_id"),
            "type": interaction_type,
            "subject": random.choice(["Discovery call", "Product demo", "Follow-up", "Renewal discussion", "Support escalation", "Quarterly review"]),
            "notes": "Discussed requirements and next steps.",
            "occurred_at": self._iso(started),
            "duration_minutes": duration,
            "outcome": random.choice(["positive", "neutral", "follow_up_required", "no_answer"]),
            "owner_id": account.get("owner_id", f"usr_{secrets.token_hex(4)}"),
        }

    @keyword("Generate Sales Quote")
    def generate_sales_quote(self, opportunity=None, item_count=None):
        """Generates a sales quote with line items, discount and VAT.

        Arguments:
        - ``opportunity`` (default ``None``): Optional opportunity value; the default or a generated value is used when omitted.
        - ``item_count`` (default ``None``): Optional number of item items; randomized when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``opportunity_id``, ``account_id``, ``items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``currency``, ``valid_until``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Sales Quote |
        """
        opportunity = opportunity or self.generate_opportunity()
        count = int(item_count) if item_count is not None else random.randint(1, 4)
        items = []
        subtotal = 0.0
        for index in range(count):
            qty = random.randint(1, 10)
            price = round(random.uniform(100, 50000), 2)
            line_total = round(qty * price, 2)
            subtotal += line_total
            items.append(
                {
                    "line": index + 1,
                    "description": random.choice(["License", "Implementation", "Training", "Support", "Hardware", "Subscription"]),
                    "quantity": qty,
                    "unit_price": price,
                    "line_total": line_total,
                }
            )
        subtotal = round(subtotal, 2)
        discount_pct = random.choice([0, 0, 5, 10, 15])
        discount = round(subtotal * discount_pct / 100.0, 2)
        taxable = round(subtotal - discount, 2)
        vat = round(taxable * 0.15, 2)
        return {
            "quote_id": f"qte_{secrets.token_hex(5)}",
            "opportunity_id": opportunity.get("opportunity_id"),
            "account_id": opportunity.get("account_id"),
            "items": items,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_amount": vat,
            "total": round(taxable + vat, 2),
            "currency": opportunity.get("currency", "SAR"),
            "valid_until": (date.today() + timedelta(days=30)).isoformat(),
            "status": random.choice(["draft", "sent", "accepted", "rejected", "expired"]),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate Sales Pipeline Summary")
    def generate_sales_pipeline_summary(self, opportunity_count=None):
        """Generates an opportunity list plus per-stage totals and weighted forecast.

        Arguments:
        - ``opportunity_count`` (default ``None``): Optional number of opportunity items; randomized when omitted.

        Returns:
        Dictionary with keys: ``generated_at``, ``opportunity_count``, ``total_pipeline_value``, ``weighted_forecast``, ``stage_totals``, ``opportunities``.

        Example:
        | ${result}= | Generate Sales Pipeline Summary |
        """
        count = int(opportunity_count) if opportunity_count is not None else random.randint(3, 10)
        account = self.generate_crm_account()
        opportunities = [self.generate_opportunity(account=account) for _ in range(count)]
        totals = {}
        for opp in opportunities:
            stage = opp["stage"]
            totals[stage] = round(totals.get(stage, 0.0) + opp["amount"], 2)
        return {
            "generated_at": self._iso(self._now()),
            "opportunity_count": count,
            "total_pipeline_value": round(sum(opp["amount"] for opp in opportunities), 2),
            "weighted_forecast": round(sum(opp["weighted_amount"] for opp in opportunities), 2),
            "stage_totals": totals,
            "opportunities": opportunities,
        }
