import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class ConstructionTechPlatformDataGenerator:
    """Robot Framework library for construction-technology test data: platforms, consultants, customers, projects, site reports, equipment rentals, change orders, subscriptions, safety inspections and invoices.

    Generators are dynamic, derive project budget usage, cost variance and progress, site labor totals, equipment rental totals, change order VAT, subscription discounts, inspection grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate ConstructionTech Platform | city=Riyadh |
    | ${project}= | Generate ConstructionTech Project | budget=1000000 |
    | ${rental}= | Generate ConstructionTech Equipment Rental | units=2 | days=7 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MODULES=["Project Planning","Budget Tracking","Daily Reports","Site Photos","RFI Management","Change Orders","Submittals","Equipment Tracking","Safety Inspections","BIM Viewer","Procurement","Cost Analytics"]
    PLANS={"Starter":599.0,"Growth":1499.0,"Professional":3299.0,"Enterprise":6999.0,"Project Add-on":999.0,"Safety Add-on":799.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["BuildNova","Al Noor ConstructionTech","SiteBridge","BuildIQ","Crescent Build","Falcon Construction","Oasis Projects","BrightBuild"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(ConstructionTechPlatformDataGenerator.NAMES)} {random.choice(ConstructionTechPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get ConstructionTech Modules")
    def get_constructiontech_modules(self):
        """Returns supported construction technology platform modules.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get ConstructionTech Modules |
        """
        return list(self.MODULES)
    @keyword("Get ConstructionTech Plans")
    def get_constructiontech_plans(self):
        """Returns supported construction technology subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get ConstructionTech Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate ConstructionTech Platform")
    def generate_constructiontech_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates a construction technology platform with modules, plans, features, integrations and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees_count``, ``customers_count``, ``modules``, ``plans``, ``languages``, ``project_types``, ``daily_reports``, ``budget_tracking``, ``site_photos``, ``rfi_management``, ``change_orders``, ``equipment_tracking``, ``safety_inspections``, ``bim_viewer``, ``procurement``, ``cost_analytics``, ``mobile_app``, ``api_access``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate ConstructionTech Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"ctp_{secrets.token_hex(4)}","platform_code":f"BLD-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Financial District'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@contech.example.sa","website":f"https://www.build_{secrets.token_hex(2)}.example.sa","employees_count":random.randint(5,350),"customers_count":random.randint(10,1800),"modules":random.sample(self.MODULES,k=random.randint(6,11)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"project_types":random.sample(["Residential","Commercial","Infrastructure","Industrial","Hospitality","Healthcare","Education","Mixed-Use"],k=random.randint(4,7)),"daily_reports":random.choice([True,True,True]),"budget_tracking":random.choice([True,True,True]),"site_photos":random.choice([True,True,False]),"rfi_management":random.choice([True,True,False]),"change_orders":random.choice([True,True,False]),"equipment_tracking":random.choice([True,True,False]),"safety_inspections":random.choice([True,True,False]),"bim_viewer":random.choice([True,True,False]),"procurement":random.choice([True,True,False]),"cost_analytics":random.choice([True,True,False]),"mobile_app":random.choice([True,True,False]),"api_access":random.choice([True,True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","Daily reports","Budget tracking","BIM viewer","Safety inspections"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate ConstructionTech Consultant")
    def generate_constructiontech_consultant(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a construction technology consultant with specialty, certifications, experience and rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultant_id``, ``consultant_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``projects_supported``, ``languages``, ``hourly_rate``, ``rating``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate ConstructionTech Consultant |
        """
        platform=platform or self.generate_constructiontech_platform(); name=name or self._person()
        record={"consultant_id":f"ctco_{secrets.token_hex(4)}","consultant_code":f"CONS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@consultant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Project Controls","Cost Management","BIM Implementation","Site Safety","Procurement","Scheduling","Quality Management","Digital Construction"]),"certifications":random.sample(["PMP","RICS","Primavera P6","BIM Certification","OSHA Safety","Lean Construction","Cost Engineering"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"projects_supported":random.randint(5,200),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(180,700),2),"rating":round(random.uniform(4.1,5.0),1),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","on_project","on_leave","training","inactive"]),"notes":random.choice(["","Cost expert","BIM specialist","Bilingual","Site safety"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate ConstructionTech Customer")
    def generate_constructiontech_customer(self,platform=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a construction technology customer with business details, project portfolio, spend and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``platform_id``, ``platform_name``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``customer_type``, ``city``, ``district``, ``address``, ``employees_count``, ``active_projects``, ``annual_build_value``, ``monthly_spend``, ``equipment_count``, ``subcontractors_count``, ``budget_tracking_enabled``, ``daily_reports_enabled``, ``safety_enabled``, ``bim_enabled``, ``onboarding_complete``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate ConstructionTech Customer |
        """
        platform=platform or self.generate_constructiontech_platform(); name=name or random.choice(["Al Noor Contracting","Saudi Builders","Gulf Construction","Crescent Contracting","Falcon Engineering","Oasis Projects","Cedar Construction","Green Valley Build"])+" "+self._person(); projects=random.randint(2,60)
        record={"customer_id":f"ctcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"contact_name":self._person(),"contact_email":f"projects_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(["General Contractor","Developer","Consultant","Subcontractor","Government","Facility Owner","Infrastructure","Hospitality"]),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","employees_count":random.randint(20,8000),"active_projects":projects,"annual_build_value":round(random.uniform(1000000,500000000),2),"monthly_spend":round(random.uniform(2000,80000),2),"equipment_count":random.randint(10,500),"subcontractors_count":random.randint(5,300),"budget_tracking_enabled":random.choice([True,True,False]),"daily_reports_enabled":random.choice([True,True,False]),"safety_enabled":random.choice([True,True,False]),"bim_enabled":random.choice([True,True,False]),"onboarding_complete":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Large portfolio","Budget tracking","Safety rollout","BIM adoption"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate ConstructionTech Project")
    def generate_constructiontech_project(self,platform=None,customer=None,name=None,project_type=None,budget=None,start_date=None,duration_days=None,spent=None,progress_percent=None,status=None,overrides=None):
        """Generates a construction project with budget, spend, cost variance, progress and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``project_type`` (default ``None``): Optional project type override; a realistic value is chosen when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``duration_days`` (default ``None``): Optional trip or billing duration in days.
        - ``spent`` (default ``None``): Optional spent value; the default or a generated value is used when omitted.
        - ``progress_percent`` (default ``None``): Optional progress percent value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``project_code``, ``platform_id``, ``customer_id``, ``customer_name``, ``name``, ``project_type``, ``city``, ``district``, ``start_date``, ``planned_end_date``, ``duration_days``, ``budget``, ``spent``, ``cost_variance``, ``budget_used_percent``, ``progress_percent``, ``over_budget``, ``status_note``, ``contractor_name``, ``project_manager_name``, ``subcontractors_count``, ``workers_count``, ``safety_score``, ``platform``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate ConstructionTech Project |
        """
        platform=platform or self.generate_constructiontech_platform(); customer=customer or self.generate_constructiontech_customer(platform=platform); ptype=project_type or random.choice(platform.get("project_types",["Commercial"])); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(duration_days) if duration_days is not None else random.choice([90,180,365,540,730]); budget=float(budget) if budget is not None else round(random.uniform(250000,50000000),2); spent=float(spent) if spent is not None else round(budget*random.uniform(0.15,0.95),2); progress=float(progress_percent) if progress_percent is not None else round(random.uniform(5,95),1); variance=round(budget-spent,2)
        record={"project_id":f"ctpr_{secrets.token_hex(4)}","project_code":f"PRJ-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"name":name or f"{random.choice(['Oasis','Crescent','Falcon','Green','Prime','Royal'])} {ptype} Project {random.randint(1,99)}","project_type":ptype,"city":customer.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"start_date":day.isoformat(),"planned_end_date":(day+timedelta(days=dur)).isoformat(),"duration_days":dur,"budget":budget,"spent":spent,"cost_variance":variance,"budget_used_percent":round(spent/budget*100.0,1) if budget else 0.0,"progress_percent":progress,"over_budget":spent>budget,"status_note":"On Track" if abs(progress-spent/budget*100.0 if budget else 0)<=20 else "Review Needed","contractor_name":customer.get("name"),"project_manager_name":self._person(),"subcontractors_count":random.randint(1,40),"workers_count":random.randint(10,800),"safety_score":random.randint(60,100),"platform":platform,"customer":customer,"currency":"SAR","status":status or random.choice(["planning","active","active","active","delayed","on_hold","completed"]),"notes":random.choice(["","Budget on track","Progress reviewed","Safety plan active","Change order pending"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate ConstructionTech Site Report")
    def generate_constructiontech_site_report(self,platform=None,project=None,report_date=None,workers=None,hours=None,weather=None,progress_percent=None,incidents=None,status=None,overrides=None):
        """Generates a site report with workers, hours, labor and equipment costs, progress, delays and incidents.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``report_date`` (default ``None``): Optional report date override (ISO date).
        - ``workers`` (default ``None``): Optional workers value; the default or a generated value is used when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``weather`` (default ``None``): Optional weather value; the default or a generated value is used when omitted.
        - ``progress_percent`` (default ``None``): Optional progress percent value; the default or a generated value is used when omitted.
        - ``incidents`` (default ``None``): Optional incidents value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``report_code``, ``platform_id``, ``project_id``, ``project_name``, ``customer_id``, ``date``, ``workers_count``, ``hours_worked``, ``worker_rate``, ``labor_cost``, ``equipment_cost``, ``total_cost``, ``weather``, ``temperature_c``, ``progress_percent``, ``work_completed``, ``delays_count``, ``delay_hours``, ``incidents_count``, ``incident_severity``, ``site_photos_count``, ``approved_by``, ``platform``, ``project``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate ConstructionTech Site Report |
        """
        platform=platform or self.generate_constructiontech_platform(); project=project or self.generate_constructiontech_project(platform=platform); day=date.fromisoformat(str(report_date)) if report_date else self._date_from_days(0); count=int(workers) if workers is not None else random.randint(5,250); hrs=float(hours) if hours is not None else random.choice([8,9,10,12]); worker_rate=round(random.uniform(25,80),2); labor_cost=round(count*hrs*worker_rate,2); equipment_cost=round(random.uniform(500,15000),2); inc=int(incidents) if incidents is not None else random.choice([0,0,0,1,2]); progress=float(progress_percent) if progress_percent is not None else float(project.get("progress_percent",50.0) or 50.0)
        record={"report_id":f"ctsr_{secrets.token_hex(4)}","report_code":f"RPT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"project_id":project.get("project_id"),"project_name":project.get("name"),"customer_id":project.get("customer_id"),"date":day.isoformat(),"workers_count":count,"hours_worked":hrs,"worker_rate":worker_rate,"labor_cost":labor_cost,"equipment_cost":equipment_cost,"total_cost":round(labor_cost+equipment_cost,2),"weather":weather or random.choice(["Sunny","Hot","Cloudy","Windy","Light Rain","Dusty"]),"temperature_c":round(random.uniform(18,48),1),"progress_percent":progress,"work_completed":random.sample(["Concrete pour","Steel fixing","Blockwork","MEP rough-in","Finishes","Painting","Excavation","Roofing"],k=random.randint(2,4)),"delays_count":random.randint(0,4),"delay_hours":round(random.uniform(0,8),1),"incidents_count":inc,"incident_severity":"None" if inc==0 else random.choice(["Minor","Moderate","Major"]),"site_photos_count":random.randint(2,30),"approved_by":self._person(),"platform":platform,"project":project,"currency":"SAR","status":status or random.choice(["draft","submitted","submitted","approved","rejected"]),"notes":random.choice(["","Work progressing","Photos uploaded","No incidents","Delay reported"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate ConstructionTech Equipment Rental")
    def generate_constructiontech_equipment_rental(self,platform=None,project=None,equipment_name=None,rental_date=None,units=None,days=None,daily_rate=None,discount_percent=None,status=None,overrides=None):
        """Generates a construction equipment rental with units, days, daily rate, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``equipment_name`` (default ``None``): Optional equipment name override; a realistic value is chosen when omitted.
        - ``rental_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``units`` (default ``None``): Optional units value; the default or a generated value is used when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``daily_rate`` (default ``None``): Optional daily rate value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``platform_id``, ``project_id``, ``project_name``, ``customer_id``, ``equipment_name``, ``date``, ``return_date``, ``units``, ``days``, ``daily_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``operator_included``, ``fuel_included``, ``insurance_included``, ``delivery_included``, ``platform``, ``project``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate ConstructionTech Equipment Rental |
        """
        platform=platform or self.generate_constructiontech_platform(); project=project or self.generate_constructiontech_project(platform=platform); equipment_name=equipment_name or random.choice(["Excavator","Crane","Concrete Pump","Scaffolding","Generator","Compactor","Forklift","Bobcat"]); day=date.fromisoformat(str(rental_date)) if rental_date else self._date_from_days(0); count=int(units) if units is not None else random.randint(1,10); dur=int(days) if days is not None else random.choice([3,7,14,30]); rate=float(daily_rate) if daily_rate is not None else round(random.uniform(300,3500),2); sub=round(count*dur*rate,2); dp=float(discount_percent) if discount_percent is not None else (10 if dur>=7 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"rental_id":f"cter_{secrets.token_hex(4)}","rental_code":f"EQP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"project_id":project.get("project_id"),"project_name":project.get("name"),"customer_id":project.get("customer_id"),"equipment_name":equipment_name,"date":day.isoformat(),"return_date":(day+timedelta(days=dur)).isoformat(),"units":count,"days":dur,"daily_rate":rate,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"operator_included":random.choice([True,True,False]),"fuel_included":random.choice([True,False]),"insurance_included":random.choice([True,True,False]),"delivery_included":random.choice([True,True,False]),"platform":platform,"project":project,"currency":"SAR","status":status or random.choice(["reserved","on_site","on_site","returned","overdue","cancelled"]),"notes":random.choice(["","Operator included","Fuel included","On-site delivery","Return by due date"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate ConstructionTech Change Order")
    def generate_constructiontech_change_order(self,platform=None,project=None,title=None,order_date=None,amount=None,days_added=None,status=None,overrides=None):
        """Generates a change order with scope, amount, days added, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``amount`` (default ``None``): Optional claimed or transaction amount (SAR).
        - ``days_added`` (default ``None``): Optional days added value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``change_order_id``, ``change_order_number``, ``platform_id``, ``project_id``, ``project_name``, ``customer_id``, ``title``, ``date``, ``reason``, ``amount``, ``vat_percent``, ``vat_amount``, ``total``, ``days_added``, ``approved``, ``approved_by``, ``affects_budget``, ``affects_schedule``, ``platform``, ``project``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate ConstructionTech Change Order |
        """
        platform=platform or self.generate_constructiontech_platform(); project=project or self.generate_constructiontech_project(platform=platform); title=title or random.choice(["Additional concrete works","Design revision","Extra MEP works","Facade upgrade","Foundation change","Extra steel","Landscape addition","Extension of scope"]); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); amt=float(amount) if amount is not None else round(random.uniform(5000,250000),2); vat=round(amt*0.15,2); dur=int(days_added) if days_added is not None else random.choice([0,3,7,14,30])
        record={"change_order_id":f"ctco2_{secrets.token_hex(4)}","change_order_number":f"CO-{random.randint(1000,9999)}","platform_id":platform.get("platform_id"),"project_id":project.get("project_id"),"project_name":project.get("name"),"customer_id":project.get("customer_id"),"title":title,"date":day.isoformat(),"reason":random.choice(["Client request","Design change","Site condition","Regulation","Additional scope","Error correction"]),"amount":amt,"vat_percent":15.0,"vat_amount":vat,"total":round(amt+vat,2),"days_added":dur,"approved":random.choice([True,True,False]),"approved_by":self._person() if random.choice([True,True,False]) else "","affects_budget":True,"affects_schedule":dur>0,"platform":platform,"project":project,"currency":"SAR","status":status or random.choice(["draft","submitted","submitted","approved","rejected","cancelled"]),"notes":random.choice(["","Client requested","Budget impact assessed","Schedule impact reviewed","Approval pending"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate ConstructionTech Subscription")
    def generate_constructiontech_subscription(self,platform=None,customer_name=None,plan=None,months=None,units=None,start_date=None,status=None,overrides=None):
        """Generates a construction technology subscription with plan, units, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``units`` (default ``None``): Optional units value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``subscription_id``, ``subscription_number``, ``platform_id``, ``platform_name``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``units``, ``price_per_month``, ``modules_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``onboarding_included``, ``support_level``, ``auto_renew``, ``paid``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate ConstructionTech Subscription |
        """
        platform=platform or self.generate_constructiontech_platform(); customer_name=customer_name or random.choice(["Al Noor Contracting","Saudi Builders","Gulf Construction","Crescent Contracting","Falcon Engineering","Oasis Projects","Cedar Construction"]); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); count=int(units) if units is not None else random.choice([5,10,25,50,100]); price=float(self.PLANS[plan]); sub=round(price*(count/10.0 if plan in ("Project Add-on","Safety Add-on") else 1)*dur/12.0,2); dp=15 if dur>=12 else (8 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"subscription_id":f"ctsub_{secrets.token_hex(4)}","subscription_number":f"SUB-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"customer_name":customer_name,"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"units":count,"price_per_month":price,"modules_included":random.sample(platform.get("modules",self.MODULES),k=min(len(platform.get("modules",self.MODULES)),random.randint(5,9))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"onboarding_included":True,"support_level":random.choice(["Standard","Priority","Dedicated"]),"auto_renew":random.choice([True,True,False]),"paid":random.choice([True,True,False]),"platform":platform,"currency":"SAR","status":status or random.choice(["trial","active","active","pending","paused","expired","cancelled"]),"notes":random.choice(["","Annual discount","Onboarding scheduled","Priority support","Renewal in 30 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate ConstructionTech Safety Inspection")
    def generate_constructiontech_safety_inspection(self,platform=None,project=None,inspector=None,inspection_date=None,issues=None,status=None,overrides=None):
        """Generates a safety inspection with issues, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``issues`` (default ``None``): Optional issues value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``platform_id``, ``project_id``, ``project_name``, ``customer_id``, ``inspector_name``, ``date``, ``inspection_type``, ``workers_checked``, ``issues_found``, ``findings``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_inspection_days``, ``platform``, ``project``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate ConstructionTech Safety Inspection |
        """
        platform=platform or self.generate_constructiontech_platform(); project=project or self.generate_constructiontech_project(platform=platform); inspector=inspector or self._person(); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); count=int(issues) if issues is not None else random.randint(0,8); score=max(0,100-count*random.randint(7,14)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(300,1500),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"ctsi_{secrets.token_hex(4)}","inspection_code":f"SAFE-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"project_id":project.get("project_id"),"project_name":project.get("name"),"customer_id":project.get("customer_id"),"inspector_name":inspector,"date":day.isoformat(),"inspection_type":random.choice(["Daily Safety","Scaffolding","Lifting","Electrical","Fire Safety","PPE Compliance","Excavation","Working at Height"]),"workers_checked":random.randint(5,300),"issues_found":count,"findings":random.sample(["Missing helmet","Unsafe scaffold","No harness","Exposed cable","Blocked exit","Poor signage","Lifting plan missing","Housekeeping"],k=min(count,8)),"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Fix scaffold","Provide PPE","Isolate cable","Add signage","Update lifting plan","Housekeeping"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_inspection_days":random.choice([1,7,30]),"platform":platform,"project":project,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Inspection passed","PPE checked","Scaffold reviewed","Corrective action assigned"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate ConstructionTech Platform Invoice")
    def generate_constructiontech_platform_invoice(self,platform=None,subscription=None,equipment_rental=None,change_order=None,safety_inspection=None,project=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled construction technology invoice from subscriptions, rentals, change orders and inspections.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``subscription`` (default ``None``): Optional subscription value; the default or a generated value is used when omitted.
        - ``equipment_rental`` (default ``None``): Optional equipment rental value; the default or a generated value is used when omitted.
        - ``change_order`` (default ``None``): Optional change order value; the default or a generated value is used when omitted.
        - ``safety_inspection`` (default ``None``): Optional safety inspection value; the default or a generated value is used when omitted.
        - ``project`` (default ``None``): Optional project value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate ConstructionTech Platform Invoice |
        """
        platform=platform or self.generate_constructiontech_platform(); items=[]
        if subscription: items.append({"description":f"{subscription.get('plan','')} ({subscription.get('units',0)} units, {subscription.get('months',1)} months)","quantity":1,"unit_price":float(subscription.get("subtotal",0.0))})
        if equipment_rental: items.append({"description":f"Equipment rental: {equipment_rental.get('equipment_name','')} ({equipment_rental.get('units',0)} x {equipment_rental.get('days',0)} days)","quantity":1,"unit_price":float(equipment_rental.get("subtotal",0.0))})
        if change_order: items.append({"description":f"Change order: {change_order.get('title','')}","quantity":1,"unit_price":float(change_order.get("amount",0.0))})
        if safety_inspection: items.append({"description":f"Safety inspection: {safety_inspection.get('inspection_type','')}","quantity":1,"unit_price":float(safety_inspection.get("fee",0.0))})
        if not items and project: items.append({"description":f"Project platform fee: {project.get('name','')}","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        if not items: items.append({"description":"Construction technology platform subscription","quantity":1,"unit_price":float(self.PLANS["Starter"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"cti_{secrets.token_hex(4)}","invoice_number":f"INV-BLD-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Subscription included","Rental included","Safety inspection included"])}
        return self._merge_overrides(record,overrides)
