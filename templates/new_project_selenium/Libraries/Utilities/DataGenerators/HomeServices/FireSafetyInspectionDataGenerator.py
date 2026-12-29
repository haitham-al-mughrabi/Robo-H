import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class FireSafetyInspectionDataGenerator:
    """Robot Framework library for fire-safety test data: companies, technicians, customers, crews, inspections, quotes, jobs, certificates, maintenance visits and invoices.

    Generators are dynamic, derive inspection grades, quote totals, job labor and material totals, certificate validity dates, maintenance visit totals, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Fire Safety Company | city=Riyadh |
    | ${quote}= | Generate Fire Safety Quote | equipment_count=8 |
    | ${inspection}= | Generate Fire Safety Inspection | issues=2 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SERVICES=["Fire Safety Inspection","Extinguisher Service","Alarm Testing","Sprinkler Inspection","Emergency Lighting","Fire Door Check","Hose Reel Service","Evacuation Drill","Smoke Detector Testing","Fire Risk Assessment","Suppression System","Safety Training"]
    EQUIPMENT=["Fire Extinguisher","Smoke Detector","Heat Detector","Sprinkler Head","Fire Hose Reel","Emergency Light","Fire Alarm Panel","Fire Door","Suppression Cylinder","Exit Sign"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["FireGuard","Al Noor Fire Safety","SafeGuard","Gulf Fire Services","Crescent Safety","Prime Fire","Desert Fire Safety","FreshSafety"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(FireSafetyInspectionDataGenerator.NAMES)} {random.choice(FireSafetyInspectionDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Fire Safety Services")
    def get_fire_safety_services(self):
        """Returns supported fire safety service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fire Safety Services |
        """
        return list(self.SERVICES)
    @keyword("Get Fire Safety Equipment")
    def get_fire_safety_equipment(self):
        """Returns supported fire safety equipment types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fire Safety Equipment |
        """
        return list(self.EQUIPMENT)
    @keyword("Generate Fire Safety Company")
    def generate_fire_safety_company(self,name=None,city=None,status=None,overrides=None):
        """Generates a fire safety company with crews, services, certifications, equipment and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``technicians_count``, ``crews_count``, ``service_types``, ``equipment_types``, ``emergency_24_7``, ``licensed``, ``civil_defense_approved``, ``extinguisher_service``, ``alarm_testing``, ``sprinkler_service``, ``suppression_service``, ``training_service``, ``evacuation_drills``, ``workmanship_warranty_months``, ``service_radius_km``, ``hourly_rate``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Safety Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"fsc_{secrets.token_hex(4)}","company_code":f"FIRE-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"service_{secrets.token_hex(3)}@firesafety.example.sa","website":f"https://www.firesafety_{secrets.token_hex(2)}.example.sa","technicians_count":random.randint(3,80),"crews_count":random.randint(1,15),"service_types":random.sample(self.SERVICES,k=random.randint(5,10)),"equipment_types":random.sample(self.EQUIPMENT,k=random.randint(5,9)),"emergency_24_7":random.choice([True,True,False]),"licensed":True,"civil_defense_approved":random.choice([True,True,False]),"extinguisher_service":random.choice([True,True,True]),"alarm_testing":random.choice([True,True,True]),"sprinkler_service":random.choice([True,True,False]),"suppression_service":random.choice([True,True,False]),"training_service":random.choice([True,True,False]),"evacuation_drills":random.choice([True,True,False]),"workmanship_warranty_months":random.choice([3,6,12]),"service_radius_km":random.randint(10,150),"hourly_rate":round(random.uniform(140,380),2),"working_hours":random.choice(["24/7","07:00-19:00","08:00-18:00","Emergency 24/7"]),"staff_count":random.randint(5,100),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1200),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","Civil defense approved","24/7 emergency","Sprinkler service","Safety training"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fire Safety Technician")
    def generate_fire_safety_technician(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a fire safety technician with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Safety Technician |
        """
        company=company or self.generate_fire_safety_company(); name=name or self._person()
        record={"technician_id":f"fst_{secrets.token_hex(4)}","technician_code":f"FIRE-T-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@technician.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Extinguisher Service","Alarm Systems","Sprinklers","Emergency Lighting","Fire Doors","Evacuation Planning","Suppression Systems","Risk Assessment"]),"certifications":random.sample(["Fire Safety Technician","NFPA Certification","First Aid","Electrical Safety","Confined Space","Safety Officer","Civil Defense Approved"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Motorbike"]),"tools":random.sample(["Pressure gauge","Smoke tester","Multimeter","Thermal camera","Torque wrench","Gas detector","Inspection tablet"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2000),"hourly_rate":round(random.uniform(110,350),2),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_call","on_leave","training","inactive"]),"notes":random.choice(["","NFPA certified","Emergency ready","Bilingual","Risk assessment trained"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fire Safety Customer")
    def generate_fire_safety_customer(self,company=None,name=None,property_type=None,status=None,overrides=None):
        """Generates a fire safety customer with property type, rooms, equipment count, risk and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``rooms_count``, ``floors_count``, ``floor_area_sqm``, ``occupants_count``, ``equipment_count``, ``equipment_types``, ``fire_risk_level``, ``sprinkler_system``, ``fire_alarm``, ``emergency_lights``, ``insurance_provider``, ``annual_inspection``, ``preferred_time``, ``access_instructions``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Safety Customer |
        """
        company=company or self.generate_fire_safety_company(); name=name or random.choice(["Al Noor Tower","Saudi Business Center","Gulf Residency","Crescent Mall","Falcon Hospital","Oasis Hotel","Cedar Plaza","Green Tower"])+" "+self._person(); equipment=random.randint(5,120)
        record={"customer_id":f"fscu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"contact_name":self._person(),"contact_email":f"facilities_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","property_type":property_type or random.choice(["Residential Tower","Office Tower","Mall","Hospital","Hotel","School","Warehouse","Factory"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","buildings_count":random.randint(1,5),"rooms_count":random.randint(2,200),"floors_count":random.randint(2,50),"floor_area_sqm":round(random.uniform(100,15000),1),"occupants_count":random.randint(5,1500),"equipment_count":equipment,"equipment_types":random.sample(self.EQUIPMENT,k=random.randint(2,5)),"fire_risk_level":random.choice(["Low","Medium","High","Critical"]),"sprinkler_system":random.choice([True,True,False]),"fire_alarm":random.choice([True,True,True]),"emergency_lights":random.choice([True,True,False]),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"annual_inspection":random.choice([True,True,False]),"preferred_time":random.choice(["Morning","Afternoon","Evening","Emergency"]),"access_instructions":random.choice(["","Security desk","Call on arrival","Service entrance","Parking available"]),"company":company,"currency":"SAR","status":status or random.choice(["active","active","new","contract","risk","inactive"]),"notes":random.choice(["","Annual inspection","Sprinkler system","Fire alarm check","Risk assessment due"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fire Safety Crew")
    def generate_fire_safety_crew(self,company=None,name=None,leader=None,members=None,status=None,overrides=None):
        """Generates a fire safety crew with leader, member count, skills, vehicle and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``leader`` (default ``None``): Optional leader value; the default or a generated value is used when omitted.
        - ``members`` (default ``None``): Optional members value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``crew_id``, ``crew_code``, ``company_id``, ``company_name``, ``name``, ``leader_name``, ``members_count``, ``member_names``, ``specialties``, ``vehicle``, ``equipment``, ``daily_capacity_buildings``, ``hourly_rate``, ``jobs_completed``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Safety Crew |
        """
        company=company or self.generate_fire_safety_company(); leader=leader or self._person(); count=int(members) if members is not None else random.randint(2,6); name=name or f"Crew {random.choice(['A','B','C','D','Alpha','Bravo','Delta','North','South'])}-{random.randint(1,99)}"
        record={"crew_id":f"fscw_{secrets.token_hex(4)}","crew_code":f"CREW-{random.randint(1000,9999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"leader_name":leader,"members_count":count,"member_names":[self._person() for _ in range(count)],"specialties":random.sample(company.get("service_types",self.SERVICES),k=min(3,len(company.get("service_types",self.SERVICES)))),"vehicle":random.choice(["Crew Van","Pickup Truck","Service Truck","Trailer"]),"equipment":random.sample(["Extinguisher refill kit","Smoke tester","Pressure gauge","Gas detector","Thermal camera","Sprinkler tools","Inspection tablet"],k=random.randint(2,5)),"daily_capacity_buildings":random.randint(2,20),"hourly_rate":round(random.uniform(220,700),2),"jobs_completed":random.randint(5,350),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["available","on_job","emergency","scheduled","training","inactive"]),"notes":random.choice(["","Emergency ready","Sprinkler certified","Commercial projects","Civil defense approved"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fire Safety Inspection")
    def generate_fire_safety_inspection(self,company=None,customer=None,technician=None,inspection_date=None,issues=None,status=None,overrides=None):
        """Generates a fire safety inspection with issues, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``issues`` (default ``None``): Optional issues value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``date``, ``inspection_type``, ``equipment_checked``, ``issues_found``, ``findings``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_inspection_days``, ``company``, ``customer``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Safety Inspection |
        """
        company=company or self.generate_fire_safety_company(); customer=customer or self.generate_fire_safety_customer(company=company); technician=technician or self.generate_fire_safety_technician(company=company); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); count=int(issues) if issues is not None else random.randint(0,6); score=max(0,100-count*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(200,700),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"fsi_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"inspection_type":random.choice(["Annual Fire Safety","Extinguisher Check","Alarm Test","Sprinkler Inspection","Emergency Lighting","Fire Door Inspection","Evacuation Drill","Risk Assessment"]),"equipment_checked":random.randint(1,max(1,int(customer.get("equipment_count",5) or 5))),"issues_found":count,"findings":random.sample(["Expired extinguisher","Blocked exit","Faulty alarm","Low pressure","Broken emergency light","Fire door not closing","Missing signage","Hose reel leak"],k=min(count,8)),"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Replace extinguisher","Clear exit","Service alarm","Refill system","Repair light","Adjust door","Add signage"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_inspection_days":random.choice([30,90,180,365]),"company":company,"customer":customer,"technician":technician,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Inspection passed","Extinguisher replaced","Alarm tested","Corrective action assigned"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fire Safety Quote")
    def generate_fire_safety_quote(self,company=None,customer=None,service_type=None,equipment_count=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a fire safety quote with equipment, materials, labor, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``equipment_count`` (default ``None``): Optional number of equipment items; randomized when omitted.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``equipment_count``, ``material_cost``, ``labor_cost``, ``equipment_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_hours``, ``warranty_months``, ``inspection_included``, ``certificate_included``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Safety Quote |
        """
        company=company or self.generate_fire_safety_company(); customer=customer or self.generate_fire_safety_customer(company=company); service=service_type or random.choice(company.get("service_types",self.SERVICES)); count=int(equipment_count) if equipment_count is not None else int(customer.get("equipment_count",5) or 5); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); material=round(count*random.uniform(90,350),2); labor=round(count*random.uniform(60,220),2); equipment=round(count*random.uniform(20,80),2); sub=round(material+labor+equipment,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); warranty=int(company.get("workmanship_warranty_months",6) or 6)
        record={"quote_id":f"fsq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service,"equipment_count":count,"material_cost":material,"labor_cost":labor,"equipment_cost":equipment,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"estimated_hours":max(1,int(count/random.uniform(2,6))),"warranty_months":warranty,"inspection_included":random.choice([True,True,True]),"certificate_included":random.choice([True,True,False]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Inspection included","Warranty included","Certificate included","Valid for 14 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fire Safety Job")
    def generate_fire_safety_job(self,company=None,quote=None,technician=None,crew=None,start_date=None,hours=None,status=None,overrides=None):
        """Generates a fire safety job with schedule, crew, materials, labor, VAT and total.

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
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``technician_id``, ``technician_name``, ``crew_id``, ``crew_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``equipment_count``, ``material_cost``, ``labor_cost``, ``equipment_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``system_shutdown``, ``fire_watch_required``, ``parts_replaced``, ``report_delivered``, ``warranty_expiry``, ``company``, ``quote``, ``technician``, ``crew``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Safety Job |
        """
        company=company or self.generate_fire_safety_company(); quote=quote or self.generate_fire_safety_quote(company=company); technician=technician or self.generate_fire_safety_technician(company=company); crew=crew or self.generate_fire_safety_crew(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=float(hours) if hours is not None else max(1.0,float(quote.get("estimated_hours",2) or 2)); material=round(float(quote.get("material_cost",0.0))*random.uniform(0.75,1.15),2); labor=round(float(technician.get("hourly_rate",160.0))*dur,2); equipment=round(float(quote.get("equipment_cost",0.0))*random.uniform(0.8,1.2),2); sub=round(material+labor+equipment,2); vat=round(sub*0.15,2); warranty=int(quote.get("warranty_months",6) or 6)
        record={"job_id":f"fsj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"crew_id":crew.get("crew_id"),"crew_name":crew.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["07:00","08:00","09:00","10:00","13:00","15:00"]),"duration_hours":dur,"equipment_count":quote.get("equipment_count"),"material_cost":material,"labor_cost":labor,"equipment_cost":equipment,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"system_shutdown":random.choice([False,False,True]),"fire_watch_required":random.choice([False,False,True]),"parts_replaced":random.randint(0,15),"report_delivered":random.choice([True,True,False]),"warranty_expiry":(day+timedelta(days=30*warranty)).isoformat(),"company":company,"quote":quote,"technician":technician,"crew":crew,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Parts replaced","System tested","Report delivered","Fire watch completed"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fire Safety Certificate")
    def generate_fire_safety_certificate(self,company=None,job=None,quote=None,customer=None,valid_months=None,start_date=None,status=None,overrides=None):
        """Generates a fire safety certificate with dates, coverage, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``valid_months`` (default ``None``): Optional duration/value for valid months; generated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``certificate_id``, ``certificate_number``, ``company_id``, ``job_id``, ``quote_id``, ``customer_id``, ``customer_name``, ``property_type``, ``start_date``, ``end_date``, ``valid_months``, ``equipment_count``, ``inspection_passed``, ``civil_defense_compliant``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``renewal_reminder_days``, ``company``, ``job``, ``quote``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Safety Certificate |
        """
        company=company or self.generate_fire_safety_company(); job=job or self.generate_fire_safety_job(company=company); quote=quote or job.get("quote") or self.generate_fire_safety_quote(company=company); customer=customer or job.get("customer") or self.generate_fire_safety_customer(company=company); months=int(valid_months) if valid_months is not None else random.choice([6,12,24]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); fee=round(random.uniform(250,900),2); vat=round(fee*0.15,2)
        record={"certificate_id":f"fscert_{secrets.token_hex(4)}","certificate_number":f"CERT-{random.randint(100000,999999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"quote_id":quote.get("quote_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"property_type":customer.get("property_type"),"start_date":day.isoformat(),"end_date":(day+timedelta(days=30*months)).isoformat(),"valid_months":months,"equipment_count":quote.get("equipment_count"),"inspection_passed":True,"civil_defense_compliant":True,"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"renewal_reminder_days":30,"company":company,"job":job,"quote":quote,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","void"]),"notes":random.choice(["","Certificate issued","Compliance verified","Renewal reminder set","Civil defense approved"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fire Safety Maintenance Visit")
    def generate_fire_safety_maintenance_visit(self,company=None,job=None,customer=None,visit_date=None,hours=None,status=None,overrides=None):
        """Generates a fire safety maintenance visit with labor, materials, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_code``, ``company_id``, ``job_id``, ``customer_id``, ``customer_name``, ``date``, ``duration_hours``, ``visit_type``, ``material_cost``, ``labor_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``equipment_checked``, ``faults_found``, ``customer_signoff``, ``next_service_months``, ``company``, ``job``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Safety Maintenance Visit |
        """
        company=company or self.generate_fire_safety_company(); job=job or self.generate_fire_safety_job(company=company); customer=customer or job.get("customer") or self.generate_fire_safety_customer(company=company); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3,4]); labor=round(float(company.get("hourly_rate",180.0))*dur,2); material=round(random.choice([0,100,200,350,500,750]),2); sub=round(labor+material,2); vat=round(sub*0.15,2)
        record={"visit_id":f"fsv_{secrets.token_hex(4)}","visit_code":f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"duration_hours":dur,"visit_type":random.choice(["Monthly Check","Quarterly Check","Annual Check","Extinguisher Service","Alarm Test","Emergency Light Check","Sprinkler Test","Emergency Callback"]),"material_cost":material,"labor_cost":labor,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"equipment_checked":random.randint(1,max(1,int(customer.get("equipment_count",5) or 5))),"faults_found":random.randint(0,4),"customer_signoff":random.choice([True,True,False]),"next_service_months":random.choice([1,3,6]),"company":company,"job":job,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Visit completed","Faults logged","Customer signoff","Next service scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fire Safety Company Invoice")
    def generate_fire_safety_company_invoice(self,company=None,quote=None,job=None,inspection=None,certificate=None,maintenance_visit=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled fire safety invoice from quotes, jobs, inspections, certificates and visits.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``certificate`` (default ``None``): Optional certificate value; the default or a generated value is used when omitted.
        - ``maintenance_visit`` (default ``None``): Optional maintenance visit value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fire Safety Company Invoice |
        """
        company=company or self.generate_fire_safety_company(); items=[]
        if job: items.append({"description":f"{job.get('service_type','Fire safety job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','Fire safety quote')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if inspection: items.append({"description":f"Inspection: {inspection.get('inspection_type','')}","quantity":1,"unit_price":float(inspection.get("fee",0.0))})
        if certificate: items.append({"description":f"Fire safety certificate ({certificate.get('valid_months',1)} months)","quantity":1,"unit_price":float(certificate.get("fee",0.0))})
        if maintenance_visit: items.append({"description":f"Maintenance visit: {maintenance_visit.get('visit_type','')}","quantity":1,"unit_price":float(maintenance_visit.get("subtotal",0.0))})
        if not items: items.append({"description":"Fire safety service","quantity":1,"unit_price":float(company.get("hourly_rate",180.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"fsi2_{secrets.token_hex(4)}","invoice_number":f"INV-FIRE-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Certificate included","Maintenance visit included"])}
        return self._merge_overrides(record,overrides)
