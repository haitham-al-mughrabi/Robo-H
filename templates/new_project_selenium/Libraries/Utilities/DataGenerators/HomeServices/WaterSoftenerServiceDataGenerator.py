import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class WaterSoftenerServiceDataGenerator:
    """Robot Framework library for water-softener test data: companies, technicians, customers, crews, inspections, quotes, jobs, maintenance visits, salt deliveries and invoices.

    Generators are dynamic, derive inspection grades, quote totals, job labor and material totals, maintenance visit totals, salt delivery totals, warranty expiry dates, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Water Softener Company | city=Riyadh |
    | ${quote}= | Generate Water Softener Quote | rooms_count=6 |
    | ${delivery}= | Generate Water Softener Salt Delivery | bags=6 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SERVICES=["Water Softener Installation","Softener Repair","Media Replacement","Salt Delivery","Water Hardness Test","System Inspection","Maintenance","Resin Cleaning","Valve Replacement","Drain Line Service","Whole House Filtration","Under Sink Softener"]
    SYSTEM_TYPES=["Ion Exchange","Salt-Free","Magnetic","Electronic","Dual Tank","Cabinet","Commercial","Portable"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["AquaSoft","Al Noor Water Care","SoftFlow","Gulf Water Services","Crescent Softeners","Prime Water","Desert Water Care","FreshWater"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(WaterSoftenerServiceDataGenerator.NAMES)} {random.choice(WaterSoftenerServiceDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Water Softener Services")
    def get_water_softener_services(self):
        """Returns supported water softener services.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Water Softener Services |
        """
        return list(self.SERVICES)
    @keyword("Get Water Softener Types")
    def get_water_softener_types(self):
        """Returns supported water softener system types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Water Softener Types |
        """
        return list(self.SYSTEM_TYPES)
    @keyword("Generate Water Softener Company")
    def generate_water_softener_company(self,name=None,city=None,status=None,overrides=None):
        """Generates a water softener company with crews, services, system types, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``technicians_count``, ``crews_count``, ``service_types``, ``system_types``, ``emergency_24_7``, ``licensed``, ``salt_delivery``, ``installation_service``, ``repair_service``, ``media_replacement``, ``water_testing``, ``whole_house``, ``commercial_service``, ``workmanship_warranty_months``, ``service_radius_km``, ``hourly_rate``, ``salt_price_per_bag``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Softener Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"wsc_{secrets.token_hex(4)}","company_code":f"WTR-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"service_{secrets.token_hex(3)}@watersoftener.example.sa","website":f"https://www.water_{secrets.token_hex(2)}.example.sa","technicians_count":random.randint(3,80),"crews_count":random.randint(1,15),"service_types":random.sample(self.SERVICES,k=random.randint(5,10)),"system_types":random.sample(self.SYSTEM_TYPES,k=random.randint(4,7)),"emergency_24_7":random.choice([True,True,False]),"licensed":True,"salt_delivery":random.choice([True,True,True]),"installation_service":random.choice([True,True,True]),"repair_service":random.choice([True,True,True]),"media_replacement":random.choice([True,True,False]),"water_testing":random.choice([True,True,False]),"whole_house":random.choice([True,True,False]),"commercial_service":random.choice([True,True,False]),"workmanship_warranty_months":random.choice([3,6,12]),"service_radius_km":random.randint(10,150),"hourly_rate":round(random.uniform(140,380),2),"salt_price_per_bag":round(random.uniform(15,35),2),"working_hours":random.choice(["24/7","07:00-19:00","08:00-18:00","Emergency 24/7"]),"staff_count":random.randint(5,100),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1200),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","Salt delivery","Whole house filtration","Media replacement","Water testing"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Water Softener Technician")
    def generate_water_softener_technician(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a water softener technician with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Softener Technician |
        """
        company=company or self.generate_water_softener_company(); name=name or self._person()
        record={"technician_id":f"wst_{secrets.token_hex(4)}","technician_code":f"WTR-T-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@technician.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Installation","Repair","Media Replacement","Valve Repair","Salt Delivery","Water Testing","Maintenance","Filtration"]),"certifications":random.sample(["Plumbing License","Water Treatment Certification","First Aid","Electrical Safety","Confined Space","Safety Officer"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Motorbike"]),"tools":random.sample(["Hardness test kit","Pipe cutter","Torque wrench","Multimeter","Water pressure gauge","Resin vacuum","Inspection tablet"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2000),"hourly_rate":round(random.uniform(110,330),2),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_call","on_leave","training","inactive"]),"notes":random.choice(["","Installation certified","Water testing expert","Bilingual","Emergency ready"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Water Softener Customer")
    def generate_water_softener_customer(self,company=None,name=None,property_type=None,status=None,overrides=None):
        """Generates a water softener customer with property type, water hardness, system details and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``rooms_count``, ``bathrooms_count``, ``occupants``, ``water_hardness_ppm``, ``current_system``, ``system_age_years``, ``salt_bags_per_month``, ``well_water``, ``water_pressure_bar``, ``previous_service``, ``concerns``, ``preferred_time``, ``access_instructions``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Softener Customer |
        """
        company=company or self.generate_water_softener_company(); name=name or self._person()
        record={"customer_id":f"wscu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","property_type":property_type or random.choice(["Villa","Apartment","Office","School","Hospital","Hotel","Factory","Warehouse","Restaurant"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","buildings_count":random.randint(1,4),"rooms_count":random.randint(2,80),"bathrooms_count":random.randint(1,20),"occupants":random.randint(1,200),"water_hardness_ppm":random.randint(120,650),"current_system":random.choice(self.SYSTEM_TYPES),"system_age_years":random.randint(0,15),"salt_bags_per_month":random.randint(1,12),"well_water":random.choice([True,False]),"water_pressure_bar":round(random.uniform(1.5,5.0),1),"previous_service":random.choice([True,False]),"concerns":random.sample(["Hard water","Scale","Salt running out","Low pressure","Taste","Staining","Dry skin"],k=random.randint(1,4)),"preferred_time":random.choice(["Morning","Afternoon","Evening","Any"]),"access_instructions":random.choice(["","Gate code provided","Call on arrival","Security desk","Parking available"]),"company":company,"currency":"SAR","status":status or random.choice(["active","active","new","contract","inactive"]),"notes":random.choice(["","Hard water area","Salt delivery customer","Maintenance contract","Installation scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Water Softener Crew")
    def generate_water_softener_crew(self,company=None,name=None,leader=None,members=None,status=None,overrides=None):
        """Generates a water softener crew with leader, member count, skills, vehicle and status.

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
        | ${result}= | Generate Water Softener Crew |
        """
        company=company or self.generate_water_softener_company(); leader=leader or self._person(); count=int(members) if members is not None else random.randint(2,6); name=name or f"Crew {random.choice(['A','B','C','D','Alpha','Bravo','Delta','North','South'])}-{random.randint(1,99)}"
        record={"crew_id":f"wscw_{secrets.token_hex(4)}","crew_code":f"CREW-{random.randint(1000,9999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"leader_name":leader,"members_count":count,"member_names":[self._person() for _ in range(count)],"specialties":random.sample(company.get("service_types",self.SERVICES),k=min(3,len(company.get("service_types",self.SERVICES)))),"vehicle":random.choice(["Crew Van","Pickup Truck","Service Truck","Trailer"]),"equipment":random.sample(["Hardness test kits","Pipe cutters","Torque wrenches","Resin vacuums","Water pressure gauges","Salt trolleys","Inspection tablets"],k=random.randint(2,5)),"daily_capacity_properties":random.randint(2,20),"hourly_rate":round(random.uniform(220,700),2),"jobs_completed":random.randint(5,350),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["available","on_job","emergency","scheduled","training","inactive"]),"notes":random.choice(["","Installation team","Salt delivery crew","Emergency ready","Commercial projects"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Water Softener Inspection")
    def generate_water_softener_inspection(self,company=None,customer=None,technician=None,inspection_date=None,status=None,overrides=None):
        """Generates a water softener inspection with hardness, issues, score, grade, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``date``, ``inspection_type``, ``hardness_before_ppm``, ``hardness_after_ppm``, ``hardness_reduction_percent``, ``water_pressure_bar``, ``issues_found``, ``findings``, ``repair_estimate``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``customer``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Softener Inspection |
        """
        company=company or self.generate_water_softener_company(); customer=customer or self.generate_water_softener_customer(company=company); technician=technician or self.generate_water_softener_technician(company=company); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(150,500),2); vat=round(fee*0.15,2); before=random.randint(220,650)
        record={"inspection_id":f"wsi_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"inspection_type":random.choice(["Water Hardness Test","Visual Inspection","System Check","Pre-Installation Survey","Post-Installation Check","Valve Inspection","Resin Check"]),"hardness_before_ppm":before,"hardness_after_ppm":random.randint(15,120),"hardness_reduction_percent":round((before-random.randint(15,120))/before*100.0,1) if before else 0.0,"water_pressure_bar":round(random.uniform(1.5,5.0),1),"issues_found":issues,"findings":random.sample(["High hardness","Salt bridge","Resin depletion","Valve leak","Low pressure","Drain blockage","Old system"],k=min(issues,7)),"repair_estimate":round(random.uniform(200,6000),2) if issues else 0.0,"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Replace media","Fix valve","Clean resin","Clear drain","Replace system"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"company":company,"customer":customer,"technician":technician,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Hardness checked","System inspected","Media replacement advised","Salt bridge found"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Water Softener Quote")
    def generate_water_softener_quote(self,company=None,customer=None,service_type=None,rooms_count=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a water softener quote with rooms, materials, labor, equipment, discount, VAT and total.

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
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``system_type``, ``rooms_count``, ``bathrooms_count``, ``material_cost``, ``labor_cost``, ``equipment_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_hours``, ``warranty_months``, ``water_test_included``, ``salt_included``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Softener Quote |
        """
        company=company or self.generate_water_softener_company(); customer=customer or self.generate_water_softener_customer(company=company); service=service_type or random.choice(company.get("service_types",self.SERVICES)); rooms=int(rooms_count) if rooms_count is not None else int(customer.get("rooms_count",4) or 4); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); material=round(rooms*random.uniform(120,600),2); labor=round(rooms*random.uniform(90,420),2); equipment=round(rooms*random.uniform(40,200),2); sub=round(material+labor+equipment,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); warranty=int(company.get("workmanship_warranty_months",6) or 6)
        record={"quote_id":f"wsq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service,"system_type":random.choice(company.get("system_types",self.SYSTEM_TYPES)),"rooms_count":rooms,"bathrooms_count":customer.get("bathrooms_count"),"material_cost":material,"labor_cost":labor,"equipment_cost":equipment,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"estimated_hours":max(1,int(rooms/random.uniform(2,6))),"warranty_months":warranty,"water_test_included":random.choice([True,True,True]),"salt_included":random.choice([True,False]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Water test included","Warranty included","System selected","Valid for 14 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Water Softener Job")
    def generate_water_softener_job(self,company=None,quote=None,technician=None,crew=None,start_date=None,hours=None,status=None,overrides=None):
        """Generates a water softener job with schedule, crew, materials, labor, equipment, VAT and total.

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
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``technician_id``, ``technician_name``, ``crew_id``, ``crew_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``system_type``, ``material_cost``, ``labor_cost``, ``equipment_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``water_shutoff``, ``bypass_installed``, ``salt_added``, ``system_tested``, ``report_delivered``, ``warranty_expiry``, ``company``, ``quote``, ``technician``, ``crew``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Softener Job |
        """
        company=company or self.generate_water_softener_company(); quote=quote or self.generate_water_softener_quote(company=company); technician=technician or self.generate_water_softener_technician(company=company); crew=crew or self.generate_water_softener_crew(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=float(hours) if hours is not None else max(1.0,float(quote.get("estimated_hours",2) or 2)); material=round(float(quote.get("material_cost",0.0))*random.uniform(0.75,1.15),2); labor=round(float(technician.get("hourly_rate",160.0))*dur,2); equipment=round(float(quote.get("equipment_cost",0.0))*random.uniform(0.8,1.2),2); sub=round(material+labor+equipment,2); vat=round(sub*0.15,2); wy=int(quote.get("warranty_months",6) or 6)
        record={"job_id":f"wsj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"crew_id":crew.get("crew_id"),"crew_name":crew.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["07:00","08:00","09:00","10:00","13:00","15:00"]),"duration_hours":dur,"system_type":quote.get("system_type"),"material_cost":material,"labor_cost":labor,"equipment_cost":equipment,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"water_shutoff":random.choice([True,False]),"bypass_installed":random.choice([True,True,False]),"salt_added":random.choice([True,True,False]),"system_tested":True,"report_delivered":random.choice([True,True,False]),"warranty_expiry":(day+timedelta(days=30*wy)).isoformat(),"company":company,"quote":quote,"technician":technician,"crew":crew,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","System installed","Water tested","Salt added","Report delivered"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Water Softener Maintenance Visit")
    def generate_water_softener_maintenance_visit(self,company=None,job=None,customer=None,visit_date=None,hours=None,status=None,overrides=None):
        """Generates a maintenance visit with labor, materials, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_code``, ``company_id``, ``job_id``, ``customer_id``, ``customer_name``, ``date``, ``duration_hours``, ``visit_type``, ``hardness_ppm``, ``material_cost``, ``labor_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``salt_level_percent``, ``faults_found``, ``customer_signoff``, ``next_service_months``, ``company``, ``job``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Softener Maintenance Visit |
        """
        company=company or self.generate_water_softener_company(); job=job or self.generate_water_softener_job(company=company); customer=customer or job.get("customer") or self.generate_water_softener_customer(company=company); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3]); labor=round(float(company.get("hourly_rate",180.0))*dur,2); material=round(random.choice([0,80,150,250,400,600]),2); sub=round(labor+material,2); vat=round(sub*0.15,2)
        record={"visit_id":f"wsv_{secrets.token_hex(4)}","visit_code":f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"duration_hours":dur,"visit_type":random.choice(["Monthly Maintenance","Quarterly Maintenance","Annual Service","Resin Cleaning","Valve Check","Salt Bridge Removal","Water Test","Emergency Callback"]),"hardness_ppm":random.randint(80,350),"material_cost":material,"labor_cost":labor,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"salt_level_percent":random.randint(10,100),"faults_found":random.randint(0,4),"customer_signoff":random.choice([True,True,False]),"next_service_months":random.choice([1,3,6]),"company":company,"job":job,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Visit completed","Salt bridge removed","Hardness checked","Next service scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Water Softener Salt Delivery")
    def generate_water_softener_salt_delivery(self,company=None,customer=None,delivery_date=None,bags=None,price_per_bag=None,delivery_fee=None,status=None,overrides=None):
        """Generates a salt delivery with bags, price per bag, delivery fee, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``delivery_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``bags`` (default ``None``): Optional bags value; the default or a generated value is used when omitted.
        - ``price_per_bag`` (default ``None``): Optional price per bag value; the default or a generated value is used when omitted.
        - ``delivery_fee`` (default ``None``): Optional delivery fee value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``delivery_id``, ``delivery_code``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``time``, ``bags``, ``bag_weight_kg``, ``total_weight_kg``, ``price_per_bag``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``delivery_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``delivered_to``, ``paid``, ``payment_method``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Softener Salt Delivery |
        """
        company=company or self.generate_water_softener_company(); customer=customer or self.generate_water_softener_customer(company=company); day=date.fromisoformat(str(delivery_date)) if delivery_date else self._date_from_days(0); count=int(bags) if bags is not None else random.randint(1,12); price=float(price_per_bag) if price_per_bag is not None else float(company.get("salt_price_per_bag",25.0)); fee=float(delivery_fee) if delivery_fee is not None else round(random.choice([0,10,15,20]),2); sub=round(count*price,2); dp=10 if count>=5 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc+fee)*0.15,2)
        record={"delivery_id":f"wsd_{secrets.token_hex(4)}","delivery_code":f"DLV-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"time":random.choice(["08:00","10:00","12:00","15:00","17:00"]),"bags":count,"bag_weight_kg":random.choice([10,20,25]),"total_weight_kg":count*20,"price_per_bag":price,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"delivery_fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+fee+vat,2),"delivered_to":random.choice(["Customer","Security desk","Storage room","Utility room"]),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Cash","Apple Pay","Online"]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","out_for_delivery","delivered","delivered","cancelled"]),"notes":random.choice(["","Salt delivered","Carried to storage","Customer paid","Next delivery monthly"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Water Softener Company Invoice")
    def generate_water_softener_company_invoice(self,company=None,quote=None,job=None,inspection=None,maintenance_visit=None,salt_delivery=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled water softener invoice from quotes, jobs, inspections, maintenance visits and salt deliveries.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``maintenance_visit`` (default ``None``): Optional maintenance visit value; the default or a generated value is used when omitted.
        - ``salt_delivery`` (default ``None``): Optional salt delivery value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Water Softener Company Invoice |
        """
        company=company or self.generate_water_softener_company(); items=[]
        if job: items.append({"description":f"{job.get('service_type','Water softener job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','Water softener quote')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if inspection: items.append({"description":f"Inspection: {inspection.get('inspection_type','')}","quantity":1,"unit_price":float(inspection.get("fee",0.0))})
        if maintenance_visit: items.append({"description":f"Maintenance visit: {maintenance_visit.get('visit_type','')}","quantity":1,"unit_price":float(maintenance_visit.get("subtotal",0.0))})
        if salt_delivery: items.append({"description":f"Salt delivery ({salt_delivery.get('bags',0)} bags)","quantity":1,"unit_price":float(salt_delivery.get("subtotal",0.0))+float(salt_delivery.get("delivery_fee",0.0))})
        if not items: items.append({"description":"Water softener service","quantity":1,"unit_price":float(company.get("hourly_rate",180.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"wsi2_{secrets.token_hex(4)}","invoice_number":f"INV-WTR-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Salt delivery included","Maintenance visit included"])}
        return self._merge_overrides(record,overrides)
