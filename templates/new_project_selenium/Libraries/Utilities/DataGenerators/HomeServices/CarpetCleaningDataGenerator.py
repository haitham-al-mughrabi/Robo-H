import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class CarpetCleaningDataGenerator:
    """Robot Framework library for carpet-cleaning test data: companies, technicians, customers, crews, inspections, quotes, jobs, warranties, maintenance visits and invoices.

    Generators are dynamic, derive quote and job totals from carpet areas, rooms and rates, warranty dates, inspection scores and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Carpet Cleaning Company | city=Riyadh |
    | ${quote}= | Generate Carpet Cleaning Quote | area_sqm=80 |
    | ${job}= | Generate Carpet Cleaning Job | hours=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SERVICE_TYPES=["Carpet Cleaning","Stain Removal","Deep Steam Cleaning","Pet Odor Treatment","Carpet Drying","Carpet Repair","Rug Cleaning","Upholstery Cleaning","Mattress Cleaning","Stain Protection","Carpet Installation","Carpet Removal"]
    FIBERS=["Wool","Nylon","Polyester","Polypropylene","Cotton","Silk","Blend","Jute"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["FreshCarpet","Al Noor Carpet Care","DeepClean","Gulf Carpet Works","SteamPro","Crescent Carpet","Desert Clean","Prime Carpet"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(CarpetCleaningDataGenerator.NAMES)} {random.choice(CarpetCleaningDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Carpet Cleaning Services")
    def get_carpet_cleaning_services(self):
        """Returns supported carpet cleaning service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Carpet Cleaning Services |
        """
        return list(self.SERVICE_TYPES)
    @keyword("Get Carpet Fibers")
    def get_carpet_fibers(self):
        """Returns supported carpet fiber types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Carpet Fibers |
        """
        return list(self.FIBERS)
    @keyword("Generate Carpet Cleaning Company")
    def generate_carpet_cleaning_company(self,name=None,city=None,status=None,overrides=None):
        """Generates a carpet cleaning company with crews, services, machines, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``technicians_count``, ``crews_count``, ``service_types``, ``fibers``, ``machines``, ``steam_extraction``, ``dry_cleaning``, ``pet_odor_treatment``, ``stain_protection``, ``upholstery_service``, ``free_inspection``, ``workmanship_warranty_years``, ``service_radius_km``, ``hourly_rate``, ``price_per_sqm_from``, ``price_per_sqm_to``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Carpet Cleaning Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"ccc_{secrets.token_hex(4)}","company_code":f"CPT-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"service_{secrets.token_hex(3)}@carpet.example.sa","website":f"https://www.carpet_{secrets.token_hex(2)}.example.sa","technicians_count":random.randint(2,100),"crews_count":random.randint(1,20),"service_types":random.sample(self.SERVICE_TYPES,k=random.randint(5,10)),"fibers":random.sample(self.FIBERS,k=random.randint(4,7)),"machines":random.randint(1,25),"steam_extraction":random.choice([True,True,True]),"dry_cleaning":random.choice([True,True,False]),"pet_odor_treatment":random.choice([True,True,False]),"stain_protection":random.choice([True,True,False]),"upholstery_service":random.choice([True,True,False]),"free_inspection":random.choice([True,True,False]),"workmanship_warranty_years":random.choice([1,2,5]),"service_radius_km":random.randint(10,150),"hourly_rate":round(random.uniform(100,320),2),"price_per_sqm_from":round(random.uniform(8,20),2),"price_per_sqm_to":round(random.uniform(25,60),2),"working_hours":random.choice(["07:00-19:00","08:00-18:00","07:00-22:00","Sun-Thu 08:00-19:00"]),"staff_count":random.randint(5,120),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1200),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","Steam extraction","Pet odor expert","Stain protection","Free inspection"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Carpet Technician")
    def generate_carpet_technician(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a carpet technician with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Carpet Technician |
        """
        company=company or self.generate_carpet_cleaning_company(); name=name or self._person()
        record={"technician_id":f"ctch_{secrets.token_hex(4)}","technician_code":f"CPT-T-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@technician.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Steam Cleaning","Stain Removal","Pet Odor","Rug Cleaning","Upholstery","Mattress","Drying","Repair"]),"certifications":random.sample(["Carpet Cleaning Level 1","Carpet Cleaning Level 2","IICRC Certification","First Aid","Chemical Safety","Pet Odor Treatment"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Motorbike"]),"tools":random.sample(["Steam extractor","Rotary brush","Wet vacuum","Drying fan","Stain kit","UV lamp","Moisture meter"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2500),"hourly_rate":round(random.uniform(80,280),2),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_leave","training","inactive"]),"notes":random.choice(["","Stain expert","Pet odor specialist","Bilingual","Fast dryer"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Carpet Customer")
    def generate_carpet_customer(self,company=None,name=None,property_type=None,status=None,overrides=None):
        """Generates a carpet customer with property type, address, room count, area, fiber and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``rooms_count``, ``area_sqm``, ``carpet_fiber``, ``carpet_color``, ``stains_count``, ``pet_odor``, ``last_cleaned_months_ago``, ``preferred_time``, ``access_instructions``, ``loyalty_points``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Carpet Customer |
        """
        company=company or self.generate_carpet_cleaning_company(); name=name or self._person()
        record={"customer_id":f"ctcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","property_type":property_type or random.choice(["Villa","Apartment","Apartment Building","Office","Warehouse","School","Hospital","Mosque","Hotel","Restaurant"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","buildings_count":random.randint(1,4),"rooms_count":random.randint(1,20),"area_sqm":round(random.uniform(20,600),1),"carpet_fiber":random.choice(company.get("fibers",self.FIBERS)),"carpet_color":random.choice(["Beige","Gray","Blue","Brown","White","Cream","Red","Green"]),"stains_count":random.randint(0,6),"pet_odor":random.choice([True,True,False]),"last_cleaned_months_ago":random.randint(1,36),"preferred_time":random.choice(["Morning","Afternoon","Evening","Any"]),"access_instructions":random.choice(["","Gate code provided","Call on arrival","Security desk","Parking available"]),"loyalty_points":random.randint(0,900),"company":company,"currency":"SAR","status":status or random.choice(["active","active","new","overdue","inactive"]),"notes":random.choice(["","Pet odor","Stain heavy","Annual cleaning","Office contract"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Carpet Cleaning Crew")
    def generate_carpet_cleaning_crew(self,company=None,name=None,leader=None,members=None,status=None,overrides=None):
        """Generates a carpet cleaning crew with leader, member count, skills, vehicle, capacity and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``leader`` (default ``None``): Optional leader value; the default or a generated value is used when omitted.
        - ``members`` (default ``None``): Optional members value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``crew_id``, ``crew_code``, ``company_id``, ``company_name``, ``name``, ``leader_name``, ``members_count``, ``member_names``, ``specialties``, ``vehicle``, ``equipment``, ``daily_capacity_sqm``, ``hourly_rate``, ``jobs_completed``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Carpet Cleaning Crew |
        """
        company=company or self.generate_carpet_cleaning_company(); leader=leader or self._person(); count=int(members) if members is not None else random.randint(2,8); name=name or f"Crew {random.choice(['A','B','C','D','Alpha','Bravo','Delta','North','South'])}-{random.randint(1,99)}"
        record={"crew_id":f"ctcw_{secrets.token_hex(4)}","crew_code":f"CREW-{random.randint(1000,9999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"leader_name":leader,"members_count":count,"member_names":[self._person() for _ in range(count)],"specialties":random.sample(company.get("service_types",self.SERVICE_TYPES),k=min(3,len(company.get("service_types",self.SERVICE_TYPES)))),"vehicle":random.choice(["Crew Van","Pickup Truck","Service Truck","Trailer"]),"equipment":random.sample(["Steam extractor","Rotary brush","Wet vacuum","Drying fans","Stain kit","Moisture meter"],k=random.randint(2,5)),"daily_capacity_sqm":round(random.uniform(60,400),1),"hourly_rate":round(random.uniform(200,700),2),"jobs_completed":random.randint(5,400),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["available","on_job","scheduled","training","inactive"]),"notes":random.choice(["","Large projects","Steam team","Pet odor specialists","Commercial ready"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Carpet Cleaning Inspection")
    def generate_carpet_cleaning_inspection(self,company=None,customer=None,technician=None,inspection_date=None,status=None,overrides=None):
        """Generates a carpet inspection with issues, cleanliness score, grade, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``date``, ``inspection_type``, ``carpet_fiber``, ``moisture_percent``, ``stains_count``, ``issues_found``, ``findings``, ``repair_estimate``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``customer``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Carpet Cleaning Inspection |
        """
        company=company or self.generate_carpet_cleaning_company(); customer=customer or self.generate_carpet_customer(company=company); technician=technician or self.generate_carpet_technician(company=company); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(80,300),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"ctsi_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"inspection_type":random.choice(["Pre-Cleaning","Stain Check","Fiber Check","Odor Check","Post-Cleaning","Warranty Claim"]),"carpet_fiber":customer.get("carpet_fiber"),"moisture_percent":round(random.uniform(5,22),1),"stains_count":random.randint(0,5),"issues_found":issues,"findings":random.sample(["Old stains","Pet odor","Frayed edges","Color fading","High moisture","Mold risk"],k=min(issues,6)),"repair_estimate":round(random.uniform(100,1800),2) if issues else 0.0,"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Deep steam clean","Treat pet odor","Stain treatment","Dry carpet","Repair edge"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"company":company,"customer":customer,"technician":technician,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Carpet inspected","Stain treatment advised","Odor treated","Carpet in good condition"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Carpet Cleaning Quote")
    def generate_carpet_cleaning_quote(self,company=None,customer=None,service_type=None,area_sqm=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a carpet cleaning quote with area, material, labor and treatment costs, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``area_sqm`` (default ``None``): Optional area in square metres.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``area_sqm``, ``price_per_sqm``, ``carpet_fiber``, ``material_cost``, ``labor_cost``, ``treatment_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_hours``, ``warranty_years``, ``stain_protection``, ``approved``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Carpet Cleaning Quote |
        """
        company=company or self.generate_carpet_cleaning_company(); customer=customer or self.generate_carpet_customer(company=company); service=service_type or random.choice(company.get("service_types",self.SERVICE_TYPES)); area=float(area_sqm) if area_sqm is not None else round(float(customer.get("area_sqm",60.0) or 60.0),1); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); rate=round(random.uniform(float(company.get("price_per_sqm_from",10.0)),float(company.get("price_per_sqm_to",45.0))),2); material=round(area*rate,2); labor=round(area*random.uniform(3,10),2); treatment=round(random.choice([0,30,75,120,200]),2); sub=round(material+labor+treatment,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); warranty=int(company.get("workmanship_warranty_years",1) or 1)
        record={"quote_id":f"ctq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service,"area_sqm":area,"price_per_sqm":rate,"carpet_fiber":customer.get("carpet_fiber"),"material_cost":material,"labor_cost":labor,"treatment_cost":treatment,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"estimated_hours":max(1,int(area/random.uniform(12,35))),"warranty_years":warranty,"stain_protection":random.choice([True,True,False]),"approved":random.choice([True,True,False]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Includes stain treatment","Warranty included","Valid for 14 days","Stain protection advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Carpet Cleaning Job")
    def generate_carpet_cleaning_job(self,company=None,quote=None,technician=None,crew=None,start_date=None,hours=None,status=None,overrides=None):
        """Generates a carpet cleaning job with schedule, crew, chemicals, labor, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``crew`` (default ``None``): Optional crew value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``technician_id``, ``technician_name``, ``crew_id``, ``crew_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``area_sqm``, ``material_cost``, ``labor_cost``, ``treatment_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``carpet_cleaned``, ``stains_removed``, ``deodorized``, ``drying_hours``, ``post_inspection_passed``, ``photos_count``, ``warranty_expiry``, ``company``, ``quote``, ``technician``, ``crew``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Carpet Cleaning Job |
        """
        company=company or self.generate_carpet_cleaning_company(); quote=quote or self.generate_carpet_cleaning_quote(company=company); technician=technician or self.generate_carpet_technician(company=company); crew=crew or self.generate_carpet_cleaning_crew(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=float(hours) if hours is not None else max(1.0,float(quote.get("estimated_hours",2) or 2)); material=round(float(quote.get("material_cost",0.0))*random.uniform(0.12,0.25),2); labor=round(float(technician.get("hourly_rate",140.0))*dur,2); treatment=round(float(quote.get("treatment_cost",0.0)),2); sub=round(material+labor+treatment,2); vat=round(sub*0.15,2); wy=int(quote.get("warranty_years",1) or 1)
        record={"job_id":f"ctj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"crew_id":crew.get("crew_id"),"crew_name":crew.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["07:00","08:00","09:00","10:00","13:00","15:00"]),"duration_hours":dur,"area_sqm":quote.get("area_sqm"),"material_cost":material,"labor_cost":labor,"treatment_cost":treatment,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"carpet_cleaned":random.choice([True,True,True]),"stains_removed":random.randint(0,int(quote.get("area_sqm",40) or 40)//20+1),"deodorized":random.choice([True,True,False]),"drying_hours":random.choice([2,3,4,6,8]),"post_inspection_passed":random.choice([True,True,False]),"photos_count":random.randint(0,12),"warranty_expiry":(day+timedelta(days=365*wy)).isoformat(),"company":company,"quote":quote,"technician":technician,"crew":crew,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Stains removed","Deodorized","Customer satisfied","Warranty issued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Carpet Cleaning Warranty")
    def generate_carpet_cleaning_warranty(self,company=None,quote=None,job=None,warranty_years=None,start_date=None,status=None,overrides=None):
        """Generates a carpet cleaning warranty with coverage, exclusions, dates, inspection and claim state.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``warranty_years`` (default ``None``): Optional duration/value for warranty years; generated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``warranty_id``, ``warranty_number``, ``company_id``, ``job_id``, ``customer_id``, ``customer_name``, ``service_type``, ``carpet_fiber``, ``warranty_years``, ``start_date``, ``end_date``, ``coverage``, ``exclusions``, ``transferable``, ``annual_inspection_required``, ``claim_active``, ``claim_description``, ``company``, ``quote``, ``job``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Carpet Cleaning Warranty |
        """
        company=company or self.generate_carpet_cleaning_company(); quote=quote or self.generate_carpet_cleaning_quote(company=company); job=job or self.generate_carpet_cleaning_job(company=company,quote=quote); years=int(warranty_years) if warranty_years is not None else int(quote.get("warranty_years",company.get("workmanship_warranty_years",1)) or 1); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        record={"warranty_id":f"ctw_{secrets.token_hex(4)}","warranty_number":f"WAR-{random.randint(100000,999999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"service_type":quote.get("service_type"),"carpet_fiber":quote.get("carpet_fiber"),"warranty_years":years,"start_date":day.isoformat(),"end_date":(day+timedelta(days=365*years)).isoformat(),"coverage":random.sample(["Workmanship","Stain reappearance","Odor","Drying","Fiber safety"],k=random.randint(2,4)),"exclusions":random.sample(["Acts of God","New stains","Physical damage","Unauthorized cleaning","Lack of maintenance"],k=random.randint(1,3)),"transferable":random.choice([True,True,False]),"annual_inspection_required":random.choice([True,True,False]),"claim_active":random.choice([False,False,True]),"claim_description":random.choice(["None","Stain returned","Odor returning","Edge fraying",None]),"company":company,"quote":quote,"job":job,"currency":"SAR","status":status or random.choice(["active","active","claim_open","expired","void"]),"notes":random.choice(["","Register on portal","Annual inspection advised","Keep receipt safe","Coverage active"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Carpet Cleaning Maintenance Visit")
    def generate_carpet_cleaning_maintenance_visit(self,company=None,job=None,quote=None,customer=None,visit_date=None,hours=None,status=None,overrides=None):
        """Generates a carpet cleaning maintenance visit with labor, materials, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_code``, ``company_id``, ``job_id``, ``customer_id``, ``customer_name``, ``date``, ``duration_hours``, ``visit_type``, ``material_cost``, ``labor_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``spot_cleaned``, ``deodorized``, ``customer_signoff``, ``next_service_months``, ``company``, ``job``, ``quote``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Carpet Cleaning Maintenance Visit |
        """
        company=company or self.generate_carpet_cleaning_company(); quote=quote or self.generate_carpet_cleaning_quote(company=company); job=job or self.generate_carpet_cleaning_job(company=company,quote=quote); customer=customer or quote.get("customer") or self.generate_carpet_customer(company=company); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3]); labor=round(float(company.get("hourly_rate",140.0))*dur,2); material=round(random.choice([0,30,60,120,250,400]),2); sub=round(labor+material,2); vat=round(sub*0.15,2)
        record={"visit_id":f"ctm_{secrets.token_hex(4)}","visit_code":f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"duration_hours":dur,"visit_type":random.choice(["Spot Cleaning","Stain Treatment","Deodorizing","Drying Check","Edge Repair","Annual Refresh"]),"material_cost":material,"labor_cost":labor,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"spot_cleaned":random.choice([True,True,False]),"deodorized":random.choice([True,True,False]),"customer_signoff":random.choice([True,True,False]),"next_service_months":random.choice([6,12,24]),"company":company,"job":job,"quote":quote,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Spot cleaned","Deodorized","Customer satisfied","Next service scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Carpet Cleaning Invoice")
    def generate_carpet_cleaning_invoice(self,company=None,quote=None,job=None,inspection=None,maintenance_visit=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled carpet cleaning invoice from quotes, jobs, inspections and maintenance visits.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``maintenance_visit`` (default ``None``): Optional maintenance visit value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Carpet Cleaning Invoice |
        """
        company=company or self.generate_carpet_cleaning_company(); items=[]
        if job: items.append({"description":f"{job.get('service_type','Carpet cleaning job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','Carpet cleaning quote')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if inspection: items.append({"description":f"Carpet inspection: {inspection.get('inspection_type','')}","quantity":1,"unit_price":float(inspection.get("fee",0.0))})
        if maintenance_visit: items.append({"description":f"Maintenance: {maintenance_visit.get('visit_type','')}","quantity":1,"unit_price":float(maintenance_visit.get("subtotal",0.0))})
        if not items: items.append({"description":"Carpet cleaning service","quantity":1,"unit_price":float(company.get("hourly_rate",140.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"cti_{secrets.token_hex(4)}","invoice_number":f"INV-CPT-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Inspection included","Maintenance included"])}
        return self._merge_overrides(record,overrides)
