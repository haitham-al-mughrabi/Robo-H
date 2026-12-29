import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class RadonTestingDataGenerator:
    """Robot Framework library for radon-testing test data: companies, technicians, customers, crews, inspections, quotes, testing jobs, lab results, mitigation certificates and invoices.

    Generators are dynamic, derive quote and job totals, lab result flags and risk levels, certificate validity dates, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Radon Testing Company | city=Riyadh |
    | ${result}= | Generate Radon Lab Result | radon_bq_m3=180 |
    | ${quote}= | Generate Radon Quote | rooms_count=6 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SERVICES=["Short-Term Radon Test","Long-Term Radon Test","Radon Inspection","Mitigation System Design","Mitigation Installation","Mitigation Maintenance","Air Quality Check","Real Estate Radon Test","School Radon Survey","Well Water Radon Test","Crawlspace Testing","Basement Testing"]
    TEST_TYPES=["Charcoal Canister","Alpha Track","Electret Ion","Continuous Monitor","CR-39 Detector","Digital Radon Monitor","Grab Sample","Long-Term Detector"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["RadonCheck","Al Noor Radon","SafeAir Radon","Gulf Radon Services","Crescent Radon","Prime Radon","Desert Radon Lab","FreshAir Radon"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(RadonTestingDataGenerator.NAMES)} {random.choice(RadonTestingDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Radon Services")
    def get_radon_services(self):
        """Returns supported radon testing and mitigation services.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Radon Services |
        """
        return list(self.SERVICES)
    @keyword("Get Radon Test Types")
    def get_radon_test_types(self):
        """Returns supported radon test device types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Radon Test Types |
        """
        return list(self.TEST_TYPES)
    @keyword("Generate Radon Testing Company")
    def generate_radon_testing_company(self,name=None,city=None,status=None,overrides=None):
        """Generates a radon testing company with crews, services, devices, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``technicians_count``, ``crews_count``, ``service_types``, ``test_types``, ``accredited_lab``, ``continuous_monitors``, ``mitigation_service``, ``real_estate_service``, ``school_service``, ``water_testing``, ``calibrated_devices``, ``workmanship_warranty_years``, ``service_radius_km``, ``hourly_rate``, ``test_price_from``, ``mitigation_from``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radon Testing Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"rdc_{secrets.token_hex(4)}","company_code":f"RAD-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"test_{secrets.token_hex(3)}@radon.example.sa","website":f"https://www.radon_{secrets.token_hex(2)}.example.sa","technicians_count":random.randint(2,60),"crews_count":random.randint(1,12),"service_types":random.sample(self.SERVICES,k=random.randint(5,10)),"test_types":random.sample(self.TEST_TYPES,k=random.randint(4,7)),"accredited_lab":random.choice([True,True,False]),"continuous_monitors":random.choice([True,True,False]),"mitigation_service":random.choice([True,True,True]),"real_estate_service":random.choice([True,True,False]),"school_service":random.choice([True,True,False]),"water_testing":random.choice([True,True,False]),"calibrated_devices":True,"workmanship_warranty_years":random.choice([1,2,5]),"service_radius_km":random.randint(10,180),"hourly_rate":round(random.uniform(120,360),2),"test_price_from":round(random.uniform(150,450),2),"mitigation_from":round(random.uniform(1500,6000),2),"working_hours":random.choice(["07:00-19:00","08:00-18:00","24 hours","Sun-Thu 08:00-19:00"]),"staff_count":random.randint(5,100),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1200),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","Accredited lab","Mitigation service","Real estate testing","Continuous monitors"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radon Technician")
    def generate_radon_technician(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a radon technician with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radon Technician |
        """
        company=company or self.generate_radon_testing_company(); name=name or self._person()
        record={"technician_id":f"rdt_{secrets.token_hex(4)}","technician_code":f"RAD-T-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@technician.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Short-Term Testing","Long-Term Testing","Mitigation Design","Mitigation Installation","Real Estate Testing","School Surveys","Water Radon","Air Quality"]),"certifications":random.sample(["Radon Measurement","Radon Mitigation","First Aid","Indoor Air Quality","Electrical Safety","Confined Space","Safety Officer"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Motorbike"]),"tools":random.sample(["Radon monitor","Charcoal canisters","Moisture meter","Air pump","Electrical tester","Bore scope","Inspection tablet"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2000),"hourly_rate":round(random.uniform(110,330),2),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_call","on_leave","training","inactive"]),"notes":random.choice(["","Mitigation certified","Bilingual","Lab trained","Real estate specialist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radon Customer")
    def generate_radon_customer(self,company=None,name=None,property_type=None,status=None,overrides=None):
        """Generates a radon customer with property type, basement details, rooms, risk and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``rooms_count``, ``floors_count``, ``basement``, ``crawlspace``, ``area_sqm``, ``occupants``, ``heating_type``, ``ventilation``, ``water_source``, ``previous_test``, ``concerns``, ``preferred_time``, ``access_instructions``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radon Customer |
        """
        company=company or self.generate_radon_testing_company(); name=name or self._person()
        record={"customer_id":f"rdcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","property_type":property_type or random.choice(["Villa","Apartment","Office","School","Hospital","Hotel","Factory","Warehouse","Basement Home"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","buildings_count":random.randint(1,4),"rooms_count":random.randint(2,50),"floors_count":random.randint(1,12),"basement":random.choice([True,True,False]),"crawlspace":random.choice([True,False]),"area_sqm":round(random.uniform(60,2000),1),"occupants":random.randint(1,200),"heating_type":random.choice(["Central","Split","Window","None"]),"ventilation":random.choice(["Natural","Mechanical","HRV","None"]),"water_source":random.choice(["Municipal","Well","Mixed"]),"previous_test":random.choice([True,False]),"concerns":random.sample(["Radon","Indoor Air","Mold","Humidity","Headaches","Allergies"],k=random.randint(1,4)),"preferred_time":random.choice(["Morning","Afternoon","Evening","Any"]),"access_instructions":random.choice(["","Gate code provided","Call on arrival","Security desk","Parking available"]),"company":company,"currency":"SAR","status":status or random.choice(["active","active","new","real_estate","risk","inactive"]),"notes":random.choice(["","Basement property","Real estate sale","Annual test","Mitigation advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radon Crew")
    def generate_radon_crew(self,company=None,name=None,leader=None,members=None,status=None,overrides=None):
        """Generates a radon crew with leader, member count, skills, vehicle and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``leader`` (default ``None``): Optional leader value; the default or a generated value is used when omitted.
        - ``members`` (default ``None``): Optional members value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``crew_id``, ``crew_code``, ``company_id``, ``company_name``, ``name``, ``leader_name``, ``members_count``, ``member_names``, ``specialties``, ``vehicle``, ``equipment``, ``daily_capacity_properties``, ``hourly_rate``, ``jobs_completed``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radon Crew |
        """
        company=company or self.generate_radon_testing_company(); leader=leader or self._person(); count=int(members) if members is not None else random.randint(2,6); name=name or f"Crew {random.choice(['A','B','C','D','Alpha','Bravo','Delta','North','South'])}-{random.randint(1,99)}"
        record={"crew_id":f"rdcw_{secrets.token_hex(4)}","crew_code":f"CREW-{random.randint(1000,9999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"leader_name":leader,"members_count":count,"member_names":[self._person() for _ in range(count)],"specialties":random.sample(company.get("service_types",self.SERVICES),k=min(3,len(company.get("service_types",self.SERVICES)))),"vehicle":random.choice(["Crew Van","Pickup Truck","Service Truck","Trailer"]),"equipment":random.sample(["Radon monitors","Charcoal canisters","Alpha track detectors","Air pumps","Mitigation fans","Piping tools","Inspection tablets"],k=random.randint(2,5)),"daily_capacity_properties":random.randint(3,25),"hourly_rate":round(random.uniform(220,700),2),"jobs_completed":random.randint(5,350),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["available","on_job","scheduled","training","inactive"]),"notes":random.choice(["","Lab ready","Mitigation team","Real estate projects","Continuous monitors"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radon Inspection")
    def generate_radon_inspection(self,company=None,customer=None,technician=None,inspection_date=None,status=None,overrides=None):
        """Generates a radon inspection with issues, score, grade, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``date``, ``inspection_type``, ``basement_present``, ``crawlspace_present``, ``cracks_found``, ``drain_paths``, ``issues_found``, ``findings``, ``repair_estimate``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``customer``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radon Inspection |
        """
        company=company or self.generate_radon_testing_company(); customer=customer or self.generate_radon_customer(company=company); technician=technician or self.generate_radon_technician(company=company); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(150,500),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"rdi_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"inspection_type":random.choice(["Visual Inspection","Basement Survey","Crawlspace Survey","Pre-Test Survey","Mitigation Inspection","Post-Mitigation Check","Real Estate Check"]),"basement_present":customer.get("basement",False),"crawlspace_present":customer.get("crawlspace",False),"cracks_found":random.randint(0,5),"drain_paths":random.randint(0,5),"issues_found":issues,"findings":random.sample(["Foundation crack","Gaps around pipes","Sump pit","High humidity","Poor ventilation","Unsealed slab","Blocked drainage"],k=min(issues,7)),"repair_estimate":round(random.uniform(200,6000),2) if issues else 0.0,"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Seal cracks","Install sub-slab depressurization","Improve ventilation","Seal sump","Place test canisters"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"company":company,"customer":customer,"technician":technician,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Visual check done","Test placement planned","Cracks noted","Mitigation recommended"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radon Quote")
    def generate_radon_quote(self,company=None,customer=None,service_type=None,rooms_count=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a radon quote with rooms, test devices, material, labor, discount, VAT and total.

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
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``rooms_count``, ``devices_count``, ``device_type``, ``material_cost``, ``labor_cost``, ``equipment_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_hours``, ``warranty_years``, ``lab_analysis_included``, ``mitigation_quote_included``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radon Quote |
        """
        company=company or self.generate_radon_testing_company(); customer=customer or self.generate_radon_customer(company=company); service=service_type or random.choice(company.get("service_types",self.SERVICES)); rooms=int(rooms_count) if rooms_count is not None else int(customer.get("rooms_count",4) or 4); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); devices=max(1,rooms+random.randint(0,2)); material=round(devices*random.uniform(40,140),2); labor=round(devices*random.uniform(30,90),2); equipment=round(devices*random.uniform(20,80),2); sub=round(material+labor+equipment,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); warranty=int(company.get("workmanship_warranty_years",1) or 1)
        record={"quote_id":f"rdq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service,"rooms_count":rooms,"devices_count":devices,"device_type":random.choice(company.get("test_types",self.TEST_TYPES)),"material_cost":material,"labor_cost":labor,"equipment_cost":equipment,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"estimated_hours":max(1,int(rooms/random.uniform(2,6))),"warranty_years":warranty,"lab_analysis_included":True,"mitigation_quote_included":service in ("Mitigation System Design","Mitigation Installation"),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Lab analysis included","Warranty included","Devices included","Valid for 14 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radon Testing Job")
    def generate_radon_testing_job(self,company=None,quote=None,technician=None,crew=None,start_date=None,hours=None,status=None,overrides=None):
        """Generates a radon testing job with schedule, crew, material, labor, equipment, VAT and total.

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
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``technician_id``, ``technician_name``, ``crew_id``, ``crew_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``rooms_count``, ``devices_placed``, ``device_type``, ``material_cost``, ``labor_cost``, ``equipment_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``devices_deployed``, ``placement_map_saved``, ``retrieval_date``, ``report_delivered``, ``warranty_expiry``, ``company``, ``quote``, ``technician``, ``crew``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radon Testing Job |
        """
        company=company or self.generate_radon_testing_company(); quote=quote or self.generate_radon_quote(company=company); technician=technician or self.generate_radon_technician(company=company); crew=crew or self.generate_radon_crew(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=float(hours) if hours is not None else max(1.0,float(quote.get("estimated_hours",2) or 2)); material=round(float(quote.get("material_cost",0.0))*random.uniform(0.85,1.15),2); labor=round(float(technician.get("hourly_rate",160.0))*dur,2); equipment=round(float(quote.get("equipment_cost",0.0))*random.uniform(0.85,1.15),2); sub=round(material+labor+equipment,2); vat=round(sub*0.15,2); wy=int(quote.get("warranty_years",1) or 1)
        record={"job_id":f"rdj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"crew_id":crew.get("crew_id"),"crew_name":crew.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["07:00","08:00","09:00","10:00","13:00","15:00"]),"duration_hours":dur,"rooms_count":quote.get("rooms_count"),"devices_placed":quote.get("devices_count"),"device_type":quote.get("device_type"),"material_cost":material,"labor_cost":labor,"equipment_cost":equipment,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"devices_deployed":True,"placement_map_saved":True,"retrieval_date":(day+timedelta(days=random.choice([2,3,7,90]))).isoformat(),"report_delivered":random.choice([True,True,False]),"warranty_expiry":(day+timedelta(days=365*wy)).isoformat(),"company":company,"quote":quote,"technician":technician,"crew":crew,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Devices deployed","Placement map saved","Retrieval scheduled","Report delivered"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radon Lab Result")
    def generate_radon_lab_result(self,company=None,job=None,technician=None,test_date=None,radon_bq_m3=None,status=None,overrides=None):
        """Generates a radon lab result with concentration, action level, risk level, mitigation flag, cost, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``radon_bq_m3`` (default ``None``): Optional radon bq m3 value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``result_id``, ``result_code``, ``company_id``, ``job_id``, ``customer_id``, ``technician_id``, ``technician_name``, ``date``, ``radon_bq_m3``, ``radon_pci_l``, ``who_limit_bq_m3``, ``epa_action_level_bq_m3``, ``risk_level``, ``mitigation_recommended``, ``action_required``, ``lab_accredited``, ``lab_reference``, ``sample_type``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``job``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radon Lab Result |
        """
        company=company or self.generate_radon_testing_company(); job=job or self.generate_radon_testing_job(company=company); technician=technician or self.generate_radon_technician(company=company); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); level=float(radon_bq_m3) if radon_bq_m3 is not None else round(random.uniform(20,350),1); risk="High" if level>300 else ("Moderate" if level>100 else "Low"); mitigation=level>100; action_required=level>100; cost=round(random.uniform(80,350),2); vat=round(cost*0.15,2)
        record={"result_id":f"rdr_{secrets.token_hex(4)}","result_code":f"LAB-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":job.get("customer_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"radon_bq_m3":level,"radon_pci_l":round(level/37.0,2),"who_limit_bq_m3":100.0,"epa_action_level_bq_m3":148.0,"risk_level":risk,"mitigation_recommended":mitigation,"action_required":action_required,"lab_accredited":True,"lab_reference":f"LAB-{random.randint(10000,99999)}","sample_type":random.choice(["Short-Term","Long-Term","Continuous","Grab"]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"company":company,"job":job,"technician":technician,"currency":"SAR","status":status or random.choice(["received","analyzed","analyzed","reported","reported"]),"notes":random.choice(["","Within safe limit","Mitigation recommended","Reported to customer","Follow-up test advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radon Mitigation Certificate")
    def generate_radon_mitigation_certificate(self,company=None,job=None,quote=None,customer=None,valid_years=None,start_date=None,status=None,overrides=None):
        """Generates a radon mitigation certificate with dates, coverage, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``valid_years`` (default ``None``): Optional duration/value for valid years; generated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``certificate_id``, ``certificate_number``, ``company_id``, ``job_id``, ``quote_id``, ``customer_id``, ``customer_name``, ``property_type``, ``start_date``, ``end_date``, ``valid_years``, ``system_type``, ``post_mitigation_bq_m3``, ``system_passed``, ``fan_warranty_years``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``job``, ``quote``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radon Mitigation Certificate |
        """
        company=company or self.generate_radon_testing_company(); job=job or self.generate_radon_testing_job(company=company); quote=quote or job.get("quote") or self.generate_radon_quote(company=company); customer=customer or job.get("customer") or self.generate_radon_customer(company=company); years=int(valid_years) if valid_years is not None else int(company.get("workmanship_warranty_years",1) or 1); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); fee=round(random.uniform(200,750),2); vat=round(fee*0.15,2)
        record={"certificate_id":f"rdcert_{secrets.token_hex(4)}","certificate_number":f"CERT-{random.randint(100000,999999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"quote_id":quote.get("quote_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"property_type":customer.get("property_type"),"start_date":day.isoformat(),"end_date":(day+timedelta(days=365*years)).isoformat(),"valid_years":years,"system_type":random.choice(["Sub-Slab Depressurization","Sub-Membrane Depressurization","Block-Wall Depressurization","Crawlspace","Sump Collection"]),"post_mitigation_bq_m3":round(random.uniform(5,80),1),"system_passed":True,"fan_warranty_years":random.choice([1,2,5]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"company":company,"job":job,"quote":quote,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","void"]),"notes":random.choice(["","System passed","Mitigation certified","Retest within limit","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Radon Invoice")
    def generate_radon_invoice(self,company=None,quote=None,job=None,inspection=None,lab_result=None,certificate=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled radon invoice from quotes, jobs, inspections, lab results and certificates.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``lab_result`` (default ``None``): Optional lab result value; the default or a generated value is used when omitted.
        - ``certificate`` (default ``None``): Optional certificate value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Radon Invoice |
        """
        company=company or self.generate_radon_testing_company(); items=[]
        if job: items.append({"description":f"{job.get('service_type','Radon job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','Radon service')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if inspection: items.append({"description":f"Inspection: {inspection.get('inspection_type','')}","quantity":1,"unit_price":float(inspection.get("fee",0.0))})
        if lab_result: items.append({"description":f"Lab analysis ({lab_result.get('radon_bq_m3',0)} Bq/m3)","quantity":1,"unit_price":float(lab_result.get("cost",0.0))})
        if certificate: items.append({"description":f"Mitigation certificate ({certificate.get('valid_years',1)} years)","quantity":1,"unit_price":float(certificate.get("fee",0.0))})
        if not items: items.append({"description":"Radon testing service","quantity":1,"unit_price":float(company.get("test_price_from",250.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"rdi2_{secrets.token_hex(4)}","invoice_number":f"INV-RAD-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Lab result included","Certificate included"])}
        return self._merge_overrides(record,overrides)
