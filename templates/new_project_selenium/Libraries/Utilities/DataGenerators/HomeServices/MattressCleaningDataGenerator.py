import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class MattressCleaningDataGenerator:
    """Robot Framework library for mattress-cleaning test data: companies, technicians, customers, crews, inspections, quotes, jobs, warranties, maintenance visits and invoices.

    Generators are dynamic, derive quote and job totals from mattress counts and rates, warranty dates, inspection scores and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Mattress Cleaning Company | city=Riyadh |
    | ${quote}= | Generate Mattress Cleaning Quote | mattress_count=2 |
    | ${job}= | Generate Mattress Cleaning Job | hours=2 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SERVICE_TYPES=["Mattress Cleaning","Deep Steam Cleaning","Stain Removal","Dust Mite Treatment","Odor Treatment","Sanitizing","Drying","Mattress Protection","Upholstery Cleaning","Pillow Cleaning","Sofa Cleaning","Mattress Inspection"]
    SIZES=["Single","Double","Queen","King","Super King"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["FreshBed","Al Noor Mattress Care","SleepClean","Gulf Mattress Works","SteamPro","Crescent Cleaning","Desert Fresh","Prime Mattress"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(MattressCleaningDataGenerator.NAMES)} {random.choice(MattressCleaningDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Mattress Cleaning Services")
    def get_mattress_cleaning_services(self):
        """Returns supported mattress cleaning service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Mattress Cleaning Services |
        """
        return list(self.SERVICE_TYPES)
    @keyword("Get Mattress Sizes")
    def get_mattress_sizes(self):
        """Returns supported mattress sizes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Mattress Sizes |
        """
        return list(self.SIZES)
    @keyword("Generate Mattress Cleaning Company")
    def generate_mattress_cleaning_company(self,name=None,city=None,status=None,overrides=None):
        """Generates a mattress cleaning company with crews, services, machines, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``technicians_count``, ``crews_count``, ``service_types``, ``sizes``, ``machines``, ``steam_extraction``, ``uv_treatment``, ``dust_mite_treatment``, ``stain_protection``, ``pillow_cleaning``, ``upholstery_service``, ``free_inspection``, ``workmanship_warranty_years``, ``service_radius_km``, ``hourly_rate``, ``price_per_mattress_from``, ``price_per_mattress_to``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mattress Cleaning Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"mcc_{secrets.token_hex(4)}","company_code":f"MAT-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"service_{secrets.token_hex(3)}@mattress.example.sa","website":f"https://www.mattress_{secrets.token_hex(2)}.example.sa","technicians_count":random.randint(2,80),"crews_count":random.randint(1,15),"service_types":random.sample(self.SERVICE_TYPES,k=random.randint(5,10)),"sizes":list(self.SIZES),"machines":random.randint(1,20),"steam_extraction":random.choice([True,True,True]),"uv_treatment":random.choice([True,True,False]),"dust_mite_treatment":random.choice([True,True,False]),"stain_protection":random.choice([True,True,False]),"pillow_cleaning":random.choice([True,True,False]),"upholstery_service":random.choice([True,True,False]),"free_inspection":random.choice([True,True,False]),"workmanship_warranty_years":random.choice([1,2,5]),"service_radius_km":random.randint(10,150),"hourly_rate":round(random.uniform(100,320),2),"price_per_mattress_from":round(random.uniform(60,140),2),"price_per_mattress_to":round(random.uniform(160,380),2),"working_hours":random.choice(["07:00-19:00","08:00-18:00","07:00-22:00","Sun-Thu 08:00-19:00"]),"staff_count":random.randint(5,100),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1200),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","Dust mite treatment","UV sanitizing","Free inspection","Stain protection"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Mattress Technician")
    def generate_mattress_technician(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a mattress technician with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mattress Technician |
        """
        company=company or self.generate_mattress_cleaning_company(); name=name or self._person()
        record={"technician_id":f"mtch_{secrets.token_hex(4)}","technician_code":f"MAT-T-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@technician.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Mattress Cleaning","Stain Removal","Dust Mite","Odor","Sanitizing","Upholstery","Pillows","Drying"]),"certifications":random.sample(["Mattress Cleaning Level 1","Mattress Cleaning Level 2","IICRC Certification","First Aid","Chemical Safety","UV Treatment"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Motorbike"]),"tools":random.sample(["Steam extractor","UV lamp","Wet vacuum","Drying fan","Stain kit","Dust mite spray","Moisture meter"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2200),"hourly_rate":round(random.uniform(80,280),2),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_leave","training","inactive"]),"notes":random.choice(["","Stain expert","Dust mite specialist","Bilingual","Fast dryer"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Mattress Customer")
    def generate_mattress_customer(self,company=None,name=None,property_type=None,status=None,overrides=None):
        """Generates a mattress customer with property type, address, mattress count, sizes and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``mattress_count``, ``size``, ``sizes``, ``stains_count``, ``dust_mite``, ``pet_odor``, ``last_cleaned_months_ago``, ``preferred_time``, ``access_instructions``, ``loyalty_points``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mattress Customer |
        """
        company=company or self.generate_mattress_cleaning_company(); name=name or self._person()
        record={"customer_id":f"mtcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","property_type":property_type or random.choice(["Villa","Apartment","Hotel","Staff Housing","Hospital","Office","Furnished Apartment","Resort"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","buildings_count":random.randint(1,4),"mattress_count":random.randint(1,12),"size":random.choice(company.get("sizes",self.SIZES)),"sizes":random.sample(company.get("sizes",self.SIZES),k=min(len(company.get("sizes",self.SIZES)), random.randint(1,3))),"stains_count":random.randint(0,6),"dust_mite":random.choice([True,True,False]),"pet_odor":random.choice([True,True,False]),"last_cleaned_months_ago":random.randint(1,36),"preferred_time":random.choice(["Morning","Afternoon","Evening","Any"]),"access_instructions":random.choice(["","Gate code provided","Call on arrival","Security desk","Parking available"]),"loyalty_points":random.randint(0,900),"company":company,"currency":"SAR","status":status or random.choice(["active","active","new","overdue","inactive"]),"notes":random.choice(["","Dust mite concern","Stain heavy","Hotel contract","Annual cleaning"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Mattress Cleaning Crew")
    def generate_mattress_cleaning_crew(self,company=None,name=None,leader=None,members=None,status=None,overrides=None):
        """Generates a mattress cleaning crew with leader, member count, skills, vehicle, capacity and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``leader`` (default ``None``): Optional leader value; the default or a generated value is used when omitted.
        - ``members`` (default ``None``): Optional members value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``crew_id``, ``crew_code``, ``company_id``, ``company_name``, ``name``, ``leader_name``, ``members_count``, ``member_names``, ``specialties``, ``vehicle``, ``equipment``, ``daily_capacity_mattresses``, ``hourly_rate``, ``jobs_completed``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mattress Cleaning Crew |
        """
        company=company or self.generate_mattress_cleaning_company(); leader=leader or self._person(); count=int(members) if members is not None else random.randint(2,8); name=name or f"Crew {random.choice(['A','B','C','D','Alpha','Bravo','Delta','North','South'])}-{random.randint(1,99)}"
        record={"crew_id":f"mtcw_{secrets.token_hex(4)}","crew_code":f"CREW-{random.randint(1000,9999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"leader_name":leader,"members_count":count,"member_names":[self._person() for _ in range(count)],"specialties":random.sample(company.get("service_types",self.SERVICE_TYPES),k=min(3,len(company.get("service_types",self.SERVICE_TYPES)))),"vehicle":random.choice(["Crew Van","Pickup Truck","Service Truck","Trailer"]),"equipment":random.sample(["Steam extractors","UV lamps","Wet vacuums","Drying fans","Stain kits","Moisture meters"],k=random.randint(2,5)),"daily_capacity_mattresses":random.randint(4,30),"hourly_rate":round(random.uniform(200,650),2),"jobs_completed":random.randint(5,350),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["available","on_job","scheduled","training","inactive"]),"notes":random.choice(["","Hotel projects","UV team","Dust mite specialists","Fast drying"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Mattress Cleaning Inspection")
    def generate_mattress_cleaning_inspection(self,company=None,customer=None,technician=None,inspection_date=None,status=None,overrides=None):
        """Generates a mattress inspection with issues, cleanliness score, grade, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``date``, ``inspection_type``, ``mattress_size``, ``moisture_percent``, ``stains_count``, ``issues_found``, ``findings``, ``repair_estimate``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``customer``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mattress Cleaning Inspection |
        """
        company=company or self.generate_mattress_cleaning_company(); customer=customer or self.generate_mattress_customer(company=company); technician=technician or self.generate_mattress_technician(company=company); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(80,280),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"mtsi_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"inspection_type":random.choice(["Pre-Cleaning","Stain Check","Dust Mite Check","Odor Check","Post-Cleaning","Warranty Claim"]),"mattress_size":customer.get("size"),"moisture_percent":round(random.uniform(5,20),1),"stains_count":random.randint(0,5),"issues_found":issues,"findings":random.sample(["Sweat stains","Dust mites","Pet odor","Yellowing","Mold risk","Sagging"],k=min(issues,6)),"repair_estimate":round(random.uniform(80,1200),2) if issues else 0.0,"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Deep steam clean","Dust mite treatment","Odor treatment","UV sanitizing","Flip mattress"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"company":company,"customer":customer,"technician":technician,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Mattress inspected","Dust mite treatment advised","Odor treated","Mattress in good condition"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Mattress Cleaning Quote")
    def generate_mattress_cleaning_quote(self,company=None,customer=None,service_type=None,mattress_count=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a mattress cleaning quote with mattress count, material, labor and treatment costs, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``mattress_count`` (default ``None``): Optional number of mattress items; randomized when omitted.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``mattress_count``, ``price_per_mattress``, ``material_cost``, ``labor_cost``, ``treatment_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_hours``, ``warranty_years``, ``stain_protection``, ``approved``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mattress Cleaning Quote |
        """
        company=company or self.generate_mattress_cleaning_company(); customer=customer or self.generate_mattress_customer(company=company); service=service_type or random.choice(company.get("service_types",self.SERVICE_TYPES)); count=int(mattress_count) if mattress_count is not None else int(customer.get("mattress_count",1) or 1); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); rate=round(random.uniform(float(company.get("price_per_mattress_from",80.0)),float(company.get("price_per_mattress_to",300.0))),2); material=round(count*rate,2); labor=round(count*random.uniform(30,80),2); treatment=round(count*random.choice([0,20,40,60,90]),2); sub=round(material+labor+treatment,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); warranty=int(company.get("workmanship_warranty_years",1) or 1)
        record={"quote_id":f"mtq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service,"mattress_count":count,"price_per_mattress":rate,"material_cost":material,"labor_cost":labor,"treatment_cost":treatment,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"estimated_hours":max(1,int(count*random.uniform(0.8,1.8))),"warranty_years":warranty,"stain_protection":random.choice([True,True,False]),"approved":random.choice([True,True,False]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Includes dust mite treatment","Warranty included","Valid for 14 days","Stain protection advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Mattress Cleaning Job")
    def generate_mattress_cleaning_job(self,company=None,quote=None,technician=None,crew=None,start_date=None,hours=None,status=None,overrides=None):
        """Generates a mattress cleaning job with schedule, crew, chemicals, labor, VAT and total.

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
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``technician_id``, ``technician_name``, ``crew_id``, ``crew_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``mattress_count``, ``material_cost``, ``labor_cost``, ``treatment_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``mattresses_cleaned``, ``stains_removed``, ``dust_mite_treated``, ``uv_sanitized``, ``drying_hours``, ``post_inspection_passed``, ``photos_count``, ``warranty_expiry``, ``company``, ``quote``, ``technician``, ``crew``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mattress Cleaning Job |
        """
        company=company or self.generate_mattress_cleaning_company(); quote=quote or self.generate_mattress_cleaning_quote(company=company); technician=technician or self.generate_mattress_technician(company=company); crew=crew or self.generate_mattress_cleaning_crew(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=float(hours) if hours is not None else max(1.0,float(quote.get("estimated_hours",2) or 2)); material=round(float(quote.get("material_cost",0.0))*random.uniform(0.12,0.25),2); labor=round(float(technician.get("hourly_rate",140.0))*dur,2); treatment=round(float(quote.get("treatment_cost",0.0)),2); sub=round(material+labor+treatment,2); vat=round(sub*0.15,2); wy=int(quote.get("warranty_years",1) or 1)
        record={"job_id":f"mtj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"crew_id":crew.get("crew_id"),"crew_name":crew.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:00","13:00","15:00"]),"duration_hours":dur,"mattress_count":quote.get("mattress_count"),"material_cost":material,"labor_cost":labor,"treatment_cost":treatment,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"mattresses_cleaned":random.choice([True,True,True]),"stains_removed":random.randint(0,int(quote.get("mattress_count",1) or 1)+1),"dust_mite_treated":random.choice([True,True,False]),"uv_sanitized":random.choice([True,True,False]),"drying_hours":random.choice([2,3,4,6]),"post_inspection_passed":random.choice([True,True,False]),"photos_count":random.randint(0,12),"warranty_expiry":(day+timedelta(days=365*wy)).isoformat(),"company":company,"quote":quote,"technician":technician,"crew":crew,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Stains removed","UV sanitized","Customer satisfied","Warranty issued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Mattress Cleaning Warranty")
    def generate_mattress_cleaning_warranty(self,company=None,quote=None,job=None,warranty_years=None,start_date=None,status=None,overrides=None):
        """Generates a mattress cleaning warranty with coverage, exclusions, dates, inspection and claim state.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``warranty_years`` (default ``None``): Optional duration/value for warranty years; generated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``warranty_id``, ``warranty_number``, ``company_id``, ``job_id``, ``customer_id``, ``customer_name``, ``service_type``, ``warranty_years``, ``start_date``, ``end_date``, ``coverage``, ``exclusions``, ``transferable``, ``annual_inspection_required``, ``claim_active``, ``claim_description``, ``company``, ``quote``, ``job``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Mattress Cleaning Warranty |
        """
        company=company or self.generate_mattress_cleaning_company(); quote=quote or self.generate_mattress_cleaning_quote(company=company); job=job or self.generate_mattress_cleaning_job(company=company,quote=quote); years=int(warranty_years) if warranty_years is not None else int(quote.get("warranty_years",company.get("workmanship_warranty_years",1)) or 1); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        record={"warranty_id":f"mtw_{secrets.token_hex(4)}","warranty_number":f"WAR-{random.randint(100000,999999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"service_type":quote.get("service_type"),"warranty_years":years,"start_date":day.isoformat(),"end_date":(day+timedelta(days=365*years)).isoformat(),"coverage":random.sample(["Workmanship","Stain reappearance","Odor","Dust mites","Drying"],k=random.randint(2,4)),"exclusions":random.sample(["Acts of God","New stains","Physical damage","Unauthorized cleaning","Lack of maintenance"],k=random.randint(1,3)),"transferable":random.choice([True,True,False]),"annual_inspection_required":random.choice([True,True,False]),"claim_active":random.choice([False,False,True]),"claim_description":random.choice(["None","Stain returned","Odor returning","Dust mite reaction",None]),"company":company,"quote":quote,"job":job,"currency":"SAR","status":status or random.choice(["active","active","claim_open","expired","void"]),"notes":random.choice(["","Register on portal","Annual inspection advised","Keep receipt safe","Coverage active"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Mattress Cleaning Maintenance Visit")
    def generate_mattress_cleaning_maintenance_visit(self,company=None,job=None,quote=None,customer=None,visit_date=None,hours=None,status=None,overrides=None):
        """Generates a mattress cleaning maintenance visit with labor, materials, VAT and total.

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
        | ${result}= | Generate Mattress Cleaning Maintenance Visit |
        """
        company=company or self.generate_mattress_cleaning_company(); quote=quote or self.generate_mattress_cleaning_quote(company=company); job=job or self.generate_mattress_cleaning_job(company=company,quote=quote); customer=customer or quote.get("customer") or self.generate_mattress_customer(company=company); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3]); labor=round(float(company.get("hourly_rate",140.0))*dur,2); material=round(random.choice([0,30,60,120,250,400]),2); sub=round(labor+material,2); vat=round(sub*0.15,2)
        record={"visit_id":f"mtm_{secrets.token_hex(4)}","visit_code":f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"duration_hours":dur,"visit_type":random.choice(["Spot Cleaning","Stain Treatment","Deodorizing","Dust Mite Refresh","Drying Check","Annual Refresh"]),"material_cost":material,"labor_cost":labor,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"spot_cleaned":random.choice([True,True,False]),"deodorized":random.choice([True,True,False]),"customer_signoff":random.choice([True,True,False]),"next_service_months":random.choice([6,12,24]),"company":company,"job":job,"quote":quote,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Spot cleaned","Deodorized","Customer satisfied","Next service scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Mattress Cleaning Invoice")
    def generate_mattress_cleaning_invoice(self,company=None,quote=None,job=None,inspection=None,maintenance_visit=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled mattress cleaning invoice from quotes, jobs, inspections and maintenance visits.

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
        | ${result}= | Generate Mattress Cleaning Invoice |
        """
        company=company or self.generate_mattress_cleaning_company(); items=[]
        if job: items.append({"description":f"{job.get('service_type','Mattress cleaning job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','Mattress cleaning quote')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if inspection: items.append({"description":f"Mattress inspection: {inspection.get('inspection_type','')}","quantity":1,"unit_price":float(inspection.get("fee",0.0))})
        if maintenance_visit: items.append({"description":f"Maintenance: {maintenance_visit.get('visit_type','')}","quantity":1,"unit_price":float(maintenance_visit.get("subtotal",0.0))})
        if not items: items.append({"description":"Mattress cleaning service","quantity":1,"unit_price":float(company.get("hourly_rate",140.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"mti_{secrets.token_hex(4)}","invoice_number":f"INV-MAT-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Inspection included","Maintenance included"])}
        return self._merge_overrides(record,overrides)
