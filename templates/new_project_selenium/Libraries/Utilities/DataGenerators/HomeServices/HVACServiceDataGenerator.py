import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class HVACServiceDataGenerator:
    """Robot Framework library for HVAC-service test data: companies, technicians, customers, units, quotes, installations, maintenance visits, repair orders, warranties and invoices.

    Generators are dynamic, derive cooling capacities, quote and service totals, maintenance discounts and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate HVAC Company | city=Riyadh |
    | ${unit}= | Generate HVAC Unit | unit_type=Split |
    | ${quote}= | Generate HVAC Quote | discount_percent=5 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    UNIT_TYPES=["Split AC","Central AC","Ducted Split","Window AC","VRF System","Chiller","Package Unit","Heat Pump","Ductless Mini-Split","Air Purifier"]
    SERVICE_TYPES=["Installation","Preventive Maintenance","Emergency Repair","Duct Cleaning","Gas Refill","Thermostat Replacement","Filter Replacement","Annual Inspection","Ducting","Controls Upgrade"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["CoolAir Services","Al Noor HVAC","Desert Climate","Gulf Cooling","ProCool","AirCare","ThermoFix","Blue Breeze"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(HVACServiceDataGenerator.NAMES)} {random.choice(HVACServiceDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get HVAC Unit Types")
    def get_hvac_unit_types(self):
        """Returns supported HVAC unit types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get HVAC Unit Types |
        """
        return list(self.UNIT_TYPES)
    @keyword("Get HVAC Service Types")
    def get_hvac_service_types(self):
        """Returns supported HVAC service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get HVAC Service Types |
        """
        return list(self.SERVICE_TYPES)
    @keyword("Generate HVAC Company")
    def generate_hvac_company(self,name=None,city=None,status=None,overrides=None):
        """Generates an HVAC company with technicians, services, licenses, emergency cover and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``emergency_phone``, ``email``, ``website``, ``technicians_count``, ``crews_count``, ``unit_types``, ``service_types``, ``brands``, ``licensed``, ``license_number``, ``insured``, ``emergency_service``, ``same_day_service``, ``maintenance_contracts``, ``duct_cleaning``, ``smart_thermostats``, ``commercial_projects``, ``amc_available``, ``workmanship_warranty_months``, ``service_radius_km``, ``callout_fee``, ``hourly_rate``, ``emergency_fee``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HVAC Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"hvc_{secrets.token_hex(4)}","company_code":f"HVAC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","emergency_phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"service_{secrets.token_hex(3)}@hvac.example.sa","website":f"https://www.hvac_{secrets.token_hex(2)}.example.sa","technicians_count":random.randint(2,60),"crews_count":random.randint(1,18),"unit_types":random.sample(self.UNIT_TYPES,k=random.randint(4,8)),"service_types":random.sample(self.SERVICE_TYPES,k=random.randint(5,9)),"brands":random.sample(["Daikin","LG","Samsung","Carrier","Trane","Mitsubishi","Gree","Midea"],k=random.randint(2,5)),"licensed":True,"license_number":f"MUN-{random.randint(10000,99999)}","insured":True,"emergency_service":random.choice([True,True,True,False]),"same_day_service":random.choice([True,True,False]),"maintenance_contracts":random.choice([True,True,False]),"duct_cleaning":random.choice([True,True,False]),"smart_thermostats":random.choice([True,False]),"commercial_projects":random.choice([True,True,False]),"amc_available":random.choice([True,True,True]),"workmanship_warranty_months":random.choice([3,6,12,24]),"service_radius_km":random.randint(10,150),"callout_fee":round(random.uniform(80,280),2),"hourly_rate":round(random.uniform(100,350),2),"emergency_fee":round(random.uniform(150,600),2),"working_hours":random.choice(["07:00-19:00","08:00-18:00","07:00-22:00","24/7"]),"staff_count":random.randint(5,120),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1300),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","24/7 emergency","Maintenance contracts","Duct cleaning","Smart thermostat installer"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HVAC Technician")
    def generate_hvac_technician(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an HVAC technician with specialty, certifications, experience and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``emergency_on_call``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HVAC Technician |
        """
        company=company or self.generate_hvac_company(); name=name or self._person()
        record={"technician_id":f"hvtech_{secrets.token_hex(4)}","technician_code":f"TECH-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@technician.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Split AC","Central AC","Chillers","VRF","Duct Cleaning","Gas Refill","Electrical Controls","Emergency Repair"]),"certifications":random.sample(["HVAC Level 1","HVAC Level 2","Refrigerant Handling","Electrical Safety","Working at Height","First Aid","Gas Certification"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Motorbike"]),"tools":random.sample(["Manifold gauges","Vacuum pump","Leak detector","Clamp meter","Drill","Thermal camera","Recovery machine"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2500),"hourly_rate":round(random.uniform(90,300),2),"emergency_on_call":random.choice([True,True,False]),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_call","on_leave","training","inactive"]),"notes":random.choice(["","Chiller specialist","Emergency team","Gas certified","Bilingual"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HVAC Customer")
    def generate_hvac_customer(self,company=None,name=None,property_type=None,status=None,overrides=None):
        """Generates an HVAC customer with property type, address, units count and preferences.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``units_count``, ``floors_count``, ``room_count``, ``connected_load_kw``, ``preferred_time``, ``maintenance_contract_active``, ``loyalty_points``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HVAC Customer |
        """
        company=company or self.generate_hvac_company(); name=name or self._person()
        record={"customer_id":f"hvcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","property_type":property_type or random.choice(["Villa","Apartment","Apartment Building","Office","Warehouse","School","Hospital","Mosque","Factory","Restaurant"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","buildings_count":random.randint(1,4),"units_count":random.randint(1,12),"floors_count":random.randint(1,10),"room_count":random.randint(2,60),"connected_load_kw":round(random.uniform(5,200),1),"preferred_time":random.choice(["Morning","Afternoon","Evening","Any"]),"maintenance_contract_active":random.choice([True,False]),"loyalty_points":random.randint(0,900),"company":company,"currency":"SAR","status":status or random.choice(["active","active","new","overdue","inactive"]),"notes":random.choice(["","Repeat customer","Commercial contract","Needs annual filter change","Emergency contact"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HVAC Unit")
    def generate_hvac_unit(self,company=None,customer=None,unit_type=None,brand=None,capacity_btu=None,status=None,overrides=None):
        """Generates an HVAC unit with type, brand, capacity, refrigerant, age, condition and warranty.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``unit_type`` (default ``None``): Optional storage unit type override.
        - ``brand`` (default ``None``): Optional brand override.
        - ``capacity_btu`` (default ``None``): Optional capacity btu value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``unit_id``, ``unit_code``, ``company_id``, ``customer_id``, ``customer_name``, ``unit_type``, ``brand``, ``model``, ``capacity_btu``, ``capacity_tons``, ``seer_rating``, ``refrigerant``, ``voltage``, ``phase``, ``install_year``, ``age_years``, ``serial_number``, ``location``, ``thermostat``, ``condition``, ``last_service_date``, ``warranty_expiry``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HVAC Unit |
        """
        company=company or self.generate_hvac_company(); customer=customer or self.generate_hvac_customer(company=company); unit_type=unit_type or random.choice(company.get("unit_types",self.UNIT_TYPES)); brand=brand or random.choice(company.get("brands",["Daikin","LG","Samsung","Carrier","Trane"])); cap=int(capacity_btu) if capacity_btu is not None else random.choice([12000,18000,24000,30000,36000,48000,60000,120000]); year=self._now().year-random.randint(0,12)
        record={"unit_id":f"hvu_{secrets.token_hex(4)}","unit_code":f"UNIT-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"unit_type":unit_type,"brand":brand,"model":f"{brand[:3].upper()}-{cap//1000}K","capacity_btu":cap,"capacity_tons":round(cap/12000.0,1),"seer_rating":round(random.uniform(14,26),1),"refrigerant":random.choice(["R410A","R32","R22","R134a","R290"]),"voltage":random.choice(["220V","230V","380V","400V"]),"phase":random.choice(["Single","Three"]),"install_year":year,"age_years":max(0,self._now().year-year),"serial_number":f"SN{secrets.token_hex(4).upper()}","location":random.choice(["Roof","Yard","Balcony","Ceiling","Wall","Basement","Utility Room"]),"thermostat":random.choice(["Standard","Programmable","Smart","Wi-Fi"]),"condition":random.choice(["Excellent","Good","Good","Fair","Poor"]),"last_service_date":self._date_from_days(-random.randint(30,700)).isoformat(),"warranty_expiry":self._date_from_days(random.randint(0,900)).isoformat(),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["working","working","working","needs_service","faulty","replaced"]),"notes":random.choice(["","Annual service due","Noisy outdoor unit","Smart thermostat installed","New filter needed"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HVAC Quote")
    def generate_hvac_quote(self,company=None,customer=None,service_type=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates an HVAC quote with equipment, materials, labor, callout, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``estimated_hours``, ``equipment_cost``, ``materials_cost``, ``labor_rate``, ``labor_cost``, ``callout_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``warranty_months``, ``approved``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HVAC Quote |
        """
        company=company or self.generate_hvac_company(); customer=customer or self.generate_hvac_customer(company=company); service_type=service_type or random.choice(company.get("service_types",self.SERVICE_TYPES)); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); hours=random.choice([1,1.5,2,3,4,6,8]); equip=round(random.uniform(0,12000),2) if service_type in ("Installation","Thermostat Replacement","Controls Upgrade","Ducting") else 0.0; materials=round(random.uniform(80,1800),2); labor=round(float(company.get("hourly_rate",160.0))*hours,2); callout=float(company.get("callout_fee",120.0)); sub=round(equip+materials+labor+callout,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"quote_id":f"hvq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service_type,"estimated_hours":hours,"equipment_cost":equip,"materials_cost":materials,"labor_rate":float(company.get("hourly_rate",160.0)),"labor_cost":labor,"callout_fee":callout,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"warranty_months":int(company.get("workmanship_warranty_months",12) or 12),"approved":random.choice([True,True,False]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Includes equipment","Warranty included","Valid for 14 days","Emergency callout fee included"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HVAC Installation Job")
    def generate_hvac_installation_job(self,company=None,quote=None,technician=None,start_date=None,hours=None,status=None,overrides=None):
        """Generates an HVAC installation or service job with labor, material, equipment costs, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``technician_id``, ``technician_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``equipment_cost``, ``material_cost``, ``labor_cost``, ``callout_fee``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``parts_used``, ``vacuum_test_done``, ``temperature_test_passed``, ``customer_signoff``, ``photos_count``, ``warranty_expiry``, ``company``, ``quote``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HVAC Installation Job |
        """
        company=company or self.generate_hvac_company(); quote=quote or self.generate_hvac_quote(company=company); technician=technician or self.generate_hvac_technician(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=float(hours) if hours is not None else float(quote.get("estimated_hours",2) or 2); equip=round(float(quote.get("equipment_cost",0.0)),2); mat=round(float(quote.get("materials_cost",200.0)),2); labor=round(float(technician.get("hourly_rate",160.0))*dur,2); callout=float(quote.get("callout_fee",120.0)); sub=round(equip+mat+labor+callout,2); vat=round(sub*0.15,2)
        record={"job_id":f"hvj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["07:00","08:00","09:00","10:00","13:00","15:00"]),"duration_hours":dur,"equipment_cost":equip,"material_cost":mat,"labor_cost":labor,"callout_fee":callout,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"parts_used":random.sample(["Filter","Capacitor","Thermostat","Fan motor","Gas R410A","Drain pump","Contactor","Thermistor"],k=random.randint(1,3)),"vacuum_test_done":random.choice([True,True,True,False]),"temperature_test_passed":random.choice([True,True,True,False]),"customer_signoff":random.choice([True,True,False]),"photos_count":random.randint(0,10),"warranty_expiry":(day+timedelta(days=30*int(company.get("workmanship_warranty_months",12) or 12))).isoformat(),"company":company,"quote":quote,"technician":technician,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Cooling restored","System tested","Customer satisfied","Follow-up advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HVAC Maintenance Visit")
    def generate_hvac_maintenance_visit(self,company=None,customer=None,technician=None,unit=None,visit_date=None,hours=None,status=None,overrides=None):
        """Generates a maintenance visit with tasks, labor, parts, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_code``, ``company_id``, ``customer_id``, ``customer_name``, ``customer_ref``, ``unit_id``, ``technician_id``, ``technician_name``, ``date``, ``duration_hours``, ``visit_type``, ``tasks``, ``temperature_before_c``, ``temperature_after_c``, ``faults_found``, ``parts_cost``, ``labor_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``next_service_months``, ``company``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HVAC Maintenance Visit |
        """
        company=company or self.generate_hvac_company(); customer=customer or unit.get("customer") if unit else self.generate_hvac_customer(company=company); technician=technician or self.generate_hvac_technician(company=company); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3]); labor=round(float(technician.get("hourly_rate",160.0))*dur,2); parts=round(random.choice([0,80,150,250,450,800]),2); sub=round(labor+parts,2); vat=round(sub*0.15,2)
        record={"visit_id":f"hvm_{secrets.token_hex(4)}","visit_code":f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"customer_ref":customer,"unit_id":unit.get("unit_id") if unit else None,"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"duration_hours":dur,"visit_type":random.choice(["Annual Service","Filter Cleaning","Gas Check","Coil Cleaning","Performance Check","Fault Diagnosis","Duct Inspection"]),"tasks":random.sample(["Clean filters","Check gas pressure","Clean condenser coil","Check drain","Test thermostat","Measure supply temperature","Inspect electrical connections"],k=random.randint(2,5)),"temperature_before_c":round(random.uniform(22,32),1),"temperature_after_c":round(random.uniform(16,22),1),"faults_found":random.randint(0,3),"parts_cost":parts,"labor_cost":labor,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"next_service_months":random.choice([3,6,12]),"company":company,"technician":technician,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Filters cleaned","Cooling improved","Next service scheduled","Parts replaced"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HVAC Repair Order")
    def generate_hvac_repair_order(self,company=None,customer=None,unit=None,technician=None,repair_date=None,issue=None,hours=None,status=None,overrides=None):
        """Generates a repair order with issue, parts, labor, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``repair_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``issue`` (default ``None``): Optional issue description override.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``repair_id``, ``repair_code``, ``company_id``, ``customer_id``, ``customer_name``, ``unit_id``, ``technician_id``, ``technician_name``, ``date``, ``issue``, ``emergency``, ``parts_cost``, ``labor_cost``, ``callout_fee``, ``duration_hours``, ``parts_used``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``working_after``, ``follow_up_needed``, ``company``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HVAC Repair Order |
        """
        company=company or self.generate_hvac_company(); customer=customer or self.generate_hvac_customer(company=company); technician=technician or self.generate_hvac_technician(company=company); day=date.fromisoformat(str(repair_date)) if repair_date else self._date_from_days(0); issue=issue or random.choice(["Not cooling","Water leak","Noisy fan","Not turning on","Ice buildup","Bad smell","Breaker trips","Remote not working"]); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3]); parts=round(random.uniform(80,1800),2); labor=round(float(technician.get("hourly_rate",160.0))*dur,2); callout=float(company.get("callout_fee",120.0)); sub=round(parts+labor+callout,2); vat=round(sub*0.15,2)
        record={"repair_id":f"hvr_{secrets.token_hex(4)}","repair_code":f"REP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"unit_id":unit.get("unit_id") if unit else None,"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"issue":issue,"emergency":random.choice([True,False]),"parts_cost":parts,"labor_cost":labor,"callout_fee":callout,"duration_hours":dur,"parts_used":random.sample(["Capacitor","Fan motor","Compressor","Gas R410A","Thermostat","Drain pump","PCB board","Remote"],k=random.randint(1,3)),"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"working_after":random.choice([True,True,True,False]),"follow_up_needed":random.choice([False,False,True]),"company":company,"technician":technician,"currency":"SAR","status":status or random.choice(["requested","scheduled","in_progress","completed","completed","cancelled"]),"notes":random.choice(["","Part replaced","Cooling restored","Customer advised service","Emergency visit"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HVAC Warranty")
    def generate_hvac_warranty(self,company=None,unit=None,job=None,warranty_years=None,start_date=None,status=None,overrides=None):
        """Generates a warranty with coverage, exclusions, dates, claim state and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``warranty_years`` (default ``None``): Optional duration/value for warranty years; generated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``warranty_id``, ``warranty_number``, ``company_id``, ``unit_id``, ``job_id``, ``customer_id``, ``customer_name``, ``unit_type``, ``brand``, ``warranty_type``, ``warranty_years``, ``start_date``, ``end_date``, ``coverage``, ``exclusions``, ``transferable``, ``annual_service_required``, ``claim_active``, ``claim_description``, ``company``, ``unit``, ``job``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HVAC Warranty |
        """
        company=company or self.generate_hvac_company(); unit=unit or self.generate_hvac_unit(company=company); job=job or self.generate_hvac_installation_job(company=company); years=int(warranty_years) if warranty_years is not None else int(company.get("workmanship_warranty_months",12) or 12)//12 or 1; day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        record={"warranty_id":f"hvw_{secrets.token_hex(4)}","warranty_number":f"WAR-{random.randint(100000,999999)}","company_id":company.get("company_id"),"unit_id":unit.get("unit_id"),"job_id":job.get("job_id"),"customer_id":unit.get("customer_id"),"customer_name":unit.get("customer_name"),"unit_type":unit.get("unit_type"),"brand":unit.get("brand"),"warranty_type":random.choice(["Workmanship","Manufacturer","Compressor","Parts & Labor","Extended"]),"warranty_years":years,"start_date":day.isoformat(),"end_date":(day+timedelta(days=365*years)).isoformat(),"coverage":random.sample(["Labor","Parts","Compressor","Controls","Leak repair","Annual inspection"],k=random.randint(2,4)),"exclusions":random.sample(["Acts of God","Unauthorized modifications","Lack of maintenance","Power surge","Physical damage"],k=random.randint(1,3)),"transferable":random.choice([True,True,False]),"annual_service_required":random.choice([True,True,False]),"claim_active":random.choice([False,False,True]),"claim_description":random.choice(["None","Compressor fault","Leak","PCB failure",None]),"company":company,"unit":unit,"job":job,"currency":"SAR","status":status or random.choice(["active","active","claim_open","expired","void"]),"notes":random.choice(["","Register on portal","Annual maintenance advised","Keep receipt safe","Coverage active"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate HVAC Invoice")
    def generate_hvac_invoice(self,company=None,quote=None,job=None,maintenance_visit=None,repair_order=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled HVAC invoice from quotes, jobs, maintenance visits and repair orders.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``maintenance_visit`` (default ``None``): Optional maintenance visit value; the default or a generated value is used when omitted.
        - ``repair_order`` (default ``None``): Optional repair order value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate HVAC Invoice |
        """
        company=company or self.generate_hvac_company(); items=[]
        if job: items.append({"description":f"{job.get('service_type','HVAC job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','HVAC quote')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if maintenance_visit: items.append({"description":f"Maintenance: {maintenance_visit.get('visit_type','')}","quantity":1,"unit_price":float(maintenance_visit.get("subtotal",0.0))})
        if repair_order: items.append({"description":f"Repair: {repair_order.get('issue','')}","quantity":1,"unit_price":float(repair_order.get("subtotal",0.0))})
        if not items: items.append({"description":"HVAC service callout","quantity":1,"unit_price":float(company.get("callout_fee",120.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"hvi_{secrets.token_hex(4)}","invoice_number":f"INV-HVAC-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Maintenance included","Repair included"])}
        return self._merge_overrides(record,overrides)
