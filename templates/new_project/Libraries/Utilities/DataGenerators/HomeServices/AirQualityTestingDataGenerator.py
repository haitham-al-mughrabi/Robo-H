import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class AirQualityTestingDataGenerator:
    """Robot Framework library for air-quality-testing test data: companies, technicians, customers, crews, inspections, quotes, testing jobs, lab samples, maintenance visits and invoices.

    Generators are dynamic, derive quote and job totals, sample costs, inspection grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Air Quality Company | city=Riyadh |
    | ${quote}= | Generate Air Quality Quote | rooms_count=6 |
    | ${sample}= | Generate Air Quality Sample | sample_type=Dust |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SERVICE_TYPES=["Indoor Air Quality Test","Mold Inspection","Asbestos Test","Radon Test","VOC Test","Dust Test","HVAC Air Test","Water Leak Check","Thermal Imaging","Air Purifier Service","Ventilation Audit","Allergy Panel"]
    SAMPLE_TYPES=["Air","Dust","Surface Swab","Mold Spore Trap","VOC","Radon","Asbestos","Water"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["AirCheck","Al Noor Air Quality","PureAir","Gulf Environmental","FreshAir Labs","Crescent Air","Desert Air Testing","Prime Air"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(AirQualityTestingDataGenerator.NAMES)} {random.choice(AirQualityTestingDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Air Quality Services")
    def get_air_quality_services(self):
        """Returns supported air quality testing service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Air Quality Services |
        """
        return list(self.SERVICE_TYPES)
    @keyword("Get Air Quality Sample Types")
    def get_air_quality_sample_types(self):
        """Returns supported air quality sample types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Air Quality Sample Types |
        """
        return list(self.SAMPLE_TYPES)
    @keyword("Generate Air Quality Company")
    def generate_air_quality_company(self,name=None,city=None,status=None,overrides=None):
        """Generates an air quality company with crews, services, lab equipment, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``technicians_count``, ``crews_count``, ``service_types``, ``sample_types``, ``laboratory``, ``partnership_lab``, ``calibrated_devices``, ``mold_certification``, ``asbestos_certification``, ``thermal_camera``, ``air_purifier_service``, ``remediation_service``, ``free_consultation``, ``workmanship_warranty_years``, ``service_radius_km``, ``hourly_rate``, ``price_per_sample_from``, ``price_per_sample_to``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Air Quality Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"aqc_{secrets.token_hex(4)}","company_code":f"AIR-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"service_{secrets.token_hex(3)}@airquality.example.sa","website":f"https://www.airquality_{secrets.token_hex(2)}.example.sa","technicians_count":random.randint(2,80),"crews_count":random.randint(1,15),"service_types":random.sample(self.SERVICE_TYPES,k=random.randint(5,10)),"sample_types":random.sample(self.SAMPLE_TYPES,k=random.randint(4,7)),"laboratory":random.choice([True,True,False]),"partnership_lab":random.choice([True,True,True]),"calibrated_devices":True,"mold_certification":random.choice([True,True,False]),"asbestos_certification":random.choice([True,True,False]),"thermal_camera":random.choice([True,True,False]),"air_purifier_service":random.choice([True,True,False]),"remediation_service":random.choice([True,True,False]),"free_consultation":random.choice([True,True,False]),"workmanship_warranty_years":random.choice([1,2,5]),"service_radius_km":random.randint(10,180),"hourly_rate":round(random.uniform(120,360),2),"price_per_sample_from":round(random.uniform(80,200),2),"price_per_sample_to":round(random.uniform(220,520),2),"working_hours":random.choice(["07:00-19:00","08:00-18:00","07:00-22:00","Sun-Thu 08:00-19:00"]),"staff_count":random.randint(5,120),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1200),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","Accredited lab","Mold testing","Thermal imaging","Air purifier service"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Air Quality Technician")
    def generate_air_quality_technician(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an air quality technician with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Air Quality Technician |
        """
        company=company or self.generate_air_quality_company(); name=name or self._person()
        record={"technician_id":f"aqt_{secrets.token_hex(4)}","technician_code":f"AIR-T-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@technician.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Indoor Air","Mold Inspection","Asbestos","Radon","VOC Testing","Dust Sampling","Thermal Imaging","HVAC Testing"]),"certifications":random.sample(["Air Quality Technician","Mold Inspection","Asbestos Inspector","Radon Testing","Thermal Imaging","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Motorbike"]),"tools":random.sample(["Air sampler","Moisture meter","Thermal camera","Radon detector","VOC monitor","Mold pump","CO2 monitor"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2000),"hourly_rate":round(random.uniform(100,320),2),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_leave","training","inactive"]),"notes":random.choice(["","Mold certified","Thermal expert","Bilingual","Lab trained"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Air Quality Customer")
    def generate_air_quality_customer(self,company=None,name=None,property_type=None,status=None,overrides=None):
        """Generates an air quality customer with property type, rooms, occupants, concerns and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``rooms_count``, ``area_sqm``, ``occupants``, ``pets``, ``concerns``, ``hvac_type``, ``leaks_history``, ``preferred_time``, ``access_instructions``, ``loyalty_points``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Air Quality Customer |
        """
        company=company or self.generate_air_quality_company(); name=name or self._person()
        record={"customer_id":f"aqcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","property_type":property_type or random.choice(["Villa","Apartment","Office","School","Hospital","Hotel","Factory","Warehouse","Restaurant"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","buildings_count":random.randint(1,4),"rooms_count":random.randint(2,80),"area_sqm":round(random.uniform(60,3000),1),"occupants":random.randint(1,200),"pets":random.choice([True,True,False]),"concerns":random.sample(["Mold","Dust","Odor","Allergies","Headaches","Humidity","VOC","Radon"],k=random.randint(1,4)),"hvac_type":random.choice(["Central","Split","Window","Ventilation","None"]),"leaks_history":random.choice([True,False]),"preferred_time":random.choice(["Morning","Afternoon","Evening","Any"]),"access_instructions":random.choice(["","Gate code provided","Call on arrival","Security desk","Parking available"]),"loyalty_points":random.randint(0,900),"company":company,"currency":"SAR","status":status or random.choice(["active","active","new","overdue","inactive"]),"notes":random.choice(["","Mold concern","Allergy concerns","Office air test","Annual inspection"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Air Quality Crew")
    def generate_air_quality_crew(self,company=None,name=None,leader=None,members=None,status=None,overrides=None):
        """Generates an air quality crew with leader, member count, skills, vehicle, capacity and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``leader`` (default ``None``): Optional leader value; the default or a generated value is used when omitted.
        - ``members`` (default ``None``): Optional members value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``crew_id``, ``crew_code``, ``company_id``, ``company_name``, ``name``, ``leader_name``, ``members_count``, ``member_names``, ``specialties``, ``vehicle``, ``equipment``, ``daily_capacity_rooms``, ``hourly_rate``, ``jobs_completed``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Air Quality Crew |
        """
        company=company or self.generate_air_quality_company(); leader=leader or self._person(); count=int(members) if members is not None else random.randint(2,6); name=name or f"Crew {random.choice(['A','B','C','D','Alpha','Bravo','Delta','North','South'])}-{random.randint(1,99)}"
        record={"crew_id":f"aqcw_{secrets.token_hex(4)}","crew_code":f"CREW-{random.randint(1000,9999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"leader_name":leader,"members_count":count,"member_names":[self._person() for _ in range(count)],"specialties":random.sample(company.get("service_types",self.SERVICE_TYPES),k=min(3,len(company.get("service_types",self.SERVICE_TYPES)))),"vehicle":random.choice(["Crew Van","Pickup Truck","Service Truck","Trailer"]),"equipment":random.sample(["Air samplers","Thermal cameras","Moisture meters","Mold pumps","VOC monitors","Radon detectors"],k=random.randint(2,5)),"daily_capacity_rooms":random.randint(5,50),"hourly_rate":round(random.uniform(220,700),2),"jobs_completed":random.randint(5,350),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["available","on_job","scheduled","training","inactive"]),"notes":random.choice(["","Lab ready","Mold team","Commercial projects","Thermal certified"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Air Quality Inspection")
    def generate_air_quality_inspection(self,company=None,customer=None,technician=None,inspection_date=None,status=None,overrides=None):
        """Generates an air inspection with issues, air quality score, grade, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``date``, ``inspection_type``, ``pm25_ug_m3``, ``co2_ppm``, ``humidity_percent``, ``voc_ppb``, ``issues_found``, ``findings``, ``repair_estimate``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``customer``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Air Quality Inspection |
        """
        company=company or self.generate_air_quality_company(); customer=customer or self.generate_air_quality_customer(company=company); technician=technician or self.generate_air_quality_technician(company=company); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(150,500),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"aqsi_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"inspection_type":random.choice(["Visual Inspection","Mold Check","Moisture Check","Airflow Check","Thermal Scan","Pre-Testing","Post-Remediation"]),"pm25_ug_m3":round(random.uniform(2,80),1),"co2_ppm":random.randint(400,1800),"humidity_percent":round(random.uniform(25,75),1),"voc_ppb":random.randint(50,1200),"issues_found":issues,"findings":random.sample(["Musty odor","Visible mold","High humidity","Poor airflow","Dust buildup","Condensation","Water stain"],k=min(issues,7)),"repair_estimate":round(random.uniform(200,4500),2) if issues else 0.0,"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Air testing","Mold remediation","Improve ventilation","Fix leak","Deep cleaning"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"company":company,"customer":customer,"technician":technician,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Air quality checked","Mold concern","Ventilation advised","Further testing recommended"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Air Quality Quote")
    def generate_air_quality_quote(self,company=None,customer=None,service_type=None,rooms_count=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates an air quality quote with rooms, sampling, material, labor and lab costs, discount, VAT and total.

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
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``rooms_count``, ``samples_count``, ``price_per_sample``, ``material_cost``, ``labor_cost``, ``lab_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_hours``, ``warranty_years``, ``lab_analysis_included``, ``approved``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Air Quality Quote |
        """
        company=company or self.generate_air_quality_company(); customer=customer or self.generate_air_quality_customer(company=company); service=service_type or random.choice(company.get("service_types",self.SERVICE_TYPES)); rooms=int(rooms_count) if rooms_count is not None else int(customer.get("rooms_count",4) or 4); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); samples=max(1,rooms+random.randint(0,3)); rate=round(random.uniform(float(company.get("price_per_sample_from",100.0)),float(company.get("price_per_sample_to",400.0))),2); material=round(samples*rate,2); labor=round(rooms*random.uniform(25,70),2); lab=round(samples*random.uniform(40,120),2); sub=round(material+labor+lab,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); warranty=int(company.get("workmanship_warranty_years",1) or 1)
        record={"quote_id":f"aqq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service,"rooms_count":rooms,"samples_count":samples,"price_per_sample":rate,"material_cost":material,"labor_cost":labor,"lab_cost":lab,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"estimated_hours":max(1,int(rooms/random.uniform(2,6))),"warranty_years":warranty,"lab_analysis_included":True,"approved":random.choice([True,True,False]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Lab analysis included","Warranty included","Valid for 14 days","Samples included"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Air Quality Testing Job")
    def generate_air_quality_testing_job(self,company=None,quote=None,technician=None,crew=None,start_date=None,hours=None,status=None,overrides=None):
        """Generates an air quality testing job with schedule, crew, materials, labor, lab fees, VAT and total.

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
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``technician_id``, ``technician_name``, ``crew_id``, ``crew_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``rooms_count``, ``samples_count``, ``material_cost``, ``labor_cost``, ``lab_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``samples_collected``, ``calibration_checked``, ``chain_of_custody``, ``results_pending``, ``report_delivered``, ``photos_count``, ``warranty_expiry``, ``company``, ``quote``, ``technician``, ``crew``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Air Quality Testing Job |
        """
        company=company or self.generate_air_quality_company(); quote=quote or self.generate_air_quality_quote(company=company); technician=technician or self.generate_air_quality_technician(company=company); crew=crew or self.generate_air_quality_crew(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=float(hours) if hours is not None else max(1.0,float(quote.get("estimated_hours",2) or 2)); material=round(float(quote.get("material_cost",0.0))*random.uniform(0.12,0.25),2); labor=round(float(technician.get("hourly_rate",160.0))*dur,2); lab=round(float(quote.get("lab_cost",0.0)),2); sub=round(material+labor+lab,2); vat=round(sub*0.15,2); wy=int(quote.get("warranty_years",1) or 1)
        record={"job_id":f"aqj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"crew_id":crew.get("crew_id"),"crew_name":crew.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["07:00","08:00","09:00","10:00","13:00","15:00"]),"duration_hours":dur,"rooms_count":quote.get("rooms_count"),"samples_count":quote.get("samples_count"),"material_cost":material,"labor_cost":labor,"lab_cost":lab,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"samples_collected":random.choice([True,True,True]),"calibration_checked":True,"chain_of_custody":True,"results_pending":random.choice([True,False]),"report_delivered":random.choice([True,True,False]),"photos_count":random.randint(0,15),"warranty_expiry":(day+timedelta(days=365*wy)).isoformat(),"company":company,"quote":quote,"technician":technician,"crew":crew,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Samples collected","Chain of custody kept","Report delivered","Lab results pending"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Air Quality Sample")
    def generate_air_quality_sample(self,company=None,job=None,technician=None,sample_type=None,sample_date=None,location=None,status=None,overrides=None):
        """Generates an air quality lab sample with type, location, result, flag, cost, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``sample_type`` (default ``None``): Optional sample type override; a realistic value is chosen when omitted.
        - ``sample_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``sample_id``, ``sample_code``, ``company_id``, ``job_id``, ``customer_id``, ``technician_id``, ``technician_name``, ``sample_type``, ``date``, ``location``, ``parameter``, ``value``, ``unit``, ``flag``, ``passed``, ``lab_reference``, ``result_date``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``chain_of_custody``, ``company``, ``job``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Air Quality Sample |
        """
        company=company or self.generate_air_quality_company(); job=job or self.generate_air_quality_testing_job(company=company); technician=technician or self.generate_air_quality_technician(company=company); stype=sample_type or random.choice(company.get("sample_types",self.SAMPLE_TYPES)); day=date.fromisoformat(str(sample_date)) if sample_date else self._date_from_days(0); loc=location or random.choice(["Living Room","Bedroom","Kitchen","Office","Basement","HVAC Return","Classroom"]); cost=round(random.uniform(80,380),2); vat=round(cost*0.15,2); val=round(random.uniform(1,150),2); flag=random.choice(["Normal","Elevated","High","Critical"])
        record={"sample_id":f"aqs_{secrets.token_hex(4)}","sample_code":f"SMP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":job.get("customer_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"sample_type":stype,"date":day.isoformat(),"location":loc,"parameter":random.choice(["PM2.5","CO2","VOC","Mold Spores","Radon","Asbestos Fibers","Humidity"]),"value":val,"unit":random.choice(["ug/m3","ppm","ppb","spores/m3","Bq/m3","f/mL","%"]),"flag":flag,"passed":flag=="Normal","lab_reference":f"LAB-{random.randint(10000,99999)}","result_date":(day+timedelta(days=random.choice([1,2,3,5]))).isoformat(),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"chain_of_custody":True,"company":company,"job":job,"technician":technician,"currency":"SAR","status":status or random.choice(["collected","in_transit","received","analyzed","analyzed","rejected"]),"notes":random.choice(["","Sample sealed","Lab received","Result within limits","Further testing advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Air Quality Maintenance Visit")
    def generate_air_quality_maintenance_visit(self,company=None,job=None,customer=None,visit_date=None,hours=None,status=None,overrides=None):
        """Generates an air quality maintenance visit with labor, materials, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_code``, ``company_id``, ``job_id``, ``customer_id``, ``customer_name``, ``date``, ``duration_hours``, ``visit_type``, ``material_cost``, ``labor_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``filters_replaced``, ``air_quality_retested``, ``customer_signoff``, ``next_service_months``, ``company``, ``job``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Air Quality Maintenance Visit |
        """
        company=company or self.generate_air_quality_company(); job=job or self.generate_air_quality_testing_job(company=company); customer=customer or job.get("customer") or self.generate_air_quality_customer(company=company); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3]); labor=round(float(company.get("hourly_rate",160.0))*dur,2); material=round(random.choice([0,80,150,250,400,650]),2); sub=round(labor+material,2); vat=round(sub*0.15,2)
        record={"visit_id":f"aqm_{secrets.token_hex(4)}","visit_code":f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"duration_hours":dur,"visit_type":random.choice(["Filter Replacement","Air Purifier Service","Duct Sanitizing","Mold Treatment","Dehumidifier Check","Ventilation Tune-Up","Annual Refresh"]),"material_cost":material,"labor_cost":labor,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"filters_replaced":random.randint(0,8),"air_quality_retested":random.choice([True,True,False]),"customer_signoff":random.choice([True,True,False]),"next_service_months":random.choice([3,6,12]),"company":company,"job":job,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Filters replaced","Air quality improved","Customer satisfied","Next service scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Air Quality Invoice")
    def generate_air_quality_invoice(self,company=None,quote=None,job=None,samples=None,maintenance_visit=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled air quality invoice from quotes, jobs, lab samples and maintenance visits.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``samples`` (default ``None``): Optional samples value; the default or a generated value is used when omitted.
        - ``maintenance_visit`` (default ``None``): Optional maintenance visit value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Air Quality Invoice |
        """
        company=company or self.generate_air_quality_company(); sample_list=list(samples or []); items=[]
        if job: items.append({"description":f"{job.get('service_type','Air quality testing job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','Air quality quote')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        for sample in sample_list: items.append({"description":f"Lab sample: {sample.get('sample_type','')} ({sample.get('location','')})","quantity":1,"unit_price":float(sample.get("cost",0.0))})
        if maintenance_visit: items.append({"description":f"Maintenance: {maintenance_visit.get('visit_type','')}","quantity":1,"unit_price":float(maintenance_visit.get("subtotal",0.0))})
        if not items: items.append({"description":"Air quality service","quantity":1,"unit_price":float(company.get("hourly_rate",160.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"aqi_{secrets.token_hex(4)}","invoice_number":f"INV-AIR-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Lab samples included","Maintenance included"])}
        return self._merge_overrides(record,overrides)
