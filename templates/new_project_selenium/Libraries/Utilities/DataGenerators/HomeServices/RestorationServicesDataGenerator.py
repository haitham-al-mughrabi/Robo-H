import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class RestorationServicesDataGenerator:
    """Robot Framework library for property-restoration test data: companies, technicians, customers, crews, inspections, quotes, jobs, drying records, warranties and invoices.

    Generators are dynamic, derive inspection grades, quote totals, job labor and material totals, drying duration and moisture goals, warranty expiry dates, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Restoration Company | city=Riyadh |
    | ${quote}= | Generate Restoration Quote | service_type=Water Damage Restoration |
    | ${job}= | Generate Restoration Job | hours=6 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SERVICES=["Water Damage Restoration","Fire Damage Restoration","Mold Remediation","Storm Damage Repair","Flood Cleanup","Smoke Odor Removal","Sewage Cleanup","Biohazard Cleanup","Contents Restoration","Reconstruction","Carpet Drying","Basement Waterproofing"]
    DAMAGE_TYPES=["Water","Fire","Mold","Storm","Flood","Smoke","Sewage","Biohazard","Hail","Wind"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["RestorePro","Al Noor Restoration","DryFast","Gulf Restoration","Crescent Emergency","Prime Restore","Desert Recovery","FreshStart Restoration"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(RestorationServicesDataGenerator.NAMES)} {random.choice(RestorationServicesDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Restoration Services")
    def get_restoration_services(self):
        """Returns supported restoration service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Restoration Services |
        """
        return list(self.SERVICES)
    @keyword("Get Restoration Damage Types")
    def get_restoration_damage_types(self):
        """Returns supported property damage types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Restoration Damage Types |
        """
        return list(self.DAMAGE_TYPES)
    @keyword("Generate Restoration Company")
    def generate_restoration_company(self,name=None,city=None,status=None,overrides=None):
        """Generates a restoration company with crews, services, certifications, equipment and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``technicians_count``, ``crews_count``, ``service_types``, ``damage_types``, ``emergency_24_7``, ``insurance_approved``, ``water_extraction``, ``mold_certification``, ``fire_restoration``, ``reconstruction_service``, ``contents_storage``, ``drying_equipment_count``, ``workmanship_warranty_years``, ``service_radius_km``, ``hourly_rate``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Restoration Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"rsc_{secrets.token_hex(4)}","company_code":f"RST-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"help_{secrets.token_hex(3)}@restoration.example.sa","website":f"https://www.restore_{secrets.token_hex(2)}.example.sa","technicians_count":random.randint(3,90),"crews_count":random.randint(1,16),"service_types":random.sample(self.SERVICES,k=random.randint(5,10)),"damage_types":random.sample(self.DAMAGE_TYPES,k=random.randint(4,8)),"emergency_24_7":random.choice([True,True,True]),"insurance_approved":random.choice([True,True,False]),"water_extraction":random.choice([True,True,True]),"mold_certification":random.choice([True,True,False]),"fire_restoration":random.choice([True,True,False]),"reconstruction_service":random.choice([True,True,False]),"contents_storage":random.choice([True,True,False]),"drying_equipment_count":random.randint(5,120),"workmanship_warranty_years":random.choice([1,2,5]),"service_radius_km":random.randint(10,180),"hourly_rate":round(random.uniform(140,380),2),"working_hours":random.choice(["24/7","07:00-19:00","08:00-18:00","Emergency 24/7"]),"staff_count":random.randint(5,120),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1200),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","24/7 emergency","Insurance approved","Mold certified","Contents storage"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Restoration Technician")
    def generate_restoration_technician(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a restoration technician with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``equipment``, ``jobs_completed``, ``hourly_rate``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Restoration Technician |
        """
        company=company or self.generate_restoration_company(); name=name or self._person()
        record={"technician_id":f"rst_{secrets.token_hex(4)}","technician_code":f"RST-T-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@technician.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Water Extraction","Mold Remediation","Fire Restoration","Smoke Odor","Flood Cleanup","Structural Drying","Contents Restoration","Reconstruction"]),"certifications":random.sample(["IICRC WRT","IICRC ASD","IICRC AMRT","Fire Restoration","First Aid","Confined Space","OSHA Safety"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Trailer"]),"equipment":random.sample(["Air movers","Dehumidifiers","Water extractor","Moisture meter","Thermal camera","HEPA scrubber","Ozone machine"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2000),"hourly_rate":round(random.uniform(110,340),2),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_call","on_leave","training","inactive"]),"notes":random.choice(["","Mold certified","Drying expert","Bilingual","Emergency response"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Restoration Customer")
    def generate_restoration_customer(self,company=None,name=None,property_type=None,status=None,overrides=None):
        """Generates a restoration customer with property type, damage details, insurance and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``rooms_count``, ``area_sqm``, ``damage_type``, ``damage_sources``, ``water_level_cm``, ``active_leak``, ``mold_present``, ``insurance_provider``, ``claim_number``, ``emergency_contact``, ``preferred_time``, ``access_instructions``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Restoration Customer |
        """
        company=company or self.generate_restoration_company(); name=name or self._person()
        record={"customer_id":f"rstcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","property_type":property_type or random.choice(["Villa","Apartment","Office","School","Hospital","Hotel","Factory","Warehouse","Restaurant"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","buildings_count":random.randint(1,4),"rooms_count":random.randint(2,80),"area_sqm":round(random.uniform(60,3000),1),"damage_type":random.choice(self.DAMAGE_TYPES),"damage_sources":random.sample(self.DAMAGE_TYPES,k=random.randint(1,4)),"water_level_cm":round(random.uniform(0,60),1),"active_leak":random.choice([True,True,False]),"mold_present":random.choice([True,False]),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"claim_number":f"CLM-{random.randint(10000,99999)}","emergency_contact":self._person(),"preferred_time":random.choice(["Morning","Afternoon","Evening","Emergency"]),"access_instructions":random.choice(["","Gate code provided","Call on arrival","Security desk","Parking available"]),"company":company,"currency":"SAR","status":status or random.choice(["active","new","emergency","restoring","completed","inactive"]),"notes":random.choice(["","Insurance claim","Water damage","Mold concern","Emergency call"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Restoration Crew")
    def generate_restoration_crew(self,company=None,name=None,leader=None,members=None,status=None,overrides=None):
        """Generates a restoration crew with leader, member count, equipment, capacity and status.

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
        | ${result}= | Generate Restoration Crew |
        """
        company=company or self.generate_restoration_company(); leader=leader or self._person(); count=int(members) if members is not None else random.randint(2,7); name=name or f"Crew {random.choice(['A','B','C','D','Alpha','Bravo','Delta','North','South'])}-{random.randint(1,99)}"
        record={"crew_id":f"rstcw_{secrets.token_hex(4)}","crew_code":f"CREW-{random.randint(1000,9999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"leader_name":leader,"members_count":count,"member_names":[self._person() for _ in range(count)],"specialties":random.sample(company.get("service_types",self.SERVICES),k=min(3,len(company.get("service_types",self.SERVICES)))),"vehicle":random.choice(["Crew Van","Pickup Truck","Service Truck","Trailer"]),"equipment":random.sample(["Air movers","Dehumidifiers","Water extractors","HEPA scrubbers","Ozone machines","Thermal cameras","Moisture meters"],k=random.randint(2,5)),"daily_capacity_sqm":random.randint(50,600),"hourly_rate":round(random.uniform(220,750),2),"jobs_completed":random.randint(5,350),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["available","on_job","emergency","scheduled","training","inactive"]),"notes":random.choice(["","Emergency ready","Mold team","Commercial projects","Water extraction"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Restoration Inspection")
    def generate_restoration_inspection(self,company=None,customer=None,technician=None,inspection_date=None,status=None,overrides=None):
        """Generates a restoration inspection with moisture, issues, score, grade, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``date``, ``inspection_type``, ``moisture_percent``, ``humidity_percent``, ``affected_sqm``, ``issues_found``, ``findings``, ``repair_estimate``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``customer``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Restoration Inspection |
        """
        company=company or self.generate_restoration_company(); customer=customer or self.generate_restoration_customer(company=company); technician=technician or self.generate_restoration_technician(company=company); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(150,500),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"rsti_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"inspection_type":random.choice(["Water Damage","Mold","Fire Damage","Storm Damage","Moisture Mapping","Pre-Restoration","Post-Restoration"]),"moisture_percent":round(random.uniform(8,45),1),"humidity_percent":round(random.uniform(25,85),1),"affected_sqm":round(random.uniform(5,400),1),"issues_found":issues,"findings":random.sample(["High moisture","Visible mold","Water staining","Damaged drywall","Wet insulation","Smoke odor","Structural damage"],k=min(issues,7)),"repair_estimate":round(random.uniform(200,9000),2) if issues else 0.0,"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Water extraction","Structural drying","Mold remediation","Replace drywall","Odor treatment"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"company":company,"customer":customer,"technician":technician,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Moisture mapped","Mold concern","Drying advised","Further inspection recommended"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Restoration Quote")
    def generate_restoration_quote(self,company=None,customer=None,service_type=None,rooms_count=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a restoration quote with rooms, materials, labor, equipment, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``rooms_count`` (default ``None``): Optional number of rooms items; randomized when omitted.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``rooms_count``, ``material_cost``, ``labor_cost``, ``equipment_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_days``, ``warranty_years``, ``insurance_claim``, ``approved``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Restoration Quote |
        """
        company=company or self.generate_restoration_company(); customer=customer or self.generate_restoration_customer(company=company); service=service_type or random.choice(company.get("service_types",self.SERVICES)); rooms=int(rooms_count) if rooms_count is not None else int(customer.get("rooms_count",4) or 4); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); material=round(rooms*random.uniform(120,600),2); labor=round(rooms*random.uniform(90,420),2); equipment=round(rooms*random.uniform(50,250),2); sub=round(material+labor+equipment,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); warranty=int(company.get("workmanship_warranty_years",1) or 1)
        record={"quote_id":f"rstq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service,"rooms_count":rooms,"material_cost":material,"labor_cost":labor,"equipment_cost":equipment,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"estimated_days":max(1,int(rooms/random.uniform(2,6))),"warranty_years":warranty,"insurance_claim":random.choice([True,True,False]),"approved":random.choice([True,True,False]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Insurance claim","Warranty included","Valid for 14 days","Equipment included"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Restoration Job")
    def generate_restoration_job(self,company=None,quote=None,technician=None,crew=None,start_date=None,hours=None,status=None,overrides=None):
        """Generates a restoration job with schedule, crew, materials, labor, equipment, VAT and total.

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
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``technician_id``, ``technician_name``, ``crew_id``, ``crew_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``rooms_count``, ``material_cost``, ``labor_cost``, ``equipment_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``water_extracted``, ``equipment_on_site``, ``air_movers_count``, ``dehumidifiers_count``, ``report_delivered``, ``warranty_expiry``, ``company``, ``quote``, ``technician``, ``crew``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Restoration Job |
        """
        company=company or self.generate_restoration_company(); quote=quote or self.generate_restoration_quote(company=company); technician=technician or self.generate_restoration_technician(company=company); crew=crew or self.generate_restoration_crew(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=float(hours) if hours is not None else max(1.0,float(quote.get("estimated_days",2) or 2)*4.0); material=round(float(quote.get("material_cost",0.0))*random.uniform(0.75,1.15),2); labor=round((float(technician.get("hourly_rate",160.0))+float(crew.get("hourly_rate",220.0))/max(1,int(crew.get("members_count",3) or 3)))*dur,2); equipment=round(float(quote.get("equipment_cost",0.0))*random.uniform(0.8,1.2),2); sub=round(material+labor+equipment,2); vat=round(sub*0.15,2); wy=int(quote.get("warranty_years",1) or 1)
        record={"job_id":f"rstj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"crew_id":crew.get("crew_id"),"crew_name":crew.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["07:00","08:00","09:00","10:00","13:00","15:00"]),"duration_hours":dur,"rooms_count":quote.get("rooms_count"),"material_cost":material,"labor_cost":labor,"equipment_cost":equipment,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"water_extracted":random.choice([True,True,True]),"equipment_on_site":True,"air_movers_count":random.randint(2,20),"dehumidifiers_count":random.randint(1,8),"report_delivered":random.choice([True,True,False]),"warranty_expiry":(day+timedelta(days=365*wy)).isoformat(),"company":company,"quote":quote,"technician":technician,"crew":crew,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Water extracted","Equipment on site","Dehumidifiers running","Report delivered"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Restoration Drying Record")
    def generate_restoration_drying_record(self,company=None,job=None,technician=None,record_date=None,day_number=None,moisture_before=None,moisture_after=None,equipment_hours=None,status=None,overrides=None):
        """Generates a drying record with moisture readings, dry goal, equipment hours, cost, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``record_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``day_number`` (default ``None``): Optional day number value; the default or a generated value is used when omitted.
        - ``moisture_before`` (default ``None``): Optional moisture before value; the default or a generated value is used when omitted.
        - ``moisture_after`` (default ``None``): Optional moisture after value; the default or a generated value is used when omitted.
        - ``equipment_hours`` (default ``None``): Optional duration/value for equipment hours; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``record_id``, ``record_code``, ``company_id``, ``job_id``, ``customer_id``, ``technician_id``, ``technician_name``, ``date``, ``day_number``, ``moisture_before_percent``, ``moisture_after_percent``, ``target_moisture_percent``, ``moisture_drop_percent``, ``dry_goal_met``, ``equipment_hours``, ``equipment_on_site``, ``air_movers_count``, ``dehumidifiers_count``, ``temperature_c``, ``relative_humidity_percent``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``job``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Restoration Drying Record |
        """
        company=company or self.generate_restoration_company(); job=job or self.generate_restoration_job(company=company); technician=technician or self.generate_restoration_technician(company=company); day=date.fromisoformat(str(record_date)) if record_date else self._date_from_days(0); num=int(day_number) if day_number is not None else random.randint(1,7); before=float(moisture_before) if moisture_before is not None else round(random.uniform(20,45),1); target=round(random.uniform(8,12),1); after=float(moisture_after) if moisture_after is not None else round(max(target,random.uniform(8,before)),1); hrs=float(equipment_hours) if equipment_hours is not None else random.choice([6,8,12,24]); cost=round(hrs*float(company.get("hourly_rate",180.0))*0.35,2); vat=round(cost*0.15,2)
        record={"record_id":f"rstd_{secrets.token_hex(4)}","record_code":f"DRY-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":job.get("customer_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"day_number":num,"moisture_before_percent":before,"moisture_after_percent":after,"target_moisture_percent":target,"moisture_drop_percent":round(before-after,1),"dry_goal_met":after<=target,"equipment_hours":hrs,"equipment_on_site":random.choice([True,True,True]),"air_movers_count":random.randint(2,20),"dehumidifiers_count":random.randint(1,8),"temperature_c":round(random.uniform(20,32),1),"relative_humidity_percent":round(random.uniform(30,65),1),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"company":company,"job":job,"technician":technician,"currency":"SAR","status":status or random.choice(["recorded","recorded","monitoring","goal_met","completed"]),"notes":random.choice(["","Drying progressing","Goal met","Continue drying","Equipment checked"])}
        if after>target: record["dry_goal_met"]=False
        return self._merge_overrides(record,overrides)
    @keyword("Generate Restoration Warranty")
    def generate_restoration_warranty(self,company=None,job=None,quote=None,customer=None,warranty_years=None,start_date=None,status=None,overrides=None):
        """Generates a restoration warranty with coverage, dates, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``warranty_years`` (default ``None``): Optional duration/value for warranty years; generated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``warranty_id``, ``warranty_number``, ``company_id``, ``job_id``, ``quote_id``, ``customer_id``, ``customer_name``, ``service_type``, ``start_date``, ``end_date``, ``warranty_years``, ``coverage_amount``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``covers_labor``, ``covers_materials``, ``covers_mold_return``, ``transferable``, ``company``, ``job``, ``quote``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Restoration Warranty |
        """
        company=company or self.generate_restoration_company(); job=job or self.generate_restoration_job(company=company); quote=quote or job.get("quote") or self.generate_restoration_quote(company=company); customer=customer or job.get("customer") or self.generate_restoration_customer(company=company); years=int(warranty_years) if warranty_years is not None else int(company.get("workmanship_warranty_years",1) or 1); day=date.fromisoformat(str(start_date)) if start_date else (self._date_from_days(0)); sub=round(float(quote.get("subtotal",0.0))*random.uniform(0.03,0.06),2); vat=round(sub*0.15,2)
        record={"warranty_id":f"rstw_{secrets.token_hex(4)}","warranty_number":f"WAR-{random.randint(100000,999999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"quote_id":quote.get("quote_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"service_type":quote.get("service_type"),"start_date":day.isoformat(),"end_date":(day+timedelta(days=365*years)).isoformat(),"warranty_years":years,"coverage_amount":round(float(quote.get("subtotal",0.0)),2),"fee":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"covers_labor":True,"covers_materials":random.choice([True,True,False]),"covers_mold_return":random.choice([True,True,False]),"transferable":random.choice([True,False]),"company":company,"job":job,"quote":quote,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","pending","expired","void"]),"notes":random.choice(["","Warranty issued","Covers labor","Covers mold return","Transferable"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Restoration Invoice")
    def generate_restoration_invoice(self,company=None,quote=None,job=None,inspection=None,drying_record=None,warranty=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled restoration invoice from quotes, jobs, inspections, drying records and warranties.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``drying_record`` (default ``None``): Optional drying record value; the default or a generated value is used when omitted.
        - ``warranty`` (default ``None``): Optional warranty value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Restoration Invoice |
        """
        company=company or self.generate_restoration_company(); items=[]
        if job: items.append({"description":f"{job.get('service_type','Restoration job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','Restoration quote')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if inspection: items.append({"description":f"Inspection: {inspection.get('inspection_type','')}","quantity":1,"unit_price":float(inspection.get("fee",0.0))})
        if drying_record: items.append({"description":f"Drying record day {drying_record.get('day_number',0)} ({drying_record.get('equipment_hours',0)}h)","quantity":1,"unit_price":float(drying_record.get("cost",0.0))})
        if warranty: items.append({"description":f"Restoration warranty ({warranty.get('warranty_years',1)} years)","quantity":1,"unit_price":float(warranty.get("fee",0.0))})
        if not items: items.append({"description":"Restoration service","quantity":1,"unit_price":float(company.get("hourly_rate",160.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"rsti2_{secrets.token_hex(4)}","invoice_number":f"INV-RST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Insurance"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Insurance claim included","Warranty included"])}
        return self._merge_overrides(record,overrides)
