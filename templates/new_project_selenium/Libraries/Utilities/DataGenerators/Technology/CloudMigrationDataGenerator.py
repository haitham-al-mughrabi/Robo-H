import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CloudMigrationDataGenerator:
    """
    Robot Framework library for cloud-migration test data: consulting companies,
    architects, projects, workloads, migration waves, cutovers, validation
    results, cost estimates, risks and invoices.

    Generators are dynamic, derive workload cost savings, validation pass rates
    and totals from linked project records and accept optional explicit arguments
    plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Cloud Migration Company | city=Riyadh |
    | ${project}= | Generate Cloud Migration Project | target_provider=AWS |
    | ${workload}= | Generate Cloud Workload | workload_type=Databases |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    PROVIDERS = ["AWS", "Microsoft Azure", "Google Cloud", "Oracle Cloud", "Alibaba Cloud", "IBM Cloud", "Private Cloud", "Hybrid Cloud"]
    WORKLOAD_TYPES = ["Virtual Machines", "Databases", "Web Applications", "File Storage", "Data Warehouse", "Kubernetes", "ERP", "Analytics", "Backup", "Networking", "Identity", "AI/ML"]
    MIGRATION_STRATEGIES = ["Rehost", "Replatform", "Refactor", "Repurchase", "Retain", "Retire", "Relocate"]
    RISK_CATEGORIES = ["Security", "Downtime", "Data Loss", "Compatibility", "Cost", "Compliance", "Performance", "Skills Gap", "Vendor Lock-in"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Tech Park", "Diplomatic Quarter"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["CloudBridge Consulting", "SkyShift", "Ascend Cloud", "NextCloud Partners", "Migration Works", "Cloud Compass", "Lift & Shift", "Summit Cloud"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(CloudMigrationDataGenerator.FIRST_NAMES)} {random.choice(CloudMigrationDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Cloud Migration Providers")
    def get_cloud_migration_providers(self):
        """Returns supported cloud providers.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cloud Migration Providers |
        """
        return list(self.PROVIDERS)

    @keyword("Get Cloud Migration Strategies")
    def get_cloud_migration_strategies(self):
        """Returns supported migration strategies.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cloud Migration Strategies |
        """
        return list(self.MIGRATION_STRATEGIES)

    @keyword("Generate Cloud Migration Company")
    def generate_cloud_migration_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a cloud-migration consulting company with providers, architects, services and rates.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``delivery_director``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``providers``, ``architects_count``, ``engineers_count``, ``delivery_methods``, ``specializations``, ``certifications``, ``assessment_service``, ``landing_zone_service``, ``migration_service``, ``managed_services``, ``finops_service``, ``training_service``, ``projects_completed``, ``average_project_weeks``, ``hourly_rate``, ``assessment_price``, ``service_radius_km``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Migration Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"cmc_{secrets.token_hex(4)}",
            "company_code": f"CMC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "delivery_director": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tech Park Road', 'Tahlia Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@cloudmigration.example.sa",
            "website": f"https://www.cloudmigration_{secrets.token_hex(2)}.example.sa",
            "providers": random.sample(self.PROVIDERS, k=random.randint(3, 6)),
            "architects_count": random.randint(3, 40),
            "engineers_count": random.randint(5, 80),
            "delivery_methods": random.sample(["Waterfall", "Agile", "Hybrid", "Phased Migration"], k=random.randint(1, 3)),
            "specializations": random.sample(["Enterprise Migration", "Data Center Exit", "SAP Migration", "Database Migration", "Cloud Security", "FinOps", "Kubernetes", "Data Platform"], k=random.randint(3, 6)),
            "certifications": random.sample(["AWS Premier Partner", "Azure Expert MSP", "Google Cloud Partner", "Oracle Partner", "ISO 27001", "SOC 2"], k=random.randint(1, 4)),
            "assessment_service": True,
            "landing_zone_service": random.choice([True, True, False]),
            "migration_service": True,
            "managed_services": random.choice([True, True, False]),
            "finops_service": random.choice([True, True, False]),
            "training_service": random.choice([True, True, False]),
            "projects_completed": random.randint(5, 200),
            "average_project_weeks": random.choice([8, 12, 16, 20, 24, 36]),
            "hourly_rate": round(random.uniform(250, 1100), 2),
            "assessment_price": round(random.uniform(15000, 120000), 2),
            "service_radius_km": random.randint(20, 500),
            "staff_count": random.randint(10, 250),
            "rating": round(random.uniform(4.1, 4.9), 1),
            "reviews_count": random.randint(5, 400),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "delivering", "presales", "standby", "closed"]),
            "notes": random.choice(["", "AWS Premier partner", "Data center exit specialists", "FinOps practice", "24/7 support"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Architect")
    def generate_cloud_architect(self, company=None, name=None, specialty=None, status=None, overrides=None):
        """Generates a cloud architect profile with specialty, certifications, experience and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``architect_id``, ``architect_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``providers_expertise``, ``projects_delivered``, ``migrations_completed``, ``languages``, ``hourly_rate``, ``rating``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Architect |
        """
        company = company or self.generate_cloud_migration_company()
        name = name or self._person()
        providers = company.get("providers", self.PROVIDERS)
        record = {
            "architect_id": f"cma_{secrets.token_hex(4)}",
            "architect_code": f"ARCH-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@cloudarchitect.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "specialty": specialty or random.choice(["Enterprise Architecture", "Cloud Security", "Data Engineering", "Application Modernization", "Kubernetes", "FinOps", "Network Architecture", "Database Migration"]),
            "certifications": random.sample(["AWS Solutions Architect Professional", "AWS Security Specialty", "Azure Solutions Architect Expert", "Google Cloud Professional Architect", "CKA", "CISSP", "TOGAF"], k=random.randint(2, 5)),
            "experience_years": random.randint(3, 25),
            "providers_expertise": random.sample(providers, k=min(len(providers), random.randint(1, 4))),
            "projects_delivered": random.randint(5, 120),
            "migrations_completed": random.randint(3, 80),
            "languages": random.sample(["Arabic", "English", "French", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "hourly_rate": float(company.get("hourly_rate", 500.0)),
            "rating": round(random.uniform(4.2, 5.0), 1),
            "company": company,
            "status": status or random.choice(["active", "active", "active", "on_project", "presales", "on_leave", "training", "inactive"]),
            "notes": random.choice(["", "AWS specialist", "Security focused", "Bilingual", "Data platform expert"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Migration Project")
    def generate_cloud_migration_project(self, company=None, architect=None, client_name=None, project_name=None, target_provider=None, workload_type=None, strategy=None, start_date=None, weeks=None, budget=None, status=None, overrides=None):
        """Generates a cloud migration project with provider, strategy, timeline, budget, savings and status.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``architect`` (default ``None``): Optional existing architect record to link or reuse.
        - ``client_name`` (default ``None``): Optional client name override.
        - ``project_name`` (default ``None``): Optional project name override.
        - ``target_provider`` (default ``None``): Optional target provider value; the default or a generated value is used when omitted.
        - ``workload_type`` (default ``None``): Optional workload type override; a realistic value is chosen when omitted.
        - ``strategy`` (default ``None``): Optional strategy value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``project_id``, ``project_code``, ``company_id``, ``company_name``, ``architect_id``, ``architect_name``, ``client_name``, ``project_name``, ``current_environment``, ``target_provider``, ``target_region``, ``workload_type``, ``strategy``, ``start_date``, ``end_date``, ``weeks``, ``phase``, ``workloads_count``, ``applications_count``, ``databases_count``, ``migration_waves``, ``budget_sar``, ``spent_sar``, ``expected_monthly_saving_sar``, ``downtime_tolerance_hours``, ``regulatory_requirements``, ``security_review_complete``, ``risk_level``, ``project_manager``, ``team_size``, ``company``, ``architect``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Migration Project |
        """
        company = company or self.generate_cloud_migration_company()
        architect = architect or self.generate_cloud_architect(company=company)
        target_provider = target_provider or random.choice(company.get("providers", self.PROVIDERS))
        workload_type = workload_type or random.choice(self.WORKLOAD_TYPES)
        strategy = strategy or random.choice(self.MIGRATION_STRATEGIES)
        client_name = client_name or random.choice(["Saudi Bank", "Al Noor Group", "Gulf Telecom", "City Hospital", "Ministry of Digital", "Retail Corp", "Energy Holdings", "Media Network"])
        project_name = project_name or f"{client_name} Cloud Migration"
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(weeks) if weeks is not None else int(company.get("average_project_weeks", 16) or 16)
        budget_value = float(budget) if budget is not None else round(random.uniform(80000, 1800000), 2)
        record = {
            "project_id": f"cmp_{secrets.token_hex(4)}",
            "project_code": f"PRJ-CM-{random.randint(1000, 9999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "architect_id": architect.get("architect_id"),
            "architect_name": architect.get("name"),
            "client_name": client_name,
            "project_name": project_name,
            "current_environment": random.choice(["On-Prem Data Center", "Colocation", "Legacy Private Cloud", "Hybrid", "Single Cloud"]),
            "target_provider": target_provider,
            "target_region": random.choice(["Riyadh", "Jeddah", "Dammam", "UAE", "Bahrain", "Frankfurt", "Ireland"]),
            "workload_type": workload_type,
            "strategy": strategy,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(weeks=duration)).isoformat(),
            "weeks": duration,
            "phase": random.choice(["Assessment", "Discovery", "Landing Zone", "Pilot", "Wave Migration", "Cutover", "Optimization", "Hypercare", "Closed"]),
            "workloads_count": random.randint(10, 500),
            "applications_count": random.randint(5, 200),
            "databases_count": random.randint(2, 80),
            "migration_waves": random.randint(2, 12),
            "budget_sar": budget_value,
            "spent_sar": round(budget_value * random.uniform(0.15, 0.85), 2),
            "expected_monthly_saving_sar": round(random.uniform(5000, 250000), 2),
            "downtime_tolerance_hours": random.choice([0, 1, 2, 4, 8, 24, 48]),
            "regulatory_requirements": random.sample(["NCA ECC", "SAMA", "ISO 27001", "PDPL", "None"], k=random.randint(1, 2)),
            "security_review_complete": random.choice([True, True, False]),
            "risk_level": random.choice(["Low", "Low", "Medium", "High"]),
            "project_manager": self._person(),
            "team_size": random.randint(4, 30),
            "company": company,
            "architect": architect,
            "status": status or random.choice(["planned", "assessment", "active", "active", "migration", "cutover", "completed", "on_hold"]),
            "notes": random.choice(["", "Data center exit", "Regulated environment", "Pilot succeeded", "Hybrid landing zone"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Workload")
    def generate_cloud_workload(self, project=None, name=None, workload_type=None, cpu_cores=None, ram_gb=None, storage_gb=None, instances=None, status=None, overrides=None):
        """Generates a workload with resources, current cost, estimated target cost, savings and status.

        Arguments:
        - ``project`` (default ``None``): Optional existing project record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``workload_type`` (default ``None``): Optional workload type override; a realistic value is chosen when omitted.
        - ``cpu_cores`` (default ``None``): Optional cpu cores value; the default or a generated value is used when omitted.
        - ``ram_gb`` (default ``None``): Optional ram gb value; the default or a generated value is used when omitted.
        - ``storage_gb`` (default ``None``): Optional storage gb value; the default or a generated value is used when omitted.
        - ``instances`` (default ``None``): Optional instances value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``workload_id``, ``workload_code``, ``project_id``, ``project_name``, ``name``, ``workload_type``, ``environment``, ``criticality``, ``cpu_cores_total``, ``ram_gb_total``, ``storage_gb_total``, ``instances``, ``operating_system``, ``database_engine``, ``current_monthly_cost_sar``, ``target_monthly_cost_sar``, ``monthly_saving_sar``, ``saving_percent``, ``migration_strategy``, ``target_service``, ``dependencies_count``, ``downtime_hours``, ``backup_required``, ``encryption_required``, ``assigned_engineer``, ``project``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Workload |
        """
        project = project or self.generate_cloud_migration_project()
        workload_type = workload_type or project.get("workload_type", random.choice(self.WORKLOAD_TYPES))
        name = name or f"{workload_type} {random.choice(['Cluster', 'App', 'Server', 'Database', 'Service'])} {random.randint(1, 99)}"
        cores = int(cpu_cores) if cpu_cores is not None else random.choice([4, 8, 16, 32, 64, 128])
        ram = float(ram_gb) if ram_gb is not None else random.choice([16, 32, 64, 128, 256, 512])
        storage = float(storage_gb) if storage_gb is not None else random.choice([200, 500, 1000, 2000, 5000, 10000])
        count = int(instances) if instances is not None else random.randint(1, 40)
        current = round(cores * 150 * count + ram * 25 * count + storage * 0.35, 2)
        saving_pct = random.uniform(10, 40)
        target = round(current * (1.0 - saving_pct / 100.0), 2)
        record = {
            "workload_id": f"cmw_{secrets.token_hex(4)}",
            "workload_code": f"WL-{random.randint(10000, 99999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "name": name,
            "workload_type": workload_type,
            "environment": random.choice(["Production", "Production", "Staging", "Test", "Development", "DR"]),
            "criticality": random.choice(["High", "High", "Medium", "Low"]),
            "cpu_cores_total": cores * count,
            "ram_gb_total": round(ram * count, 1),
            "storage_gb_total": round(storage * count, 1),
            "instances": count,
            "operating_system": random.choice(["Linux", "Windows Server", "Oracle Linux", "AIX", "Containerized", "Managed Service"]),
            "database_engine": workload_type == "Databases" and random.choice(["PostgreSQL", "MySQL", "Oracle", "SQL Server", "MongoDB", "Redis"]) or None,
            "current_monthly_cost_sar": current,
            "target_monthly_cost_sar": target,
            "monthly_saving_sar": round(current - target, 2),
            "saving_percent": round(saving_pct, 1),
            "migration_strategy": project.get("strategy", random.choice(self.MIGRATION_STRATEGIES)),
            "target_service": random.choice(["EC2", "RDS", "EKS", "Azure VMs", "Azure SQL", "GKE", "Cloud SQL", "Object Storage", "Lambda"]),
            "dependencies_count": random.randint(0, 12),
            "downtime_hours": random.choice([0, 0, 1, 2, 4, 8, 12]),
            "backup_required": random.choice([True, True, False]),
            "encryption_required": random.choice([True, True, False]),
            "assigned_engineer": self._person(),
            "project": project,
            "currency": project.get("currency", "SAR"),
            "status": status or random.choice(["discovered", "assessed", "planned", "wave_assigned", "migrated", "migrated", "validated", "decommissioned", "deferred"]),
            "notes": random.choice(["", "High-criticality workload", "Needs DBA support", "Zero downtime target", "Pilot workload"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Migration Wave")
    def generate_migration_wave(self, project=None, name=None, start_date=None, workloads_count=None, status=None, overrides=None):
        """Generates a migration wave with schedule, workload count, cutover date, risk and status.

        Arguments:
        - ``project`` (default ``None``): Optional existing project record to link or reuse.
        - ``name`` (default ``None``): Optional display name override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``workloads_count`` (default ``None``): Optional number of workloads items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``wave_id``, ``wave_code``, ``project_id``, ``project_name``, ``name``, ``start_date``, ``end_date``, ``cutover_date``, ``workloads_count``, ``applications_count``, ``databases_count``, ``risk_level``, ``downtime_window_hours``, ``rollback_plan_ready``, ``communication_plan_ready``, ``freeze_period``, ``team_lead``, ``tested_in_staging``, ``dependency_waves``, ``project``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Migration Wave |
        """
        project = project or self.generate_cloud_migration_project()
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(random.randint(1, 30))
        count = int(workloads_count) if workloads_count is not None else random.randint(3, 30)
        duration = random.choice([3, 5, 7, 10, 14])
        record = {
            "wave_id": f"cmwv_{secrets.token_hex(4)}",
            "wave_code": f"WAVE-{random.randint(1, 99):02d}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "name": name or f"Wave {random.randint(1, 12)} - {random.choice(['Core Apps', 'Databases', 'Web Tier', 'Analytics', 'ERP', 'Pilot', 'Storage'])}",
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration)).isoformat(),
            "cutover_date": (day + timedelta(days=random.randint(duration - 2, duration + 2))).isoformat(),
            "workloads_count": count,
            "applications_count": max(1, count // 2),
            "databases_count": max(0, count // 5),
            "risk_level": random.choice(["Low", "Low", "Medium", "High"]),
            "downtime_window_hours": random.choice([2, 4, 6, 8, 12, 24]),
            "rollback_plan_ready": random.choice([True, True, False]),
            "communication_plan_ready": random.choice([True, True, False]),
            "freeze_period": random.choice([False, False, True]),
            "team_lead": self._person(),
            "tested_in_staging": random.choice([True, True, False]),
            "dependency_waves": random.sample(["Wave 0", "Wave 1", "Wave 2", "Wave 3"], k=random.randint(0, 2)),
            "project": project,
            "status": status or random.choice(["planned", "planning", "ready", "in_progress", "in_progress", "cutover", "completed", "completed", "on_hold"]),
            "notes": random.choice(["", "Business critical apps", "Database wave", "Requires change approval", "Pilot wave"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Migration Cutover")
    def generate_migration_cutover(self, project=None, wave=None, cutover_date=None, scheduled_start_time=None, window_minutes=None, status=None, overrides=None):
        """Generates a cutover plan with schedule, downtime, rollback readiness, tasks and status.

        Arguments:
        - ``project`` (default ``None``): Optional existing project record to link or reuse.
        - ``wave`` (default ``None``): Optional existing migration wave record to link or reuse.
        - ``cutover_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``scheduled_start_time`` (default ``None``): Optional time override (``HH:MM``); derived when omitted.
        - ``window_minutes`` (default ``None``): Optional duration/value for window minutes; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``cutover_id``, ``cutover_code``, ``project_id``, ``wave_id``, ``wave_name``, ``date``, ``scheduled_start_time``, ``window_minutes``, ``downtime_minutes``, ``within_window``, ``cutover_lead``, ``bridge_call``, ``rollback_plan_ready``, ``rollback_executed``, ``tasks_total``, ``tasks_completed``, ``go_no_go_decision``, ``business_approval``, ``security_approval``, ``monitoring_checked``, ``project``, ``wave``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Migration Cutover |
        """
        project = project or self.generate_cloud_migration_project()
        wave = wave or self.generate_migration_wave(project=project)
        day = date.fromisoformat(str(cutover_date)) if cutover_date else self._date_from_days(random.randint(1, 20))
        start_time = scheduled_start_time or random.choice(["22:00", "23:00", "00:00", "01:00", "02:00"])
        window = int(window_minutes) if window_minutes is not None else random.choice([120, 240, 360, 480, 720, 1440])
        actual_downtime = random.randint(max(0, window // 4), window)
        record = {
            "cutover_id": f"cmcut_{secrets.token_hex(4)}",
            "cutover_code": f"CUT-{random.randint(10000, 99999)}",
            "project_id": project.get("project_id"),
            "wave_id": wave.get("wave_id"),
            "wave_name": wave.get("name"),
            "date": day.isoformat(),
            "scheduled_start_time": start_time,
            "window_minutes": window,
            "downtime_minutes": actual_downtime,
            "within_window": actual_downtime <= window,
            "cutover_lead": self._person(),
            "bridge_call": True,
            "rollback_plan_ready": bool(wave.get("rollback_plan_ready")),
            "rollback_executed": False,
            "tasks_total": random.randint(10, 80),
            "tasks_completed": 0,
            "go_no_go_decision": random.choice(["GO", "GO", "GO", "NO-GO", "PENDING"]),
            "business_approval": random.choice([True, True, False]),
            "security_approval": random.choice([True, True, False]),
            "monitoring_checked": random.choice([True, True, False]),
            "project": project,
            "wave": wave,
            "status": status or random.choice(["planned", "ready", "ready", "in_progress", "completed", "completed", "rolled_back", "cancelled"]),
            "notes": random.choice(["", "Bridge call scheduled", "Rollback plan tested", "All approvals received", "Extended window required"]),
        }
        record["tasks_completed"] = record["tasks_total"] if record["status"] in ("completed", "rolled_back") else random.randint(0, record["tasks_total"])
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Migration Validation")
    def generate_cloud_migration_validation(self, project=None, wave=None, validation_date=None, tests_count=None, status=None, overrides=None):
        """Generates a validation report with tests, pass/fail counts, pass percentage, issues and status.

        Arguments:
        - ``project`` (default ``None``): Optional existing project record to link or reuse.
        - ``wave`` (default ``None``): Optional existing migration wave record to link or reuse.
        - ``validation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``tests_count`` (default ``None``): Optional number of tests items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``validation_id``, ``validation_code``, ``project_id``, ``wave_id``, ``wave_name``, ``date``, ``validation_type``, ``tests_count``, ``passed_count``, ``failed_count``, ``pass_percent``, ``critical_failures``, ``performance_ok``, ``data_integrity_ok``, ``security_ok``, ``backup_restore_ok``, ``issues``, ``signoff_required``, ``signed_off_by``, ``project``, ``wave``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Migration Validation |
        """
        project = project or self.generate_cloud_migration_project()
        wave = wave or self.generate_migration_wave(project=project)
        day = date.fromisoformat(str(validation_date)) if validation_date else self._date_from_days(0)
        total = int(tests_count) if tests_count is not None else random.randint(20, 250)
        failed = random.randint(0, max(1, total // 12))
        passed = total - failed
        rate = round(passed / max(1, total) * 100.0, 1)
        record = {
            "validation_id": f"cmv_{secrets.token_hex(4)}",
            "validation_code": f"VAL-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "project_id": project.get("project_id"),
            "wave_id": wave.get("wave_id"),
            "wave_name": wave.get("name"),
            "date": day.isoformat(),
            "validation_type": random.choice(["Functional", "Performance", "Security", "Data Integrity", "Backup/Restore", "DR Test", "User Acceptance", "Post-Cutover"]),
            "tests_count": total,
            "passed_count": passed,
            "failed_count": failed,
            "pass_percent": rate,
            "critical_failures": random.randint(0, min(2, failed)),
            "performance_ok": random.choice([True, True, False]),
            "data_integrity_ok": random.choice([True, True, False]),
            "security_ok": random.choice([True, True, False]),
            "backup_restore_ok": random.choice([True, True, False]),
            "issues": random.sample(["Slow query", "Certificate mismatch", "Login delay", "Missing DNS record", "Backup timeout", "Report layout", "File permission"], k=min(failed, 4)) if failed else [],
            "signoff_required": True,
            "signed_off_by": self._person() if rate >= 95 else None,
            "project": project,
            "wave": wave,
            "status": status or random.choice(["scheduled", "in_progress", "completed", "completed", "passed", "failed", "conditional"]),
            "notes": random.choice(["", "All critical tests passed", "Minor issues logged", "Ready for sign-off", "Retest required"]),
        }
        if record["status"] in ("passed",) or (rate >= 95 and random.choice([True, True, False])):
            record["status"] = "passed"
        elif rate < 80:
            record["status"] = "failed"
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Cost Estimate")
    def generate_cloud_cost_estimate(self, project=None, compute_cost=None, storage_cost=None, network_cost=None, support_cost=None, migration_tool_cost=None, discount_percent=None, status=None, overrides=None):
        """Generates a monthly cloud cost estimate with components, discount, VAT, total and savings.

        Arguments:
        - ``project`` (default ``None``): Optional existing project record to link or reuse.
        - ``compute_cost`` (default ``None``): Optional compute cost override; calculated when omitted.
        - ``storage_cost`` (default ``None``): Optional storage cost override; calculated when omitted.
        - ``network_cost`` (default ``None``): Optional network cost override; calculated when omitted.
        - ``support_cost`` (default ``None``): Optional support cost override; calculated when omitted.
        - ``migration_tool_cost`` (default ``None``): Optional migration tool cost override; calculated when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``estimate_id``, ``estimate_code``, ``project_id``, ``project_name``, ``target_provider``, ``date``, ``compute_cost``, ``storage_cost``, ``network_cost``, ``support_cost``, ``migration_tool_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``annual_total``, ``expected_monthly_saving``, ``payback_months``, ``reserved_instances``, ``savings_plan``, ``valid_until``, ``approved``, ``project``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Cost Estimate |
        """
        project = project or self.generate_cloud_migration_project()
        compute = round(float(compute_cost) if compute_cost is not None else random.uniform(5000, 250000), 2)
        storage = round(float(storage_cost) if storage_cost is not None else random.uniform(800, 60000), 2)
        network = round(float(network_cost) if network_cost is not None else random.uniform(300, 25000), 2)
        support = round(float(support_cost) if support_cost is not None else compute * random.uniform(0.05, 0.15), 2)
        tools = round(float(migration_tool_cost) if migration_tool_cost is not None else random.uniform(500, 18000), 2)
        subtotal = round(compute + storage + network + support + tools, 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 3, 5, 8])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "estimate_id": f"cmce_{secrets.token_hex(4)}",
            "estimate_code": f"EST-{random.randint(100000, 999999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "target_provider": project.get("target_provider"),
            "date": self._now().date().isoformat(),
            "compute_cost": compute,
            "storage_cost": storage,
            "network_cost": network,
            "support_cost": support,
            "migration_tool_cost": tools,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "annual_total": round((subtotal - discount + vat) * 12, 2),
            "expected_monthly_saving": round(random.uniform(5000, 180000), 2),
            "payback_months": random.randint(4, 48),
            "reserved_instances": random.choice([True, True, False]),
            "savings_plan": random.choice([True, False]),
            "valid_until": self._date_from_days(random.choice([14, 30, 60])).isoformat(),
            "approved": random.choice([True, True, False]),
            "project": project,
            "currency": project.get("currency", "SAR"),
            "status": status or random.choice(["draft", "draft", "sent", "approved", "accepted", "rejected", "expired"]),
            "notes": random.choice(["", "Includes support plan", "Reserved capacity priced", "FinOps review done", "Annual estimate attached"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Migration Risk")
    def generate_cloud_migration_risk(self, project=None, title=None, category=None, probability=None, impact=None, status=None, overrides=None):
        """Generates a migration risk with category, probability, impact, score, mitigation and status.

        Arguments:
        - ``project`` (default ``None``): Optional existing project record to link or reuse.
        - ``title`` (default ``None``): Optional title override.
        - ``category`` (default ``None``): Category value override.
        - ``probability`` (default ``None``): Optional probability value; the default or a generated value is used when omitted.
        - ``impact`` (default ``None``): Optional impact value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``risk_id``, ``risk_code``, ``project_id``, ``project_name``, ``title``, ``category``, ``description``, ``probability``, ``impact``, ``score``, ``severity``, ``mitigation``, ``owner``, ``due_date``, ``contingency_plan``, ``project``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Migration Risk |
        """
        project = project or self.generate_cloud_migration_project()
        category = category or random.choice(self.RISK_CATEGORIES)
        title = title or random.choice(["Data loss during migration", "Extended downtime", "Security misconfiguration", "Compatibility issue with legacy app", "Cost overrun", "Missing cloud skills", "Regulatory non-compliance", "Vendor outage"])
        prob = int(probability) if probability is not None else random.randint(1, 5)
        imp = int(impact) if impact is not None else random.randint(1, 5)
        score = prob * imp
        severity = "Low" if score <= 5 else ("Medium" if score <= 12 else ("High" if score <= 19 else "Critical"))
        record = {
            "risk_id": f"cmrk_{secrets.token_hex(4)}",
            "risk_code": f"RISK-{random.randint(100, 999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("project_name"),
            "title": title,
            "category": category,
            "description": random.choice(["Identified during assessment", "Raised in design workshop", "Found during pilot", "Reported by security review"]),
            "probability": prob,
            "impact": imp,
            "score": score,
            "severity": severity,
            "mitigation": random.choice(["Runbook and rehearsal", "Dual-write cutover", "Security review gate", "Pilot wave first", "Rollback plan", "Training session", "Vendor escalation path"]),
            "owner": self._person(),
            "due_date": self._date_from_days(random.randint(7, 90)).isoformat(),
            "contingency_plan": random.choice(["Rollback within 2 hours", "Extend cutover window", "Use backup region", "Escalate to steering committee"]),
            "project": project,
            "status": status or random.choice(["open", "open", "mitigating", "mitigating", "resolved", "accepted", "closed"]),
            "notes": random.choice(["", "Weekly tracking", "Steering committee visibility", "Mitigation in progress", "Closed after validation"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Cloud Migration Invoice")
    def generate_cloud_migration_invoice(self, company=None, project=None, cost_estimate=None, consulting_fee=None, training_fee=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled cloud-migration invoice from projects, cost estimates, consulting and training fees.

        Arguments:
        - ``company`` (default ``None``): Optional existing company record to link or reuse.
        - ``project`` (default ``None``): Optional existing project record to link or reuse.
        - ``cost_estimate`` (default ``None``): Optional cost estimate value; the default or a generated value is used when omitted.
        - ``consulting_fee`` (default ``None``): Optional consulting fee value; the default or a generated value is used when omitted.
        - ``training_fee`` (default ``None``): Optional training fee value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional dictionary of field overrides merged into the generated record.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``project_id``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_terms``, ``payment_method``, ``company``, ``project``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cloud Migration Invoice |
        """
        company = company or self.generate_cloud_migration_company()
        items = []
        if consulting_fee is not None:
            items.append({"description": "Cloud migration consulting", "quantity": 1, "unit_price": float(consulting_fee)})
        elif project:
            items.append({"description": f"Migration project: {project.get('project_name', '')}", "quantity": 1, "unit_price": round(float(project.get("budget_sar", 100000.0)) * 0.25, 2)})
        if cost_estimate:
            items.append({"description": f"Cloud cost estimate {cost_estimate.get('estimate_code', '')}", "quantity": 1, "unit_price": float(cost_estimate.get("subtotal", 0.0))})
        if training_fee is not None:
            items.append({"description": "Cloud training program", "quantity": 1, "unit_price": float(training_fee)})
        if not items:
            items.append({"description": "Cloud migration assessment", "quantity": 1, "unit_price": float(company.get("assessment_price", 25000.0))})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"cmi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-CMC-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "project_id": project.get("project_id") if project else None,
            "line_items": items,
            "subtotal": subtotal,
            "discount_percent": extra_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "currency": company.get("currency", "SAR"),
            "issued_at": self._iso(self._now()),
            "due_date": (self._now().date() + timedelta(days=30)).isoformat(),
            "payment_terms": random.choice(["Net 30", "Net 45", "Net 60", "50% upfront"]),
            "payment_method": random.choice(["Bank Transfer", "Card", "Credit Terms", "Letter of Credit"]),
            "company": company,
            "project": project,
            "status": status or random.choice(["issued", "issued", "paid", "paid", "overdue", "void"]),
            "notes": random.choice(["", "Includes VAT", "Milestone billing", "Assessment included", "Training included"]),
        }
        return self._merge_overrides(record, overrides)
