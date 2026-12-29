import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ApiPlatformDataGenerator:
    """
    Robot Framework library for API-platform test data: companies, developers,
    clients, API products, endpoints, API keys, usage records, incidents,
    subscription contracts and invoices.

    Generators are dynamic, derive usage costs, success rates, SLA credits,
    contract discounts, key expiry dates and invoice totals from linked records
    and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Api Platform Company | city=Riyadh |
    | ${api}= | Generate Api Product | pricing_per_1000_requests=2.5 |
    | ${usage}= | Generate Api Usage Record | requests=50000 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    AUTH_TYPES = ["API Key", "OAuth 2.0", "JWT", "Basic Auth", "HMAC", "Mutual TLS", "Bearer Token", "OpenID Connect"]
    PLAN_TYPES = {"Free": 0.0, "Developer": 199.0, "Starter": 999.0, "Business": 4999.0, "Enterprise": 19999.0, "Pay-as-you-go": 0.0}
    CATEGORIES = ["Identity", "Payments", "Messaging", "Maps", "Weather", "Data Enrichment", "Documents", "AI", "Logistics", "Banking", "Government", "Analytics"]
    ENVIRONMENTS = ["Sandbox", "Production", "Staging", "Partner"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["ApiWorks", "OpenBridge", "Cloud Gateway", "Al Noor APIs", "Nexus Platform", "Data API Co", "Swift Integrations", "Developer Hub"]

    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self, dt): return dt.isoformat().replace("+00:00", "Z")
    @staticmethod
    def _person(): return f"{random.choice(ApiPlatformDataGenerator.FIRST_NAMES)} {random.choice(ApiPlatformDataGenerator.LAST_NAMES)}"
    @staticmethod
    def _merge_overrides(record, overrides):
        if overrides:
            if not isinstance(overrides, dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self, days_from_now):
        return self._now().date() + timedelta(days=int(days_from_now if days_from_now is not None else random.randint(0, 21)))

    @keyword("Get Api Platform Auth Types")
    def get_api_platform_auth_types(self):
        """Returns supported API authentication types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Api Platform Auth Types |
        """
        return list(self.AUTH_TYPES)

    @keyword("Get Api Platform Plan Types")
    def get_api_platform_plan_types(self):
        """Returns supported API subscription plan names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Api Platform Plan Types |
        """
        return list(self.PLAN_TYPES.keys())

    @keyword("Generate Api Platform Company")
    def generate_api_platform_company(self, name=None, city=None, status=None, overrides=None):
        """Generates an API platform company with products, developers, clients, regions, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``founder_name``, ``cto_name``, ``developer_relations``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``apis_count``, ``endpoints_count``, ``developers_count``, ``clients_count``, ``categories``, ``auth_types``, ``plan_types``, ``cloud_providers``, ``regions``, ``portal``, ``sandbox_available``, ``openapi_docs``, ``webhooks``, ``sdk_languages``, ``rate_limits_enabled``, ``usage_billing``, ``partner_program``, ``uptime_sla``, ``support_hours``, ``avg_latency_ms``, ``free_tier_requests``, ``price_per_1000_requests_from``, ``hourly_rate``, ``support_from_monthly``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Api Platform Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"apco_{secrets.token_hex(4)}", "company_code": f"API-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name, "founder_name": self._person(), "cto_name": self._person(), "developer_relations": self._person(),
            "city": city, "district": random.choice(self.DISTRICTS), "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}", "email": f"developers_{secrets.token_hex(3)}@apiplatform.example.sa",
            "website": f"https://www.apiplatform_{secrets.token_hex(2)}.example.sa",
            "apis_count": random.randint(1, 40), "endpoints_count": random.randint(10, 500), "developers_count": random.randint(4, 120),
            "clients_count": random.randint(5, 500), "categories": random.sample(self.CATEGORIES, k=random.randint(2, 5)),
            "auth_types": random.sample(self.AUTH_TYPES, k=random.randint(3, 6)), "plan_types": random.sample(list(self.PLAN_TYPES.keys()), k=min(len(list(self.PLAN_TYPES.keys())), random.randint(3, 6))),
            "cloud_providers": random.sample(["AWS", "Azure", "Google Cloud", "Oracle Cloud", "On-Premise"], k=random.randint(1, 3)),
            "regions": random.sample(["Saudi Arabia", "UAE", "Bahrain", "Europe", "US East", "Asia"], k=random.randint(1, 4)),
            "portal": random.choice([True, True, True]), "sandbox_available": random.choice([True, True, False]),
            "openapi_docs": random.choice([True, True, True, False]), "webhooks": random.choice([True, True, False]),
            "sdk_languages": random.sample(["JavaScript", "Python", "Java", "PHP", "C#", "Go", "Ruby", "Swift"], k=random.randint(2, 5)),
            "rate_limits_enabled": True, "usage_billing": random.choice([True, True, False]), "partner_program": random.choice([True, True, False]),
            "uptime_sla": random.choice(["99.5%", "99.9%", "99.95%", "99.99%"]), "support_hours": random.choice(["Business hours", "12x5", "24x7"]),
            "avg_latency_ms": random.randint(20, 400), "free_tier_requests": random.choice([100, 500, 1000, 5000, 10000]),
            "price_per_1000_requests_from": round(random.uniform(0.1, 5.0), 3), "hourly_rate": round(random.uniform(250, 950), 2),
            "support_from_monthly": round(random.uniform(500, 8000), 2), "staff_count": random.randint(8, 150),
            "rating": round(random.uniform(4.0, 4.9), 1), "reviews_count": random.randint(10, 900),
            "currency": "SAR", "status": status or random.choice(["active", "active", "active", "launching", "maintenance", "inactive"]),
            "notes": random.choice(["", "Developer portal", "Free tier available", "24x7 support", "Global regions"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Api Developer")
    def generate_api_developer(self, company=None, name=None, role=None, seniority=None, status=None, overrides=None):
        """Generates an API developer with role, seniority, skills, certifications, rate and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``seniority`` (default ``None``): Optional seniority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``developer_id``, ``developer_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``role``, ``seniority``, ``skills``, ``certifications``, ``experience_years``, ``languages``, ``remote``, ``hourly_rate``, ``apis_built``, ``clients_supported``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Api Developer |
        """
        company = company or self.generate_api_platform_company()
        name = name or self._person()
        record = {
            "developer_id": f"apdev_{secrets.token_hex(4)}", "developer_code": f"DEV-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"), "company_name": company.get("name"), "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@developer.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "role": role or random.choice(["Backend Developer", "API Engineer", "Platform Engineer", "Integration Engineer", "Developer Advocate", "Solutions Architect", "Security Engineer", "SDK Engineer"]),
            "seniority": seniority or random.choice(["Junior", "Mid-Level", "Senior", "Lead", "Principal"]),
            "skills": random.sample(["REST", "GraphQL", "OpenAPI", "OAuth 2.0", "OIDC", "API Gateway", "Kong", "Apigee", "Node.js", "Python", "Go", "Java", "Kubernetes", "AWS", "Azure", "PostgreSQL", "Redis", "Webhooks", "Rate Limiting", "Observability"], k=random.randint(4, 8)),
            "certifications": random.sample(["AWS Developer", "Azure Developer", "Kong Certified", "Apigee Certified", "OAuth Specialist", "Kubernetes CKA", "Security+"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 22), "languages": random.sample(["Arabic", "English", "French", "Hindi", "Urdu"], k=random.randint(1, 3)),
            "remote": random.choice([True, True, False]), "hourly_rate": round(random.uniform(160, 700), 2),
            "apis_built": random.randint(1, 80), "clients_supported": random.randint(1, 40), "rating": round(random.uniform(4.0, 5.0), 1),
            "company": company, "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_project", "available", "training", "inactive"]),
            "notes": random.choice(["", "API gateway specialist", "OAuth expert", "Bilingual", "Available for integration"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Api Client")
    def generate_api_client(self, company=None, name=None, industry=None, employees=None, status=None, overrides=None):
        """Generates an API client with industry, size, contact, use cases, plan and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``industry`` (default ``None``): Optional industry value; the default or a generated value is used when omitted.
        - ``employees`` (default ``None``): Optional employees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``client_id``, ``client_code``, ``company_id``, ``name``, ``contact_name``, ``contact_title``, ``email``, ``phone``, ``industry``, ``city``, ``district``, ``address``, ``employees``, ``current_plan``, ``use_cases``, ``apis_in_use``, ``environments``, ``monthly_requests``, ``monthly_spend``, ``sla_required``, ``compliance_requirement``, ``webhook_url``, ``satisfaction_score``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Api Client |
        """
        company = company or self.generate_api_platform_company()
        if name is None:
            name = f"{random.choice(['Al Noor', 'Gulf', 'Saudi', 'Kingdom', 'Desert', 'Blue', 'Prime', 'Future'])} {random.choice(['Bank', 'Retail', 'Hospital', 'Logistics', 'Fintech', 'Marketplace', 'Agency', 'Telecom'])}"
        emp = int(employees) if employees is not None else random.choice([20, 50, 100, 250, 500, 1000, 2500])
        record = {
            "client_id": f"apcli_{secrets.token_hex(4)}", "client_code": f"CLI-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"), "name": name, "contact_name": self._person(),
            "contact_title": random.choice(["CTO", "CIO", "Integration Lead", "Head of Engineering", "Product Manager", "CEO"]),
            "email": f"api_{secrets.token_hex(3)}@client.example.sa", "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "industry": industry or random.choice(["Banking", "Retail", "Healthcare", "Government", "Logistics", "Telecom", "Fintech", "Real Estate", "SaaS"]),
            "city": random.choice(self.CITIES), "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}",
            "employees": emp, "current_plan": random.choice(list(self.PLAN_TYPES.keys())),
            "use_cases": random.sample(["Payments", "Identity verification", "Document signing", "Maps", "Weather", "SMS notifications", "Data enrichment", "Fraud checks", "Logistics tracking", "AI chat"], k=random.randint(2, 5)),
            "apis_in_use": random.randint(1, 12), "environments": random.sample(self.ENVIRONMENTS, k=random.randint(1, 3)),
            "monthly_requests": random.choice([10000, 50000, 100000, 500000, 1000000, 5000000, 20000000]),
            "monthly_spend": round(random.uniform(500, 80000), 2), "sla_required": random.choice(["99.5%", "99.9%", "99.95%", "99.99%"]),
            "compliance_requirement": random.choice(["None", "NCA ECC", "PCI DSS", "ISO 27001", "SOC 2", "Data residency", "HIPAA"]),
            "webhook_url": f"https://client_{secrets.token_hex(2)}.example.sa/webhooks",
            "satisfaction_score": round(random.uniform(3.8, 5.0), 1), "company": company, "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["lead", "active", "active", "active", "onboarding", "at_risk", "inactive"]),
            "notes": random.choice(["", "Multi-API integration", "Sandbox testing", "Enterprise SLA", "Renewal pending"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Api Product")
    def generate_api_product(self, company=None, name=None, category=None, version=None, pricing_per_1000_requests=None, status=None, overrides=None):
        """Generates an API product with category, version, base URL, auth, rate limit, SLA, pricing and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``version`` (default ``None``): Optional version value; the default or a generated value is used when omitted.
        - ``pricing_per_1000_requests`` (default ``None``): Optional pricing per 1000 requests value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``api_id``, ``api_code``, ``company_id``, ``company_name``, ``name``, ``category``, ``version``, ``base_url``, ``description``, ``auth_types``, ``endpoints_count``, ``method_types``, ``response_format``, ``pricing_per_1000_requests``, ``free_tier_requests``, ``rate_limit_per_minute``, ``sla_uptime``, ``avg_latency_ms``, ``timeout_seconds``, ``max_payload_kb``, ``sandbox_available``, ``webhooks_supported``, ``regions``, ``popular``, ``deprecated``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Api Product |
        """
        company = company or self.generate_api_platform_company()
        category = category or random.choice(company.get("categories", self.CATEGORIES))
        name = name or f"{random.choice(['Smart', 'Open', 'Direct', 'Unified', 'Instant', 'Secure', 'Global', 'Local'])} {category} API"
        price = float(pricing_per_1000_requests) if pricing_per_1000_requests is not None else round(random.uniform(0.05, 6.5), 3)
        record = {
            "api_id": f"apip_{secrets.token_hex(4)}", "api_code": f"API-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"), "company_name": company.get("name"), "name": name, "category": category,
            "version": version or f"v{random.randint(1, 4)}",
            "base_url": f"https://api.{name.lower().replace(' ', '-')}.example.sa/v{random.randint(1, 4)}",
            "description": random.choice(["Real-time verification", "Data lookup service", "Transaction processing", "Message delivery", "Document generation", "AI inference", "Tracking and events"]),
            "auth_types": random.sample(company.get("auth_types", self.AUTH_TYPES), k=min(len(company.get("auth_types", self.AUTH_TYPES)), random.randint(1, 3))),
            "endpoints_count": random.randint(3, 120), "method_types": random.sample(["GET", "POST", "PUT", "PATCH", "DELETE"], k=random.randint(2, 4)),
            "response_format": random.choice(["JSON", "XML", "JSON + XML", "CSV"]), "pricing_per_1000_requests": price,
            "free_tier_requests": int(company.get("free_tier_requests", 1000) or 1000),
            "rate_limit_per_minute": random.choice([60, 120, 300, 600, 1000, 3000, 10000]),
            "sla_uptime": company.get("uptime_sla", "99.9%"), "avg_latency_ms": random.randint(20, 400),
            "timeout_seconds": random.choice([5, 10, 15, 30, 60]), "max_payload_kb": random.choice([64, 256, 1024, 5120, 10240]),
            "sandbox_available": random.choice([True, True, True]), "webhooks_supported": random.choice([True, True, False]),
            "regions": random.sample(company.get("regions", ["Saudi Arabia", "UAE"]), k=min(len(company.get("regions", ["Saudi Arabia", "UAE"])), random.randint(1, 3))),
            "popular": random.choice([True, True, False]), "deprecated": random.choice([False, False, False, True]),
            "company": company, "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "beta", "maintenance", "deprecated", "retired"]),
            "notes": random.choice(["", "High volume API", "Free tier available", "Webhooks supported", "Beta features"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Api Endpoint")
    def generate_api_endpoint(self, api=None, method=None, path=None, auth_type=None, status=None, overrides=None):
        """Generates an API endpoint with method, path, auth, rate limit, latency, version and status.

        Arguments:
        - ``api`` (default ``None``): Optional api value; the default or a generated value is used when omitted.
        - ``method`` (default ``None``): Optional method value; the default or a generated value is used when omitted.
        - ``path`` (default ``None``): Optional path value; the default or a generated value is used when omitted.
        - ``auth_type`` (default ``None``): Optional auth type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``endpoint_id``, ``endpoint_code``, ``api_id``, ``api_name``, ``method``, ``path``, ``description``, ``auth_type``, ``rate_limit_per_minute``, ``avg_latency_ms``, ``max_latency_ms``, ``timeout_seconds``, ``request_format``, ``response_format``, ``idempotent``, ``cacheable``, ``deprecated``, ``requires_signature``, ``pagination``, ``version``, ``documented``, ``tested``, ``sla_uptime``, ``api``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Api Endpoint |
        """
        api = api or self.generate_api_product()
        method = method or random.choice(["GET", "POST", "PUT", "PATCH", "DELETE"])
        path = path or random.choice(["/v1/verify", "/v1/accounts", "/v1/payments", "/v1/messages", "/v1/documents", "/v1/search", "/v1/events", "/v1/status"])
        auth = auth_type or random.choice(api.get("auth_types", self.AUTH_TYPES))
        record = {
            "endpoint_id": f"apie_{secrets.token_hex(4)}", "endpoint_code": f"EP-{random.randint(10000, 99999)}",
            "api_id": api.get("api_id"), "api_name": api.get("name"), "method": method, "path": path,
            "description": random.choice(["Verify identity", "Create resource", "Retrieve details", "Send message", "Generate document", "Search records", "Receive event"]),
            "auth_type": auth, "rate_limit_per_minute": api.get("rate_limit_per_minute"),
            "avg_latency_ms": random.randint(10, max(30, int(api.get("avg_latency_ms", 100) or 100))),
            "max_latency_ms": random.randint(200, 3000), "timeout_seconds": api.get("timeout_seconds", 10),
            "request_format": random.choice(["JSON", "Form Data", "Query Params", "Multipart", "JSON + Query Params"]),
            "response_format": api.get("response_format", "JSON"), "idempotent": method in ("GET", "PUT", "DELETE"),
            "cacheable": method == "GET", "deprecated": api.get("deprecated", False), "requires_signature": auth in ("HMAC", "Mutual TLS"),
            "pagination": method == "GET" and random.choice([True, False]), "version": api.get("version"),
            "documented": random.choice([True, True, True, False]), "tested": random.choice([True, True, True, False]),
            "sla_uptime": api.get("sla_uptime"), "api": api, "currency": api.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "beta", "deprecated", "disabled"]),
            "notes": random.choice(["", "Requires API key", "Rate limited", "Supports pagination", "Webhook trigger"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Api Key")
    def generate_api_key(self, api=None, client=None, environment=None, scopes=None, expiry_days=None, status=None, overrides=None):
        """Generates an API key with environment, scopes, rate limit, creation/expiry dates and status.

        Arguments:
        - ``api`` (default ``None``): Optional api value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.
        - ``scopes`` (default ``None``): Optional scopes value; the default or a generated value is used when omitted.
        - ``expiry_days`` (default ``None``): Optional day offset/value for expiry days; derived from today when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``key_id``, ``key_prefix``, ``api_id``, ``api_name``, ``client_id``, ``client_name``, ``environment``, ``scopes``, ``rate_limit_per_minute``, ``quota_monthly_requests``, ``ip_allowlist``, ``created_at``, ``expiry_date``, ``expiry_days``, ``last_used_at``, ``usage_count``, ``active``, ``rotation_required``, ``webhooks_configured``, ``api``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Api Key |
        """
        api = api or self.generate_api_product()
        client = client or self.generate_api_client()
        environment = environment or random.choice(self.ENVIRONMENTS)
        days = int(expiry_days) if expiry_days is not None else random.choice([30, 90, 180, 365, 730])
        created = self._date_from_days(-random.randint(0, 60))
        record = {
            "key_id": f"apkey_{secrets.token_hex(4)}", "key_prefix": f"sk_{environment.lower()[:3]}_{secrets.token_hex(3)}",
            "api_id": api.get("api_id"), "api_name": api.get("name"), "client_id": client.get("client_id"), "client_name": client.get("name"),
            "environment": environment, "scopes": scopes or random.sample(["read", "write", "admin", "payments", "webhooks", "reports"], k=random.randint(1, 4)),
            "rate_limit_per_minute": api.get("rate_limit_per_minute"), "quota_monthly_requests": random.choice([10000, 50000, 100000, 500000, 1000000, 5000000]),
            "ip_allowlist": random.sample(["10.0.0.1", "192.168.1.10", "203.0.113.5", "198.51.100.20", "Any"], k=random.randint(1, 2)),
            "created_at": self._iso(datetime(created.year, created.month, created.day, tzinfo=timezone.utc)),
            "expiry_date": (created + timedelta(days=days)).isoformat(), "expiry_days": days,
            "last_used_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))) if random.choice([True, True, False]) else None,
            "usage_count": random.randint(0, 900000), "active": status not in ("revoked", "expired") if status else random.choice([True, True, True, False]),
            "rotation_required": days <= 90, "webhooks_configured": random.choice([True, False]),
            "api": api, "client": client, "currency": api.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "rotating", "expired", "revoked"]),
            "notes": random.choice(["", "Production key", "Sandbox testing", "Rotation due soon", "Restricted scopes"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Api Usage Record")
    def generate_api_usage_record(self, api=None, api_key=None, client=None, usage_date=None, requests=None, failed_requests=None, status=None, overrides=None):
        """Generates a usage record with successful/failed requests, success rate, cost, VAT and total.

        Arguments:
        - ``api`` (default ``None``): Optional api value; the default or a generated value is used when omitted.
        - ``api_key`` (default ``None``): Optional api key value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``usage_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``requests`` (default ``None``): Optional requests value; the default or a generated value is used when omitted.
        - ``failed_requests`` (default ``None``): Optional failed requests value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``usage_id``, ``usage_code``, ``api_id``, ``api_name``, ``api_key_id``, ``client_id``, ``client_name``, ``date``, ``requests``, ``requests_failed``, ``requests_successful``, ``success_rate_percent``, ``free_requests``, ``billable_requests``, ``price_per_1000_requests``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``avg_latency_ms``, ``p95_latency_ms``, ``p99_latency_ms``, ``rate_limit_hits``, ``quota_used_percent``, ``environment``, ``billing_period``, ``api``, ``api_key``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Api Usage Record |
        """
        api = api or self.generate_api_product()
        client = client or (api_key.get("client") if api_key else None) or self.generate_api_client()
        if api_key is None:
            api_key = self.generate_api_key(api=api, client=client)
        day = date.fromisoformat(str(usage_date)) if usage_date else self._date_from_days(0)
        total = int(requests) if requests is not None else random.choice([5000, 25000, 100000, 500000, 1000000, 5000000])
        failed = int(failed_requests) if failed_requests is not None else random.randint(0, max(1, total // 100))
        success = max(0, total - failed)
        billable_thousands = max(0.0, (total - int(api.get("free_tier_requests", 1000) or 1000)) / 1000.0)
        cost = round(billable_thousands * float(api.get("pricing_per_1000_requests", 0.5)), 2)
        vat = round(cost * 0.15, 2)
        record = {
            "usage_id": f"apusg_{secrets.token_hex(4)}", "usage_code": f"USG-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "api_id": api.get("api_id"), "api_name": api.get("name"), "api_key_id": api_key.get("key_id"),
            "client_id": client.get("client_id"), "client_name": client.get("name"), "date": day.isoformat(),
            "requests": total, "requests_failed": failed, "requests_successful": success,
            "success_rate_percent": round(success / total * 100.0, 2) if total else 100.0,
            "free_requests": int(api.get("free_tier_requests", 1000) or 1000), "billable_requests": max(0, total - int(api.get("free_tier_requests", 1000) or 1000)),
            "price_per_1000_requests": float(api.get("pricing_per_1000_requests", 0.5)),
            "cost": cost, "vat_percent": 15.0, "vat_amount": vat, "total": round(cost + vat, 2),
            "avg_latency_ms": random.randint(20, 800), "p95_latency_ms": random.randint(150, 2000), "p99_latency_ms": random.randint(300, 4000),
            "rate_limit_hits": random.randint(0, 200), "quota_used_percent": round(total / max(1, int(api_key.get("quota_monthly_requests", 100000) or 100000)) * 100.0, 1),
            "environment": api_key.get("environment"), "billing_period": day.strftime("%Y-%m"),
            "api": api, "api_key": api_key, "client": client, "currency": api.get("currency", "SAR"),
            "status": status or random.choice(["rated", "rated", "rated", "billed", "adjusted"]),
            "notes": random.choice(["", "Overage billed", "Free tier applied", "High latency observed", "Rate limit hits recorded"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Api Incident")
    def generate_api_incident(self, api=None, endpoint=None, client=None, incident_date=None, severity=None, downtime_minutes=None, status=None, overrides=None):
        """Generates an API incident with severity, downtime, root cause, SLA credit, VAT and total.

        Arguments:
        - ``api`` (default ``None``): Optional api value; the default or a generated value is used when omitted.
        - ``endpoint`` (default ``None``): Optional endpoint value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``incident_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``downtime_minutes`` (default ``None``): Optional duration/value for downtime minutes; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``incident_id``, ``incident_number``, ``api_id``, ``api_name``, ``endpoint_id``, ``endpoint_path``, ``client_id``, ``client_name``, ``date``, ``detected_at``, ``severity``, ``title``, ``category``, ``downtime_minutes``, ``affected_requests``, ``affected_clients``, ``root_cause``, ``resolution``, ``sla_credit_percent``, ``sla_credit_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``postmortem_done``, ``status_page_updated``, ``escalated``, ``api``, ``endpoint``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Api Incident |
        """
        api = api or self.generate_api_product()
        endpoint = endpoint or self.generate_api_endpoint(api=api)
        client = client or self.generate_api_client()
        day = date.fromisoformat(str(incident_date)) if incident_date else self._date_from_days(0)
        sev = severity or random.choice(["Low", "Medium", "High", "Critical"])
        downtime = int(downtime_minutes) if downtime_minutes is not None else random.choice([5, 10, 15, 30, 60, 120, 240, 480])
        credit_pct = {"Low": 0, "Medium": 5, "High": 10, "Critical": 25}.get(sev, 5)
        if downtime >= 120 and sev in ("High", "Critical"): credit_pct += 5
        base_monthly = max(500.0, float(client.get("monthly_spend", 5000.0) or 5000.0))
        credit = round(base_monthly * credit_pct / 100.0, 2)
        vat = round(credit * 0.15, 2)
        record = {
            "incident_id": f"apinc_{secrets.token_hex(4)}", "incident_number": f"INC-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "api_id": api.get("api_id"), "api_name": api.get("name"), "endpoint_id": endpoint.get("endpoint_id"),
            "endpoint_path": endpoint.get("path"), "client_id": client.get("client_id"), "client_name": client.get("name"),
            "date": day.isoformat(), "detected_at": self._iso(datetime(day.year, day.month, day.day, random.randint(0, 23), random.choice([0, 5, 10, 15, 20, 30, 45]), tzinfo=timezone.utc)),
            "severity": sev, "title": random.choice(["Elevated error rate", "API timeout", "Authentication failures", "Gateway outage", "High latency", "Rate limiter misconfiguration", "Webhook delivery delay"]),
            "category": random.choice(["Availability", "Latency", "Authentication", "Network", "Database", "Deployment", "Third-Party", "Configuration"]),
            "downtime_minutes": downtime, "affected_requests": random.randint(100, 100000), "affected_clients": random.randint(1, 50),
            "root_cause": random.choice(["Deployment issue", "Database lock", "Certificate expiry", "Traffic spike", "Provider outage", "Configuration error", "Under investigation"]),
            "resolution": random.choice(["Rolled back deployment", "Scaled capacity", "Renewed certificate", "Restarted service", "Applied fix", "Pending"]),
            "sla_credit_percent": credit_pct, "sla_credit_amount": credit, "vat_percent": 15.0, "vat_amount": vat, "total": round(credit + vat, 2),
            "postmortem_done": random.choice([True, True, False]), "status_page_updated": random.choice([True, True, True, False]),
            "escalated": random.choice([True, False]), "api": api, "endpoint": endpoint, "client": client,
            "currency": api.get("currency", "SAR"),
            "status": status or random.choice(["open", "open", "investigating", "mitigating", "resolved", "resolved", "closed"]),
            "notes": random.choice(["", "Client notified", "SLA credit approved", "Root cause identified", "Postmortem scheduled"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Api Subscription Contract")
    def generate_api_subscription_contract(self, company=None, client=None, plan=None, months=None, start_date=None, monthly_fee=None, status=None, overrides=None):
        """Generates an API subscription contract with plan, term, quota, overage, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``monthly_fee`` (default ``None``): Optional monthly fee value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``contract_id``, ``contract_number``, ``company_id``, ``company_name``, ``client_id``, ``client_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``included_requests_monthly``, ``overage_price_per_1000``, ``rate_limit_per_minute``, ``sla_uptime``, ``support_level``, ``included_environments``, ``webhooks_included``, ``auto_renew``, ``renewal_notice_days``, ``payment_terms``, ``company``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Api Subscription Contract |
        """
        company = company or self.generate_api_platform_company()
        client = client or self.generate_api_client(company=company)
        plan = plan if plan in self.PLAN_TYPES else random.choice(list(self.PLAN_TYPES.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12, 24, 36])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        fee = float(monthly_fee) if monthly_fee is not None else float(self.PLAN_TYPES[plan] or random.uniform(500, 5000))
        subtotal = round(fee * duration, 2)
        discount_pct = 15 if duration >= 24 else (10 if duration >= 12 else (5 if duration >= 6 else 0))
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "contract_id": f"apctr_{secrets.token_hex(4)}", "contract_number": f"API-CTR-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"), "company_name": company.get("name"), "client_id": client.get("client_id"), "client_name": client.get("name"),
            "plan": plan, "start_date": day.isoformat(), "end_date": (day + timedelta(days=duration * 30)).isoformat(), "months": duration,
            "monthly_fee": fee, "subtotal": subtotal, "discount_percent": discount_pct, "discount_amount": discount,
            "vat_percent": 15.0, "vat_amount": vat, "total": round(subtotal - discount + vat, 2),
            "included_requests_monthly": {"Free": 1000, "Developer": 50000, "Starter": 250000, "Business": 2000000, "Enterprise": 20000000, "Pay-as-you-go": 0}.get(plan, 50000),
            "overage_price_per_1000": round(random.uniform(0.1, 3.5), 3),
            "rate_limit_per_minute": {"Free": 60, "Developer": 120, "Starter": 300, "Business": 1000, "Enterprise": 10000, "Pay-as-you-go": 300}.get(plan, 120),
            "sla_uptime": {"Free": "No SLA", "Developer": "99.5%", "Starter": "99.9%", "Business": "99.95%", "Enterprise": "99.99%", "Pay-as-you-go": "99.5%"}.get(plan, "99.9%"),
            "support_level": {"Free": "Community", "Developer": "Email", "Starter": "Email", "Business": "Priority", "Enterprise": "24x7 Dedicated", "Pay-as-you-go": "Email"}.get(plan, "Email"),
            "included_environments": {"Free": 1, "Developer": 2, "Starter": 3, "Business": 4, "Enterprise": 4, "Pay-as-you-go": 2}.get(plan, 2),
            "webhooks_included": plan not in ("Free",),
            "auto_renew": random.choice([True, False]), "renewal_notice_days": random.choice([30, 60, 90]),
            "payment_terms": random.choice(["Net 15", "Net 30", "Net 45"]), "company": company, "client": client,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "active", "pending_renewal", "expired", "terminated"]),
            "notes": random.choice(["", "Overage billed monthly", "Priority support", "Annual discount applied", "Renewal scheduled"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Api Platform Invoice")
    def generate_api_platform_invoice(self, company=None, subscription=None, usage_record=None, client=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled API platform invoice from subscription contracts and usage records.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``usage_record`` (default ``None``): Optional usage record value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``client_id``, ``client_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``billing_period``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Api Platform Invoice |
        """
        company = company or self.generate_api_platform_company()
        if client is None:
            client = (subscription or {}).get("client") or (usage_record or {}).get("client") or self.generate_api_client(company=company)
        items = []
        if subscription:
            items.append({"description": f"{subscription.get('plan', '')} API plan ({subscription.get('months', 1)} months)", "quantity": 1, "unit_price": float(subscription.get("subtotal", 0.0))})
        if usage_record:
            items.append({"description": f"{usage_record.get('api_name', 'API')} usage ({usage_record.get('billable_requests', 0)} billable requests)", "quantity": 1, "unit_price": float(usage_record.get("cost", 0.0))})
        if not items:
            items.append({"description": "API platform services", "quantity": 1, "unit_price": 1000.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"api_{secrets.token_hex(4)}", "invoice_number": f"INV-API-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"), "company_name": company.get("name"), "client_id": client.get("client_id"), "client_name": client.get("name"),
            "line_items": items, "subtotal": subtotal, "discount_percent": extra_pct, "discount_amount": discount,
            "vat_percent": 15.0, "vat_amount": vat, "total": round(subtotal - discount + vat, 2),
            "currency": company.get("currency", "SAR"), "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=15)).isoformat(), "billing_period": self._now().strftime("%Y-%m"),
            "payment_method": random.choice(["Bank Transfer", "Bank Transfer", "Card", "Cheque"]), "company": company,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Usage included", "Subscription included", "Overage included"]),
        }
        return self._merge_overrides(record, overrides)
