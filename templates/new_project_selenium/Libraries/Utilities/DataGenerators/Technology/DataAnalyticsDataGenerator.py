import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class DataAnalyticsDataGenerator:
    """
    Robot Framework library for data-analytics test data: consultancies,
    engineers, clients, datasets, projects, dashboards, reports, pipeline runs,
    subscription contracts and invoices.

    Generators are dynamic, derive project end dates, hours, costs, dataset
    sizes, pipeline success rates, contract totals and invoice totals from linked
    records and accept optional explicit arguments plus an ``overrides``
    dictionary.

    Examples:
    | ${company}= | Generate Data Analytics Company | city=Riyadh |
    | ${project}= | Generate Data Analytics Project | weeks=8 |
    | ${run}= | Generate Data Analytics Pipeline Run | rows_processed=100000 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    TOOLS = ["Power BI", "Tableau", "Looker", "Snowflake", "Databricks", "dbt", "Apache Airflow", "Python", "SQL", "Microsoft Fabric", "BigQuery", "Excel", "R", "Apache Spark"]
    PROJECT_TYPES = ["Data Warehouse", "Dashboards & Reporting", "Data Migration", "Machine Learning", "Data Governance", "Real-Time Analytics", "Customer Analytics", "Financial Analytics", "Data Quality", "Self-Service BI"]
    SUBSCRIPTION_PLANS = {"Starter": 4500.0, "Growth": 9000.0, "Business": 18000.0, "Enterprise": 36000.0, "Analytics Partner": 22000.0}
    DATA_MATURITY = ["Low", "Medium", "High"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["DataBridge", "Insight Analytics", "Al Noor Data", "Blue Metric", "Desert BI", "Decision Lab", "Quantify", "Clear Data"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(DataAnalyticsDataGenerator.FIRST_NAMES)} {random.choice(DataAnalyticsDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Data Analytics Tools")
    def get_data_analytics_tools(self):
        """Returns supported data analytics tools.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Data Analytics Tools |
        """
        return list(self.TOOLS)

    @keyword("Get Data Analytics Project Types")
    def get_data_analytics_project_types(self):
        """Returns supported data analytics project types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Data Analytics Project Types |
        """
        return list(self.PROJECT_TYPES)

    @keyword("Generate Data Analytics Company")
    def generate_data_analytics_company(self, name=None, city=None, status=None, overrides=None):
        """Generates an analytics consultancy with team, clients, tools, services, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``founder_name``, ``cto_name``, ``data_lead_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``engineers_count``, ``clients_count``, ``tools``, ``project_types``, ``industries``, ``cloud_partners``, ``managed_analytics``, ``dashboard_service``, ``ml_service``, ``data_governance``, ``iso_27001``, ``soc2``, ``remote_delivery``, ``on_site_days_per_week``, ``avg_project_weeks``, ``hourly_rate``, ``subscription_from``, ``response_time_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Analytics Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"daco_{secrets.token_hex(4)}",
            "company_code": f"DAC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "founder_name": self._person(),
            "cto_name": self._person(),
            "data_lead_name": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@analytics.example.sa",
            "website": f"https://www.analytics_{secrets.token_hex(2)}.example.sa",
            "engineers_count": random.randint(4, 120),
            "clients_count": random.randint(5, 180),
            "tools": random.sample(self.TOOLS, k=random.randint(4, 8)),
            "project_types": random.sample(self.PROJECT_TYPES, k=random.randint(4, 7)),
            "industries": random.sample(["Banking", "Retail", "Healthcare", "Government", "Logistics", "Telecom", "Energy", "Education", "SaaS"], k=random.randint(2, 5)),
            "cloud_partners": random.sample(["Microsoft Azure", "AWS", "Google Cloud", "Snowflake", "Databricks", "Oracle Cloud"], k=random.randint(2, 4)),
            "managed_analytics": random.choice([True, True, False]),
            "dashboard_service": random.choice([True, True, False]),
            "ml_service": random.choice([True, True, False]),
            "data_governance": random.choice([True, True, False]),
            "iso_27001": random.choice([True, False]),
            "soc2": random.choice([True, False]),
            "remote_delivery": random.choice([True, True, False]),
            "on_site_days_per_week": random.choice([0, 1, 2, 3, 5]),
            "avg_project_weeks": random.choice([4, 6, 8, 12, 16, 24]),
            "hourly_rate": round(random.uniform(250, 950), 2),
            "subscription_from": self.SUBSCRIPTION_PLANS["Starter"],
            "response_time_hours": random.choice([2, 4, 8, 24, 48]),
            "staff_count": random.randint(8, 180),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 900),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "delivering", "presales", "inactive"]),
            "notes": random.choice(["", "Microsoft Fabric partner", "Managed analytics", "Data governance specialists", "ML projects"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Analytics Engineer")
    def generate_data_analytics_engineer(self, company=None, name=None, role=None, seniority=None, status=None, overrides=None):
        """Generates a data engineer with role, seniority, skills, certifications, rate and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``seniority`` (default ``None``): Optional seniority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``engineer_id``, ``engineer_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``role``, ``seniority``, ``skills``, ``certifications``, ``experience_years``, ``languages``, ``remote``, ``hourly_rate``, ``projects_delivered``, ``clients_served``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Analytics Engineer |
        """
        company = company or self.generate_data_analytics_company()
        name = name or self._person()
        record = {
            "engineer_id": f"daeng_{secrets.token_hex(4)}",
            "engineer_code": f"ENG-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@engineer.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "role": role or random.choice(["Data Engineer", "Analytics Engineer", "BI Developer", "Data Scientist", "ML Engineer", "Data Platform Engineer", "Data Governance Analyst"]),
            "seniority": seniority or random.choice(["Junior", "Mid-Level", "Senior", "Lead", "Principal"]),
            "skills": random.sample(["SQL", "Python", "dbt", "Airflow", "Snowflake", "Databricks", "Power BI", "Tableau", "Azure Data Factory", "Spark", "Data Modeling", "Data Quality", "Machine Learning", "Azure", "AWS"], k=random.randint(4, 8)),
            "certifications": random.sample(["Azure Data Engineer", "AWS Data Analytics", "SnowPro Core", "Databricks Engineer", "Tableau Desktop", "Power BI Data Analyst", "Google Data Engineer", "Scrum Master"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 22),
            "languages": random.sample(["Arabic", "English", "French", "Hindi", "Urdu"], k=random.randint(1, 3)),
            "remote": random.choice([True, True, False]),
            "hourly_rate": round(random.uniform(220, 900), 2),
            "projects_delivered": random.randint(2, 120),
            "clients_served": random.randint(1, 50),
            "rating": round(random.uniform(4.1, 5.0), 1),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_project", "available", "training", "inactive"]),
            "notes": random.choice(["", "Databricks certified", "BI specialist", "Bilingual", "Available for new project"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Analytics Client")
    def generate_data_analytics_client(self, company=None, name=None, industry=None, employees=None, status=None, overrides=None):
        """Generates a client with industry, size, data maturity, tools, plan and contact details.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``industry`` (default ``None``): Optional industry value; the default or a generated value is used when omitted.
        - ``employees`` (default ``None``): Optional employees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``client_id``, ``client_code``, ``company_id``, ``name``, ``contact_name``, ``contact_title``, ``email``, ``phone``, ``industry``, ``city``, ``district``, ``address``, ``employees``, ``data_maturity``, ``current_tools``, ``cloud_provider``, ``data_sources_count``, ``analytics_use_cases``, ``compliance_requirement``, ``subscription_plan``, ``monthly_spend``, ``satisfaction_score``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Analytics Client |
        """
        company = company or self.generate_data_analytics_company()
        if name is None:
            name = f"{random.choice(['Al Noor', 'Gulf', 'Saudi', 'Kingdom', 'Desert', 'Blue', 'Prime', 'Future'])} {random.choice(['Bank', 'Retail', 'Hospital', 'Logistics', 'Energy', 'Telecom', 'Holdings', 'University'])}"
        emp = int(employees) if employees is not None else random.choice([50, 100, 250, 500, 1000, 2500, 5000])
        record = {
            "client_id": f"dacli_{secrets.token_hex(4)}",
            "client_code": f"CLI-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "name": name,
            "contact_name": self._person(),
            "contact_title": random.choice(["CDO", "IT Director", "Head of Analytics", "CFO", "COO", "Business Intelligence Manager", "CEO"]),
            "email": f"data_{secrets.token_hex(3)}@client.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "industry": industry or random.choice(["Banking", "Retail", "Healthcare", "Government", "Logistics", "Telecom", "Energy", "Education", "SaaS"]),
            "city": random.choice(self.CITIES),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}",
            "employees": emp,
            "data_maturity": random.choice(self.DATA_MATURITY),
            "current_tools": random.sample(self.TOOLS, k=random.randint(1, 5)),
            "cloud_provider": random.choice(["Azure", "AWS", "Google Cloud", "On-Premise", "Hybrid", "Oracle Cloud"]),
            "data_sources_count": random.randint(3, 80),
            "analytics_use_cases": random.sample(["Executive dashboards", "Sales analytics", "Finance reporting", "Operations monitoring", "Customer segmentation", "Fraud detection", "Forecasting", "Regulatory reporting", "Data quality"], k=random.randint(2, 5)),
            "compliance_requirement": random.choice(["None", "Regulatory", "Data residency", "ISO 27001", "NCA ECC", "PCI DSS", "Data privacy"]),
            "subscription_plan": random.choice(list(self.SUBSCRIPTION_PLANS.keys())),
            "monthly_spend": round(random.uniform(3000, 65000), 2),
            "satisfaction_score": round(random.uniform(3.8, 5.0), 1),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "onboarding", "at_risk", "suspended", "churned"]),
            "notes": random.choice(["", "Cloud migration planned", "Executive dashboards", "Data governance program", "Renewal pending"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Analytics Dataset")
    def generate_data_analytics_dataset(self, company=None, client=None, name=None, domain=None, rows_count=None, columns_count=None, size_gb=None, status=None, overrides=None):
        """Generates a dataset with source, schema, rows, columns, size, quality, PII, refresh and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``domain`` (default ``None``): Optional domain value; the default or a generated value is used when omitted.
        - ``rows_count`` (default ``None``): Optional number of rows items; randomized when omitted.
        - ``columns_count`` (default ``None``): Optional number of columns items; randomized when omitted.
        - ``size_gb`` (default ``None``): Optional size gb value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``dataset_id``, ``dataset_code``, ``company_id``, ``client_id``, ``client_name``, ``name``, ``domain``, ``layer``, ``source_system``, ``format``, ``rows_count``, ``columns_count``, ``size_gb``, ``refresh_frequency``, ``quality_score``, ``quality_checks``, ``contains_pii``, ``pii_masked``, ``owner_name``, ``retention_days``, ``last_refreshed``, ``next_refresh``, ``schema_version``, ``company``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Analytics Dataset |
        """
        company = company or self.generate_data_analytics_company()
        client = client or self.generate_data_analytics_client(company=company)
        rows = int(rows_count) if rows_count is not None else random.choice([5000, 25000, 100000, 500000, 1000000, 5000000, 20000000])
        columns = int(columns_count) if columns_count is not None else random.randint(5, 120)
        if size_gb is not None:
            size = float(size_gb)
        else:
            size = round(max(0.01, rows * columns * random.uniform(0.000004, 0.00002)), 2)
        domain = domain or random.choice(["Sales", "Finance", "Customers", "Operations", "HR", "Marketing", "Inventory", "Logistics", "Healthcare", "Risk"])
        name = name or f"{domain} Data Mart"
        record = {
            "dataset_id": f"dads_{secrets.token_hex(4)}",
            "dataset_code": f"DS-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "name": name,
            "domain": domain,
            "layer": random.choice(["Bronze", "Silver", "Gold", "Staging", "Curated", "Reporting"]),
            "source_system": random.choice(["ERP", "CRM", "POS", "E-Commerce", "Billing", "HR System", "Warehouse", "IoT", "Spreadsheet", "Third-Party API"]),
            "format": random.choice(["Delta", "Parquet", "CSV", "JSON", "SQL Table", "Avro", "Iceberg"]),
            "rows_count": rows,
            "columns_count": columns,
            "size_gb": size,
            "refresh_frequency": random.choice(["Real-time", "Hourly", "Daily", "Weekly", "Monthly"]),
            "quality_score": round(random.uniform(62.0, 99.5), 1),
            "quality_checks": random.randint(5, 60),
            "contains_pii": random.choice([True, True, False]),
            "pii_masked": random.choice([True, True, False]),
            "owner_name": self._person(),
            "retention_days": random.choice([30, 90, 180, 365, 730, 1825]),
            "last_refreshed": self._iso(self._now() - timedelta(hours=random.randint(0, 72))),
            "next_refresh": self._iso(self._now() + timedelta(hours=random.randint(1, 24))),
            "schema_version": f"v{random.randint(1, 4)}.{random.randint(0, 9)}",
            "company": company,
            "client": client,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "certified", "refreshing", "deprecated", "quarantined"]),
            "notes": random.choice(["", "Certified dataset", "Contains PII", "Daily refresh", "Executive reporting source"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Analytics Project")
    def generate_data_analytics_project(self, company=None, client=None, engineer=None, name=None, project_type=None, start_date=None, weeks=None, budget=None, status=None, overrides=None):
        """Generates an analytics project with schedule, budget, estimated/actual hours, cost and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``engineer`` (default ``None``): Optional engineer value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``project_type`` (default ``None``): Optional project type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``project_code``, ``company_id``, ``client_id``, ``client_name``, ``engineer_id``, ``engineer_name``, ``name``, ``project_type``, ``start_date``, ``weeks``, ``end_date``, ``priority``, ``hourly_rate``, ``budget``, ``estimated_hours``, ``actual_hours``, ``cost_to_date``, ``budget_remaining``, ``progress_percent``, ``team_size``, ``tools``, ``deliverables``, ``data_sources_count``, ``cloud``, ``remote_delivery``, ``company``, ``client``, ``engineer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Analytics Project |
        """
        company = company or self.generate_data_analytics_company()
        client = client or self.generate_data_analytics_client(company=company)
        engineer = engineer or self.generate_data_analytics_engineer(company=company)
        project_type = project_type or random.choice(company.get("project_types", self.PROJECT_TYPES))
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(weeks) if weeks is not None else random.choice([4, 6, 8, 12, 16, 20])
        hourly = float(engineer.get("hourly_rate", 450.0))
        total_budget = float(budget) if budget is not None else round(random.uniform(25000, 350000), 2)
        estimated_hours = round(total_budget / hourly, 1) if hourly else 0.0
        actual_hours = round(max(0.0, estimated_hours * random.uniform(0.25, 1.1)), 1)
        cost_to_date = round(actual_hours * hourly * random.uniform(0.92, 1.0), 2)
        record = {
            "project_id": f"dapr_{secrets.token_hex(4)}",
            "project_code": f"PRJ-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "engineer_id": engineer.get("engineer_id"),
            "engineer_name": engineer.get("name"),
            "name": name or f"{project_type} for {client.get('name')}",
            "project_type": project_type,
            "start_date": day.isoformat(),
            "weeks": duration,
            "end_date": (day + timedelta(weeks=duration)).isoformat(),
            "priority": random.choice(["Low", "Medium", "Medium", "High", "Critical"]),
            "hourly_rate": hourly,
            "budget": total_budget,
            "estimated_hours": estimated_hours,
            "actual_hours": actual_hours,
            "cost_to_date": cost_to_date,
            "budget_remaining": round(total_budget - cost_to_date, 2),
            "progress_percent": round(min(100.0, actual_hours / max(1.0, estimated_hours) * random.uniform(65.0, 100.0)), 1),
            "team_size": random.randint(1, 8),
            "tools": random.sample(company.get("tools", self.TOOLS), k=min(len(company.get("tools", self.TOOLS)), random.randint(2, 5))),
            "deliverables": random.sample(["Data model", "ETL pipelines", "Power BI dashboard", "Data quality rules", "Migration plan", "Governance policy", "ML prototype", "User training"], k=random.randint(2, 4)),
            "data_sources_count": random.randint(2, 25),
            "cloud": random.choice(company.get("cloud_partners", ["Azure", "AWS", "Snowflake"])),
            "remote_delivery": random.choice([True, True, False]),
            "company": company,
            "client": client,
            "engineer": engineer,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["planned", "active", "active", "active", "uat", "on_hold", "completed", "cancelled"]),
            "notes": random.choice(["", "Weekly steering meeting", "Milestone 1 approved", "Client requested change", "Phase 2 planned"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Analytics Dashboard")
    def generate_data_analytics_dashboard(self, project=None, client=None, name=None, tool=None, pages_count=None, charts_count=None, status=None, overrides=None):
        """Generates a dashboard with tool, pages, charts, data sources, users, load time, security and status.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``tool`` (default ``None``): Optional tool value; the default or a generated value is used when omitted.
        - ``pages_count`` (default ``None``): Optional number of pages items; randomized when omitted.
        - ``charts_count`` (default ``None``): Optional number of charts items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``dashboard_id``, ``dashboard_code``, ``project_id``, ``client_id``, ``client_name``, ``name``, ``owner_name``, ``tool``, ``pages_count``, ``charts_count``, ``data_sources_count``, ``datasets``, ``refresh_frequency``, ``users_count``, ``load_time_seconds``, ``performance_grade``, ``mobile_enabled``, ``row_level_security``, ``export_enabled``, ``bookmarks_count``, ``alerts_configured``, ``usage_last_month``, ``uat_passed``, ``go_live_date``, ``project``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Analytics Dashboard |
        """
        company = None
        if project:
            company = project.get("company")
        if not company:
            company = self.generate_data_analytics_company()
        project = project or self.generate_data_analytics_project(company=company)
        client = client or project.get("client") or self.generate_data_analytics_client(company=company)
        tool = tool or random.choice(["Power BI", "Tableau", "Looker", "Microsoft Fabric", "Qlik", "Metabase", "Custom Web App"])
        pages = int(pages_count) if pages_count is not None else random.randint(1, 12)
        charts = int(charts_count) if charts_count is not None else pages * random.randint(2, 6)
        load_time = round(random.uniform(0.8, 12.0), 2)
        record = {
            "dashboard_id": f"dadb_{secrets.token_hex(4)}",
            "dashboard_code": f"DB-{random.randint(1000, 9999)}",
            "project_id": project.get("project_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "name": name or f"{random.choice(['Executive', 'Sales', 'Finance', 'Operations', 'Customer', 'Logistics'])} Dashboard",
            "owner_name": project.get("engineer_name") or self._person(),
            "tool": tool,
            "pages_count": pages,
            "charts_count": charts,
            "data_sources_count": random.randint(1, 12),
            "datasets": random.sample(["Sales Mart", "Finance Mart", "Customer 360", "Operations Mart", "Inventory Mart", "HR Mart"], k=random.randint(1, 3)),
            "refresh_frequency": random.choice(["Real-time", "Hourly", "Daily", "Daily", "Weekly", "Monthly"]),
            "users_count": random.randint(5, 800),
            "load_time_seconds": load_time,
            "performance_grade": "A" if load_time <= 2.0 else ("B" if load_time <= 4.0 else ("C" if load_time <= 8.0 else "D")),
            "mobile_enabled": random.choice([True, True, False]),
            "row_level_security": random.choice([True, True, False]),
            "export_enabled": random.choice([True, True, False]),
            "bookmarks_count": random.randint(0, 12),
            "alerts_configured": random.randint(0, 8),
            "usage_last_month": random.randint(0, 5000),
            "uat_passed": random.choice([True, True, False]),
            "go_live_date": self._date_from_days(-random.randint(0, 180)).isoformat(),
            "project": project,
            "client": client,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["design", "development", "development", "uat", "published", "published", "published", "archived"]),
            "notes": random.choice(["", "Row-level security enabled", "Mobile layout ready", "Refresh alerts configured", "UAT feedback addressed"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Analytics Report")
    def generate_data_analytics_report(self, project=None, client=None, name=None, report_type=None, report_date=None, period_days=None, status=None, overrides=None):
        """Generates an analytics report with period, metrics, pages, insights, action items and status.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``report_type`` (default ``None``): Optional report type override; a realistic value is chosen when omitted.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).
        - ``period_days`` (default ``None``): Optional number of days covered by the report.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``project_id``, ``client_id``, ``client_name``, ``name``, ``report_type``, ``period_start``, ``period_end``, ``period_days``, ``metrics_count``, ``pages_count``, ``data_sources_count``, ``generated_by``, ``generated_at``, ``insight_count``, ``action_items``, ``anomalies_detected``, ``forecast_included``, ``executive_summary``, ``approved``, ``approved_by``, ``shared_with``, ``project``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Analytics Report |
        """
        company = None
        if project:
            company = project.get("company")
        if not company:
            company = self.generate_data_analytics_company()
        project = project or self.generate_data_analytics_project(company=company)
        client = client or project.get("client") or self.generate_data_analytics_client(company=company)
        report_type = report_type or random.choice(["Executive", "Operational", "Ad-hoc", "Compliance", "Finance", "Customer", "Data Quality"])
        end = date.fromisoformat(str(report_date)) if report_date else self._date_from_days(0)
        days = int(period_days) if period_days is not None else random.choice([7, 14, 30, 60, 90])
        start = end - timedelta(days=days)
        record = {
            "report_id": f"darp_{secrets.token_hex(4)}",
            "report_code": f"RPT-{end.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "project_id": project.get("project_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "name": name or f"{report_type} Analytics Report",
            "report_type": report_type,
            "period_start": start.isoformat(),
            "period_end": end.isoformat(),
            "period_days": days,
            "metrics_count": random.randint(5, 45),
            "pages_count": random.randint(2, 30),
            "data_sources_count": random.randint(1, 15),
            "generated_by": project.get("engineer_name") or self._person(),
            "generated_at": self._iso(self._now()),
            "insight_count": random.randint(2, 12),
            "action_items": random.randint(0, 8),
            "anomalies_detected": random.randint(0, 5),
            "forecast_included": random.choice([True, False]),
            "executive_summary": random.choice([True, True, False]),
            "approved": random.choice([True, True, False]),
            "approved_by": random.choice([client.get("contact_name"), None]),
            "shared_with": random.sample(["CEO", "CFO", "COO", "Board", "Department Heads", "Client Team"], k=random.randint(1, 3)),
            "project": project,
            "client": client,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "draft", "in_review", "approved", "published", "published", "archived"]),
            "notes": random.choice(["", "Board pack included", "Action items assigned", "Data quality caveat noted", "Shared with client"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Analytics Pipeline Run")
    def generate_data_analytics_pipeline_run(self, project=None, dataset=None, pipeline_name=None, run_date=None, rows_processed=None, rows_failed=None, duration_minutes=None, sla_minutes=None, status=None, overrides=None):
        """Generates a pipeline run with rows succeeded/failed, success rate, duration, SLA and compute cost.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``dataset`` (default ``None``): Optional dataset value; the default or a generated value is used when omitted.
        - ``pipeline_name`` (default ``None``): Optional pipeline name override; a realistic value is chosen when omitted.
        - ``run_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``rows_processed`` (default ``None``): Optional rows processed value; the default or a generated value is used when omitted.
        - ``rows_failed`` (default ``None``): Optional rows failed value; the default or a generated value is used when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``sla_minutes`` (default ``None``): Optional duration/value for sla minutes; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``run_id``, ``run_code``, ``project_id``, ``dataset_id``, ``dataset_name``, ``pipeline_name``, ``run_date``, ``start_time``, ``duration_minutes``, ``rows_processed``, ``rows_failed``, ``rows_succeeded``, ``success_rate``, ``retries_count``, ``status_reason``, ``sla_minutes``, ``sla_met``, ``trigger``, ``compute_engine``, ``compute_cost``, ``data_quality_passed``, ``notification_sent``, ``project``, ``dataset``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Analytics Pipeline Run |
        """
        company = None
        if project:
            company = project.get("company")
        if not company:
            company = self.generate_data_analytics_company()
        project = project or self.generate_data_analytics_project(company=company)
        if dataset is None and project.get("client"):
            dataset = self.generate_data_analytics_dataset(company=company, client=project.get("client"))
        elif dataset is None:
            dataset = self.generate_data_analytics_dataset(company=company)
        day = date.fromisoformat(str(run_date)) if run_date else self._date_from_days(0)
        processed = int(rows_processed) if rows_processed is not None else random.choice([10000, 50000, 100000, 500000, 1000000, 5000000])
        failed = int(rows_failed) if rows_failed is not None else random.randint(0, max(1, processed // 20))
        succeeded = max(0, processed - failed)
        duration = int(duration_minutes) if duration_minutes is not None else random.randint(2, 180)
        sla = int(sla_minutes) if sla_minutes is not None else random.choice([30, 60, 90, 120, 180])
        compute_rate = round(random.uniform(0.4, 2.5), 2)
        compute_cost = round(duration / 60.0 * compute_rate * random.uniform(2.0, 12.0), 2)
        record = {
            "run_id": f"darn_{secrets.token_hex(4)}",
            "run_code": f"RUN-{day.strftime('%Y%m%d')}-{random.randint(1000, 9999)}",
            "project_id": project.get("project_id"),
            "dataset_id": dataset.get("dataset_id"),
            "dataset_name": dataset.get("name"),
            "pipeline_name": pipeline_name or random.choice(["sales_daily_load", "finance_month_end", "customer_360_refresh", "operations_sync", "inventory_snapshot", "risk_scoring", "data_quality_check"]),
            "run_date": day.isoformat(),
            "start_time": random.choice(["01:00", "02:00", "03:00", "04:00", "05:00", "06:00", "12:00", "18:00"]),
            "duration_minutes": duration,
            "rows_processed": processed,
            "rows_failed": failed,
            "rows_succeeded": succeeded,
            "success_rate": round(succeeded / processed * 100.0, 2) if processed else 100.0,
            "retries_count": random.randint(0, 3),
            "status_reason": random.choice(["Completed", "Completed with warnings", "Schema drift handled", "Source timeout", "Upstream delay"]),
            "sla_minutes": sla,
            "sla_met": duration <= sla,
            "trigger": random.choice(["Scheduled", "Manual", "API", "Dependency", "Backfill"]),
            "compute_engine": random.choice(["Databricks", "Snowflake", "Azure Data Factory", "Airflow", "Spark", "dbt Cloud"]),
            "compute_cost": compute_cost,
            "data_quality_passed": random.choice([True, True, True, False]),
            "notification_sent": random.choice([True, True, False]),
            "project": project,
            "dataset": dataset,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["queued", "running", "success", "success", "success", "success_with_warnings", "failed", "cancelled"]),
            "notes": random.choice(["", "Retry succeeded", "Minor schema drift", "Data quality checks passed", "SLA met"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Analytics Subscription Contract")
    def generate_data_analytics_subscription_contract(self, company=None, client=None, plan=None, months=None, start_date=None, monthly_fee=None, status=None, overrides=None):
        """Generates a subscription contract with plan, term, fees, discount, VAT, total and status.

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
        Dictionary with keys: ``contract_id``, ``contract_number``, ``company_id``, ``company_name``, ``client_id``, ``client_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``dashboards_limited``, ``datasets_limited``, ``included_hours_monthly``, ``response_time_hours``, ``quarterly_reviews``, ``auto_renew``, ``renewal_notice_days``, ``payment_terms``, ``company``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Analytics Subscription Contract |
        """
        company = company or self.generate_data_analytics_company()
        client = client or self.generate_data_analytics_client(company=company)
        plan = plan if plan in self.SUBSCRIPTION_PLANS else random.choice(list(self.SUBSCRIPTION_PLANS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12, 24, 36])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        fee = float(monthly_fee) if monthly_fee is not None else float(self.SUBSCRIPTION_PLANS[plan])
        if monthly_fee is None:
            fee = round(fee + max(0, int(client.get("data_sources_count", 3) or 3) - 3) * 250.0, 2)
        subtotal = round(fee * duration, 2)
        discount_pct = 15 if duration >= 24 else (10 if duration >= 12 else (5 if duration >= 6 else 0))
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "contract_id": f"dactr_{secrets.token_hex(4)}",
            "contract_number": f"DAC-CTR-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "plan": plan,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "monthly_fee": fee,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "dashboards_limited": {"Starter": 3, "Growth": 8, "Business": 20, "Enterprise": 50, "Analytics Partner": 30}.get(plan, 5),
            "datasets_limited": {"Starter": 5, "Growth": 15, "Business": 40, "Enterprise": 120, "Analytics Partner": 80}.get(plan, 10),
            "included_hours_monthly": {"Starter": 10, "Growth": 25, "Business": 60, "Enterprise": 150, "Analytics Partner": 100}.get(plan, 15),
            "response_time_hours": {"Starter": 48, "Growth": 24, "Business": 8, "Enterprise": 2, "Analytics Partner": 4}.get(plan, 24),
            "quarterly_reviews": random.choice([True, True, False]),
            "auto_renew": random.choice([True, False]),
            "renewal_notice_days": random.choice([30, 60, 90]),
            "payment_terms": random.choice(["Net 15", "Net 30", "Net 45"]),
            "company": company,
            "client": client,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "active", "pending_renewal", "expired", "terminated"]),
            "notes": random.choice(["", "Quarterly business review", "Includes managed analytics", "Data governance add-on", "Renewal scheduled"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Data Analytics Invoice")
    def generate_data_analytics_invoice(self, company=None, contract=None, project=None, pipeline_run=None, report=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled analytics invoice from contracts, projects, pipeline runs and reports.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``contract`` (default ``None``): Optional contract value; the default or a generated value is used when omitted.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``pipeline_run`` (default ``None``): Optional pipeline run value; the default or a generated value is used when omitted.
        - ``report`` (default ``None``): Optional report value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Data Analytics Invoice |
        """
        company = company or self.generate_data_analytics_company()
        items = []
        if contract:
            items.append({"description": f"{contract.get('plan', '')} analytics subscription ({contract.get('months', 1)} months)", "quantity": 1, "unit_price": float(contract.get("subtotal", 0.0))})
        if project:
            items.append({"description": f"Project {project.get('name', '')} (cost to date)", "quantity": 1, "unit_price": float(project.get("cost_to_date", 0.0))})
        if pipeline_run:
            items.append({"description": f"Pipeline run {pipeline_run.get('pipeline_name', '')}", "quantity": 1, "unit_price": float(pipeline_run.get("compute_cost", 0.0))})
        if report:
            items.append({"description": f"Analytics report: {report.get('name', '')}", "quantity": 1, "unit_price": float(report.get("pages_count", 1) or 1) * 150.0})
        if not items:
            items.append({"description": "Data analytics services", "quantity": 1, "unit_price": 5000.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"dai_{secrets.token_hex(4)}",
            "invoice_number": f"INV-DAC-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": company.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=15)).isoformat(),
            "payment_method": random.choice(["Bank Transfer", "Bank Transfer", "Card", "Cheque"]),
            "company": company,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "partial", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Subscription included", "Project milestone included", "Report included"]),
        }
        return self._merge_overrides(record, overrides)
