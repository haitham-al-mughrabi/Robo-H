import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class StaffingAgencyDataGenerator:
    """
    Robot Framework library for staffing-agency test data: staffing agencies,
    recruiters, candidates, job orders, placements, timesheets, contracts and
    invoices.

    Examples:
    | ${agency}= | Generate Staffing Agency | city=Riyadh |
    | ${candidate}= | Generate Staffing Candidate | city=Riyadh |
    | ${job_order}= | Generate Staffing Job Order | agency=${agency} | category=IT |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    JOB_CATEGORIES = ["IT & Technology", "Engineering", "Healthcare", "Accounting & Finance", "Sales", "Marketing", "Human Resources", "Administration", "Logistics & Warehouse", "Construction", "Hospitality", "Retail", "Education", "Legal", "Customer Service", "Manufacturing"]
    PLACEMENT_TYPES = ["Permanent", "Permanent", "Temporary", "Contract", "Temporary-to-Permanent", "Contract-to-Hire", "Part-time", "Locum", "Executive Search", "Project-based"]
    EMPLOYMENT_TYPES = ["Full-time", "Full-time", "Part-time", "Contract", "Temporary", "Internship", "Freelance"]
    CANDIDATE_STATUSES = ["new", "screened", "shortlisted", "interviewing", "offer", "placed", "placed", "rejected", "withdrawn", "talent_pool", "inactive"]
    JOB_ORDER_STATUSES = ["open", "open", "open", "sourcing", "interviewing", "offer_stage", "filled", "filled", "on_hold", "cancelled"]
    PLACEMENT_STATUSES = ["pending_start", "pending_start", "active", "active", "active", "completed", "completed", "terminated", "cancelled"]
    CONTRACT_STATUSES = ["draft", "sent", "sent", "signed", "active", "active", "completed", "terminated", "expired"]
    INVOICE_STATUSES = ["draft", "issued", "sent", "partial", "paid", "paid", "overdue", "disputed", "void"]
    CITIES = ["Riyadh", "Jeddah", "Dammam", "Makkah", "Madinah", "Khobar", "AlUla", "Tabuk"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Sahafah", "Al Muruj"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Shehri"]
    AGENCY_NAMES = ["Talent Bridge", "Gulf Staffing Solutions", "Riyadh Recruitment Co.", "Elite Workforce", "Prime Talent", "Future Hire", "Kingdom Staffing", "Smart Recruit"]
    CLIENT_COMPANIES = ["Gulf Tech", "Saudi Retail Group", "Desert Logistics", "City Hospital", "Al Noor Holding", "Riyadh Contracting", "Oasis Energy", "Blue Wave Finance"]
    JOB_TITLES = {
        "IT & Technology": ["Software Engineer", "Senior Developer", "DevOps Engineer", "QA Engineer", "Data Analyst", "IT Support Specialist", "Cybersecurity Analyst", "Product Manager"],
        "Engineering": ["Civil Engineer", "Mechanical Engineer", "Electrical Engineer", "Project Engineer", "Site Engineer", "Maintenance Engineer", "Process Engineer"],
        "Healthcare": ["Registered Nurse", "Staff Nurse", "Lab Technician", "Radiographer", "Pharmacist", "Physiotherapist", "Dental Assistant", "Caregiver"],
        "Accounting & Finance": ["Accountant", "Senior Accountant", "Financial Analyst", "Accounts Payable Clerk", "Payroll Specialist", "Audit Associate", "Treasury Analyst"],
        "Sales": ["Sales Representative", "Account Executive", "Sales Manager", "Business Development Executive", "Key Account Manager", "Retail Sales Associate"],
        "Marketing": ["Marketing Executive", "Digital Marketing Specialist", "Content Writer", "SEO Specialist", "Social Media Manager", "Brand Manager"],
        "Human Resources": ["HR Coordinator", "Recruiter", "HR Generalist", "Payroll Officer", "Training Specialist", "HR Manager"],
        "Administration": ["Administrative Assistant", "Office Manager", "Executive Secretary", "Receptionist", "Data Entry Clerk", "Document Controller"],
        "Logistics & Warehouse": ["Warehouse Supervisor", "Forklift Operator", "Delivery Driver", "Inventory Controller", "Logistics Coordinator", "Dispatcher"],
        "Construction": ["Site Supervisor", "Foreman", "Electrician", "Plumber", "HVAC Technician", "Welder", "Mason", "Safety Officer"],
        "Hospitality": ["Hotel Receptionist", "Chef", "Waiter", "Housekeeping Supervisor", "Barista", "Event Coordinator", "Concierge"],
        "Retail": ["Store Manager", "Cashier", "Sales Associate", "Visual Merchandiser", "Inventory Clerk", "Customer Service Representative"],
        "Education": ["Teacher", "Math Teacher", "English Teacher", "Teaching Assistant", "Librarian", "School Counselor", "Training Coordinator"],
        "Legal": ["Legal Counsel", "Paralegal", "Legal Secretary", "Compliance Officer", "Contract Specialist", "Legal Researcher"],
        "Customer Service": ["Call Center Agent", "Customer Service Representative", "Technical Support Agent", "Complaint Officer", "Receptionist", "Help Desk Agent"],
        "Manufacturing": ["Production Operator", "Machine Operator", "Quality Inspector", "Production Supervisor", "Maintenance Technician", "Packing Operative"],
    }
    SKILLS = ["Microsoft Office", "Excel", "Communication", "Teamwork", "Customer Service", "Leadership", "Problem Solving", "Time Management", "English", "Arabic", "SQL", "Python", "Java", "AutoCAD", "SAP", "CRM", "Salesforce", "Data Analysis", "Project Management", "Forklift License", "Driving License", "First Aid", "Accounting Software", "Social Media", "SEO", "Recruitment", "Payroll", "Negotiation"]
    LANGUAGES = ["Arabic", "English", "Arabic and English", "Urdu", "Hindi", "Tagalog", "French"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(StaffingAgencyDataGenerator.FIRST_NAMES)} {random.choice(StaffingAgencyDataGenerator.LAST_NAMES)}"

    @keyword("Get Staffing Job Categories")
    def get_staffing_job_categories(self):
        """Returns supported staffing job categories.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Staffing Job Categories |
        """
        return list(self.JOB_CATEGORIES)

    @keyword("Get Staffing Placement Types")
    def get_staffing_placement_types(self):
        """Returns supported staffing placement types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Staffing Placement Types |
        """
        return list(self.PLACEMENT_TYPES)

    @keyword("Generate Staffing Agency")
    def generate_staffing_agency(self, name=None, city=None, status=None):
        """Generates a staffing agency with recruiters, specializations, licenses, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``agency_id``, ``agency_code``, ``name``, ``owner_name``, ``managing_director``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``license_number``, ``license_expiry``, ``founded_year``, ``office_count``, ``office_cities``, ``recruiters_count``, ``account_managers_count``, ``staff_count``, ``job_categories``, ``specializations``, ``placement_types``, ``clients_count``, ``active_job_orders``, ``open_positions``, ``candidates_database``, ``placements_monthly``, ``placements_total``, ``fill_rate_percent``, ``avg_time_to_fill_days``, ``avg_retention_months``, ``permanent_fee_percent``, ``contract_margin_percent``, ``temp_hourly_markup_percent``, ``payroll_service``, ``visa_processing``, ``executive_search``, ``labor_supply``, ``international_recruitment``, ``online_timesheets``, ``client_portal``, ``candidate_portal``, ``compliance_checks``, ``background_checks``, ``medical_insurance_support``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Staffing Agency |
        """
        city = city or random.choice(self.CITIES)
        name = name or f"{random.choice(self.AGENCY_NAMES)} {city}"
        return {
            "agency_id": f"stag_{secrets.token_hex(4)}",
            "agency_code": f"SA-{city[:3].upper()}-{random.randint(10, 99)}",
            "name": name,
            "owner_name": self._person(),
            "managing_director": self._person(),
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street', 'Al Malqa Street'])}, {city}",
            "phone": f"+96611{random.randint(1000000, 9999999)}",
            "email": f"hello_{secrets.token_hex(3)}@staffing.example.sa",
            "website": f"https://www.staffing_{secrets.token_hex(2)}.example.sa",
            "license_number": f"MOL-{random.randint(10000, 99999)}",
            "license_expiry": (date.today() + timedelta(days=random.randint(60, 1200))).isoformat(),
            "founded_year": random.randint(2005, 2023),
            "office_count": random.randint(1, 6),
            "office_cities": random.sample(self.CITIES, k=random.randint(1, 4)),
            "recruiters_count": random.randint(5, 120),
            "account_managers_count": random.randint(2, 40),
            "staff_count": random.randint(10, 200),
            "job_categories": random.sample(self.JOB_CATEGORIES, k=random.randint(4, 10)),
            "specializations": random.sample(self.JOB_CATEGORIES, k=random.randint(2, 5)),
            "placement_types": random.sample(self.PLACEMENT_TYPES, k=random.randint(3, 7)),
            "clients_count": random.randint(10, 800),
            "active_job_orders": random.randint(5, 300),
            "open_positions": random.randint(10, 600),
            "candidates_database": random.randint(500, 120000),
            "placements_monthly": random.randint(1, 150),
            "placements_total": random.randint(50, 12000),
            "fill_rate_percent": round(random.uniform(55, 92), 1),
            "avg_time_to_fill_days": random.randint(12, 70),
            "avg_retention_months": random.randint(6, 48),
            "permanent_fee_percent": round(random.uniform(12, 25), 1),
            "contract_margin_percent": round(random.uniform(12, 35), 1),
            "temp_hourly_markup_percent": round(random.uniform(20, 55), 1),
            "payroll_service": random.choice([True, True, False]),
            "visa_processing": random.choice([True, True, False]),
            "executive_search": random.choice([False, False, True]),
            "labor_supply": random.choice([True, True, False]),
            "international_recruitment": random.choice([True, False]),
            "online_timesheets": random.choice([True, True, False]),
            "client_portal": random.choice([True, True, False]),
            "candidate_portal": random.choice([True, True, False]),
            "compliance_checks": random.choice([True, True, True, False]),
            "background_checks": random.choice([True, True, False]),
            "medical_insurance_support": random.choice([True, True, False]),
            "currency": "SAR",
            "rating": round(random.uniform(3.9, 4.9), 1),
            "reviews_count": random.randint(10, 2000),
            "status": status or random.choice(["active", "active", "active", "active", "busy", "limited", "inactive"]),
            "notes": random.choice(["", "Strong IT bench", "Large hospitality team", "Fast permanent hiring", "Healthcare specialists", "Executive search available", "Multilingual candidates"]),
        }

    @keyword("Generate Staffing Recruiter")
    def generate_staffing_recruiter(self, agency=None, name=None, status=None):
        """Generates a staffing recruiter with specialization, clients, performance, commission and status.

        Arguments:
        - ``agency`` (default ``None``): Optional agency value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``recruiter_id``, ``recruiter_code``, ``name``, ``gender``, ``age``, ``agency_id``, ``agency_name``, ``city``, ``phone``, ``email``, ``employee_id``, ``role``, ``specializations``, ``employment_type``, ``experience_years``, ``languages``, ``certifications``, ``clients_managed``, ``active_job_orders``, ``candidates_sourced_month``, ``interviews_scheduled_month``, ``placements_month``, ``placements_total``, ``fill_rate_percent``, ``avg_time_to_fill_days``, ``offer_acceptance_percent``, ``revenue_month``, ``base_salary``, ``commission_percent``, ``target_bonus``, ``currency``, ``preferred_placement_type``, ``recruitment_channels``, ``work_days``, ``shift``, ``rating``, ``reviews_count``, ``hire_date``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Staffing Recruiter |
        """
        agency = agency or self.generate_staffing_agency()
        name = name or self._person()
        return {
            "recruiter_id": f"srec_{secrets.token_hex(4)}",
            "recruiter_code": f"RC-{random.randint(1000, 9999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(23, 50),
            "agency_id": agency.get("agency_id"),
            "agency_name": agency.get("name"),
            "city": agency.get("city"),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"recruiter_{secrets.token_hex(3)}@staffing.example.sa",
            "employee_id": f"EMP-{random.randint(100000, 999999)}",
            "role": random.choice(["Recruiter", "Senior Recruiter", "Talent Acquisition Specialist", "Account Manager", "Team Lead", "Branch Manager", "Executive Recruiter"]),
            "specializations": random.sample(agency.get("job_categories", self.JOB_CATEGORIES), k=min(len(agency.get("job_categories", self.JOB_CATEGORIES)), random.randint(1, 4))),
            "employment_type": random.choice(["Full-time", "Full-time", "Contract"]),
            "experience_years": random.randint(1, 20),
            "languages": random.sample(["Arabic", "English", "Hindi", "Urdu", "Tagalog", "French"], k=random.randint(1, 3)),
            "certifications": random.sample(["SHRM-CP", "PHR", "Recruitment Certification", "Behavioral Interviewing", "HR Analytics", "LinkedIn Recruiter Certified"], k=random.randint(1, 4)),
            "clients_managed": random.randint(1, 35),
            "active_job_orders": random.randint(1, 30),
            "candidates_sourced_month": random.randint(5, 150),
            "interviews_scheduled_month": random.randint(2, 70),
            "placements_month": random.randint(0, 12),
            "placements_total": random.randint(5, 600),
            "fill_rate_percent": round(random.uniform(50, 92), 1),
            "avg_time_to_fill_days": random.randint(10, 60),
            "offer_acceptance_percent": round(random.uniform(65, 98), 1),
            "revenue_month": round(random.uniform(0, 180000), 2),
            "base_salary": round(random.uniform(6000, 25000), 2),
            "commission_percent": round(random.uniform(2, 15), 1),
            "target_bonus": round(random.uniform(1000, 20000), 2),
            "currency": "SAR",
            "preferred_placement_type": random.choice(self.PLACEMENT_TYPES),
            "recruitment_channels": random.sample(["LinkedIn", "Referrals", "Job Boards", "Database", "Campus", "Walk-in", "Agencies"], k=random.randint(2, 4)),
            "work_days": random.sample(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"], k=random.randint(4, 6)),
            "shift": random.choice(["Morning", "Afternoon", "Full Day", "Hybrid", "Remote"]),
            "rating": round(random.uniform(4.0, 5.0), 1),
            "reviews_count": random.randint(0, 400),
            "hire_date": (date.today() - timedelta(days=random.randint(30, 4000))).isoformat(),
            "status": status or random.choice(["active", "active", "active", "active", "interviewing", "on_leave", "inactive"]),
            "notes": random.choice(["", "Strong IT network", "Great client relationships", "Top biller", "Healthcare expert", "Fast turnaround", "Multilingual recruiter"]),
        }

    @keyword("Generate Staffing Candidate")
    def generate_staffing_candidate(self, name=None, category=None, city=None, status=None):
        """Generates a staffing candidate with resume details, skills, availability, salary expectation and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``category`` (default ``None``): Category value override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``candidate_id``, ``candidate_number``, ``name``, ``gender``, ``age``, ``date_of_birth``, ``phone``, ``email``, ``city``, ``district``, ``nationality``, ``gender_preference``, ``current_job_title``, ``target_job_title``, ``job_category``, ``years_experience``, ``current_employer``, ``notice_period_days``, ``availability``, ``education_level``, ``degree``, ``university``, ``graduation_year``, ``skills``, ``languages``, ``certifications``, ``driving_license``, ``has_transport``, ``willing_relocate``, ``willing_travel``, ``preferred_cities``, ``preferred_placement_type``, ``expected_salary``, ``current_salary``, ``minimum_salary``, ``salary_currency``, ``benefits_expected``, ``resume_url``, ``resume_updated_date``, ``linkedin_url``, ``portfolio_url``, ``source``, ``recruiter_owner``, ``screening_score``, ``interview_score``, ``background_check``, ``medical_check``, ``visa_status``, ``notes``, ``tags``, ``status``, ``created_at``, ``updated_at``.

        Example:
        | ${result}= | Generate Staffing Candidate |
        """
        name = name or self._person()
        category = category or random.choice(self.JOB_CATEGORIES)
        if category not in self.JOB_CATEGORIES:
            category = "IT & Technology"
        city = city or random.choice(self.CITIES)
        titles = self.JOB_TITLES.get(category, self.JOB_TITLES["IT & Technology"])
        return {
            "candidate_id": f"scnd_{secrets.token_hex(4)}",
            "candidate_number": f"CND-{random.randint(100000, 999999)}",
            "name": name,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(21, 58),
            "date_of_birth": (date.today() - timedelta(days=random.randint(21 * 365, 58 * 365))).isoformat(),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"candidate_{secrets.token_hex(3)}@example.sa",
            "city": city,
            "district": random.choice(self.DISTRICTS),
            "nationality": random.choice(["Saudi", "Saudi", "Saudi", "Egyptian", "Jordanian", "Sudanese", "Indian", "Pakistani", "Filipino", "Syrian"]),
            "gender_preference": None,
            "current_job_title": random.choice(titles),
            "target_job_title": random.choice(titles),
            "job_category": category,
            "years_experience": random.randint(0, 25),
            "current_employer": random.choice(["Current Employer", "Not Employed", "Freelance", "Government", "Private Company"]),
            "notice_period_days": random.choice([0, 0, 15, 30, 60, 90]),
            "availability": random.choice(["Immediately", "Immediately", "Within 2 weeks", "Within 1 month", "Within 2 months", "Negotiable"]),
            "education_level": random.choice(["High School", "Diploma", "Bachelor's Degree", "Bachelor's Degree", "Master's Degree", "PhD"]),
            "degree": random.choice(["BSc Computer Science", "BSc Engineering", "BA Business", "BSc Nursing", "BA Accounting", "MBA", "Diploma in IT", "High School Diploma"]),
            "university": random.choice(["King Saud University", "King Fahd University of Petroleum and Minerals", "King Abdulaziz University", "Princess Nourah University", "Imam University", "Cairo University", "University of Manila", "Indira Gandhi University"]),
            "graduation_year": random.randint(1995, 2025),
            "skills": random.sample(self.SKILLS, k=random.randint(3, 8)),
            "languages": random.sample(self.LANGUAGES, k=random.randint(1, 2)),
            "certifications": random.sample(["PMP", "AWS Certified", "CISSP", "CPA", "CIPD", "Six Sigma", "First Aid", "Forklift License", "Driving License", "IELTS", "TOEFL", "CFA"], k=random.randint(1, 4)),
            "driving_license": random.choice([True, True, False]),
            "has_transport": random.choice([True, True, False]),
            "willing_relocate": random.choice([True, True, False]),
            "willing_travel": random.choice([True, False]),
            "preferred_cities": random.sample(self.CITIES, k=random.randint(1, 3)),
            "preferred_placement_type": random.choice(self.PLACEMENT_TYPES),
            "expected_salary": round(random.uniform(4000, 45000), 2),
            "current_salary": round(random.uniform(3500, 40000), 2),
            "minimum_salary": round(random.uniform(3500, 38000), 2),
            "salary_currency": "SAR",
            "benefits_expected": random.sample(["Housing allowance", "Transport allowance", "Medical insurance", "Annual flight", "Relocation support", "End of service", "Paid vacation", "Flexible hours", "Work from home"], k=random.randint(2, 5)),
            "resume_url": f"https://docs.staffing.example.sa/resumes/{secrets.token_hex(4)}.pdf",
            "resume_updated_date": (date.today() - timedelta(days=random.randint(0, 300))).isoformat(),
            "linkedin_url": f"https://www.linkedin.com/in/candidate-{secrets.token_hex(3)}",
            "portfolio_url": f"https://portfolio.example.sa/{secrets.token_hex(3)}" if random.choice([False, False, True]) else None,
            "source": random.choice(["LinkedIn", "Referral", "Job Board", "Database", "Walk-in", "Campus", "Agency Website"]),
            "recruiter_owner": self._person(),
            "screening_score": random.randint(45, 98),
            "interview_score": random.randint(0, 100) if random.choice([False, True]) else None,
            "background_check": random.choice(["not_started", "in_progress", "passed", "passed", "failed"]),
            "medical_check": random.choice(["not_started", "in_progress", "passed", "passed", "failed"]),
            "visa_status": random.choice(["Transferable Iqama", "Transferable Visa", "Saudi Citizen", "Requires Sponsorship", "Visit Visa"]),
            "notes": random.choice(["", "Strong communication", "Immediately available", "Open to contract", "Excellent references", "Salary above budget", "Relocation required"]),
            "tags": random.sample(["senior", "junior", "immediate", "bilingual", "remote", "contract", "permanent", "short_notice"], k=random.randint(1, 3)),
            "status": status or random.choice(self.CANDIDATE_STATUSES),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 700))),
            "updated_at": self._iso(self._now() - timedelta(days=random.randint(0, 30))),
        }

    @keyword("Generate Staffing Job Order")
    def generate_staffing_job_order(self, agency=None, client_name=None, category=None, placement_type=None, status=None):
        """Generates a client job order with role, requirements, salary, openings, timeline and status.

        Arguments:
        - ``agency`` (default ``None``): Optional agency value; the default or a generated value is used when omitted.
        - ``client_name`` (default ``None``): Optional client name override; a realistic value is chosen when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``placement_type`` (default ``None``): Optional placement type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``job_order_id``, ``job_order_number``, ``agency_id``, ``agency_name``, ``city``, ``client_name``, ``client_contact_name``, ``client_contact_phone``, ``client_contact_email``, ``job_title``, ``job_category``, ``placement_type``, ``employment_type``, ``openings_count``, ``filled_count``, ``work_city``, ``work_location``, ``work_mode``, ``shift``, ``salary_min``, ``salary_max``, ``currency``, ``housing_allowance``, ``transport_allowance``, ``medical_insurance``, ``annual_flights``, ``commission_included``, ``experience_min_years``, ``education_required``, ``required_skills``, ``required_languages``, ``driving_license_required``, ``own_transport_required``, ``visa_status_required``, ``gender_preference``, ``age_min``, ``age_max``, ``job_description``, ``responsibilities``, ``benefits``, ``priority``, ``recruiter_owner_id``, ``recruiter_owner_name``, ``created_date``, ``target_fill_date``, ``start_date_flexible``, ``candidates_submitted``, ``candidates_interviewed``, ``offers_made``, ``fee_percent``, ``markup_percent``, ``contract_duration_months``, ``exclusive``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Staffing Job Order |
        """
        agency = agency or self.generate_staffing_agency()
        category = category or random.choice(agency.get("job_categories", self.JOB_CATEGORIES))
        if category not in self.JOB_CATEGORIES:
            category = "IT & Technology"
        placement_type = placement_type or random.choice(agency.get("placement_types", self.PLACEMENT_TYPES))
        if placement_type not in self.PLACEMENT_TYPES:
            placement_type = "Permanent"
        titles = self.JOB_TITLES.get(category, self.JOB_TITLES["IT & Technology"])
        client_name = client_name or random.choice(self.CLIENT_COMPANIES)
        openings = random.randint(1, 10)
        salary_min = round(random.uniform(4000, 18000), 2)
        salary_max = round(salary_min * random.uniform(1.2, 1.8), 2)
        return {
            "job_order_id": f"sjor_{secrets.token_hex(4)}",
            "job_order_number": f"JO-{random.randint(100000, 999999)}",
            "agency_id": agency.get("agency_id"),
            "agency_name": agency.get("name"),
            "city": agency.get("city"),
            "client_name": client_name,
            "client_contact_name": self._person(),
            "client_contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "client_contact_email": f"hr_{secrets.token_hex(3)}@client.example.sa",
            "job_title": random.choice(titles),
            "job_category": category,
            "placement_type": placement_type,
            "employment_type": random.choice(self.EMPLOYMENT_TYPES),
            "openings_count": openings,
            "filled_count": random.randint(0, openings),
            "work_city": random.choice(self.CITIES),
            "work_location": random.choice(["Head Office", "Branch", "Warehouse", "Hospital", "Plant", "Construction Site", "Remote", "Hybrid"]),
            "work_mode": random.choice(["On-site", "On-site", "Hybrid", "Remote"]),
            "shift": random.choice(["Day", "Night", "Rotating", "Flexible", "Weekend", "Full-time"]),
            "salary_min": salary_min,
            "salary_max": salary_max,
            "currency": "SAR",
            "housing_allowance": random.choice([False, True]),
            "transport_allowance": random.choice([False, True]),
            "medical_insurance": random.choice([True, True, False]),
            "annual_flights": random.choice([False, True]),
            "commission_included": random.choice([False, True]),
            "experience_min_years": random.randint(0, 10),
            "education_required": random.choice(["Any", "High School", "Diploma", "Bachelor's Degree", "Master's Degree"]),
            "required_skills": random.sample(self.SKILLS, k=random.randint(2, 6)),
            "required_languages": random.sample(["Arabic", "English", "Hindi", "Urdu", "Tagalog"], k=random.randint(1, 3)),
            "driving_license_required": random.choice([False, False, True]),
            "own_transport_required": random.choice([False, False, True]),
            "visa_status_required": random.choice(["Any", "Transferable Iqama", "Saudi Citizen", "Sponsorship Provided"]),
            "gender_preference": random.choice(["Any", "Any", "Any", "Male", "Female"]),
            "age_min": random.choice([None, None, 20, 21, 25]),
            "age_max": random.choice([None, None, 45, 50, 55]),
            "job_description": f"Seeking a qualified {category.lower()} professional for {client_name}.",
            "responsibilities": random.sample(["Deliver daily tasks", "Manage team", "Report to manager", "Coordinate with departments", "Ensure safety compliance", "Meet targets", "Handle customer issues"], k=random.randint(2, 4)),
            "benefits": random.sample(["Housing", "Transport", "Medical insurance", "Annual leave", "Flight tickets", "End of service", "Training", "Bonus"], k=random.randint(2, 5)),
            "priority": random.choice(["Low", "Normal", "Normal", "High", "Urgent"]),
            "recruiter_owner_id": f"srec_{secrets.token_hex(3)}",
            "recruiter_owner_name": self._person(),
            "created_date": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "target_fill_date": (date.today() + timedelta(days=random.randint(7, 90))).isoformat(),
            "start_date_flexible": random.choice([True, True, False]),
            "candidates_submitted": random.randint(0, 60),
            "candidates_interviewed": random.randint(0, 30),
            "offers_made": random.randint(0, 8),
            "fee_percent": round(random.uniform(8, 25), 1) if placement_type not in ("Temporary", "Contract", "Temporary-to-Permanent") else None,
            "markup_percent": round(random.uniform(20, 55), 1) if placement_type in ("Temporary", "Contract", "Temporary-to-Permanent") else None,
            "contract_duration_months": random.choice([3, 6, 12, 24]) if placement_type in ("Temporary", "Contract", "Contract-to-Hire", "Project-based") else None,
            "exclusive": random.choice([True, True, False]),
            "status": status or random.choice(self.JOB_ORDER_STATUSES),
            "notes": random.choice(["", "Urgent requirement", "Preferred candidates pre-screened", "Client wants quick turnaround", "Bilingual candidates preferred", "Open to fresh graduates", "Potential for permanent hire"]),
        }

    @keyword("Generate Staffing Placement")
    def generate_staffing_placement(self, agency=None, candidate=None, job_order=None, recruiter=None, status=None):
        """Generates a staffing placement with role, start date, salary, placement fee, margin, guarantees and status.

        Arguments:
        - ``agency`` (default ``None``): Optional agency value; the default or a generated value is used when omitted.
        - ``candidate`` (default ``None``): Optional candidate value; the default or a generated value is used when omitted.
        - ``job_order`` (default ``None``): Optional job order value; the default or a generated value is used when omitted.
        - ``recruiter`` (default ``None``): Optional recruiter value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``placement_id``, ``placement_number``, ``agency_id``, ``agency_name``, ``city``, ``candidate_id``, ``candidate_name``, ``candidate_phone``, ``job_order_id``, ``job_order_number``, ``client_name``, ``job_title``, ``job_category``, ``placement_type``, ``recruiter_id``, ``recruiter_name``, ``work_city``, ``work_location``, ``start_date``, ``end_date``, ``contract_duration_months``, ``annual_salary``, ``monthly_salary``, ``hourly_rate``, ``currency``, ``placement_fee``, ``fee_percent``, ``markup_percent``, ``probation_period_days``, ``guarantee_period_days``, ``guarantee_active``, ``offer_accepted``, ``offer_accepted_date``, ``contract_signed``, ``contract_signed_date``, ``visa_transfer_completed``, ``medical_check_passed``, ``onboarding_completed``, ``first_day_attended``, ``billing_starts_date``, ``invoice_frequency``, ``timesheet_required``, ``client_rating``, ``candidate_rating``, ``replacement_required``, ``replacement_reason``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Staffing Placement |
        """
        agency = agency or self.generate_staffing_agency()
        candidate = candidate or self.generate_staffing_candidate(category=random.choice(agency.get("job_categories", self.JOB_CATEGORIES)), city=agency.get("city"))
        job_order = job_order or self.generate_staffing_job_order(agency=agency, category=candidate.get("job_category"), client_name=random.choice(self.CLIENT_COMPANIES))
        recruiter = recruiter or self.generate_staffing_recruiter(agency)
        start = date.today() + timedelta(days=random.choice([-30, -7, 0, 0, 7, 14, 30]))
        salary = round(random.uniform(float(job_order.get("salary_min", 6000)), float(job_order.get("salary_max", 12000))), 2)
        placement_type = job_order.get("placement_type", "Permanent")
        fee = round(salary * (float(job_order.get("fee_percent", 15) or 15) / 100.0) * 12, 2) if placement_type not in ("Temporary", "Contract", "Temporary-to-Permanent", "Part-time") else round(salary * random.uniform(0.15, 0.35), 2)
        return {
            "placement_id": f"splc_{secrets.token_hex(4)}",
            "placement_number": f"PL-{random.randint(100000, 999999)}",
            "agency_id": agency.get("agency_id"),
            "agency_name": agency.get("name"),
            "city": agency.get("city"),
            "candidate_id": candidate.get("candidate_id"),
            "candidate_name": candidate.get("name"),
            "candidate_phone": candidate.get("phone"),
            "job_order_id": job_order.get("job_order_id"),
            "job_order_number": job_order.get("job_order_number"),
            "client_name": job_order.get("client_name"),
            "job_title": job_order.get("job_title"),
            "job_category": job_order.get("job_category"),
            "placement_type": placement_type,
            "recruiter_id": recruiter.get("recruiter_id"),
            "recruiter_name": recruiter.get("name"),
            "work_city": job_order.get("work_city", agency.get("city")),
            "work_location": job_order.get("work_location"),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=365)).isoformat() if placement_type in ("Temporary", "Contract", "Project-based") else None,
            "contract_duration_months": random.choice([3, 6, 12]) if placement_type in ("Temporary", "Contract", "Project-based") else None,
            "annual_salary": salary,
            "monthly_salary": round(salary / 12.0, 2),
            "hourly_rate": round(salary / 2080.0, 2) if placement_type in ("Temporary", "Contract", "Part-time") else None,
            "currency": "SAR",
            "placement_fee": fee,
            "fee_percent": job_order.get("fee_percent") or round(random.uniform(10, 20), 1),
            "markup_percent": job_order.get("markup_percent"),
            "probation_period_days": random.choice([30, 60, 90]) if placement_type not in ("Temporary", "Contract") else None,
            "guarantee_period_days": random.choice([30, 60, 90]) if placement_type not in ("Temporary", "Contract") else None,
            "guarantee_active": True,
            "offer_accepted": random.choice([True, True, True, False]),
            "offer_accepted_date": (start - timedelta(days=random.randint(5, 30))).isoformat(),
            "contract_signed": random.choice([True, True, True, False]),
            "contract_signed_date": (start - timedelta(days=random.randint(1, 15))).isoformat() if random.choice([True, False]) else None,
            "visa_transfer_completed": random.choice([True, True, False]),
            "medical_check_passed": random.choice([True, True, True, False]),
            "onboarding_completed": random.choice([True, False]) if start <= date.today() else False,
            "first_day_attended": random.choice([True, False]) if start < date.today() else None,
            "billing_starts_date": start.isoformat(),
            "invoice_frequency": random.choice(["One-time", "Monthly", "Biweekly", "Weekly"]) if placement_type in ("Temporary", "Contract", "Part-time") else "One-time",
            "timesheet_required": placement_type in ("Temporary", "Contract", "Part-time", "Temporary-to-Permanent"),
            "client_rating": random.choice([None, None, 4, 5, 5]),
            "candidate_rating": random.choice([None, None, 4, 5, 5]),
            "replacement_required": random.choice([False, False, False, True]),
            "replacement_reason": random.choice([None, None, None, "Candidate resigned", "Client terminated", "Failed probation", "No-show"]),
            "status": status or random.choice(self.PLACEMENT_STATUSES),
            "notes": random.choice(["", "Started on time", "Client very happy", "Candidate relocating", "Visa transfer in progress", "Contract extension likely", "First placement of month"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(0, 180))),
        }

    @keyword("Generate Staffing Timesheet")
    def generate_staffing_timesheet(self, placement=None, candidate=None, week_offset=None, status=None):
        """Generates a staffing timesheet with regular/overtime hours, rates, approval, payroll and status.

        Arguments:
        - ``placement`` (default ``None``): Optional body placement override.
        - ``candidate`` (default ``None``): Optional candidate value; the default or a generated value is used when omitted.
        - ``week_offset`` (default ``None``): Optional week offset value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``timesheet_id``, ``timesheet_number``, ``placement_id``, ``placement_number``, ``agency_name``, ``client_name``, ``job_title``, ``candidate_id``, ``candidate_name``, ``work_city``, ``week_start_date``, ``week_end_date``, ``daily_hours``, ``daily_hours_list``, ``total_hours``, ``regular_hours``, ``overtime_hours``, ``public_holiday_hours``, ``hourly_rate``, ``overtime_rate``, ``base_pay``, ``overtime_pay``, ``allowances``, ``deductions``, ``gross_pay``, ``net_pay``, ``bill_rate``, ``bill_total``, ``margin_amount``, ``currency``, ``approved_by_client``, ``client_approver_name``, ``client_approved_date``, ``approved_by_candidate``, ``submitted_by``, ``submitted_at``, ``payroll_processed``, ``payroll_date``, ``invoice_generated``, ``invoice_id``, ``payment_status``, ``dispute_reason``, ``notes``, ``status``.

        Example:
        | ${result}= | Generate Staffing Timesheet |
        """
        placement = placement or self.generate_staffing_placement()
        candidate = candidate or {"candidate_id": placement.get("candidate_id"), "name": placement.get("candidate_name")}
        week_start = date.today() - timedelta(days=date.today().weekday()) + timedelta(days=7 * (int(week_offset) if week_offset is not None else random.choice([-2, -1, 0, 0, 1])))
        daily_hours = [round(random.choice([0, 0, 6, 7, 8, 8, 8, 9, 10, 12]), 1) for _ in range(7)]
        regular = round(min(40.0, sum(daily_hours)), 1)
        overtime = round(max(0.0, sum(daily_hours) - 40.0), 1)
        hourly = float(placement.get("hourly_rate", round(float(placement.get("monthly_salary", 8000)) / 2080.0, 2)) or 50)
        overtime_rate = round(hourly * 1.5, 2)
        base_pay = round(regular * hourly, 2)
        overtime_pay = round(overtime * overtime_rate, 2)
        allowances = round(random.uniform(0, 500), 2) if random.choice([False, False, True]) else 0.0
        deductions = round(random.uniform(0, 300), 2) if random.choice([False, False, True]) else 0.0
        gross = round(base_pay + overtime_pay + allowances, 2)
        net = round(gross - deductions, 2)
        bill_rate = round(hourly * (1 + float(placement.get("markup_percent", 30) or 30) / 100.0), 2)
        bill_total = round((regular + overtime * 1.5) * bill_rate, 2)
        return {
            "timesheet_id": f"stts_{secrets.token_hex(5)}",
            "timesheet_number": f"TS-{week_start.strftime('%y%m%d')}-{random.randint(1000, 9999)}",
            "placement_id": placement.get("placement_id"),
            "placement_number": placement.get("placement_number"),
            "agency_name": placement.get("agency_name"),
            "client_name": placement.get("client_name"),
            "job_title": placement.get("job_title"),
            "candidate_id": candidate.get("candidate_id"),
            "candidate_name": candidate.get("name"),
            "work_city": placement.get("work_city"),
            "week_start_date": week_start.isoformat(),
            "week_end_date": (week_start + timedelta(days=6)).isoformat(),
            "daily_hours": {f"day_{i + 1}": h for i, h in enumerate(daily_hours)},
            "daily_hours_list": daily_hours,
            "total_hours": round(sum(daily_hours), 1),
            "regular_hours": regular,
            "overtime_hours": overtime,
            "public_holiday_hours": 0.0,
            "hourly_rate": hourly,
            "overtime_rate": overtime_rate,
            "base_pay": base_pay,
            "overtime_pay": overtime_pay,
            "allowances": allowances,
            "deductions": deductions,
            "gross_pay": gross,
            "net_pay": net,
            "bill_rate": bill_rate,
            "bill_total": bill_total,
            "margin_amount": round(bill_total - gross, 2),
            "currency": "SAR",
            "approved_by_client": random.choice([True, True, True, False]),
            "client_approver_name": self._person(),
            "client_approved_date": (week_start + timedelta(days=8)).isoformat() if random.choice([False, True]) else None,
            "approved_by_candidate": random.choice([True, True, False]),
            "submitted_by": self._person(),
            "submitted_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
            "payroll_processed": random.choice([False, True]),
            "payroll_date": (week_start + timedelta(days=12)).isoformat() if random.choice([False, True]) else None,
            "invoice_generated": random.choice([False, True]),
            "invoice_id": f"sinv_{secrets.token_hex(3)}" if random.choice([False, True]) else None,
            "payment_status": random.choice(["pending", "paid", "paid", "disputed"]),
            "dispute_reason": random.choice([None, None, "Hours not matching client record", "Missing overtime approval", "Candidate arrived late"]),
            "notes": random.choice(["", "Approved on time", "Overtime pre-approved", "Candidate worked weekend", "Client query resolved", "Payroll submitted"]),
            "status": status or random.choice(["draft", "submitted", "submitted", "pending_approval", "approved", "approved", "processed", "disputed", "rejected"]),
        }

    @keyword("Generate Staffing Contract")
    def generate_staffing_contract(self, agency=None, client_name=None, placement=None, placement_type=None, status=None):
        """Generates a staffing contract with terms, fees, duration, signatures, compliance and status.

        Arguments:
        - ``agency`` (default ``None``): Optional agency value; the default or a generated value is used when omitted.
        - ``client_name`` (default ``None``): Optional client name override; a realistic value is chosen when omitted.
        - ``placement`` (default ``None``): Optional body placement override.
        - ``placement_type`` (default ``None``): Optional placement type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``contract_id``, ``contract_number``, ``agency_id``, ``agency_name``, ``city``, ``client_name``, ``client_contact``, ``client_email``, ``placement_id``, ``placement_number``, ``job_title``, ``placement_type``, ``contract_start_date``, ``contract_end_date``, ``duration_months``, ``auto_renewal``, ``renewal_notice_days``, ``probation_period_days``, ``fee_percent``, ``markup_percent``, ``flat_fee_amount``, ``minimum_guarantee_months``, ``payment_terms_days``, ``invoice_frequency``, ``exclusivity``, ``replacement_guarantee_days``, ``replacement_terms``, ``confidentiality_clause``, ``non_solicitation_clause``, ``liability_clause``, ``compliance_clause``, ``data_protection_clause``, ``currency``, ``governing_law``, ``jurisdiction``, ``agency_signed``, ``agency_signatory``, ``agency_signed_date``, ``client_signed``, ``client_signatory``, ``client_signed_date``, ``contract_file_url``, ``amendment_count``, ``last_amendment_date``, ``expiry_notice_sent``, ``signed_fully``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Staffing Contract |
        """
        agency = agency or self.generate_staffing_agency()
        placement = placement or self.generate_staffing_placement(agency=agency)
        client_name = client_name or placement.get("client_name", random.choice(self.CLIENT_COMPANIES))
        placement_type = placement_type or placement.get("placement_type", random.choice(self.PLACEMENT_TYPES))
        if placement_type not in self.PLACEMENT_TYPES:
            placement_type = "Permanent"
        start = date.today() - timedelta(days=random.randint(0, 120))
        duration = random.choice([3, 6, 12, 24]) if placement_type in ("Temporary", "Contract", "Temporary-to-Permanent", "Contract-to-Hire", "Project-based") else None
        return {
            "contract_id": f"scon_{secrets.token_hex(5)}",
            "contract_number": f"CTR-{start.strftime('%y%m')}-{random.randint(1000, 9999)}",
            "agency_id": agency.get("agency_id"),
            "agency_name": agency.get("name"),
            "city": agency.get("city"),
            "client_name": client_name,
            "client_contact": self._person(),
            "client_email": f"contracts_{secrets.token_hex(3)}@client.example.sa",
            "placement_id": placement.get("placement_id"),
            "placement_number": placement.get("placement_number"),
            "job_title": placement.get("job_title"),
            "placement_type": placement_type,
            "contract_start_date": start.isoformat(),
            "contract_end_date": (start + timedelta(days=30 * duration)).isoformat() if duration else None,
            "duration_months": duration,
            "auto_renewal": random.choice([False, True]) if duration else False,
            "renewal_notice_days": random.choice([14, 30, 45]) if duration else None,
            "probation_period_days": random.choice([30, 60, 90]) if placement_type not in ("Temporary", "Contract") else None,
            "fee_percent": round(random.uniform(10, 22), 1) if placement_type not in ("Temporary", "Contract", "Temporary-to-Permanent", "Part-time") else None,
            "markup_percent": round(random.uniform(20, 50), 1) if placement_type in ("Temporary", "Contract", "Temporary-to-Permanent") else None,
            "flat_fee_amount": round(random.uniform(5000, 30000), 2) if random.choice([False, False, True]) else 0.0,
            "minimum_guarantee_months": random.choice([0, 1, 3]) if placement_type not in ("Temporary", "Contract") else 0,
            "payment_terms_days": random.choice([0, 15, 30, 45, 60]),
            "invoice_frequency": random.choice(["One-time", "Monthly", "Biweekly", "Weekly"]),
            "exclusivity": random.choice(["Exclusive", "Non-exclusive"]),
            "replacement_guarantee_days": random.choice([0, 30, 60, 90]) if placement_type not in ("Temporary", "Contract") else 0,
            "replacement_terms": random.choice(["Free replacement within guarantee period", "One free replacement", "No replacement", "50% discount on replacement"]),
            "confidentiality_clause": True,
            "non_solicitation_clause": random.choice([True, True, False]),
            "liability_clause": random.choice([True, True, False]),
            "compliance_clause": True,
            "data_protection_clause": True,
            "currency": "SAR",
            "governing_law": "Laws of the Kingdom of Saudi Arabia",
            "jurisdiction": "Riyadh",
            "agency_signed": random.choice([True, True, True, False]),
            "agency_signatory": self._person(),
            "agency_signed_date": start.isoformat() if random.choice([False, True]) else None,
            "client_signed": random.choice([True, True, True, False]),
            "client_signatory": self._person(),
            "client_signed_date": start.isoformat() if random.choice([False, True]) else None,
            "contract_file_url": f"https://docs.staffing.example.sa/contracts/{secrets.token_hex(4)}.pdf",
            "amendment_count": random.randint(0, 3),
            "last_amendment_date": (start + timedelta(days=random.randint(1, 90))).isoformat() if random.choice([False, True]) else None,
            "expiry_notice_sent": False,
            "signed_fully": random.choice([True, True, False]),
            "status": status or random.choice(self.CONTRACT_STATUSES),
            "notes": random.choice(["", "Standard agreement", "Client requested exclusivity", "Auto-renewal enabled", "SLA attached", "Awaiting client signature", "Amendment signed"]),
        }

    @keyword("Generate Staffing Invoice")
    def generate_staffing_invoice(self, agency=None, placement=None, client_name=None, discount_percent=None, status=None):
        """Generates a staffing invoice with placement fee or timesheet lines, taxes, payment and status.

        Arguments:
        - ``agency`` (default ``None``): Optional agency value; the default or a generated value is used when omitted.
        - ``placement`` (default ``None``): Optional body placement override.
        - ``client_name`` (default ``None``): Optional client name override; a realistic value is chosen when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``agency_id``, ``agency_name``, ``city``, ``client_name``, ``client_contact``, ``billing_email``, ``billing_address``, ``placement_id``, ``placement_number``, ``job_title``, ``candidate_name``, ``placement_type``, ``invoice_date``, ``due_date``, ``billing_period_start``, ``billing_period_end``, ``lines``, ``lines_count``, ``subtotal``, ``discount_percent``, ``discount``, ``vat``, ``total``, ``amount_paid``, ``balance_due``, ``currency``, ``payment_method``, ``payment_status``, ``purchase_order_number``, ``tax_invoice``, ``vat_number``, ``contract_number``, ``prepared_by``, ``days_overdue``, ``late_fee``, ``credit_note_issued``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Staffing Invoice |
        """
        agency = agency or self.generate_staffing_agency()
        placement = placement or self.generate_staffing_placement(agency=agency)
        client_name = client_name or placement.get("client_name", random.choice(self.CLIENT_COMPANIES))
        placement_type = placement.get("placement_type", "Permanent")
        lines = []
        if placement_type in ("Temporary", "Contract", "Temporary-to-Permanent", "Part-time", "Project-based"):
            for week in range(1, random.randint(2, 3)):
                hours = random.choice([30, 35, 40, 44, 48])
                rate = round(float(placement.get("markup_percent", 30) or 30) / 100.0 * float(placement.get("hourly_rate", 50) or 50) + float(placement.get("hourly_rate", 50) or 50), 2)
                lines.append({"description": f"Contract staffing hours - week {week}", "quantity": hours, "unit_price": rate, "line_total": round(hours * rate, 2)})
        else:
            fee = float(placement.get("placement_fee", 15000) or 15000)
            lines.append({"description": f"Permanent placement fee - {placement.get('job_title')} ({placement.get('candidate_name')})", "quantity": 1, "unit_price": fee, "line_total": round(fee, 2)})
        subtotal = round(sum(l["line_total"] for l in lines), 2)
        discount_pct = float(discount_percent) if discount_percent is not None else random.choice([0.0, 0.0, 5.0, 10.0])
        discount = round(subtotal * discount_pct / 100.0, 2)
        vat = round((subtotal - discount) * 0.15, 2)
        total = round(subtotal - discount + vat, 2)
        paid = round(total if random.choice([True, True, False]) else 0.0, 2)
        today = date.today()
        return {
            "invoice_id": f"sinv_{secrets.token_hex(5)}",
            "invoice_number": f"STI-{today.year}-{random.randint(100000, 999999)}",
            "agency_id": agency.get("agency_id"),
            "agency_name": agency.get("name"),
            "city": agency.get("city"),
            "client_name": client_name,
            "client_contact": self._person(),
            "billing_email": f"ap_{secrets.token_hex(3)}@client.example.sa",
            "billing_address": f"{random.choice(['King Fahd Road', 'Olaya Street', 'Tahlia Street'])}, {agency.get('city')}",
            "placement_id": placement.get("placement_id"),
            "placement_number": placement.get("placement_number"),
            "job_title": placement.get("job_title"),
            "candidate_name": placement.get("candidate_name"),
            "placement_type": placement_type,
            "invoice_date": today.isoformat(),
            "due_date": (today + timedelta(days=random.choice([0, 15, 30, 45, 60]))).isoformat(),
            "billing_period_start": (today - timedelta(days=random.randint(14, 30))).isoformat(),
            "billing_period_end": today.isoformat(),
            "lines": lines,
            "lines_count": len(lines),
            "subtotal": subtotal,
            "discount_percent": discount_pct,
            "discount": discount,
            "vat": vat,
            "total": total,
            "amount_paid": paid,
            "balance_due": round(max(0.0, total - paid), 2),
            "currency": "SAR",
            "payment_method": random.choice(["Bank Transfer", "Cheque", "Credit Card", "Online Payment", "Wire Transfer"]),
            "payment_status": "paid" if paid >= total else random.choice(["unpaid", "pending", "partial", "overdue"]),
            "purchase_order_number": f"PO-{random.randint(100000, 999999)}",
            "tax_invoice": random.choice([True, True, False]),
            "vat_number": f"3{random.randint(100000000000, 999999999999)}03",
            "contract_number": f"CTR-{random.randint(1000, 9999)}",
            "prepared_by": self._person(),
            "days_overdue": random.randint(1, 90) if random.choice([False, False, True]) else 0,
            "late_fee": round(random.uniform(0, 300), 2) if random.choice([False, False, True]) else 0.0,
            "credit_note_issued": random.choice([False, False, False, True]),
            "status": status or random.choice(self.INVOICE_STATUSES),
            "notes": random.choice(["", "Thank you for your business", "Payment due within 30 days", "PO referenced", "Contract staffing invoice", "Placement fee invoice", "Replacement guarantee active"]),
        }
