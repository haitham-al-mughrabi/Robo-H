import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class CleanTechPlatformDataGenerator:
    """Robot Framework library for cleantech-platform test data: platforms, consultants, customers, projects, carbon credits, subscriptions, audits, energy reports, training workshops and invoices.

    Generators are dynamic, derive project costs and emission reductions, carbon credit totals, subscription discounts, audit grades, energy costs and savings and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate CleanTech Platform | city=Riyadh |
    | ${project}= | Generate CleanTech Project | capacity_kw=250 |
    | ${credit}= | Generate Carbon Credit | credits_count=120 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Carbon Tracking","Energy Monitoring","Solar Assets","Fleet Emissions","Waste Management","ESG Reporting","Water Usage","Energy Trading","Building Efficiency","Supplier Audits","Carbon Credits","Compliance"]
    PLANS={"Starter":299.0,"Growth":799.0,"Professional":1699.0,"Enterprise":3499.0,"Carbon Add-on":599.0,"Audit Add-on":699.0}
    PROJECT_TYPES=["Solar Installation","Energy Efficiency","Waste Reduction","Fleet Electrification","Water Recycling","Carbon Capture","Green Building","LED Retrofit"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["CleanNova","Al Noor CleanTech","GreenPulse","CarbonIQ","EcoSphere","Crescent CleanTech","Falcon Green","BrightPlanet"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(CleanTechPlatformDataGenerator.NAMES)} {random.choice(CleanTechPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get CleanTech Modules")
    def get_cleantech_modules(self):
        """Returns supported cleantech platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get CleanTech Modules |
        """
        return list(self.MODULES)
    @keyword("Get CleanTech Plans")
    def get_cleantech_plans(self):
        """Returns supported cleantech platform subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get CleanTech Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate CleanTech Platform")
    def generate_cleantech_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates a cleantech platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``carbon_accounting``, ``iot_sensors``, ``esg_reporting``, ``carbon_credits``, ``energy_trading``, ``supplier_audits``, ``api_access``, ``mobile_app``, ``ai_forecasting``, ``regulatory_compliance``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate CleanTech Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"ctp_{secrets.token_hex(4)}","platform_code":f"CLN-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Digital City'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@cleantech.example.sa","website":f"https://www.cleantech_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,350),"customers_count":random.randint(5,1500),"modules":random.sample(self.MODULES,k=random.randint(5,10)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"carbon_accounting":random.choice([True,True,True]),"iot_sensors":random.choice([True,True,False]),"esg_reporting":random.choice([True,True,False]),"carbon_credits":random.choice([True,True,False]),"energy_trading":random.choice([True,True,False]),"supplier_audits":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"mobile_app":random.choice([True,True,False]),"ai_forecasting":random.choice([True,True,False]),"regulatory_compliance":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","Carbon accounting","ESG reporting","IoT sensors","Carbon credits"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate CleanTech Consultant")
    def generate_cleantech_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a cleantech consultant with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``clients_served``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate CleanTech Consultant |
        """
        platform=platform or self.generate_cleantech_platform(); name=name or self._person()
        record={"consultant_id":f"ctco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Carbon Accounting","ESG Reporting","Solar Energy","Energy Efficiency","Waste Management","Water Conservation","Carbon Markets","Sustainability Strategy"]),"certifications":random.sample(["GHG Protocol","ESG Reporting","Carbon Accounting","LEED","ISO 14001","Energy Auditor","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"clients_served":random.randint(5,300),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(180,750),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_project","on_leave","training","inactive"]),"notes":random.choice(["","ESG expert","Carbon markets","Bilingual","Energy auditor"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate CleanTech Customer")
    def generate_cleantech_customer(self,platform=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a cleantech customer with company details, emissions, sustainability score and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``platform_id``, ``platform_name``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``customer_type``, ``city``, ``district``, ``address``, ``industry``, ``annual_emissions_tons``, ``sustainability_score``, ``sustainability_rating``, ``renewable_percent``, ``net_zero_target_year``, ``carbon_credits_purchased``, ``onboarding_complete``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate CleanTech Customer |
        """
        platform=platform or self.generate_cleantech_platform(); name=name or random.choice(["Al Noor Group","Saudi Tech","Gulf Industries","Crescent Bank","Falcon Logistics","Oasis Retail","Cedar Consulting","Green Farms"])+" "+self._person(); score=random.randint(20,100); emissions=round(random.uniform(50,50000),1)
        record={"customer_id":f"ctcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"contact_name":self._person(),"contact_email":f"esg_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(["SME","Corporate","Industrial","Government","Hospitality","Retail","Logistics","Agriculture"]),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","industry":random.choice(["Manufacturing","Retail","Logistics","Energy","Hospitality","Technology","Healthcare","Construction"]),"annual_emissions_tons":emissions,"sustainability_score":score,"sustainability_rating":"A" if score>=85 else ("B" if score>=70 else ("C" if score>=55 else "D")),"renewable_percent":round(random.uniform(0,80),1),"net_zero_target_year":random.choice([2030,2035,2040,2045,2050]),"carbon_credits_purchased":random.randint(0,5000),"onboarding_complete":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Net-zero roadmap","ESG reporting","Carbon credits buyer","Solar project planned"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate CleanTech Project")
    def generate_cleantech_project(self,platform=None,customer=None,project_type=None,capacity_kw=None,budget=None,reduction_tons=None,start_date=None,months=None,status=None,overrides=None):
        """Generates a cleantech project with capacity, emission reduction, budget, cost, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``project_type`` (default ``None``): Optional project type override; a realistic value is chosen when omitted.
        - ``capacity_kw`` (default ``None``): Optional system capacity in kilowatts.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``reduction_tons`` (default ``None``): Optional reduction tons value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``project_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``project_type``, ``start_date``, ``end_date``, ``months``, ``capacity_kw``, ``budget``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``expected_reduction_tons``, ``payback_years``, ``location``, ``contractor``, ``permits_obtained``, ``incentive_included``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate CleanTech Project |
        """
        platform=platform or self.generate_cleantech_platform(); customer=customer or self.generate_cleantech_customer(platform=platform); ptype=project_type or random.choice(self.PROJECT_TYPES); cap=float(capacity_kw) if capacity_kw is not None else round(random.uniform(20,2000),1); b=float(budget) if budget is not None else round(random.uniform(20000,2500000),2); red=float(reduction_tons) if reduction_tons is not None else round(cap*random.uniform(0.6,1.5),1); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(months) if months is not None else random.choice([3,6,9,12,18,24]); cost=round(b*random.uniform(0.85,1.0),2); vat=round(cost*0.15,2)
        record={"project_id":f"ctpr_{secrets.token_hex(4)}","project_code":f"PROJ-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"project_type":ptype,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"capacity_kw":cap,"budget":b,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"expected_reduction_tons":red,"payback_years":round(random.uniform(1.5,8.0),1),"location":random.choice(self.CITIES),"contractor":random.choice(["Al Noor Energy","GreenBuild","SolarTech","EcoWorks","Crescent Engineering"]),"permits_obtained":random.choice([True,True,False]),"incentive_included":random.choice([True,False]),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["planned","approved","in_progress","in_progress","completed","completed","on_hold","cancelled"]),"notes":random.choice(["","Emission reduction verified","Permits approved","Installation started","Project completed"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Carbon Credit")
    def generate_carbon_credit(self,platform=None,project=None,customer=None,credits_count=None,price_per_credit=None,purchase_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a carbon credit purchase with credits, price, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``credits_count`` (default ``None``): Optional number of credits items; randomized when omitted.
        - ``price_per_credit`` (default ``None``): Optional price per credit value; the default or a generated value is used when omitted.
        - ``purchase_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``credit_id``, ``credit_code``, ``platform_id``, ``project_id``, ``project_name``, ``customer_id``, ``customer_name``, ``date``, ``credits_count``, ``price_per_credit``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``registry``, ``vintage_year``, ``certificate_issued``, ``retirement_status``, ``platform``, ``project``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Carbon Credit |
        """
        platform=platform or self.generate_cleantech_platform(); project=project or self.generate_cleantech_project(platform=platform); customer=customer or project.get("customer") or self.generate_cleantech_customer(platform=platform); count=int(credits_count) if credits_count is not None else random.choice([10,25,50,100,250,500]); price=float(price_per_credit) if price_per_credit is not None else round(random.uniform(35,120),2); day=date.fromisoformat(str(purchase_date)) if purchase_date else self._date_from_days(0); sub=round(count*price,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=100 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"credit_id":f"ctcr_{secrets.token_hex(4)}","credit_code":f"CREDIT-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"project_id":project.get("project_id"),"project_name":project.get("project_type"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"credits_count":count,"price_per_credit":price,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"registry":random.choice(["Verra","Gold Standard","Saudi Carbon Registry","Regional Registry"]),"vintage_year":random.randint(2020,self._now().year),"certificate_issued":random.choice([True,True,False]),"retirement_status":random.choice(["Active","Retired","Pending Retirement"]),"platform":platform,"project":project,"customer":customer,"currency":"SAR","status":status or random.choice(["pending","confirmed","confirmed","completed","cancelled"]),"notes":random.choice(["","Certificate issued","For ESG offset","Verified project","Volume discount"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate CleanTech Subscription")
    def generate_cleantech_subscription(self,platform=None,customer_name=None,plan=None,months=None,users=None,start_date=None,status=None,overrides=None):
        """Generates a cleantech platform subscription with plan, users, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``users`` (default ``None``): Optional users value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``users``, ``price_per_month``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``onboarding_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate CleanTech Subscription |
        """
        platform=platform or self.generate_cleantech_platform(); customer_name=customer_name or random.choice(["Al Noor Group","Saudi Tech","Gulf Industries","Crescent Bank","Falcon Logistics","Oasis Retail","Cedar Consulting"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); count=int(users) if users is not None else random.choice([5,10,25,50,100]); price=float(self.PLANS[plan]); sub=round(price*(count if plan in ("Enterprise","Carbon Add-on","Audit Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"ctsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"users":count,"price_per_month":price,"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)),random.randint(4,8))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","Priority support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate CleanTech Audit")
    def generate_cleantech_audit(self,platform=None,customer=None,auditor=None,audit_date=None,status=None,overrides=None):
        """Generates a cleantech audit with issues, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``auditor`` (default ``None``): Optional auditor value; the default or a generated value is used when omitted.
        - ``audit_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``audit_id``, ``audit_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``auditor_name``, ``date``, ``audit_type``, ``issues_found``, ``findings``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_audit_months``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate CleanTech Audit |
        """
        platform=platform or self.generate_cleantech_platform(); customer=customer or self.generate_cleantech_customer(platform=platform); auditor=auditor or self._person(); day=date.fromisoformat(str(audit_date)) if audit_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(400,2500),2); vat=round(fee*0.15,2)
        record={"audit_id":f"ctau_{secrets.token_hex(4)}","audit_code":f"AUDIT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"auditor_name":auditor,"date":day.isoformat(),"audit_type":random.choice(["Energy Audit","Carbon Audit","Waste Audit","Water Audit","ESG Review","Supplier Audit","Compliance Audit"]),"issues_found":issues,"findings":random.sample(["Missing meter data","High energy use","Poor waste segregation","Water leak","Incomplete ESG data","Supplier non-compliance","Outdated permits"],k=min(issues,7)),"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Install meters","Fix leak","Improve segregation","Collect supplier data","Update permits"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_audit_months":random.choice([6,12,24]),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Audit passed","Metering gaps","ESG data improved","Follow-up audit set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate CleanTech Energy Report")
    def generate_cleantech_energy_report(self,platform=None,customer=None,report_month=None,consumption_kwh=None,renewable_kwh=None,rate_per_kwh=None,status=None,overrides=None):
        """Generates an energy report with consumption, renewable share, grid usage, energy cost, savings, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``report_month`` (default ``None``): Optional report month value; the default or a generated value is used when omitted.
        - ``consumption_kwh`` (default ``None``): Optional consumption kwh value; the default or a generated value is used when omitted.
        - ``renewable_kwh`` (default ``None``): Optional renewable kwh value; the default or a generated value is used when omitted.
        - ``rate_per_kwh`` (default ``None``): Optional rate per kwh value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``month``, ``consumption_kwh``, ``renewable_kwh``, ``grid_kwh``, ``renewable_percent``, ``rate_per_kwh``, ``energy_cost``, ``savings``, ``vat_percent``, ``vat_amount``, ``total``, ``peak_kwh``, ``off_peak_kwh``, ``co2_avoided_tons``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate CleanTech Energy Report |
        """
        platform=platform or self.generate_cleantech_platform(); customer=customer or self.generate_cleantech_customer(platform=platform); month=report_month or self._now().strftime("%Y-%m"); cons=float(consumption_kwh) if consumption_kwh is not None else round(random.uniform(1000,50000),1); renew=float(renewable_kwh) if renewable_kwh is not None else round(cons*random.uniform(0.1,0.8),1); grid=max(0.0,round(cons-renew,2)); rate=float(rate_per_kwh) if rate_per_kwh is not None else round(random.uniform(0.18,0.45),2); cost=round(grid*rate,2); savings=round(renew*rate,2); vat=round(cost*0.15,2)
        record={"report_id":f"cter_{secrets.token_hex(4)}","report_code":f"ENERGY-{month.replace('-','')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"month":month,"consumption_kwh":cons,"renewable_kwh":renew,"grid_kwh":grid,"renewable_percent":round((renew/cons*100.0),1) if cons else 0.0,"rate_per_kwh":rate,"energy_cost":cost,"savings":savings,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"peak_kwh":round(cons*random.uniform(0.15,0.35),1),"off_peak_kwh":round(cons*random.uniform(0.4,0.7),1),"co2_avoided_tons":round(renew*0.0004,2),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","published","published","verified"]),"notes":random.choice(["","Renewable share improved","Peak usage high","CO2 reduced","Meter data synced"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate CleanTech Training Workshop")
    def generate_cleantech_training_workshop(self,platform=None,title=None,hours=None,price=None,seats=None,workshop_date=None,status=None,overrides=None):
        """Generates a cleantech training workshop with hours, price, cost, margin, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``seats`` (default ``None``): Optional seats value; the default or a generated value is used when omitted.
        - ``workshop_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``workshop_id``, ``workshop_code``, ``platform_id``, ``platform_name``, ``title``, ``date``, ``duration_hours``, ``delivery_mode``, ``language``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``seats``, ``seats_available``, ``instructor_name``, ``certificate_included``, ``materials_included``, ``vat_percent``, ``vat_amount``, ``total``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate CleanTech Training Workshop |
        """
        platform=platform or self.generate_cleantech_platform(); title=title or random.choice(["Carbon Accounting 101","ESG Reporting Essentials","Solar Project Finance","Energy Auditing","Carbon Markets","Waste Reduction","Sustainability Strategy","ISO 14001"]); dur=float(hours) if hours is not None else random.choice([2,4,6,8,12,16]); p=float(price) if price is not None else round(dur*random.uniform(80,220),2); cost=round(p*random.uniform(0.35,0.6),2); count=int(seats) if seats is not None else random.choice([10,15,20,30,50]); day=date.fromisoformat(str(workshop_date)) if workshop_date else self._date_from_days(random.randint(3,60)); vat=round(p*0.15,2)
        record={"workshop_id":f"cttw_{secrets.token_hex(4)}","workshop_code":f"WS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"title":title,"date":day.isoformat(),"duration_hours":dur,"delivery_mode":random.choice(["Live Online","In-person","Blended","Self-paced"]),"language":random.choice(["Arabic","English","Bilingual"]),"price":p,"cost_price":cost,"margin_amount":round(p-cost,2),"margin_percent":round((p-cost)/p*100.0,1) if p else 0.0,"seats":count,"seats_available":random.randint(0,count),"instructor_name":self._person(),"certificate_included":random.choice([True,True,False]),"materials_included":random.choice([True,True,False]),"vat_percent":15.0,"vat_amount":vat,"total":round(p+vat,2),"platform":platform,"currency":"SAR","status":status or random.choice(["scheduled","open","full","completed","cancelled"]),"notes":random.choice(["","Certificate included","Hands-on workshop","Corporate group","New content"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate CleanTech Platform Invoice")
    def generate_cleantech_platform_invoice(self,platform=None,subscription=None,project=None,carbon_credit=None,audit=None,training_workshop=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled cleantech invoice from subscriptions, projects, carbon credits, audits and workshops.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``carbon_credit`` (default ``None``): Optional carbon credit value; the default or a generated value is used when omitted.
        - ``audit`` (default ``None``): Optional audit value; the default or a generated value is used when omitted.
        - ``training_workshop`` (default ``None``): Optional training workshop value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate CleanTech Platform Invoice |
        """
        platform=platform or self.generate_cleantech_platform(); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('users',0)} users, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if project: items.append({"description":f"Project: {project.get('project_type','')} ({project.get('capacity_kw',0)} kW)","quantity":1,"unit_price":float(project.get("cost",0.0))})
        if carbon_credit: items.append({"description":f"Carbon credits ({carbon_credit.get('credits_count',0)} credits)","quantity":1,"unit_price":float(carbon_credit.get("subtotal",0.0))})
        if audit: items.append({"description":f"Audit: {audit.get('audit_type','')}","quantity":1,"unit_price":float(audit.get("fee",0.0))})
        if training_workshop: items.append({"description":f"Workshop: {training_workshop.get('title','')}","quantity":1,"unit_price":float(training_workshop.get("price",0.0))})
        if not items: items.append({"description":"CleanTech platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"cti_{secrets.token_hex(4)}","invoice_number":f"INV-CLN-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Project included","Carbon credits included"])}
        return self._merge_overrides(record,overrides)
