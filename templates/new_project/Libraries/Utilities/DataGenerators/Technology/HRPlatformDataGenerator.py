import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class HRPlatformDataGenerator:
    """Robot Framework library for HR-platform test data: platforms, consultants, employees, job openings, candidates, recruitments, subscriptions, training courses, payroll runs and invoices.

    Generators are dynamic, derive placement fees from salaries, subscription discounts, course margins, payroll totals from linked employees and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate HR Platform | city=Riyadh |
    | ${employee}= | Generate HR Employee | salary=15000 |
    | ${payroll}= | Generate HR Payroll Run |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Recruitment","Onboarding","Payroll","Attendance","Performance","Time Off","Benefits","Training","Employee Records","Analytics","Expenses","Compliance"]
    PLANS={"Starter":299.0,"Growth":799.0,"Professional":1499.0,"Enterprise":3499.0,"Payroll Add-on":599.0,"Recruitment Add-on":899.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["HR Nova","Al Noor People","PeopleHub","TalentBridge","WorkSphere","Crescent HR","Falcon People","BrightHR"]
    DEPARTMENTS=["Engineering","Product","Design","Sales","Marketing","Finance","Human Resources","Operations","Customer Success","Legal"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(HRPlatformDataGenerator.NAMES)} {random.choice(HRPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get HR Platform Modules")
    def get_hr_platform_modules(self):
        """Returns supported HR platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get HR Platform Modules |
        """
        return list(self.MODULES)
    @keyword("Get HR Plans")
    def get_hr_plans(self):
        """Returns supported HR platform subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get HR Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate HR Platform")
    def generate_hr_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates an HR platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``payroll_compliance``, ``gosi_integration``, ``mobile_app``, ``self_service``, ``onboarding_workflows``, ``performance_reviews``, ``time_tracking``, ``leave_management``, ``recruitment_ats``, ``api_access``, ``payroll_processing``, ``training_modules``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HR Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"hrp_{secrets.token_hex(4)}","platform_code":f"HR-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Digital City'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@hrplatform.example.sa","website":f"https://www.hrplatform_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,400),"customers_count":random.randint(10,3000),"modules":random.sample(self.MODULES,k=random.randint(5,10)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"payroll_compliance":random.choice([True,True,True]),"gosi_integration":random.choice([True,True,False]),"mobile_app":random.choice([True,True,False]),"self_service":random.choice([True,True,False]),"onboarding_workflows":random.choice([True,True,False]),"performance_reviews":random.choice([True,True,False]),"time_tracking":random.choice([True,True,False]),"leave_management":random.choice([True,True,False]),"recruitment_ats":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"payroll_processing":random.choice([True,True,False]),"training_modules":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2500),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","Payroll compliant","Recruitment ATS","Self-service portal","Arabic support"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HR Consultant")
    def generate_hr_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an HR consultant with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``clients_served``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HR Consultant |
        """
        platform=platform or self.generate_hr_platform(); name=name or self._person()
        record={"consultant_id":f"hrco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Recruitment","Payroll","Onboarding","Performance Management","Labor Law","Compensation","Training","Employee Relations","HR Analytics"]),"certifications":random.sample(["CIPD","SHRM-CP","SHRM-SCP","HR Diploma","Labor Law Certification","Payroll Certification","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"clients_served":random.randint(5,300),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(150,650),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_project","on_leave","training","inactive"]),"notes":random.choice(["","CIPD certified","Labor law expert","Bilingual","Payroll specialist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HR Employee")
    def generate_hr_employee(self,platform=None,name=None,department=None,salary=None,status=None,overrides=None):
        """Generates an HR employee with department, salary, allowances, hire date and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``salary`` (default ``None``): Optional salary value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``employee_id``, ``employee_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``department``, ``job_title``, ``employment_type``, ``hire_date``, ``salary``, ``housing_allowance``, ``transport_allowance``, ``total_allowances``, ``total_package``, ``bank_iban``, ``gosi_registered``, ``iqama_number``, ``nationality``, ``manager_name``, ``leave_balance_days``, ``performance_score``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HR Employee |
        """
        platform=platform or self.generate_hr_platform(); name=name or self._person(); dept=department or random.choice(self.DEPARTMENTS); sal=float(salary) if salary is not None else round(random.uniform(6000,45000),2); housing=round(sal*0.25,2); transport=round(sal*0.1,2)
        record={"employee_id":f"hre_{secrets.token_hex(4)}","employee_code":f"EMP-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@employee.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","department":dept,"job_title":random.choice(["Specialist","Senior Specialist","Manager","Senior Manager","Director","Coordinator","Analyst","Engineer"]),"employment_type":random.choice(["Full-time","Full-time","Part-time","Contract","Intern"]),"hire_date":(self._now().date()-timedelta(days=random.randint(30,2500))).isoformat(),"salary":sal,"housing_allowance":housing,"transport_allowance":transport,"total_allowances":round(housing+transport,2),"total_package":round(sal+housing+transport,2),"bank_iban":f"SA{random.randint(1000000000,9999999999)}","gosi_registered":True,"iqama_number":f"{random.randint(1000000000,9999999999)}","nationality":random.choice(["Saudi","Saudi","Saudi","Egyptian","Jordanian","Indian","Filipino","Sudanese"]),"manager_name":self._person(),"leave_balance_days":random.randint(0,30),"performance_score":round(random.uniform(60,100),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","active","probation","on_leave","terminated"]),"notes":random.choice(["","High performer","Remote eligible","Onboarding pending","Payroll active"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HR Job Opening")
    def generate_hr_job_opening(self,platform=None,title=None,department=None,openings=None,salary_min=None,salary_max=None,status=None,overrides=None):
        """Generates a job opening with department, openings count, salary range, requirements and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``openings`` (default ``None``): Optional openings value; the default or a generated value is used when omitted.
        - ``salary_min`` (default ``None``): Optional salary min value; the default or a generated value is used when omitted.
        - ``salary_max`` (default ``None``): Optional salary max value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``platform_id``, ``platform_name``, ``title``, ``department``, ``openings``, ``employment_type``, ``experience_level``, ``salary_min``, ``salary_max``, ``salary_midpoint``, ``location``, ``remote_allowed``, ``requirements``, ``benefits``, ``hiring_manager``, ``posted_date``, ``closing_date``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HR Job Opening |
        """
        platform=platform or self.generate_hr_platform(); dept=department or random.choice(self.DEPARTMENTS); title=title or random.choice(["Software Engineer","Product Manager","Accountant","Sales Representative","HR Specialist","Designer","Data Analyst","Operations Coordinator"]); count=int(openings) if openings is not None else random.randint(1,10); smin=float(salary_min) if salary_min is not None else round(random.uniform(6000,20000),2); smax=float(salary_max) if salary_max is not None else round(smin*random.uniform(1.3,1.8),2)
        record={"job_id":f"hrjob_{secrets.token_hex(4)}","job_code":f"JOB-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"title":title,"department":dept,"openings":count,"employment_type":random.choice(["Full-time","Full-time","Part-time","Contract","Internship"]),"experience_level":random.choice(["Entry","Mid-Level","Senior","Lead","Executive"]),"salary_min":smin,"salary_max":smax,"salary_midpoint":round((smin+smax)/2.0,2),"location":random.choice(self.CITIES),"remote_allowed":random.choice([True,True,False]),"requirements":random.sample(["Bachelor's degree","3+ years experience","English proficiency","Arabic proficiency","Team leadership","Analytical skills","Communication skills","Relevant certification"],k=random.randint(3,6)),"benefits":random.sample(["Health insurance","Annual leave","Performance bonus","Training budget","Flexible hours","Remote work"],k=random.randint(2,5)),"hiring_manager":self._person(),"posted_date":self._date_from_days(0).isoformat(),"closing_date":self._date_from_days(random.randint(14,90)).isoformat(),"platform":platform,"currency":"SAR","status":status or random.choice(["draft","open","open","open","on_hold","filled","closed"]),"notes":random.choice(["","Urgent hire","Internal referral available","Remote friendly","New role"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HR Candidate")
    def generate_hr_candidate(self,platform=None,job=None,name=None,experience_years=None,expected_salary=None,status=None,overrides=None):
        """Generates a candidate with experience, expected salary, skills, stage and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``expected_salary`` (default ``None``): Expected salary used for comparison.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``candidate_id``, ``candidate_code``, ``platform_id``, ``job_id``, ``job_title``, ``department``, ``name``, ``email``, ``phone``, ``experience_years``, ``current_company``, ``current_title``, ``expected_salary``, ``notice_period_days``, ``skills``, ``languages``, ``education``, ``remote_preferred``, ``source``, ``interview_score``, ``platform``, ``job``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HR Candidate |
        """
        platform=platform or self.generate_hr_platform(); job=job or self.generate_hr_job_opening(platform=platform); name=name or self._person(); exp=int(experience_years) if experience_years is not None else random.randint(0,20); sal=float(expected_salary) if expected_salary is not None else round(float(job.get("salary_midpoint",12000.0))*random.uniform(0.8,1.15),2)
        record={"candidate_id":f"hrcan_{secrets.token_hex(4)}","candidate_code":f"CAND-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"job_id":job.get("job_id"),"job_title":job.get("title"),"department":job.get("department"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@candidate.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","experience_years":exp,"current_company":random.choice(["Al Noor Group","Saudi Tech","Gulf Industries","Crescent Bank","Falcon Logistics","Oasis Retail"]),"current_title":random.choice(["Specialist","Senior Specialist","Manager","Analyst","Engineer","Coordinator"]),"expected_salary":sal,"notice_period_days":random.choice([0,15,30,45,60,90]),"skills":random.sample(["Communication","Leadership","Excel","SQL","Python","Recruitment","Payroll","Project Management","Negotiation","Jira","Sales","Design"],k=random.randint(3,7)),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"education":random.choice(["Bachelor's","Master's","Diploma","High School","PhD"]),"remote_preferred":random.choice([True,True,False]),"source":random.choice(["LinkedIn","Referral","Job Board","Website","Agency","Walk-in"]),"interview_score":round(random.uniform(50,100),1),"platform":platform,"job":job,"currency":"SAR","status":status or random.choice(["new","screening","interview","finalist","offer","hired","rejected","withdrawn"]),"notes":random.choice(["","Strong technical fit","Salary negotiation pending","Available immediately","Referral candidate"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HR Recruitment")
    def generate_hr_recruitment(self,platform=None,job=None,candidate=None,offer_salary=None,placement_fee_percent=None,start_date=None,status=None,overrides=None):
        """Generates a recruitment record with salary, placement fee, VAT, total and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``candidate`` (default ``None``): Optional candidate value; the default or a generated value is used when omitted.
        - ``offer_salary`` (default ``None``): Optional offer salary value; the default or a generated value is used when omitted.
        - ``placement_fee_percent`` (default ``None``): Optional placement fee percent value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``recruitment_id``, ``recruitment_number``, ``platform_id``, ``platform_name``, ``job_id``, ``job_title``, ``candidate_id``, ``candidate_name``, ``date``, ``offer_salary``, ``placement_fee_percent``, ``placement_fee``, ``guarantee_days``, ``contract_type``, ``start_date``, ``invoiced``, ``replacement_required``, ``consultant_name``, ``vat_percent``, ``vat_amount``, ``total``, ``platform``, ``job``, ``candidate``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HR Recruitment |
        """
        platform=platform or self.generate_hr_platform(); job=job or self.generate_hr_job_opening(platform=platform); candidate=candidate or self.generate_hr_candidate(platform=platform,job=job); sal=float(offer_salary) if offer_salary is not None else float(candidate.get("expected_salary",12000.0)); pct=float(placement_fee_percent) if placement_fee_percent is not None else random.choice([10,12.5,15,17.5,20]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); fee=round(sal*pct/100.0,2); vat=round(fee*0.15,2)
        record={"recruitment_id":f"hrrec_{secrets.token_hex(4)}","recruitment_number":f"REC-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"job_id":job.get("job_id"),"job_title":job.get("title"),"candidate_id":candidate.get("candidate_id"),"candidate_name":candidate.get("name"),"date":day.isoformat(),"offer_salary":sal,"placement_fee_percent":pct,"placement_fee":fee,"guarantee_days":random.choice([30,60,90]),"contract_type":random.choice(["Permanent","Contract","Executive Search"]),"start_date":(day+timedelta(days=int(candidate.get("notice_period_days",30) or 30))).isoformat(),"invoiced":random.choice([True,True,False]),"replacement_required":random.choice([False,False,True]),"consultant_name":self._person(),"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"platform":platform,"job":job,"candidate":candidate,"currency":"SAR","status":status or random.choice(["offer_sent","offer_accepted","hired","hired","completed","rejected","withdrawn"]),"notes":random.choice(["","Offer accepted","Guarantee active","Invoice raised","Start date confirmed"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HR Subscription")
    def generate_hr_subscription(self,platform=None,customer_name=None,plan=None,months=None,start_date=None,status=None,overrides=None):
        """Generates an HR platform subscription with plan, seats, discount, VAT, total and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``seats``, ``price_per_month``, ``billing_cycle``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``onboarding_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HR Subscription |
        """
        platform=platform or self.generate_hr_platform(); customer_name=customer_name or random.choice(["Al Noor Group","Saudi Tech","Gulf Industries","Crescent Bank","Falcon Logistics","Oasis Retail","Cedar Consulting"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); seats=random.choice([10,25,50,100,250]); price=float(self.PLANS[plan]); sub=round(price*(seats if plan in ("Enterprise","Recruitment Add-on","Payroll Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"hrsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"seats":seats,"price_per_month":price,"billing_cycle":random.choice(["Monthly","Quarterly","Annual"]),"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)), random.randint(4,8))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","Priority support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HR Training Course")
    def generate_hr_training_course(self,platform=None,name=None,hours=None,price=None,status=None,overrides=None):
        """Generates an HR training course with hours, price, cost, margin, seats and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``course_id``, ``course_code``, ``platform_id``, ``platform_name``, ``name``, ``category``, ``delivery_mode``, ``duration_hours``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``language``, ``certificate_included``, ``max_seats``, ``instructor_name``, ``rating``, ``reviews_count``, ``enrollments_count``, ``next_session_date``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HR Training Course |
        """
        platform=platform or self.generate_hr_platform(); name=name or random.choice(["HR Analytics","Payroll Compliance","Recruitment Interviewing","Performance Management","Labor Law Essentials","Leadership Skills","Onboarding Best Practices","Employee Relations"]); dur=float(hours) if hours is not None else random.choice([2,4,6,8,12,16,24]); course_price=float(price) if price is not None else round(dur*random.uniform(80,220),2); cost=round(course_price*random.uniform(0.35,0.6),2)
        record={"course_id":f"hrtr_{secrets.token_hex(4)}","course_code":f"TRN-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"category":random.choice(["Compliance","Leadership","Recruitment","Payroll","Performance","Onboarding","Employee Relations"]),"delivery_mode":random.choice(["Live Online","In-person","Self-paced","Blended"]),"duration_hours":dur,"price":course_price,"cost_price":cost,"margin_amount":round(course_price-cost,2),"margin_percent":round((course_price-cost)/course_price*100.0,1) if course_price else 0.0,"language":random.choice(["Arabic","English","Bilingual"]),"certificate_included":random.choice([True,True,False]),"max_seats":random.choice([15,20,30,50]),"instructor_name":self._person(),"rating":round(random.uniform(4.0,5.0),1),"reviews_count":random.randint(0,800),"enrollments_count":random.randint(0,3000),"next_session_date":self._date_from_days(random.randint(3,90)).isoformat(),"platform":platform,"currency":"SAR","status":random.choice(["published","published","draft","archived"]),"notes":random.choice(["","Compliance course","Leadership track","Certificate included","New content"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HR Payroll Run")
    def generate_hr_payroll_run(self,platform=None,employees=None,month=None,status=None,overrides=None):
        """Generates a payroll run with gross, deductions, net, contributions, admin fee, VAT and total cost.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``employees`` (default ``None``): Optional employees value; the default or a generated value is used when omitted.
        - ``month`` (default ``None``): Optional month value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``payroll_id``, ``payroll_code``, ``platform_id``, ``platform_name``, ``month``, ``employees_count``, ``employee_ids``, ``gross_payroll``, ``deductions``, ``net_payroll``, ``employer_contributions``, ``total_cost``, ``admin_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``payment_date``, ``bank_file_generated``, ``gosi_file_generated``, ``payslips_sent``, ``approved_by``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HR Payroll Run |
        """
        platform=platform or self.generate_hr_platform(); emps=list(employees or [self.generate_hr_employee(platform=platform) for _ in range(random.randint(3,12))]); period=month or self._now().strftime("%Y-%m"); gross=round(sum(float(e.get("salary",0.0)) or 0.0 for e in emps),2); deductions=round(gross*random.uniform(0.08,0.12),2); net=round(gross-deductions,2); employer=round(gross*0.12,2); total_cost=round(gross+employer,2); admin_fee=round(gross*0.01,2); vat=round(admin_fee*0.15,2)
        record={"payroll_id":f"hrpay_{secrets.token_hex(4)}","payroll_code":f"PAY-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"month":period,"employees_count":len(emps),"employee_ids":[e.get("employee_id") for e in emps],"gross_payroll":gross,"deductions":deductions,"net_payroll":net,"employer_contributions":employer,"total_cost":total_cost,"admin_fee":admin_fee,"vat_percent":15.0,"vat_amount":vat,"total":round(admin_fee+vat,2),"payment_date":self._date_from_days(random.randint(0,30)).isoformat(),"bank_file_generated":random.choice([True,True,False]),"gosi_file_generated":random.choice([True,True,False]),"payslips_sent":random.choice([True,True,False]),"approved_by":self._person(),"platform":platform,"currency":"SAR","status":status or random.choice(["draft","processing","approved","paid","paid","cancelled"]),"notes":random.choice(["","Bank file ready","GOSI submitted","Payslips sent","Approved by finance"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HR Platform Invoice")
    def generate_hr_platform_invoice(self,platform=None,subscription=None,training_courses=None,recruitment=None,payroll_run=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled HR platform invoice from subscriptions, courses, recruitment and payroll runs.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``training_courses`` (default ``None``): Optional training courses value; the default or a generated value is used when omitted.
        - ``recruitment`` (default ``None``): Optional recruitment value; the default or a generated value is used when omitted.
        - ``payroll_run`` (default ``None``): Optional payroll run value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HR Platform Invoice |
        """
        platform=platform or self.generate_hr_platform(); courses=list(training_courses or []); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('seats',0)} seats, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if recruitment: items.append({"description":f"Recruitment: {recruitment.get('job_title','')} ({recruitment.get('candidate_name','')})","quantity":1,"unit_price":float(recruitment.get("placement_fee",0.0))})
        if payroll_run: items.append({"description":f"Payroll processing {payroll_run.get('month','')}","quantity":1,"unit_price":float(payroll_run.get("admin_fee",0.0))})
        for course in courses: items.append({"description":f"Training: {course.get('name','')} ({course.get('duration_hours',0)} h)","quantity":1,"unit_price":float(course.get("price",0.0))})
        if not items: items.append({"description":"HR platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"hri_{secrets.token_hex(4)}","invoice_number":f"INV-HR-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Training included","Payroll included"])}
        return self._merge_overrides(record,overrides)
