import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class PressureWashingDataGenerator:
    """Robot Framework library for pressure-washing test data: companies, technicians, customers, crews, inspections, quotes, jobs, warranties, maintenance visits and invoices.

    Generators are dynamic, derive inspection grades, quote totals, job labor and material totals, warranty expiry dates, maintenance visit totals, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Pressure Washing Company | city=Riyadh |
    | ${quote}= | Generate Pressure Washing Quote | area_sqm=120 |
    | ${job}= | Generate Pressure Washing Job | hours=4 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SERVICES=["Driveway Cleaning","Patio Cleaning","Roof Cleaning","Deck Cleaning","Fence Cleaning","Sidewalk Cleaning","Pool Deck Cleaning","Garage Floor Cleaning","Wall Cleaning","Brick Cleaning","Gutter Cleaning","Commercial Cleaning"]
    SURFACES=["Concrete","Stone","Brick","Wood","Tile","Pavers","Asphalt","Stucco","Metal","Vinyl"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["WashPro","Al Noor Pressure Washing","CleanBlast","Gulf Exterior Care","Crescent Wash","Prime Clean","Desert Wash","FreshSurface"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(PressureWashingDataGenerator.NAMES)} {random.choice(PressureWashingDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Pressure Washing Services")
    def get_pressure_washing_services(self):
        """Returns supported pressure washing services.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pressure Washing Services |
        """
        return list(self.SERVICES)
    @keyword("Get Pressure Washing Surfaces")
    def get_pressure_washing_surfaces(self):
        """Returns supported pressure washing surface types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pressure Washing Surfaces |
        """
        return list(self.SURFACES)
    @keyword("Generate Pressure Washing Company")
    def generate_pressure_washing_company(self,name=None,city=None,status=None,overrides=None):
        """Generates a pressure washing company with crews, services, equipment, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``technicians_count``, ``crews_count``, ``service_types``, ``surfaces``, ``soft_wash_service``, ``roof_cleaning``, ``commercial_service``, ``water_recovery``, ``eco_friendly_detergent``, ``hot_water``, ``surface_cleaner``, ``workmanship_warranty_months``, ``service_radius_km``, ``hourly_rate``, ``price_per_sqm``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pressure Washing Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"pwc_{secrets.token_hex(4)}","company_code":f"PRS-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"help_{secrets.token_hex(3)}@pressurewash.example.sa","website":f"https://www.wash_{secrets.token_hex(2)}.example.sa","technicians_count":random.randint(3,70),"crews_count":random.randint(1,12),"service_types":random.sample(self.SERVICES,k=random.randint(5,10)),"surfaces":random.sample(self.SURFACES,k=random.randint(4,8)),"soft_wash_service":random.choice([True,True,False]),"roof_cleaning":random.choice([True,True,False]),"commercial_service":random.choice([True,True,False]),"water_recovery":random.choice([True,True,False]),"eco_friendly_detergent":random.choice([True,True,True]),"hot_water":random.choice([True,True,False]),"surface_cleaner":random.choice([True,True,True]),"workmanship_warranty_months":random.choice([1,3,6]),"service_radius_km":random.randint(10,150),"hourly_rate":round(random.uniform(120,340),2),"price_per_sqm":round(random.uniform(2,8),2),"working_hours":random.choice(["07:00-19:00","08:00-18:00","07:00-20:00","Sun-Thu 08:00-19:00"]),"staff_count":random.randint(5,90),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1200),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","Soft wash","Roof cleaning","Eco detergent","Commercial projects"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pressure Washing Technician")
    def generate_pressure_washing_technician(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a pressure washing technician with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``equipment``, ``jobs_completed``, ``hourly_rate``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pressure Washing Technician |
        """
        company=company or self.generate_pressure_washing_company(); name=name or self._person()
        record={"technician_id":f"pwt_{secrets.token_hex(4)}","technician_code":f"PRS-T-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@technician.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Driveway Cleaning","Roof Cleaning","Patio Cleaning","Deck Cleaning","Soft Washing","Gutter Cleaning","Commercial Cleaning","Surface Restoration"]),"certifications":random.sample(["Pressure Washing Certification","Roof Cleaning","First Aid","Working at Height","Chemical Safety","Electrical Safety"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Trailer"]),"equipment":random.sample(["Pressure washer","Surface cleaner","Rotary nozzle","Soft wash pump","Water recovery unit","Extension wand","Detergent tank"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2000),"hourly_rate":round(random.uniform(100,300),2),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_call","on_leave","training","inactive"]),"notes":random.choice(["","Roof certified","Bilingual","Soft wash expert","Emergency ready"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pressure Washing Customer")
    def generate_pressure_washing_customer(self,company=None,name=None,property_type=None,status=None,overrides=None):
        """Generates a pressure washing customer with property type, surfaces, area, concerns and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``surface_types``, ``total_area_sqm``, ``stories_count``, ``roof_access``, ``water_source``, ``drain_access``, ``concerns``, ``preferred_time``, ``access_instructions``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pressure Washing Customer |
        """
        company=company or self.generate_pressure_washing_company(); name=name or self._person()
        record={"customer_id":f"pwcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","property_type":property_type or random.choice(["Villa","Apartment","Office","School","Hospital","Hotel","Factory","Warehouse","Restaurant"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","buildings_count":random.randint(1,4),"surface_types":random.sample(self.SURFACES,k=random.randint(1,4)),"total_area_sqm":round(random.uniform(20,1500),1),"stories_count":random.randint(1,5),"roof_access":random.choice([True,True,False]),"water_source":random.choice(["Municipal","Tank","Well"]),"drain_access":random.choice([True,True,False]),"concerns":random.sample(["Dirt","Mold","Stains","Oil","Moss","Gum","Salt","Algae"],k=random.randint(1,4)),"preferred_time":random.choice(["Morning","Afternoon","Evening","Any"]),"access_instructions":random.choice(["","Gate code provided","Call on arrival","Security desk","Parking available"]),"company":company,"currency":"SAR","status":status or random.choice(["active","active","new","contract","inactive"]),"notes":random.choice(["","Driveway project","Roof cleaning","Commercial property","Annual cleaning"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pressure Washing Crew")
    def generate_pressure_washing_crew(self,company=None,name=None,leader=None,members=None,status=None,overrides=None):
        """Generates a pressure washing crew with leader, member count, skills, vehicle and status.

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
        | ${result}= | Generate Pressure Washing Crew |
        """
        company=company or self.generate_pressure_washing_company(); leader=leader or self._person(); count=int(members) if members is not None else random.randint(2,6); name=name or f"Crew {random.choice(['A','B','C','D','Alpha','Bravo','Delta','North','South'])}-{random.randint(1,99)}"
        record={"crew_id":f"pwcw_{secrets.token_hex(4)}","crew_code":f"CREW-{random.randint(1000,9999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"leader_name":leader,"members_count":count,"member_names":[self._person() for _ in range(count)],"specialties":random.sample(company.get("service_types",self.SERVICES),k=min(3,len(company.get("service_types",self.SERVICES)))),"vehicle":random.choice(["Crew Van","Pickup Truck","Service Truck","Trailer"]),"equipment":random.sample(["Pressure washers","Surface cleaners","Rotary nozzles","Soft wash pumps","Water recovery units","Extension wands","Detergent tanks"],k=random.randint(2,5)),"daily_capacity_sqm":random.randint(100,1200),"hourly_rate":round(random.uniform(220,650),2),"jobs_completed":random.randint(5,350),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["available","on_job","scheduled","training","inactive"]),"notes":random.choice(["","Roof team","Commercial projects","Soft wash ready","Water recovery"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pressure Washing Inspection")
    def generate_pressure_washing_inspection(self,company=None,customer=None,technician=None,inspection_date=None,status=None,overrides=None):
        """Generates a pressure washing inspection with issues, score, grade, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``date``, ``inspection_type``, ``surface_types``, ``area_sqm``, ``issues_found``, ``findings``, ``repair_estimate``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``customer``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pressure Washing Inspection |
        """
        company=company or self.generate_pressure_washing_company(); customer=customer or self.generate_pressure_washing_customer(company=company); technician=technician or self.generate_pressure_washing_technician(company=company); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(120,450),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"pwi_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"inspection_type":random.choice(["Surface Inspection","Roof Inspection","Mold Assessment","Stain Assessment","Pre-Cleaning Survey","Post-Cleaning Check"]),"surface_types":customer.get("surface_types",["Concrete"]),"area_sqm":customer.get("total_area_sqm"),"issues_found":issues,"findings":random.sample(["Heavy dirt","Mold growth","Oil stains","Moss","Algae","Paint damage","Loose joints","Water pooling"],k=min(issues,8)),"repair_estimate":round(random.uniform(150,4000),2) if issues else 0.0,"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Soft wash","Surface cleaning","Mold treatment","Degreaser","Roof cleaning","Seal surface"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"company":company,"customer":customer,"technician":technician,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Surface inspected","Mold noted","Soft wash advised","Cleaning plan prepared"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pressure Washing Quote")
    def generate_pressure_washing_quote(self,company=None,customer=None,service_type=None,area_sqm=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a pressure washing quote with area, materials, labor, equipment, discount, VAT and total.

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
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``area_sqm``, ``surface_types``, ``material_cost``, ``labor_cost``, ``equipment_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_hours``, ``warranty_months``, ``water_recovery_included``, ``eco_detergent_included``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pressure Washing Quote |
        """
        company=company or self.generate_pressure_washing_company(); customer=customer or self.generate_pressure_washing_customer(company=company); service=service_type or random.choice(company.get("service_types",self.SERVICES)); area=float(area_sqm) if area_sqm is not None else float(customer.get("total_area_sqm",80.0) or 80.0); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); material=round(area*random.uniform(1.5,4.5),2); labor=round(area*random.uniform(2,6),2); equipment=round(area*random.uniform(0.8,2.5),2); sub=round(material+labor+equipment,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); warranty=int(company.get("workmanship_warranty_months",1) or 1)
        record={"quote_id":f"pwq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service,"area_sqm":area,"surface_types":customer.get("surface_types",["Concrete"]),"material_cost":material,"labor_cost":labor,"equipment_cost":equipment,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"estimated_hours":max(1,int(area/random.uniform(25,80))),"warranty_months":warranty,"water_recovery_included":random.choice([True,True,False]),"eco_detergent_included":random.choice([True,True,True]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Warranty included","Eco detergent","Water recovery included","Valid for 14 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pressure Washing Job")
    def generate_pressure_washing_job(self,company=None,quote=None,technician=None,crew=None,start_date=None,hours=None,status=None,overrides=None):
        """Generates a pressure washing job with schedule, crew, materials, labor, equipment, VAT and total.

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
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``technician_id``, ``technician_name``, ``crew_id``, ``crew_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``area_sqm``, ``material_cost``, ``labor_cost``, ``equipment_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``water_recovery_used``, ``surfaces_cleaned``, ``before_after_photos``, ``customer_signoff``, ``warranty_expiry``, ``company``, ``quote``, ``technician``, ``crew``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pressure Washing Job |
        """
        company=company or self.generate_pressure_washing_company(); quote=quote or self.generate_pressure_washing_quote(company=company); technician=technician or self.generate_pressure_washing_technician(company=company); crew=crew or self.generate_pressure_washing_crew(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=float(hours) if hours is not None else max(1.0,float(quote.get("estimated_hours",2) or 2)); material=round(float(quote.get("material_cost",0.0))*random.uniform(0.8,1.15),2); labor=round(float(technician.get("hourly_rate",160.0))*dur,2); equipment=round(float(quote.get("equipment_cost",0.0))*random.uniform(0.85,1.15),2); sub=round(material+labor+equipment,2); vat=round(sub*0.15,2); wy=int(quote.get("warranty_months",1) or 1)
        record={"job_id":f"pwj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"crew_id":crew.get("crew_id"),"crew_name":crew.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["07:00","08:00","09:00","10:00","13:00","15:00"]),"duration_hours":dur,"area_sqm":quote.get("area_sqm"),"material_cost":material,"labor_cost":labor,"equipment_cost":equipment,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"water_recovery_used":quote.get("water_recovery_included",False),"surfaces_cleaned":quote.get("surface_types",["Concrete"]),"before_after_photos":random.choice([True,True,False]),"customer_signoff":random.choice([True,True,False]),"warranty_expiry":(day+timedelta(days=30*wy)).isoformat(),"company":company,"quote":quote,"technician":technician,"crew":crew,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Area cleaned","Photos uploaded","Customer signoff","Warranty issued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pressure Washing Warranty")
    def generate_pressure_washing_warranty(self,company=None,job=None,quote=None,customer=None,warranty_months=None,start_date=None,status=None,overrides=None):
        """Generates a pressure washing warranty with dates, coverage, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``warranty_months`` (default ``None``): Optional duration/value for warranty months; generated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``warranty_id``, ``warranty_number``, ``company_id``, ``job_id``, ``quote_id``, ``customer_id``, ``customer_name``, ``service_type``, ``start_date``, ``end_date``, ``warranty_months``, ``coverage_amount``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``covers_labor``, ``covers_return_stains``, ``transferable``, ``company``, ``job``, ``quote``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pressure Washing Warranty |
        """
        company=company or self.generate_pressure_washing_company(); job=job or self.generate_pressure_washing_job(company=company); quote=quote or job.get("quote") or self.generate_pressure_washing_quote(company=company); customer=customer or job.get("customer") or self.generate_pressure_washing_customer(company=company); months=int(warranty_months) if warranty_months is not None else random.choice([1,3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); fee=round(random.uniform(100,400),2); vat=round(fee*0.15,2)
        record={"warranty_id":f"pww_{secrets.token_hex(4)}","warranty_number":f"WAR-{random.randint(100000,999999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"quote_id":quote.get("quote_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"service_type":quote.get("service_type"),"start_date":day.isoformat(),"end_date":(day+timedelta(days=30*months)).isoformat(),"warranty_months":months,"coverage_amount":round(float(quote.get("subtotal",0.0)),2),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"covers_labor":True,"covers_return_stains":random.choice([True,True,False]),"transferable":random.choice([True,False]),"company":company,"job":job,"quote":quote,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","void"]),"notes":random.choice(["","Warranty issued","Covers labor","Covers return stains","Transferable"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pressure Washing Maintenance Visit")
    def generate_pressure_washing_maintenance_visit(self,company=None,job=None,customer=None,visit_date=None,hours=None,status=None,overrides=None):
        """Generates a pressure washing maintenance visit with labor, materials, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_code``, ``company_id``, ``job_id``, ``customer_id``, ``customer_name``, ``date``, ``duration_hours``, ``visit_type``, ``material_cost``, ``labor_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``areas_cleaned``, ``customer_signoff``, ``next_service_months``, ``company``, ``job``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pressure Washing Maintenance Visit |
        """
        company=company or self.generate_pressure_washing_company(); job=job or self.generate_pressure_washing_job(company=company); customer=customer or job.get("customer") or self.generate_pressure_washing_customer(company=company); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3]); labor=round(float(company.get("hourly_rate",160.0))*dur,2); material=round(random.choice([0,80,150,250,400]),2); sub=round(labor+material,2); vat=round(sub*0.15,2)
        record={"visit_id":f"pwv_{secrets.token_hex(4)}","visit_code":f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"duration_hours":dur,"visit_type":random.choice(["Annual Refresh","Surface Touch-up","Mold Treatment","Stain Treatment","Roof Check","Gutter Cleaning","Commercial Maintenance"]),"material_cost":material,"labor_cost":labor,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"areas_cleaned":random.sample(self.SURFACES,k=random.randint(1,3)),"customer_signoff":random.choice([True,True,False]),"next_service_months":random.choice([3,6,12]),"company":company,"job":job,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Visit completed","Touch-up done","Mold treated","Next service scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pressure Washing Company Invoice")
    def generate_pressure_washing_company_invoice(self,company=None,quote=None,job=None,inspection=None,warranty=None,maintenance_visit=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled pressure washing invoice from quotes, jobs, inspections, warranties and maintenance visits.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``warranty`` (default ``None``): Optional warranty value; the default or a generated value is used when omitted.
        - ``maintenance_visit`` (default ``None``): Optional maintenance visit value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pressure Washing Company Invoice |
        """
        company=company or self.generate_pressure_washing_company(); items=[]
        if job: items.append({"description":f"{job.get('service_type','Pressure washing job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','Pressure washing quote')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if inspection: items.append({"description":f"Inspection: {inspection.get('inspection_type','')}","quantity":1,"unit_price":float(inspection.get("fee",0.0))})
        if warranty: items.append({"description":f"Warranty ({warranty.get('warranty_months',1)} months)","quantity":1,"unit_price":float(warranty.get("fee",0.0))})
        if maintenance_visit: items.append({"description":f"Maintenance visit: {maintenance_visit.get('visit_type','')}","quantity":1,"unit_price":float(maintenance_visit.get("subtotal",0.0))})
        if not items: items.append({"description":"Pressure washing service","quantity":1,"unit_price":float(company.get("hourly_rate",160.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"pwi2_{secrets.token_hex(4)}","invoice_number":f"INV-PRS-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Warranty included","Maintenance visit included"])}
        return self._merge_overrides(record,overrides)
