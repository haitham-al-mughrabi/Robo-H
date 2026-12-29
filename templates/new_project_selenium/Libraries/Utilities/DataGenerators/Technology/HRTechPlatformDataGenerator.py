import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class HRTechPlatformDataGenerator:
    """Robot Framework library for HR-tech test data: platforms, consultants, customers, job requisitions, candidates, applications, payroll runs, subscriptions, compliance audits and invoices.

    Generators are dynamic, derive hiring budgets, posting fees, match scores, payroll deductions, net pay, employer costs, subscription discounts, audit grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate HRTech Platform | city=Riyadh |
    | ${requisition}= | Generate HRTech Job Requisition | openings=3 | posting_fee=750 |
    | ${payroll}= | Generate HRTech Payroll Run | employees_count=50 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Recruitment","Applicant Tracking","Onboarding","Employee Records","Payroll","Time & Attendance","Performance Reviews","Benefits","Leave Management","Training","Compliance","Analytics"]
    PLANS={"Starter":399.0,"Growth":999.0,"Professional":2199.0,"Enterprise":4999.0,"Employee Add-on":499.0,"Payroll Add-on":799.0}
    FRAMEWORKS=["GDPR","SOC 2","ISO 27001","Labor Law","Equal Pay","Data Privacy"]
    DEPARTMENTS=["Engineering","Sales","Marketing","Operations","Finance","HR","Customer Support","Product","Legal","IT"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["HRNova","Al Noor HRTech","PeopleBridge","TalentIQ","Crescent HR","Falcon HR","Oasis People","BrightHR"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(HRTechPlatformDataGenerator.NAMES)} {random.choice(HRTechPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get HRTech Modules")
    def get_hrtech_modules(self):
        """Returns supported HR technology platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get HRTech Modules |
        """
        return list(self.MODULES)
    @keyword("Get HRTech Plans")
    def get_hrtech_plans(self):
        """Returns supported HR technology subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get HRTech Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate HRTech Platform")
    def generate_hrtech_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates an HR-tech platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``recruitment``, ``onboarding``, ``payroll``, ``attendance``, ``performance``, ``benefits``, ``leave_management``, ``training``, ``compliance``, ``analytics``, ``self_service``, ``api_access``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HRTech Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"hrp_{secrets.token_hex(4)}","platform_code":f"HR-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Financial District'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@hrtech.example.sa","website":f"https://www.hrtech_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,350),"customers_count":random.randint(10,1800),"modules":random.sample(self.MODULES,k=random.randint(6,11)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"recruitment":random.choice([True,True,True]),"onboarding":random.choice([True,True,False]),"payroll":random.choice([True,True,False]),"attendance":random.choice([True,True,False]),"performance":random.choice([True,True,False]),"benefits":random.choice([True,True,False]),"leave_management":random.choice([True,True,False]),"training":random.choice([True,True,False]),"compliance":random.choice([True,True,True]),"analytics":random.choice([True,True,False]),"self_service":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","Recruitment suite","Payroll module","Compliance tracking","Employee self-service"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HRTech Consultant")
    def generate_hrtech_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an HR-tech consultant with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``clients_served``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HRTech Consultant |
        """
        platform=platform or self.generate_hrtech_platform(); name=name or self._person()
        record={"consultant_id":f"hrco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Recruitment","Onboarding","Payroll","HR Compliance","Performance Management","Employee Engagement","HR Analytics","Benefits"]),"certifications":random.sample(["SHRM","CIPD","PMP","HR Analytics","Payroll Certification","Labor Law"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"clients_served":random.randint(5,300),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(150,650),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_project","on_leave","training","inactive"]),"notes":random.choice(["","Recruitment expert","Compliance focused","Bilingual","Payroll specialist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HRTech Customer")
    def generate_hrtech_customer(self,platform=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates an HR-tech customer with company details, employees, spend, modules and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``platform_id``, ``platform_name``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``customer_type``, ``industry``, ``city``, ``district``, ``address``, ``employees_count``, ``locations_count``, ``monthly_spend``, ``modules``, ``recruitment_enabled``, ``payroll_enabled``, ``compliance_enabled``, ``self_service_enabled``, ``compliance_frameworks``, ``onboarding_complete``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HRTech Customer |
        """
        platform=platform or self.generate_hrtech_platform(); name=name or random.choice(["Al Noor Group","Saudi Retail","Gulf Logistics","Crescent Tech","Falcon Energy","Oasis Healthcare","Cedar Group","Green Valley Group"])+" "+self._person(); employees=random.randint(20,5000)
        record={"customer_id":f"hrcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"contact_name":self._person(),"contact_email":f"hr_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(["Enterprise","SME","Agency","Startup","Government","Healthcare","Education","Retail"]),"industry":random.choice(["Retail","Banking","Technology","Healthcare","Logistics","Government","Education","Energy"]),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","employees_count":employees,"locations_count":random.randint(1,50),"monthly_spend":round(random.uniform(1500,90000),2),"modules":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)),random.randint(4,8))),"recruitment_enabled":random.choice([True,True,False]),"payroll_enabled":random.choice([True,True,False]),"compliance_enabled":random.choice([True,True,False]),"self_service_enabled":random.choice([True,True,False]),"compliance_frameworks":random.sample(self.FRAMEWORKS,k=random.randint(1,3)),"onboarding_complete":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Recruitment rollout","Payroll migration","Compliance audit","Self-service launch"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HRTech Job Requisition")
    def generate_hrtech_job_requisition(self,platform=None,customer=None,title=None,department=None,location=None,openings=None,salary_per_hire=None,posting_fee=None,status=None,overrides=None):
        """Generates a job requisition with openings, salary budget, posting fee and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``department`` (default ``None``): Optional department value; the default or a generated value is used when omitted.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``openings`` (default ``None``): Optional openings value; the default or a generated value is used when omitted.
        - ``salary_per_hire`` (default ``None``): Optional salary per hire value; the default or a generated value is used when omitted.
        - ``posting_fee`` (default ``None``): Optional posting fee value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``requisition_id``, ``requisition_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``title``, ``department``, ``location``, ``employment_type``, ``seniority``, ``openings``, ``salary_per_hire``, ``annual_salary_budget``, ``posting_fee``, ``remote_allowed``, ``created_date``, ``closing_date``, ``hiring_manager``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HRTech Job Requisition |
        """
        platform=platform or self.generate_hrtech_platform(); customer=customer or self.generate_hrtech_customer(platform=platform); dept=department or random.choice(self.DEPARTMENTS); title=title or f"{dept} Specialist"; loc=location or random.choice(self.CITIES); count=int(openings) if openings is not None else random.randint(1,20); salary=float(salary_per_hire) if salary_per_hire is not None else round(random.uniform(60000,180000),2); fee=float(posting_fee) if posting_fee is not None else round(count*random.uniform(150,400),2)
        record={"requisition_id":f"hrr_{secrets.token_hex(4)}","requisition_code":f"REQ-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"title":title,"department":dept,"location":loc,"employment_type":random.choice(["Full-Time","Part-Time","Contract","Temporary","Internship"]),"seniority":random.choice(["Junior","Mid-Level","Senior","Lead","Manager","Director"]),"openings":count,"salary_per_hire":salary,"annual_salary_budget":round(count*salary,2),"posting_fee":fee,"remote_allowed":random.choice([True,True,False]),"created_date":self._date_from_days(0).isoformat(),"closing_date":self._date_from_days(random.randint(14,60)).isoformat(),"hiring_manager":self._person(),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","open","open","open","on_hold","closed","cancelled"]),"notes":random.choice(["","Active requisition","Urgent hire","Remote friendly","Approval pending"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HRTech Candidate")
    def generate_hrtech_candidate(self,platform=None,name=None,target_title=None,experience_years=None,source=None,status=None,overrides=None):
        """Generates a candidate with target title, experience, salary expectations, rating and contacts.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``target_title`` (default ``None``): Optional target title override; generated when omitted.
        - ``experience_years`` (default ``None``): Optional number of years of experience.
        - ``source`` (default ``None``): Optional source value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``candidate_id``, ``candidate_code``, ``platform_id``, ``name``, ``email``, ``phone``, ``target_title``, ``experience_years``, ``current_salary``, ``expected_salary``, ``current_company``, ``location``, ``source``, ``skills``, ``education``, ``rating``, ``open_to_work``, ``remote_preference``, ``available_days``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HRTech Candidate |
        """
        platform=platform or self.generate_hrtech_platform(); name=name or self._person(); title=target_title or f"{random.choice(self.DEPARTMENTS)} Professional"; exp=int(experience_years) if experience_years is not None else random.randint(0,20); current=round(random.uniform(45000,180000),2); expected=round(current*random.uniform(1.05,1.35),2)
        record={"candidate_id":f"hrc_{secrets.token_hex(4)}","candidate_code":f"CAND-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@candidate.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","target_title":title,"experience_years":exp,"current_salary":current,"expected_salary":expected,"current_company":random.choice(["Al Noor Group","Saudi Retail","Gulf Tech","Crescent Solutions","Falcon Services","Oasis Group"]),"location":random.choice(self.CITIES),"source":source or random.choice(["LinkedIn","Referral","Job Board","Company Site","Agency","Career Fair","Social Media"]),"skills":random.sample(["Leadership","Communication","Excel","SQL","Project Management","Sales","Customer Service","Negotiation","Python","HRIS"],k=random.randint(3,6)),"education":random.choice(["Bachelor","Master","Diploma","PhD"]),"rating":random.randint(1,5),"open_to_work":random.choice([True,True,False]),"remote_preference":random.choice([True,True,False]),"available_days":random.randint(1,90),"platform":platform,"currency":"SAR","status":status or random.choice(["new","screened","shortlisted","interviewing","offered","hired","rejected","inactive"]),"notes":random.choice(["","Strong experience","Immediate availability","Salary expectations high","Referral candidate"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HRTech Application")
    def generate_hrtech_application(self,platform=None,requisition=None,candidate=None,application_date=None,stage=None,match_score=None,status=None,overrides=None):
        """Generates a job application with stage, match score, interview score, fee and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``requisition`` (default ``None``): Optional requisition value; the default or a generated value is used when omitted.
        - ``candidate`` (default ``None``): Optional candidate value; the default or a generated value is used when omitted.
        - ``application_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``stage`` (default ``None``): Optional stage value; the default or a generated value is used when omitted.
        - ``match_score`` (default ``None``): Optional match score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``application_id``, ``application_code``, ``platform_id``, ``requisition_id``, ``requisition_title``, ``candidate_id``, ``candidate_name``, ``date``, ``stage``, ``match_score``, ``match_grade``, ``interview_score``, ``source``, ``recruiter_name``, ``fee``, ``platform``, ``requisition``, ``candidate``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HRTech Application |
        """
        platform=platform or self.generate_hrtech_platform(); requisition=requisition or self.generate_hrtech_job_requisition(platform=platform); candidate=candidate or self.generate_hrtech_candidate(platform=platform); day=date.fromisoformat(str(application_date)) if application_date else self._date_from_days(0); stage=stage or random.choice(["Applied","Screened","Interview","Technical Test","Offer","Hired","Rejected"]); score=int(match_score) if match_score is not None else random.randint(45,98)
        record={"application_id":f"hra_{secrets.token_hex(4)}","application_code":f"APP-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"requisition_id":requisition.get("requisition_id"),"requisition_title":requisition.get("title"),"candidate_id":candidate.get("candidate_id"),"candidate_name":candidate.get("name"),"date":day.isoformat(),"stage":stage,"match_score":score,"match_grade":"A" if score>=85 else ("B" if score>=70 else ("C" if score>=55 else "D")),"interview_score":random.randint(40,98) if stage in ("Interview","Technical Test","Offer","Hired") else 0,"source":candidate.get("source"),"recruiter_name":self._person(),"fee":round(random.uniform(0,250),2),"platform":platform,"requisition":requisition,"candidate":candidate,"currency":"SAR","status":status or random.choice(["submitted","screening","in_progress","interview","offer","hired","rejected","withdrawn"]),"notes":random.choice(["","Strong match","Interview scheduled","Offer pending","Candidate withdrew"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HRTech Payroll Run")
    def generate_hrtech_payroll_run(self,platform=None,customer=None,pay_period=None,employees_count=None,gross_total=None,deductions_total=None,status=None,overrides=None):
        """Generates a payroll run with gross, deductions, net pay, employer contributions and service fee.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``pay_period`` (default ``None``): Optional pay period value; the default or a generated value is used when omitted.
        - ``employees_count`` (default ``None``): Optional number of employees items; randomized when omitted.
        - ``gross_total`` (default ``None``): Optional gross total value; the default or a generated value is used when omitted.
        - ``deductions_total`` (default ``None``): Optional deductions total value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``payroll_id``, ``payroll_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``pay_period``, ``pay_date``, ``employees_count``, ``gross_total``, ``deductions_total``, ``net_total``, ``employer_contributions``, ``total_cost``, ``service_fee``, ``currency``, ``paid``, ``payslips_sent``, ``bank_file_generated``, ``platform``, ``customer``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HRTech Payroll Run |
        """
        platform=platform or self.generate_hrtech_platform(); customer=customer or self.generate_hrtech_customer(platform=platform); period=pay_period or self._now().strftime("%Y-%m"); count=int(employees_count) if employees_count is not None else random.randint(10,500); gross=float(gross_total) if gross_total is not None else round(count*random.uniform(6000,18000),2); deductions=float(deductions_total) if deductions_total is not None else round(gross*random.uniform(0.08,0.18),2); net=round(gross-deductions,2); employer=round(gross*0.12,2); service_fee=round(gross*0.008,2)
        record={"payroll_id":f"hrpay_{secrets.token_hex(4)}","payroll_code":f"PAY-{str(period).replace('-','')}-{random.randint(1000,9999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"pay_period":period,"pay_date":self._date_from_days(0).isoformat(),"employees_count":count,"gross_total":gross,"deductions_total":deductions,"net_total":net,"employer_contributions":employer,"total_cost":round(gross+employer,2),"service_fee":service_fee,"currency":"SAR","paid":random.choice([True,True,False]),"payslips_sent":random.choice([True,True,False]),"bank_file_generated":random.choice([True,True,False]),"platform":platform,"customer":customer,"status":status or random.choice(["draft","processing","completed","completed","completed","failed"]),"notes":random.choice(["","Payroll processed","Payslips sent","Bank file generated","Approval pending"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HRTech Subscription")
    def generate_hrtech_subscription(self,platform=None,customer_name=None,plan=None,months=None,employees=None,start_date=None,status=None,overrides=None):
        """Generates an HR-tech subscription with plan, employees, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``employees`` (default ``None``): Optional employees value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``employees``, ``price_per_month``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``onboarding_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HRTech Subscription |
        """
        platform=platform or self.generate_hrtech_platform(); customer_name=customer_name or random.choice(["Al Noor Group","Saudi Retail","Gulf Logistics","Crescent Tech","Falcon Energy","Oasis Healthcare","Cedar Group"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); count=int(employees) if employees is not None else random.choice([50,100,250,500,1000]); price=float(self.PLANS[plan]); sub=round(price*(count/100.0 if plan in ("Employee Add-on","Payroll Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"hrsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"employees":count,"price_per_month":price,"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)),random.randint(5,9))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","Priority support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HRTech Compliance Audit")
    def generate_hrtech_compliance_audit(self,platform=None,customer=None,consultant=None,framework=None,audit_date=None,controls_failed=None,status=None,overrides=None):
        """Generates a compliance audit with controls, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``consultant`` (default ``None``): Optional consultant value; the default or a generated value is used when omitted.
        - ``framework`` (default ``None``): Optional framework value; the default or a generated value is used when omitted.
        - ``audit_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``controls_failed`` (default ``None``): Optional controls failed value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``audit_id``, ``audit_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``consultant_id``, ``consultant_name``, ``framework``, ``date``, ``controls_total``, ``controls_passed``, ``controls_failed``, ``score``, ``grade``, ``passed``, ``failed_controls``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_audit_months``, ``certificate_issued``, ``platform``, ``customer``, ``consultant``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HRTech Compliance Audit |
        """
        platform=platform or self.generate_hrtech_platform(); customer=customer or self.generate_hrtech_customer(platform=platform); consultant=consultant or self.generate_hrtech_consultant(platform=platform); fw=framework or random.choice(self.FRAMEWORKS); day=date.fromisoformat(str(audit_date)) if audit_date else self._date_from_days(0); total=max(20,random.choice([40,60,80,100,120,150])); failed=int(controls_failed) if controls_failed is not None else random.randint(0,20); failed=min(failed,total); passed=total-failed; score=round(passed/total*100.0,1); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(2000,12000),2); vat=round(fee*0.15,2)
        record={"audit_id":f"hrca_{secrets.token_hex(4)}","audit_code":f"AUD-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"consultant_id":consultant.get("consultant_id"),"consultant_name":consultant.get("name"),"framework":fw,"date":day.isoformat(),"controls_total":total,"controls_passed":passed,"controls_failed":failed,"score":score,"grade":grade,"passed":score>=80,"failed_controls":random.sample(["Access control","Employee records","Payroll approvals","Leave tracking","Data retention","Equal pay","Privacy notices","Training records"],k=min(failed,8)),"corrective_action":"None" if score>=80 else random.choice(["Fix access controls","Update records","Add payroll approvals","Enable leave tracking","Update privacy policy"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_audit_months":random.choice([3,6,12]),"certificate_issued":score>=80,"platform":platform,"customer":customer,"consultant":consultant,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","passed","failed"]),"notes":random.choice(["","Audit passed","Controls failed","Remediation plan","Certificate issued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HRTech Platform Invoice")
    def generate_hrtech_platform_invoice(self,platform=None,subscription=None,job_requisition=None,payroll_run=None,compliance_audit=None,application=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled HR-tech invoice from subscriptions, requisitions, payroll runs, audits and applications.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``job_requisition`` (default ``None``): Optional job requisition value; the default or a generated value is used when omitted.
        - ``payroll_run`` (default ``None``): Optional payroll run value; the default or a generated value is used when omitted.
        - ``compliance_audit`` (default ``None``): Optional compliance audit value; the default or a generated value is used when omitted.
        - ``application`` (default ``None``): Optional application value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HRTech Platform Invoice |
        """
        platform=platform or self.generate_hrtech_platform(); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('employees',0)} employees, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if job_requisition: items.append({"description":f"Job posting: {job_requisition.get('title','')} ({job_requisition.get('openings',0)} openings)","quantity":1,"unit_price":float(job_requisition.get("posting_fee",0.0))})
        if payroll_run: items.append({"description":f"Payroll service: {payroll_run.get('pay_period','')} ({payroll_run.get('employees_count',0)} employees)","quantity":1,"unit_price":float(payroll_run.get("service_fee",0.0))})
        if compliance_audit: items.append({"description":f"Compliance audit: {compliance_audit.get('framework','')}","quantity":1,"unit_price":float(compliance_audit.get("fee",0.0))})
        if application: items.append({"description":f"Application fee: {application.get('candidate_name','')}","quantity":1,"unit_price":float(application.get("fee",0.0))})
        if not items: items.append({"description":"HRTech platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"hri_{secrets.token_hex(4)}","invoice_number":f"INV-HR-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Payroll included","Compliance audit included"])}
        return self._merge_overrides(record,overrides)
