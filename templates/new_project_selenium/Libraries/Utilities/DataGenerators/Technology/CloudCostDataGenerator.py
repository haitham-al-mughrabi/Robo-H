import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CloudCostDataGenerator:
    """
    Robot Framework library for cloud-cost and FinOps test data: clients,
    analysts, cloud accounts, service prices, usage records, anomalies, budgets,
    optimization recommendations, allocation reports and invoices.

    Generators are dynamic, derive usage costs, anomaly variances, budget
    statuses, savings percentages, allocation totals and invoice totals from
    linked records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${client}= | Generate Cloud Cost Client | monthly_spend=50000 |
    | ${usage}= | Generate Cloud Usage Record | quantity=720 |
    | ${budget}= | Generate Cloud Budget | amount=10000 | spent=9000 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PROVIDERS = ["AWS", "Microsoft Azure", "Google Cloud", "Oracle Cloud", "Alibaba Cloud", "Private Cloud", "Hybrid"]
    CATEGORIES = ["Compute", "Storage", "Networking", "Databases", "Analytics", "AI/ML", "Security", "Support", "Licensing", "Monitoring", "Serverless", "Containers"]
    OPTIMIZATION_TYPES = ["Rightsizing", "Savings Plan", "Reserved Instances", "Storage Tiering", "Idle Resource Cleanup", "Spot Instances", "Licensing Optimization", "Commitment Discount", "Architecture Modernization"]
    ENVIRONMENTS = ["Production", "Development", "Staging", "Testing", "Disaster Recovery", "Sandbox"]
    REGIONS = ["Riyadh", "Jeddah", "Dammam", "UAE North", "Bahrain", "Frankfurt", "Ireland", "Virginia", "Singapore"]
    INDUSTRIES = ["Banking", "Retail", "Healthcare", "Government", "Logistics", "Telecom", "Energy", "Education", "SaaS", "Media"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    CLIENT_NAMES = ["Al Noor Bank", "Gulf Retail", "Saudi Health", "Kingdom Logistics", "Desert Telecom", "Future SaaS", "Prime Energy", "Blue Media"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CloudCostDataGenerator.FIRST_NAMES)} {random.choice(CloudCostDataGenerator.LAST_NAMES)}"

    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict):
                raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record

    def _date_from_days(self, days_from_now):
        base = self._now().date()
        return base + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Cloud Cost Providers")
    def get_cloud_cost_providers(self):
        """Returns supported cloud providers.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cloud Cost Providers |
        """
        return list(self.PROVIDERS)

    @keyword("Get Cloud Cost Service Categories")
    def get_cloud_cost_service_categories(self):
        """Returns supported cloud service categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cloud Cost Service Categories |
        """
        return list(self.CATEGORIES)

    @keyword("Generate Cloud Cost Client")
    def generate_cloud_cost_client(self, name=None, industry=None, monthly_spend=None, status=None, overrides=None):
        """Generates a FinOps client with industry, accounts, spend, providers, budget and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``industry`` (default ``None``): Optional industry value; the default or a generated value is used when omitted.
        - ``monthly_spend`` (default ``None``): Optional monthly spend value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``client_id``, ``client_code``, ``name``, ``industry``, ``contact_name``, ``contact_title``, ``email``, ``phone``, ``city``, ``providers``, ``accounts_count``, ``environments_count``, ``monthly_spend``, ``annual_spend``, ``monthly_budget``, ``budget_utilization_percent``, ``billing_export_enabled``, ``tagging_maturity``, ``showback_enabled``, ``chargeback_enabled``, ``commitment_coverage_percent``, ``savings_plan_active``, ``reserved_instances_active``, ``finops_team_size``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Cost Client |
        """
        if name is None:
            name = random.choice(self.CLIENT_NAMES)
        spend = float(monthly_spend) if monthly_spend is not None else round(random.uniform(5000, 250000), 2)
        record = {
            "client_id": f"finc_{secrets.token_hex(4)}",
            "client_code": f"FIN-{random.randint(10000, 99999)}",
            "name": name,
            "industry": industry or random.choice(self.INDUSTRIES),
            "contact_name": self._person(),
            "contact_title": random.choice(["CFO", "CTO", "FinOps Lead", "Cloud Manager", "VP Engineering", "IT Director"]),
            "email": f"finops_{secrets.token_hex(3)}@client.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "city": random.choice(self.CITIES),
            "providers": random.sample(self.PROVIDERS, k=random.randint(1, 3)),
            "accounts_count": random.randint(1, 30),
            "environments_count": random.randint(1, 6),
            "monthly_spend": spend,
            "annual_spend": round(spend * 12, 2),
            "monthly_budget": round(spend * random.uniform(0.85, 1.15), 2),
            "budget_utilization_percent": 0.0,
            "billing_export_enabled": random.choice([True, True, False]),
            "tagging_maturity": random.choice(["Low", "Medium", "High"]),
            "showback_enabled": random.choice([True, True, False]),
            "chargeback_enabled": random.choice([True, False]),
            "commitment_coverage_percent": round(random.uniform(20, 85), 1),
            "savings_plan_active": random.choice([True, True, False]),
            "reserved_instances_active": random.choice([True, True, False]),
            "finops_team_size": random.randint(1, 12),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "onboarding", "optimizing", "inactive"]),
            "notes": random.choice(["", "Multi-cloud", "FinOps review monthly", "Tagging cleanup planned", "Savings targets set"]),
        }
        budget = float(record["monthly_budget"] or 1.0)
        record["budget_utilization_percent"] = round(spend / max(1.0, budget) * 100.0, 1)
        return self._merge_overrides(record, overrides)

    @keyword("Generate FinOps Analyst")
    def generate_finops_analyst(self, name=None, role=None, seniority=None, status=None, overrides=None):
        """Generates a FinOps analyst with role, seniority, skills, certifications, rate and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``seniority`` (default ``None``): Optional seniority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``analyst_id``, ``analyst_code``, ``name``, ``email``, ``phone``, ``role``, ``seniority``, ``skills``, ``certifications``, ``experience_years``, ``languages``, ``remote``, ``hourly_rate``, ``clients_managed``, ``total_savings_found_sar``, ``rating``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FinOps Analyst |
        """
        name = name or self._person()
        record = {
            "analyst_id": f"fina_{secrets.token_hex(4)}",
            "analyst_code": f"ANL-{random.randint(10000, 99999)}",
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@finops.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "role": role or random.choice(["FinOps Analyst", "Cloud Cost Analyst", "FinOps Engineer", "Cloud Optimization Consultant", "Billing Analyst", "FinOps Lead"]),
            "seniority": seniority or random.choice(["Junior", "Mid-Level", "Senior", "Lead", "Principal"]),
            "skills": random.sample(["AWS Cost Explorer", "Azure Cost Management", "GCP Billing", "Kubernetes Cost", "Kubecost", "CloudHealth", "Power BI", "SQL", "Python", "Unit Economics", "Tagging Strategy", "Budgeting", "Anomaly Detection", "Showback"], k=random.randint(4, 8)),
            "certifications": random.sample(["FinOps Certified Practitioner", "AWS Cloud Practitioner", "Azure Fundamentals", "AWS Solutions Architect", "Google Cloud Digital Leader", "Scrum Master"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 20),
            "languages": random.sample(["Arabic", "English", "French", "Hindi", "Urdu"], k=random.randint(1, 3)),
            "remote": random.choice([True, True, False]),
            "hourly_rate": round(random.uniform(180, 650), 2),
            "clients_managed": random.randint(1, 25),
            "total_savings_found_sar": round(random.uniform(10000, 2500000), 2),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "on_project", "available", "training", "inactive"]),
            "notes": random.choice(["", "FinOps Certified", "Strong tagging skill", "Bilingual", "Available for engagement"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Cost Account")
    def generate_cloud_cost_account(self, client=None, provider=None, account_name=None, environment=None, region=None, monthly_spend=None, status=None, overrides=None):
        """Generates a cloud billing account with provider, environment, region, spend, budget and status.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``provider`` (default ``None``): Optional provider value; the default or a generated value is used when omitted.
        - ``account_name`` (default ``None``): Optional account name override; a realistic value is chosen when omitted.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``monthly_spend`` (default ``None``): Optional monthly spend value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``account_id``, ``account_code``, ``client_id``, ``client_name``, ``provider``, ``account_name``, ``account_number``, ``environment``, ``region``, ``billing_cycle``, ``cost_center``, ``owner_name``, ``monthly_spend``, ``monthly_budget``, ``budget_utilization_percent``, ``forecast_month_end``, ``budget_status``, ``active_resources``, ``idle_resources``, ``tagging_score``, ``savings_plan_covered_percent``, ``billing_export_enabled``, ``cost_allocation_tags``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Cost Account |
        """
        client = client or self.generate_cloud_cost_client()
        provider = provider or random.choice(client.get("providers", self.PROVIDERS))
        environment = environment or random.choice(self.ENVIRONMENTS)
        region = region or random.choice(self.REGIONS)
        account_name = account_name or f"{client.get('name', 'Client').replace(' ', '-').lower()}-{environment.lower()}"
        spend = float(monthly_spend) if monthly_spend is not None else round(float(client.get("monthly_spend", 20000)) / max(1, int(client.get("accounts_count", 3) or 3)) * random.uniform(0.7, 1.3), 2)
        budget = round(spend * random.uniform(0.9, 1.2), 2)
        utilization = round(spend / max(1.0, budget) * 100.0, 1)
        status_calc = "within_budget" if utilization <= 80 else ("near_budget" if utilization <= 100 else "over_budget")
        record = {
            "account_id": f"finacc_{secrets.token_hex(4)}",
            "account_code": f"ACC-{random.randint(10000, 99999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "provider": provider,
            "account_name": account_name,
            "account_number": f"{random.randint(100000000000, 999999999999)}",
            "environment": environment,
            "region": region,
            "billing_cycle": random.choice(["Monthly", "Monthly", "Annual"]),
            "cost_center": random.choice(["IT", "Engineering", "Product", "Operations", "Finance", "Data", "Security"]),
            "owner_name": self._person(),
            "monthly_spend": spend,
            "monthly_budget": budget,
            "budget_utilization_percent": utilization,
            "forecast_month_end": round(spend * random.uniform(0.95, 1.15), 2),
            "budget_status": status_calc,
            "active_resources": random.randint(5, 500),
            "idle_resources": random.randint(0, 50),
            "tagging_score": round(random.uniform(40, 98), 1),
            "savings_plan_covered_percent": round(random.uniform(0, 80), 1),
            "billing_export_enabled": random.choice([True, True, True, False]),
            "cost_allocation_tags": random.sample(["team", "project", "environment", "owner", "cost-center", "application"], k=random.randint(2, 5)),
            "client": client,
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "monitoring", "attention_needed", "closed"]),
            "notes": random.choice(["", "Budget alert configured", "Idle resources found", "Tagging cleanup needed", "Shared cost account"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Cost Service")
    def generate_cloud_cost_service(self, provider=None, category=None, service_name=None, region=None, unit=None, unit_price=None, status=None, overrides=None):
        """Generates a cloud service price item with provider, category, unit, unit price, free tier and status.

        Arguments:
        - ``provider`` (default ``None``): Optional provider value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``service_name`` (default ``None``): Optional service name override; a realistic value is chosen when omitted.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``unit_price`` (default ``None``): Optional unit price override; calculated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``service_id``, ``service_code``, ``provider``, ``category``, ``service_name``, ``region``, ``unit``, ``unit_price``, ``currency``, ``tier``, ``free_tier_available``, ``free_tier_limit``, ``discount_available``, ``reserved_discount_percent``, ``spot_supported``, ``billing_granularity``, ``pricing_updated``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Cost Service |
        """
        provider = provider or random.choice(self.PROVIDERS)
        category = category or random.choice(self.CATEGORIES)
        service_name = service_name or random.choice(["Virtual Machine", "Object Storage", "Block Storage", "Load Balancer", "Managed Database", "Data Warehouse", "Serverless Function", "Kubernetes Cluster", "CDN", "VPN Gateway", "Monitoring", "WAF"])
        region = region or random.choice(self.REGIONS)
        unit = unit or random.choice(["hour", "GB-month", "GB", "request", "million-requests", "month", "user-month"])
        price = float(unit_price) if unit_price is not None else round(random.uniform(0.05, 35.0), 4)
        record = {
            "service_id": f"fins_{secrets.token_hex(4)}",
            "service_code": f"SVC-{random.randint(1000, 9999)}",
            "provider": provider,
            "category": category,
            "service_name": service_name,
            "region": region,
            "unit": unit,
            "unit_price": price,
            "currency": "SAR",
            "tier": random.choice(["Standard", "Premium", "Enterprise", "Basic", "Performance"]),
            "free_tier_available": random.choice([True, False]),
            "free_tier_limit": random.choice(["None", "750 hours/month", "5 GB-month", "1 million requests", "100 GB egress"]),
            "discount_available": random.choice([True, True, False]),
            "reserved_discount_percent": random.choice([15, 25, 35, 40, 50]),
            "spot_supported": category in ("Compute", "Containers", "AI/ML", "Analytics"),
            "billing_granularity": random.choice(["Hourly", "Monthly", "Per request", "Per GB"]),
            "pricing_updated": self._date_from_days(-random.randint(0, 90)).isoformat(),
            "status": status or random.choice(["active", "active", "active", "regional", "deprecated"]),
            "notes": random.choice(["", "Commitment discount eligible", "Free tier available", "Regional pricing", "Price varies by tier"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Usage Record")
    def generate_cloud_usage_record(self, client=None, account=None, service=None, usage_date=None, quantity=None, discount_percent=None, status=None, overrides=None):
        """Generates a usage record with quantity, unit price, usage cost, discount, VAT and total.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``service`` (default ``None``): Optional service value; the default or a generated value is used when omitted.
        - ``usage_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``usage_id``, ``usage_code``, ``client_id``, ``client_name``, ``account_id``, ``account_name``, ``provider``, ``category``, ``service_name``, ``region``, ``date``, ``quantity``, ``unit``, ``unit_price``, ``usage_cost``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``billing_period``, ``reserved_coverage``, ``spot_usage``, ``tag_team``, ``tag_project``, ``cost_center``, ``client``, ``account``, ``service``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Usage Record |
        """
        client = client or self.generate_cloud_cost_client()
        account = account or self.generate_cloud_cost_account(client=client)
        service = service or self.generate_cloud_cost_service(provider=account.get("provider"))
        day = date.fromisoformat(str(usage_date)) if usage_date else self._date_from_days(0)
        qty = float(quantity) if quantity is not None else round(random.uniform(10, 5000), 2)
        unit_price = float(service.get("unit_price", 1.0))
        usage_cost = round(qty * unit_price, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 15, 25])
        discount = round(usage_cost * discount_pct / 100.0, 2)
        vat = round((usage_cost - discount) * 0.15, 2)
        record = {
            "usage_id": f"finu_{secrets.token_hex(4)}",
            "usage_code": f"USG-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "account_id": account.get("account_id"),
            "account_name": account.get("account_name"),
            "provider": service.get("provider"),
            "category": service.get("category"),
            "service_name": service.get("service_name"),
            "region": service.get("region"),
            "date": day.isoformat(),
            "quantity": qty,
            "unit": service.get("unit"),
            "unit_price": unit_price,
            "usage_cost": usage_cost,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(usage_cost - discount + vat, 2),
            "billing_period": day.strftime("%Y-%m"),
            "reserved_coverage": random.choice([True, False]),
            "spot_usage": random.choice([True, False]),
            "tag_team": random.choice(["Engineering", "Data", "Product", "Operations", "Security", "Finance"]),
            "tag_project": random.choice(["Core Platform", "Mobile App", "Analytics", "Website", "Migration", "Shared Services"]),
            "cost_center": account.get("cost_center"),
            "client": client,
            "account": account,
            "service": service,
            "currency": client.get("currency", "SAR"),
            "status": status or random.choice(["rated", "rated", "rated", "billed", "adjusted"]),
            "notes": random.choice(["", "Reserved instance covered", "Spot usage included", "Cost allocation tagged", "Adjustment applied"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Cost Anomaly")
    def generate_cloud_cost_anomaly(self, client=None, account=None, service_name=None, detected_date=None, expected_cost=None, actual_cost=None, status=None, overrides=None):
        """Generates a cost anomaly with expected and actual cost, variance, severity, cause and status.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``service_name`` (default ``None``): Optional service name override; a realistic value is chosen when omitted.
        - ``detected_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``expected_cost`` (default ``None``): Expected cost used for comparison.
        - ``actual_cost`` (default ``None``): Optional actual cost override; calculated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``anomaly_id``, ``anomaly_code``, ``client_id``, ``client_name``, ``account_id``, ``account_name``, ``provider``, ``service_name``, ``detected_date``, ``billing_period``, ``expected_cost``, ``actual_cost``, ``variance``, ``variance_percent``, ``severity``, ``direction``, ``probable_cause``, ``detection_source``, ``auto_resolved``, ``alert_sent``, ``owner_notified``, ``resolution``, ``client``, ``account``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Cost Anomaly |
        """
        client = client or self.generate_cloud_cost_client()
        account = account or self.generate_cloud_cost_account(client=client)
        service_name = service_name or random.choice(["Virtual Machine", "Object Storage", "Data Warehouse", "Kubernetes Cluster", "Serverless Function", "Networking Egress", "Managed Database"])
        day = date.fromisoformat(str(detected_date)) if detected_date else self._date_from_days(0)
        expected = float(expected_cost) if expected_cost is not None else round(random.uniform(500, 20000), 2)
        actual = float(actual_cost) if actual_cost is not None else round(expected * random.uniform(1.15, 3.5), 2)
        variance = round(actual - expected, 2)
        variance_pct = round(variance / expected * 100.0, 1) if expected else 0.0
        severity = "Low" if variance_pct < 20 else ("Medium" if variance_pct < 50 else ("High" if variance_pct < 100 else "Critical"))
        record = {
            "anomaly_id": f"finan_{secrets.token_hex(4)}",
            "anomaly_code": f"ANM-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "account_id": account.get("account_id"),
            "account_name": account.get("account_name"),
            "provider": account.get("provider"),
            "service_name": service_name,
            "detected_date": day.isoformat(),
            "billing_period": day.strftime("%Y-%m"),
            "expected_cost": expected,
            "actual_cost": actual,
            "variance": variance,
            "variance_percent": variance_pct,
            "severity": severity,
            "direction": "Increase" if variance >= 0 else "Decrease",
            "probable_cause": random.choice(["New resources deployed", "Traffic spike", "Data transfer increase", "Storage growth", "Misconfigured autoscaling", "Forgotten test environment", "Price change", "Batch job overrun"]),
            "detection_source": random.choice(["Cost Anomaly Detection", "Budget Alert", "Daily Review", "Client Report", "BI Dashboard"]),
            "auto_resolved": random.choice([False, False, True]),
            "alert_sent": random.choice([True, True, False]),
            "owner_notified": self._person(),
            "resolution": random.choice(["Investigated", "Resource removed", "Scaling fixed", "Pending", "Accepted business growth"]),
            "client": client,
            "account": account,
            "currency": client.get("currency", "SAR"),
            "status": status or random.choice(["open", "open", "investigating", "mitigated", "resolved", "resolved", "ignored"]),
            "notes": random.choice(["", "Client notified", "Root cause identified", "Resource tagged", "Watch for recurrence"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Budget")
    def generate_cloud_budget(self, client=None, account=None, name=None, period_month=None, amount=None, spent=None, threshold_percent=None, status=None, overrides=None):
        """Generates a cloud budget with amount, spent, utilization, threshold, status and alert details.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``period_month`` (default ``None``): Optional period month value; the default or a generated value is used when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``spent`` (default ``None``): Optional spent value; the default or a generated value is used when omitted.
        - ``threshold_percent`` (default ``None``): Optional threshold percent value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``budget_id``, ``budget_code``, ``client_id``, ``client_name``, ``account_id``, ``account_name``, ``name``, ``period_month``, ``scope``, ``amount``, ``spent``, ``remaining``, ``utilization_percent``, ``threshold_percent``, ``forecast_month_end``, ``alert_emails``, ``alert_enabled``, ``period_scope``, ``client``, ``account``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Budget |
        """
        client = client or self.generate_cloud_cost_client()
        account = account or self.generate_cloud_cost_account(client=client)
        period = str(period_month) if period_month else self._now().strftime("%Y-%m")
        budget = float(amount) if amount is not None else round(float(account.get("monthly_budget", 10000) or 10000), 2)
        actual = float(spent) if spent is not None else round(budget * random.uniform(0.55, 1.15), 2)
        utilization = round(actual / max(1.0, budget) * 100.0, 1)
        threshold = int(threshold_percent) if threshold_percent is not None else random.choice([70, 80, 90, 100])
        status_calc = "within_budget" if utilization < threshold else ("at_threshold" if utilization <= 100 else "exceeded")
        record = {
            "budget_id": f"finb_{secrets.token_hex(4)}",
            "budget_code": f"BGT-{random.randint(1000, 9999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "account_id": account.get("account_id"),
            "account_name": account.get("account_name"),
            "name": name or f"{period} Cloud Budget",
            "period_month": period,
            "scope": random.choice(["Account", "Provider", "Service", "Team", "Environment", "Project"]),
            "amount": budget,
            "spent": actual,
            "remaining": round(budget - actual, 2),
            "utilization_percent": utilization,
            "threshold_percent": threshold,
            "forecast_month_end": round(actual * random.uniform(1.0, 1.3), 2),
            "alert_emails": random.sample(["finops@client.example.sa", "cto@client.example.sa", "finance@client.example.sa", "cloud@client.example.sa"], k=random.randint(1, 3)),
            "alert_enabled": random.choice([True, True, True, False]),
            "period_scope": random.choice(["Monthly", "Quarterly", "Annual"]),
            "client": client,
            "account": account,
            "currency": client.get("currency", "SAR"),
            "status": status or status_calc,
            "notes": random.choice(["", "Forecast looks positive", "Review weekly", "Threshold nearing", "Budget owner notified"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Cost Optimization Recommendation")
    def generate_cloud_cost_optimization_recommendation(self, client=None, account=None, title=None, optimization_type=None, estimated_monthly_savings=None, effort=None, priority=None, status=None, overrides=None):
        """Generates an optimization recommendation with type, savings, effort, priority and status.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``account`` (default ``None``): Optional account value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``optimization_type`` (default ``None``): Optional optimization type override; a realistic value is chosen when omitted.
        - ``estimated_monthly_savings`` (default ``None``): Optional estimated monthly savings value; the default or a generated value is used when omitted.
        - ``effort`` (default ``None``): Optional effort value; the default or a generated value is used when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``recommendation_id``, ``recommendation_code``, ``client_id``, ``client_name``, ``account_id``, ``account_name``, ``title``, ``optimization_type``, ``provider``, ``service_name``, ``current_monthly_cost``, ``estimated_monthly_savings``, ``estimated_annual_savings``, ``savings_percent``, ``effort``, ``risk_level``, ``priority``, ``action_steps``, ``owner_team``, ``implementation_date``, ``dependencies``, ``client``, ``account``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Cost Optimization Recommendation |
        """
        client = client or self.generate_cloud_cost_client()
        account = account or self.generate_cloud_cost_account(client=client)
        opt_type = optimization_type or random.choice(self.OPTIMIZATION_TYPES)
        title = title or random.choice(["Rightsize underutilized VMs", "Purchase savings plan", "Delete unattached disks", "Move cold data to archive tier", "Terminate idle dev resources", "Resize overprovisioned databases", "Use spot for batch jobs", "Clean unused snapshots"])
        savings = float(estimated_monthly_savings) if estimated_monthly_savings is not None else round(random.uniform(120, 18000), 2)
        effort = effort or random.choice(["Low", "Low", "Medium", "High"])
        record = {
            "recommendation_id": f"finr_{secrets.token_hex(4)}",
            "recommendation_code": f"REC-{random.randint(100000, 999999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "account_id": account.get("account_id"),
            "account_name": account.get("account_name"),
            "title": title,
            "optimization_type": opt_type,
            "provider": account.get("provider"),
            "service_name": random.choice(["Virtual Machine", "Object Storage", "Managed Database", "Kubernetes Cluster", "Serverless Function", "Load Balancer", "Snapshots"]),
            "current_monthly_cost": round(savings * random.uniform(1.8, 4.5), 2),
            "estimated_monthly_savings": savings,
            "estimated_annual_savings": round(savings * 12, 2),
            "savings_percent": round(savings / max(1.0, savings * 3.0) * 100.0, 1),
            "effort": effort,
            "risk_level": random.choice(["Low", "Low", "Medium", "High"]),
            "priority": priority or random.choice(["Low", "Medium", "Medium", "High", "High"]),
            "action_steps": random.sample(["Review utilization metrics", "Resize resource", "Enable autoscaling", "Delete unused resource", "Purchase commitment", "Adjust storage tier", "Validate with owner"], k=random.randint(2, 4)),
            "owner_team": random.choice(["Platform", "Data", "Engineering", "DevOps", "Security", "Product"]),
            "implementation_date": self._date_from_days(random.randint(0, 60)).isoformat(),
            "dependencies": random.choice(["None", "Maintenance window", "Client approval", "Application testing", "Procurement approval"]),
            "client": client,
            "account": account,
            "currency": client.get("currency", "SAR"),
            "status": status or random.choice(["open", "open", "under_review", "approved", "in_progress", "implemented", "dismissed"]),
            "notes": random.choice(["", "Quick win", "Requires approval", "Savings validated", "Scheduled for implementation"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Cost Allocation Report")
    def generate_cloud_cost_allocation_report(self, client=None, period_month=None, total_cost=None, status=None, overrides=None):
        """Generates a cost allocation report with category breakdown, totals, tagging and status.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``period_month`` (default ``None``): Optional period month value; the default or a generated value is used when omitted.
        - ``total_cost`` (default ``None``): Optional total cost override; calculated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``client_id``, ``client_name``, ``period_month``, ``total_cost``, ``currency``, ``breakdown``, ``top_category``, ``top_category_cost``, ``accounts_included``, ``tagged_cost_percent``, ``untagged_cost``, ``showback_enabled``, ``chargeback_enabled``, ``savings_identified``, ``variance_vs_budget_percent``, ``reconciled``, ``shared_costs_allocated``, ``prepared_by``, ``distributed_to``, ``client``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Cost Allocation Report |
        """
        client = client or self.generate_cloud_cost_client()
        period = str(period_month) if period_month else self._now().strftime("%Y-%m")
        total = float(total_cost) if total_cost is not None else round(random.uniform(10000, 150000), 2)
        categories = random.sample(self.CATEGORIES, k=random.randint(3, 5))
        weights = [random.uniform(0.5, 2.5) for _ in categories]
        raw = [total * weight / sum(weights) for weight in weights]
        breakdown = [{"category": category, "cost": round(value, 2)} for category, value in zip(categories, raw[:-1])]
        breakdown.append({"category": categories[-1], "cost": round(total - sum(item["cost"] for item in breakdown), 2)})
        top = max(breakdown, key=lambda item: item["cost"])
        record = {
            "report_id": f"finrep_{secrets.token_hex(4)}",
            "report_code": f"RPT-{period.replace('-', '')}-{random.randint(100, 999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "period_month": period,
            "total_cost": total,
            "currency": client.get("currency", "SAR"),
            "breakdown": breakdown,
            "top_category": top["category"],
            "top_category_cost": top["cost"],
            "accounts_included": int(client.get("accounts_count", 1) or 1),
            "tagged_cost_percent": round(random.uniform(55, 99), 1),
            "untagged_cost": round(total * random.uniform(0.02, 0.2), 2),
            "showback_enabled": client.get("showback_enabled"),
            "chargeback_enabled": client.get("chargeback_enabled"),
            "savings_identified": round(random.uniform(0, total * 0.15), 2),
            "variance_vs_budget_percent": round(random.uniform(-15, 20), 1),
            "reconciled": random.choice([True, True, False]),
            "shared_costs_allocated": random.choice([True, True, False]),
            "prepared_by": self._person(),
            "distributed_to": random.sample(["CFO", "CTO", "Finance Team", "Engineering Leads", "Product Owners"], k=random.randint(1, 3)),
            "client": client,
            "status": status or random.choice(["draft", "draft", "reviewed", "published", "published", "archived"]),
            "notes": random.choice(["", "Reconciled with invoice", "Tagging improvement needed", "Shared costs allocated", "Board review ready"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Cost Invoice")
    def generate_cloud_cost_invoice(self, client=None, usage_record=None, allocation_report=None, support_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled cloud-cost invoice from usage records, allocation reports and support fees.

        Arguments:
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``usage_record`` (default ``None``): Optional usage record value; the default or a generated value is used when omitted.
        - ``allocation_report`` (default ``None``): Optional allocation report value; the default or a generated value is used when omitted.
        - ``support_fee`` (default ``None``): Optional support fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``client_id``, ``client_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``billing_period``, ``payment_method``, ``cost_allocation_reconciled``, ``client``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Cost Invoice |
        """
        client = client or self.generate_cloud_cost_client()
        items = []
        if usage_record:
            items.append({"description": f"{usage_record.get('service_name', 'Cloud usage')} ({usage_record.get('quantity', 0)} {usage_record.get('unit', '')})", "quantity": 1, "unit_price": float(usage_record.get("usage_cost", 0.0))})
        if allocation_report:
            items.append({"description": f"Allocated cloud cost {allocation_report.get('period_month', '')} ({allocation_report.get('top_category', 'Cloud')})", "quantity": 1, "unit_price": float(allocation_report.get("total_cost", 0.0))})
        if support_fee is not None:
            items.append({"description": "Cloud support plan", "quantity": 1, "unit_price": float(support_fee)})
        if not items:
            items.append({"description": "Cloud services", "quantity": 1, "unit_price": 1000.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"fini_{secrets.token_hex(4)}",
            "invoice_number": f"INV-FIN-{random.randint(100000, 999999)}",
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": client.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=15)).isoformat(),
            "billing_period": self._now().strftime("%Y-%m"),
            "payment_method": random.choice(["Bank Transfer", "Bank Transfer", "Card", "Cheque"]),
            "cost_allocation_reconciled": random.choice([True, True, False]),
            "client": client,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Usage included", "Allocation report included", "Support fee included"]),
        }
        return self._merge_overrides(record, overrides)
