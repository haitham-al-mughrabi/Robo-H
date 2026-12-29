import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SoftwareCompanyDataGenerator:
    """
    Robot Framework library for software-company test data: companies,
    developers, clients, projects, sprints, tickets, releases, licenses,
    maintenance contracts and invoices.

    Generators are dynamic, derive project schedules, budgets, hourly costs,
    sprint velocity, ticket totals, license and contract totals and invoice
    totals from linked records and accept optional explicit arguments plus an
    ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Software Company | city=Riyadh |
    | ${project}= | Generate Software Development Project | weeks=8 | budget=150000 |
    | ${sprint}= | Generate Software Sprint | story_points_planned=40 |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ROLES = ["Software Engineer", "Frontend Developer", "Backend Developer", "Full Stack Developer", "Mobile Developer", "QA Engineer", "DevOps Engineer", "Product Manager", "UX Designer", "Data Engineer", "Security Engineer", "Scrum Master"]
    PROJECT_TYPES = ["Web App", "Mobile App", "SaaS Platform", "API", "Enterprise Integration", "E-Commerce", "Internal Tool", "Migration", "MVP", "Portal", "Automation", "Data Platform"]
    TICKET_TYPES = ["Bug", "Feature", "Task", "Improvement", "Security", "Tech Debt", "Documentation", "Support"]
    PRIORITIES = ["Low", "Medium", "High", "Critical"]
    PLANS = {"Standard": 0.08, "Business": 0.12, "Enterprise": 0.18, "Mission Critical": 0.25}
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Khobar", "Makkah", "Madinah", "AlUla", "Tabuk", "Qassim"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    COMPANY_NAMES = ["CodeCraft", "Pixel & Logic", "Al Noor Software", "CloudNine Tech", "DevHouse", "ByteWorks", "Digital Horizon", "StackLine"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(SoftwareCompanyDataGenerator.FIRST_NAMES)} {random.choice(SoftwareCompanyDataGenerator.LAST_NAMES)}"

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

    @keyword("Get Software Company Roles")
    def get_software_company_roles(self):
        """Returns supported software company roles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Software Company Roles |
        """
        return list(self.ROLES)

    @keyword("Get Software Company Project Types")
    def get_software_company_project_types(self):
        """Returns supported software project types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Software Company Project Types |
        """
        return list(self.PROJECT_TYPES)

    @keyword("Generate Software Company")
    def generate_software_company(self, name=None, city=None, status=None, overrides=None):
        """Generates a software company with team, clients, services, stack, offices, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``founder_name``, ``cto_name``, ``delivery_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``developers_count``, ``qa_count``, ``devops_count``, ``designers_count``, ``project_managers_count``, ``clients_count``, ``roles``, ``project_types``, ``frontend_stack``, ``backend_stack``, ``cloud_providers``, ``database_stack``, ``web_development``, ``mobile_development``, ``api_development``, ``cloud_devops``, ``ai_integration``, ``ui_ux_design``, ``qa_automation``, ``agile_process``, ``iso_27001``, ``soc2``, ``remote_delivery``, ``onsite_days_per_week``, ``avg_project_weeks``, ``hourly_rate``, ``license_from_per_seat_monthly``, ``support_from_monthly``, ``support_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Software Company |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.COMPANY_NAMES)} {city}"
        record = {
            "company_id": f"swc_{secrets.token_hex(4)}",
            "company_code": f"SWC-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "founder_name": self._person(),
            "cto_name": self._person(),
            "delivery_manager": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@software.example.sa",
            "website": f"https://www.software_{secrets.token_hex(2)}.example.sa",
            "developers_count": random.randint(8, 250),
            "qa_count": random.randint(1, 50),
            "devops_count": random.randint(1, 20),
            "designers_count": random.randint(1, 30),
            "project_managers_count": random.randint(1, 25),
            "clients_count": random.randint(5, 220),
            "roles": random.sample(self.ROLES, k=random.randint(5, 9)),
            "project_types": random.sample(self.PROJECT_TYPES, k=random.randint(4, 8)),
            "frontend_stack": random.sample(["React", "Next.js", "Vue", "Angular", "Svelte", "React Native", "Flutter"], k=random.randint(2, 4)),
            "backend_stack": random.sample(["Node.js", "Python", "Java", "C#", ".NET", "Go", "PHP", "Ruby", "Rust"], k=random.randint(2, 4)),
            "cloud_providers": random.sample(["AWS", "Azure", "Google Cloud", "Oracle Cloud", "On-Premise"], k=random.randint(1, 4)),
            "database_stack": random.sample(["PostgreSQL", "MySQL", "SQL Server", "MongoDB", "Redis", "Oracle"], k=random.randint(2, 4)),
            "web_development": random.choice([True, True, True]),
            "mobile_development": random.choice([True, True, False]),
            "api_development": random.choice([True, True, False]),
            "cloud_devops": random.choice([True, True, False]),
            "ai_integration": random.choice([True, True, False]),
            "ui_ux_design": random.choice([True, True, False]),
            "qa_automation": random.choice([True, True, False]),
            "agile_process": random.choice([True, True, True]),
            "iso_27001": random.choice([True, False]),
            "soc2": random.choice([True, False]),
            "remote_delivery": random.choice([True, True, False]),
            "onsite_days_per_week": random.choice([0, 1, 2, 3, 5]),
            "avg_project_weeks": random.choice([4, 6, 8, 12, 16, 24]),
            "hourly_rate": round(random.uniform(180, 850), 2),
            "license_from_per_seat_monthly": round(random.uniform(45, 350), 2),
            "support_from_monthly": round(random.uniform(1500, 12000), 2),
            "support_hours": random.choice(["08:00-18:00", "08:00-20:00", "24/7"]),
            "staff_count": random.randint(10, 300),
            "rating": round(random.uniform(4.0, 4.9), 1),
            "reviews_count": random.randint(10, 900),
            "currency": "SAR",
            "status": status or random.choice(["active", "active", "active", "delivering", "presales", "inactive"]),
            "notes": random.choice(["", "Agile delivery", "Cloud native", "QA automation included", "24/7 support"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Software Developer")
    def generate_software_developer(self, company=None, name=None, role=None, seniority=None, status=None, overrides=None):
        """Generates a software developer with role, seniority, skills, certifications, rate and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``seniority`` (default ``None``): Optional seniority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``developer_id``, ``developer_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``role``, ``seniority``, ``skills``, ``certifications``, ``experience_years``, ``languages``, ``remote``, ``hourly_rate``, ``projects_delivered``, ``clients_served``, ``satisfaction_score``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Software Developer |
        """
        company = company or self.generate_software_company()
        name = name or self._person()
        record = {
            "developer_id": f"swd_{secrets.token_hex(4)}",
            "developer_code": f"DEV-{random.randint(10000, 99999)}",
            "company_id": company.get("company_id"),
            "company_name": company.get("name"),
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}_{random.randint(10, 99)}@developer.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "role": role or random.choice(company.get("roles", self.ROLES)),
            "seniority": seniority or random.choice(["Junior", "Mid-Level", "Senior", "Lead", "Principal"]),
            "skills": random.sample(["JavaScript", "TypeScript", "React", "Node.js", "Python", "Java", "C#", ".NET", "Go", "SQL", "AWS", "Azure", "Docker", "Kubernetes", "CI/CD", "Flutter", "QA Automation", "Figma", "Product Strategy"], k=random.randint(4, 8)),
            "certifications": random.sample(["AWS Developer", "Azure Developer", "Scrum Master", "ISTQB", "CKA", "PMP", "Google Cloud Engineer", "Security+"], k=random.randint(1, 4)),
            "experience_years": random.randint(1, 22),
            "languages": random.sample(["Arabic", "English", "French", "Hindi", "Urdu"], k=random.randint(1, 3)),
            "remote": random.choice([True, True, False]),
            "hourly_rate": round(random.uniform(120, 650), 2),
            "projects_delivered": random.randint(1, 100),
            "clients_served": random.randint(1, 40),
            "satisfaction_score": round(random.uniform(4.0, 5.0), 1),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["active", "active", "active", "on_project", "available", "training", "inactive"]),
            "notes": random.choice(["", "Full stack", "Cloud certified", "Bilingual", "Available next sprint"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Software Client")
    def generate_software_client(self, company=None, name=None, industry=None, employees=None, status=None, overrides=None):
        """Generates a client with industry, size, contact, current systems, compliance and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``industry`` (default ``None``): Optional industry value; the default or a generated value is used when omitted.
        - ``employees`` (default ``None``): Optional employees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``client_id``, ``client_code``, ``company_id``, ``name``, ``contact_name``, ``contact_title``, ``email``, ``phone``, ``industry``, ``city``, ``district``, ``address``, ``employees``, ``current_systems``, ``cloud_provider``, ``compliance_requirement``, ``preferred_engagement``, ``budget_range``, ``monthly_spend``, ``satisfaction_score``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Software Client |
        """
        company = company or self.generate_software_company()
        if name is None:
            name = f"{random.choice(['Al Noor', 'Gulf', 'Saudi', 'Kingdom', 'Desert', 'Blue', 'Prime', 'Future'])} {random.choice(['Bank', 'Retail', 'Hospital', 'Logistics', 'Energy', 'Telecom', 'Holdings', 'Startup'])}"
        emp = int(employees) if employees is not None else random.choice([20, 50, 100, 250, 500, 1000, 2500, 5000])
        record = {
            "client_id": f"swcli_{secrets.token_hex(4)}",
            "client_code": f"CLI-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
            "name": name,
            "contact_name": self._person(),
            "contact_title": random.choice(["CTO", "CIO", "IT Director", "Product Manager", "Head of Digital", "CEO", "Operations Director"]),
            "email": f"projects_{secrets.token_hex(3)}@client.example.sa",
            "phone": f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789', k=7))}",
            "industry": industry or random.choice(["Banking", "Retail", "Healthcare", "Government", "Logistics", "Telecom", "Energy", "Education", "SaaS", "Real Estate"]),
            "city": random.choice(self.CITIES),
            "district": random.choice(self.DISTRICTS),
            "address": f"Building {random.randint(1, 999)}, {random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}",
            "employees": emp,
            "current_systems": random.sample(["ERP", "CRM", "Legacy Portal", "E-Commerce", "Mobile App", "Data Warehouse", "Accounting", "HR System", "POS"], k=random.randint(2, 5)),
            "cloud_provider": random.choice(["AWS", "Azure", "Google Cloud", "On-Premise", "Hybrid"]),
            "compliance_requirement": random.choice(["None", "NCA ECC", "PCI DSS", "ISO 27001", "SOC 2", "Data residency", "HIPAA"]),
            "preferred_engagement": random.choice(["Fixed Price", "Time & Material", "Dedicated Team", "Retainer", "Staff Augmentation"]),
            "budget_range": random.choice(["Under 50K", "50K-150K", "150K-500K", "500K-1M", "Above 1M"]),
            "monthly_spend": round(random.uniform(3000, 90000), 2),
            "satisfaction_score": round(random.uniform(3.8, 5.0), 1),
            "company": company,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["lead", "active", "active", "active", "onboarding", "at_risk", "inactive"]),
            "notes": random.choice(["", "Digital transformation", "Mobile app planned", "Needs cloud migration", "Renewal pending"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Software Development Project")
    def generate_software_development_project(self, company=None, client=None, developer=None, name=None, project_type=None, start_date=None, weeks=None, budget=None, status=None, overrides=None):
        """Generates a software project with schedule, budget, hours, costs, progress and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``developer`` (default ``None``): Optional developer value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``project_type`` (default ``None``): Optional project type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``project_code``, ``company_id``, ``client_id``, ``client_name``, ``developer_id``, ``developer_name``, ``name``, ``project_type``, ``start_date``, ``weeks``, ``end_date``, ``priority``, ``hourly_rate``, ``budget``, ``estimated_hours``, ``actual_hours``, ``cost_to_date``, ``budget_remaining``, ``progress_percent``, ``team_size``, ``frontend_stack``, ``backend_stack``, ``cloud``, ``database``, ``deliverables``, ``milestones_count``, ``delivery_model``, ``repo_created``, ``code_review_enabled``, ``automated_tests``, ``remote_delivery``, ``company``, ``client``, ``developer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Software Development Project |
        """
        company = company or self.generate_software_company()
        client = client or self.generate_software_client(company=company)
        developer = developer or self.generate_software_developer(company=company)
        project_type = project_type or random.choice(company.get("project_types", self.PROJECT_TYPES))
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(weeks) if weeks is not None else random.choice([4, 6, 8, 12, 16, 20, 24])
        hourly = float(developer.get("hourly_rate", 350.0))
        total_budget = float(budget) if budget is not None else round(random.uniform(40000, 600000), 2)
        estimated_hours = round(total_budget / hourly, 1) if hourly else 0.0
        actual_hours = round(max(0.0, estimated_hours * random.uniform(0.2, 1.1)), 1)
        internal_rate = round(hourly * random.uniform(0.55, 0.75), 2)
        cost_to_date = round(actual_hours * internal_rate, 2)
        record = {
            "project_id": f"swpj_{secrets.token_hex(4)}",
            "project_code": f"PRJ-{day.strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "company_id": company.get("company_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "developer_id": developer.get("developer_id"),
            "developer_name": developer.get("name"),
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
            "team_size": random.randint(2, 14),
            "frontend_stack": random.sample(company.get("frontend_stack", ["React", "Next.js", "Vue"]), k=min(2, len(company.get("frontend_stack", ["React"])))),
            "backend_stack": random.sample(company.get("backend_stack", ["Node.js", "Python"]), k=min(2, len(company.get("backend_stack", ["Node.js"])))),
            "cloud": random.choice(company.get("cloud_providers", ["AWS", "Azure"])),
            "database": random.choice(company.get("database_stack", ["PostgreSQL", "MySQL"])),
            "deliverables": random.sample(["Requirements document", "UI/UX prototype", "API specification", "Web application", "Mobile app", "Automated tests", "Deployment pipeline", "User manual", "Training session"], k=random.randint(2, 5)),
            "milestones_count": random.randint(2, 8),
            "delivery_model": random.choice(["Agile Scrum", "Kanban", "Waterfall", "Hybrid"]),
            "repo_created": random.choice([True, True, True]),
            "code_review_enabled": True,
            "automated_tests": random.choice([True, True, False]),
            "remote_delivery": random.choice([True, True, False]),
            "company": company,
            "client": client,
            "developer": developer,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["planned", "active", "active", "active", "in_qa", "uat", "on_hold", "completed", "cancelled"]),
            "notes": random.choice(["", "Sprint reviews weekly", "Client staging environment", "Phase 2 planned", "Milestone 1 accepted"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Software Sprint")
    def generate_software_sprint(self, project=None, name=None, start_date=None, days=None, story_points_planned=None, status=None, overrides=None):
        """Generates a sprint with dates, planned/completed points, velocity, completion and status.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``story_points_planned`` (default ``None``): Optional story points planned value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``sprint_id``, ``sprint_code``, ``project_id``, ``project_name``, ``name``, ``start_date``, ``end_date``, ``days``, ``goal``, ``story_points_planned``, ``story_points_completed``, ``story_points_carried_over``, ``completion_percent``, ``velocity``, ``bugs_fixed``, ``stories_delivered``, ``team_size``, ``ceremonies``, ``demo_done``, ``retro_done``, ``impediments_count``, ``project``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Software Sprint |
        """
        company = None
        if project:
            company = project.get("company")
        if not company:
            company = self.generate_software_company()
        project = project or self.generate_software_development_project(company=company)
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        duration = int(days) if days is not None else random.choice([5, 7, 10, 14, 21])
        planned = int(story_points_planned) if story_points_planned is not None else random.choice([20, 30, 40, 50, 60, 80])
        completed = random.randint(0, planned)
        record = {
            "sprint_id": f"swsp_{secrets.token_hex(4)}",
            "sprint_code": f"SPR-{random.randint(1, 99):02d}",
            "project_id": project.get("project_id"),
            "project_name": project.get("name"),
            "name": name or f"Sprint {random.randint(1, 30)}",
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration - 1)).isoformat(),
            "days": duration,
            "goal": random.choice(["Complete checkout flow", "Build admin dashboard", "Integrate payment gateway", "Improve performance", "Mobile login release", "Data migration wave", "Security hardening", "API v2 delivery"]),
            "story_points_planned": planned,
            "story_points_completed": completed,
            "story_points_carried_over": planned - completed,
            "completion_percent": round(completed / planned * 100.0, 1) if planned else 0.0,
            "velocity": completed,
            "bugs_fixed": random.randint(0, 20),
            "stories_delivered": random.randint(0, 15),
            "team_size": random.randint(2, 10),
            "ceremonies": random.sample(["Sprint Planning", "Daily Standup", "Sprint Review", "Retrospective", "Backlog Refinement"], k=random.randint(3, 5)),
            "demo_done": random.choice([True, True, False]),
            "retro_done": random.choice([True, True, False]),
            "impediments_count": random.randint(0, 5),
            "project": project,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["planned", "active", "active", "review", "completed", "completed", "cancelled"]),
            "notes": random.choice(["", "Good velocity", "Client demo positive", "Carry-over to next sprint", "Team stable"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Software Ticket")
    def generate_software_ticket(self, project=None, sprint=None, developer=None, title=None, ticket_type=None, priority=None, estimated_hours=None, spent_hours=None, status=None, overrides=None):
        """Generates a software ticket with type, priority, assignee, estimates, spent hours, cost and status.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``sprint`` (default ``None``): Optional sprint value; the default or a generated value is used when omitted.
        - ``developer`` (default ``None``): Optional developer value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``estimated_hours`` (default ``None``): Optional duration/value for estimated hours; generated when omitted.
        - ``spent_hours`` (default ``None``): Optional duration/value for spent hours; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``project_id``, ``sprint_id``, ``developer_id``, ``developer_name``, ``title``, ``ticket_type``, ``priority``, ``severity``, ``status_detail``, ``estimated_hours``, ``spent_hours``, ``remaining_hours``, ``story_points``, ``billable``, ``hourly_rate``, ``cost``, ``component``, ``labels``, ``acceptance_criteria_met``, ``code_review_done``, ``tests_added``, ``opened_date``, ``due_date``, ``project``, ``sprint``, ``developer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Software Ticket |
        """
        company = (project or {}).get("company") or (sprint or {}).get("project", {}).get("company") or self.generate_software_company()
        project = project or self.generate_software_development_project(company=company)
        sprint = sprint or self.generate_software_sprint(project=project)
        developer = developer or self.generate_software_developer(company=company)
        ticket_type = ticket_type or random.choice(self.TICKET_TYPES)
        priority = priority or random.choice(self.PRIORITIES)
        estimate = float(estimated_hours) if estimated_hours is not None else random.choice([1, 2, 3, 5, 8, 13, 21])
        spent = float(spent_hours) if spent_hours is not None else round(max(0.0, estimate * random.uniform(0.2, 1.3)), 1)
        rate = float(developer.get("hourly_rate", 300.0))
        cost = round(spent * rate, 2)
        record = {
            "ticket_id": f"swtk_{secrets.token_hex(4)}",
            "ticket_number": f"TKT-{random.randint(100000, 999999)}",
            "project_id": project.get("project_id"),
            "sprint_id": sprint.get("sprint_id"),
            "developer_id": developer.get("developer_id"),
            "developer_name": developer.get("name"),
            "title": title or random.choice(["Login button unresponsive", "Add export to CSV", "Fix payment callback", "Optimize dashboard query", "Implement password reset", "Update API docs", "Refactor authentication", "Fix mobile layout"]),
            "ticket_type": ticket_type,
            "priority": priority,
            "severity": random.choice(["Trivial", "Minor", "Major", "Critical"]) if ticket_type in ("Bug", "Security") else "Normal",
            "status_detail": random.choice(["Ready for QA", "In code review", "Blocked by API", "Waiting for client", "Deployed to staging"]),
            "estimated_hours": estimate,
            "spent_hours": spent,
            "remaining_hours": round(max(0.0, estimate - spent), 1),
            "story_points": random.choice([1, 2, 3, 5, 8, 13]),
            "billable": random.choice([True, True, True, False]),
            "hourly_rate": rate,
            "cost": cost,
            "component": random.choice(["Frontend", "Backend", "Mobile", "API", "Database", "DevOps", "UI/UX", "Security"]),
            "labels": random.sample(["urgent", "customer-reported", "regression", "performance", "security", "ux", "api", "release-blocker", "tech-debt"], k=random.randint(1, 3)),
            "acceptance_criteria_met": random.choice([True, True, False]),
            "code_review_done": random.choice([True, True, False]),
            "tests_added": random.choice([True, True, False]),
            "opened_date": self._date_from_days(-random.randint(0, 20)).isoformat(),
            "due_date": self._date_from_days(random.randint(1, 14)).isoformat(),
            "project": project,
            "sprint": sprint,
            "developer": developer,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["open", "open", "in_progress", "in_progress", "in_review", "qa", "done", "done", "closed"]),
            "notes": random.choice(["", "Reproduced on staging", "Fix ready for review", "Tests passing", "Needs product confirmation"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Software Release")
    def generate_software_release(self, project=None, version=None, release_date=None, environment=None, tickets_count=None, status=None, overrides=None):
        """Generates a release with version, environment, tickets, change summary, downtime and status.

        Arguments:
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``version`` (default ``None``): Optional version value; the default or a generated value is used when omitted.
        - ``release_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``environment`` (default ``None``): Optional environment value; the default or a generated value is used when omitted.
        - ``tickets_count`` (default ``None``): Optional number of tickets items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``release_id``, ``release_code``, ``project_id``, ``project_name``, ``version``, ``release_date``, ``release_time``, ``environment``, ``release_type``, ``tickets_count``, ``features_count``, ``bugs_fixed_count``, ``downtime_minutes``, ``zero_downtime``, ``rollback_plan_ready``, ``backup_taken``, ``smoke_tests_passed``, ``monitoring_checked``, ``released_by``, ``approved_by``, ``release_notes``, ``post_release_issues``, ``project``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Software Release |
        """
        company = (project or {}).get("company") or self.generate_software_company()
        project = project or self.generate_software_development_project(company=company)
        day = date.fromisoformat(str(release_date)) if release_date else self._date_from_days(0)
        tickets = int(tickets_count) if tickets_count is not None else random.randint(3, 60)
        record = {
            "release_id": f"swrel_{secrets.token_hex(4)}",
            "release_code": f"REL-{random.randint(100000, 999999)}",
            "project_id": project.get("project_id"),
            "project_name": project.get("name"),
            "version": version or f"v{random.randint(1, 9)}.{random.randint(0, 12)}.{random.randint(0, 9)}",
            "release_date": day.isoformat(),
            "release_time": random.choice(["18:00", "20:00", "22:00", "02:00", "06:00"]),
            "environment": environment or random.choice(["Staging", "Production", "UAT", "Pre-Production"]),
            "release_type": random.choice(["Minor", "Major", "Patch", "Hotfix", "Beta"]),
            "tickets_count": tickets,
            "features_count": random.randint(0, max(1, tickets // 2)),
            "bugs_fixed_count": random.randint(0, max(1, tickets // 2)),
            "downtime_minutes": random.randint(0, 60),
            "zero_downtime": random.choice([True, False]),
            "rollback_plan_ready": random.choice([True, True, True]),
            "backup_taken": random.choice([True, True, True]),
            "smoke_tests_passed": random.choice([True, True, True, False]),
            "monitoring_checked": random.choice([True, True, False]),
            "released_by": self._person(),
            "approved_by": self._person(),
            "release_notes": random.choice(["Feature flags enabled", "Performance improvements", "Security patches applied", "Bug fixes and UI updates", "New API endpoints"]),
            "post_release_issues": random.randint(0, 3),
            "project": project,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["planned", "approved", "in_progress", "deployed", "deployed", "deployed", "rolled_back", "cancelled"]),
            "notes": random.choice(["", "Smoke tests passed", "Rollback plan ready", "Deployed by CI/CD", "Post-release monitoring normal"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Software Product License")
    def generate_software_product_license(self, company=None, client=None, product_name=None, seats=None, months=None, unit_price=None, start_date=None, status=None, overrides=None):
        """Generates a software license with seats, term, monthly fee, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``client`` (default ``None``): Optional client dictionary used to link fields.
        - ``product_name`` (default ``None``): Optional product name override; a realistic value is chosen when omitted.
        - ``seats`` (default ``None``): Optional seats value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``unit_price`` (default ``None``): Optional unit price override; calculated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``license_id``, ``license_key``, ``company_id``, ``client_id``, ``client_name``, ``product_name``, ``edition``, ``seats``, ``start_date``, ``end_date``, ``months``, ``unit_price_per_seat``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``billing_cycle``, ``auto_renew``, ``support_included``, ``updates_included``, ``environment``, ``activated``, ``company``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Software Product License |
        """
        company = company or self.generate_software_company()
        client = client or self.generate_software_client(company=company)
        product_name = product_name or random.choice(["Enterprise Suite", "POS Platform", "CRM Pro", "Analytics Hub", "HR Cloud", "Booking Engine", "Field Service App", "Billing System"])
        seat_count = int(seats) if seats is not None else random.choice([5, 10, 25, 50, 100, 250, 500])
        duration = int(months) if months is not None else random.choice([3, 6, 12, 24, 36])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        price_per_seat = float(unit_price) if unit_price is not None else round(random.uniform(45, 320), 2)
        monthly_fee = round(price_per_seat * seat_count, 2)
        subtotal = round(monthly_fee * duration, 2)
        discount_pct = 15 if duration >= 24 else (10 if duration >= 12 else (5 if duration >= 6 else 0))
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "license_id": f"swlic_{secrets.token_hex(4)}",
            "license_key": f"LIC-{secrets.token_hex(4).upper()}-{secrets.token_hex(4).upper()}",
            "company_id": company.get("company_id"),
            "client_id": client.get("client_id"),
            "client_name": client.get("name"),
            "product_name": product_name,
            "edition": random.choice(["Standard", "Professional", "Enterprise", "Starter", "Unlimited"]),
            "seats": seat_count,
            "start_date": day.isoformat(),
            "end_date": (day + timedelta(days=duration * 30)).isoformat(),
            "months": duration,
            "unit_price_per_seat": price_per_seat,
            "monthly_fee": monthly_fee,
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount_amount": discount,
            "vat_percent": 15.0,
            "vat_amount": vat,
            "total": round(subtotal - discount + vat, 2),
            "billing_cycle": random.choice(["Monthly", "Quarterly", "Annual"]),
            "auto_renew": random.choice([True, False]),
            "support_included": random.choice([True, True, False]),
            "updates_included": True,
            "environment": random.choice(["Cloud", "On-Premise", "Private Cloud", "Hybrid"]),
            "activated": random.choice([True, True, False]),
            "company": company,
            "client": client,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "active", "pending_renewal", "expired", "cancelled"]),
            "notes": random.choice(["", "Annual billing", "Includes updates", "Auto-renew enabled", "Seat count can be adjusted"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Software Maintenance Contract")
    def generate_software_maintenance_contract(self, company=None, client=None, plan=None, months=None, start_date=None, monthly_fee=None, status=None, overrides=None):
        """Generates a maintenance contract with plan, SLA, support hours, fees, discount, VAT and total.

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
        Dictionary with keys: ``contract_id``, ``contract_number``, ``company_id``, ``client_id``, ``client_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``response_time_hours``, ``resolution_target_hours``, ``support_hours``, ``included_hours_monthly``, ``monitoring_included``, ``backup_support``, ``security_patching``, ``report_schedule``, ``account_manager``, ``auto_renew``, ``renewal_notice_days``, ``company``, ``client``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Software Maintenance Contract |
        """
        company = company or self.generate_software_company()
        client = client or self.generate_software_client(company=company)
        plan = plan if plan in self.PLANS else random.choice(list(self.PLANS.keys()))
        duration = int(months) if months is not None else random.choice([3, 6, 12, 24, 36])
        day = date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        fee = float(monthly_fee) if monthly_fee is not None else round(float(company.get("support_from_monthly", 3000.0)) * random.uniform(1.0, 3.0), 2)
        subtotal = round(fee * duration, 2)
        discount_pct = 15 if duration >= 24 else (10 if duration >= 12 else (5 if duration >= 6 else 0))
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "contract_id": f"swmc_{secrets.token_hex(4)}",
            "contract_number": f"MC-{random.randint(100000, 999999)}",
            "company_id": company.get("company_id"),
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
            "response_time_hours": {"Standard": 24, "Business": 8, "Enterprise": 4, "Mission Critical": 1}.get(plan, 8),
            "resolution_target_hours": {"Standard": 72, "Business": 24, "Enterprise": 8, "Mission Critical": 4}.get(plan, 24),
            "support_hours": "24/7" if plan == "Mission Critical" else random.choice(["08:00-18:00", "08:00-20:00", "24/7"]),
            "included_hours_monthly": {"Standard": 5, "Business": 15, "Enterprise": 40, "Mission Critical": 100}.get(plan, 10),
            "monitoring_included": random.choice([True, True, False]),
            "backup_support": random.choice([True, True, False]),
            "security_patching": random.choice([True, True, False]),
            "report_schedule": random.choice(["Monthly", "Quarterly", "Weekly"]),
            "account_manager": self._person(),
            "auto_renew": random.choice([True, False]),
            "renewal_notice_days": random.choice([30, 60, 90]),
            "company": company,
            "client": client,
            "currency": company.get("currency", "SAR"),
            "status": status or random.choice(["draft", "active", "active", "active", "pending_renewal", "expired", "terminated"]),
            "notes": random.choice(["", "Quarterly service review", "24/7 monitoring", "Includes patching", "Renewal scheduled"]),
        }
        return self._merge_overrides(record, overrides)

    @keyword("Generate Software Invoice")
    def generate_software_invoice(self, company=None, project=None, license=None, maintenance_contract=None, ticket=None, discount_percent=None, status=None, overrides=None):
        """Generates a reconciled software invoice from projects, licenses, maintenance contracts and tickets.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``license`` (default ``None``): Optional fishing license dictionary used to link quota fields.
        - ``maintenance_contract`` (default ``None``): Optional maintenance contract value; the default or a generated value is used when omitted.
        - ``ticket`` (default ``None``): Optional ticket value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Software Invoice |
        """
        company = company or self.generate_software_company()
        items = []
        if project:
            items.append({"description": f"Project {project.get('name', '')} (cost to date)", "quantity": 1, "unit_price": float(project.get("cost_to_date", 0.0))})
        if license:
            items.append({"description": f"License {license.get('product_name', '')} ({license.get('seats', 0)} seats, {license.get('months', 1)} months)", "quantity": 1, "unit_price": float(license.get("subtotal", 0.0))})
        if maintenance_contract:
            items.append({"description": f"Maintenance contract {maintenance_contract.get('plan', '')} ({maintenance_contract.get('months', 1)} months)", "quantity": 1, "unit_price": float(maintenance_contract.get("subtotal", 0.0))})
        if ticket and ticket.get("billable"):
            items.append({"description": f"Support ticket {ticket.get('ticket_number', '')}: {ticket.get('title', '')}", "quantity": 1, "unit_price": float(ticket.get("cost", 0.0))})
        if not items:
            items.append({"description": "Software development services", "quantity": 1, "unit_price": 5000.0})
        subtotal = round(sum(float(item["quantity"]) * float(item["unit_price"]) for item in items), 2)
        extra_pct = float(discount_percent) if discount_percent is not None else random.choice([0, 0, 5, 10])
        discount = round(subtotal * extra_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        record = {
            "invoice_id": f"swi_{secrets.token_hex(4)}",
            "invoice_number": f"INV-SWC-{random.randint(100000, 999999)}",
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
            "notes": random.choice(["", "Includes VAT", "License included", "Project milestone included", "Maintenance included"]),
        }
        return self._merge_overrides(record, overrides)
