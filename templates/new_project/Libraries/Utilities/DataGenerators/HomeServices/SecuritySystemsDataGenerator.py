import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class SecuritySystemsDataGenerator:
    """Robot Framework library for security-systems test data: companies, technicians, customers, security systems, quotes, installation jobs, monitoring plans, alarm events, maintenance visits and invoices.

    Generators are dynamic, derive quote and job totals, monitoring discounts, alarm response metrics and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Security Company | city=Riyadh |
    | ${quote}= | Generate Security Quote | discount_percent=5 |
    | ${alarm}= | Generate Security Alarm Event |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SYSTEM_TYPES=["CCTV","Burglar Alarm","Access Control","Smart Lock","Intercom","Motion Sensor","Glass Break Sensor","Fire Alarm","Perimeter Fence","Video Doorbell"]
    SERVICE_TYPES=["Installation","Maintenance","Monitoring","Emergency Repair","System Upgrade","Inspection","Remote Support","Cloud Video Setup","Access Control Setup"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["SafeGuard Security","Al Noor Security","SecureHome","Gulf Protection","WatchTower","Sentinel Systems","SafeTech","Fortress Security"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(SecuritySystemsDataGenerator.NAMES)} {random.choice(SecuritySystemsDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Security System Types")
    def get_security_system_types(self):
        """Returns supported security system types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Security System Types |
        """
        return list(self.SYSTEM_TYPES)
    @keyword("Get Security Systems Service Types")
    def get_security_service_types(self):
        """Returns supported security service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Security Systems Service Types |
        """
        return list(self.SERVICE_TYPES)
    @keyword("Generate Security Company")
    def generate_security_company(self,name=None,city=None,status=None,overrides=None):
        """Generates a security company with technicians, services, licenses, monitoring center and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``emergency_phone``, ``email``, ``website``, ``technicians_count``, ``crews_count``, ``system_types``, ``service_types``, ``licensed``, ``license_number``, ``license_expiry``, ``insured``, ``monitoring_center``, ``monitoring_24x7``, ``cloud_recording``, ``smart_home_integration``, ``access_control``, ``fire_alarm``, ``remote_support``, ``emergency_service``, ``free_assessment``, ``maintenance_plans``, ``workmanship_warranty_months``, ``service_radius_km``, ``callout_fee``, ``hourly_rate``, ``emergency_fee``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"sec_{secrets.token_hex(4)}","company_code":f"SEC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","emergency_phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"service_{secrets.token_hex(3)}@security.example.sa","website":f"https://www.security_{secrets.token_hex(2)}.example.sa","technicians_count":random.randint(2,80),"crews_count":random.randint(1,18),"system_types":random.sample(self.SYSTEM_TYPES,k=random.randint(5,9)),"service_types":random.sample(self.SERVICE_TYPES,k=random.randint(4,8)),"licensed":True,"license_number":f"SLD-{random.randint(10000,99999)}","license_expiry":self._date_from_days(random.randint(60,900)).isoformat(),"insured":True,"monitoring_center":random.choice([True,True,False]),"monitoring_24x7":random.choice([True,True,False]),"cloud_recording":random.choice([True,True,False]),"smart_home_integration":random.choice([True,True,False]),"access_control":random.choice([True,True,False]),"fire_alarm":random.choice([True,True,False]),"remote_support":random.choice([True,True,False]),"emergency_service":random.choice([True,True,False]),"free_assessment":random.choice([True,True,False]),"maintenance_plans":random.choice([True,True,False]),"workmanship_warranty_months":random.choice([6,12,24]),"service_radius_km":random.randint(10,150),"callout_fee":round(random.uniform(80,280),2),"hourly_rate":round(random.uniform(100,320),2),"emergency_fee":round(random.uniform(150,600),2),"working_hours":random.choice(["07:00-19:00","08:00-18:00","07:00-22:00","24/7"]),"staff_count":random.randint(5,120),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1300),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","24/7 monitoring","Cloud recording","Smart home integration","Licensed installer"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Security Technician")
    def generate_security_technician(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a security technician with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``emergency_on_call``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Technician |
        """
        company=company or self.generate_security_company(); name=name or self._person()
        record={"technician_id":f"sectech_{secrets.token_hex(4)}","technician_code":f"TECH-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@technician.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["CCTV","Burglar Alarm","Access Control","Smart Locks","Fire Alarm","Intercom","Network Configuration","Monitoring Systems","Access Control"]),"certifications":random.sample(["Security Systems Level 1","Security Systems Level 2","CCTV Installation","Access Control Certification","Fire Alarm Certification","First Aid","Working at Height"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Motorbike"]),"tools":random.sample(["Crimper","Multimeter","IP Scanner","Drill","Cable tester","Ladder","Thermal camera"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2500),"hourly_rate":round(random.uniform(90,300),2),"emergency_on_call":random.choice([True,True,False]),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_call","on_leave","training","inactive"]),"notes":random.choice(["","CCTV specialist","Access control expert","Emergency team","Bilingual"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Security Customer")
    def generate_security_customer(self,company=None,name=None,property_type=None,status=None,overrides=None):
        """Generates a security customer with property type, address, current system and preferences.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``floors_count``, ``cameras_count``, ``doors_protected``, ``current_system``, ``smart_home_ready``, ``monitoring_required``, ``preferred_time``, ``loyalty_points``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Customer |
        """
        company=company or self.generate_security_company(); name=name or self._person()
        record={"customer_id":f"seccu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","property_type":property_type or random.choice(["Villa","Apartment","Office","Warehouse","School","Hospital","Mosque","Factory","Retail Store","Construction Site"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","buildings_count":random.randint(1,4),"floors_count":random.randint(1,10),"cameras_count":random.randint(0,60),"doors_protected":random.randint(1,20),"current_system":random.choice(["None","Legacy CCTV","Alarm Only","Access Control","Full Security"]),"smart_home_ready":random.choice([True,True,False]),"monitoring_required":random.choice([True,True,False]),"preferred_time":random.choice(["Morning","Afternoon","Evening","Any"]),"loyalty_points":random.randint(0,900),"company":company,"currency":"SAR","status":status or random.choice(["active","active","new","overdue","inactive"]),"notes":random.choice(["","Repeat customer","Commercial contract","Needs upgrade","Monitored site"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Security System")
    def generate_security_system(self,company=None,customer=None,system_type=None,name=None,status=None,overrides=None):
        """Generates a security system with type, cameras, sensors, storage, connectivity and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``system_type`` (default ``None``): Optional solar system type override.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``system_id``, ``system_code``, ``company_id``, ``customer_id``, ``customer_name``, ``name``, ``system_type``, ``brand``, ``model``, ``cameras_count``, ``camera_resolution``, ``nvr_channels``, ``storage_tb``, ``alarm_sensors``, ``motion_sensors``, ``access_doors``, ``intercom``, ``fire_alarm_integrated``, ``cloud_backup``, ``remote_view``, ``wifi_enabled``, ``poe_ports``, ``battery_backup``, ``install_date``, ``warranty_expiry``, ``system_health``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security System |
        """
        company=company or self.generate_security_company(); customer=customer or self.generate_security_customer(company=company); stype=system_type or random.choice(company.get("system_types",self.SYSTEM_TYPES)); name=name or f"{stype} System"
        record={"system_id":f"secs_{secrets.token_hex(4)}","system_code":f"SYS-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"name":name,"system_type":stype,"brand":random.choice(["Hikvision","Dahua","Bosch","Honeywell","Axis","Ajax","Ubiquiti","DSC"]),"model":f"MDL-{random.randint(100,999)}","cameras_count":random.randint(0,32),"camera_resolution":random.choice(["2MP","4MP","5MP","8MP","4K"]),"nvr_channels":random.choice([4,8,16,32,64]),"storage_tb":random.choice([0,1,2,4,8,16,32]),"alarm_sensors":random.randint(0,24),"motion_sensors":random.randint(0,12),"access_doors":random.randint(0,12),"intercom":random.choice([True,False]),"fire_alarm_integrated":random.choice([True,False]),"cloud_backup":random.choice([True,True,False]),"remote_view":random.choice([True,True,True]),"wifi_enabled":random.choice([True,True,False]),"poe_ports":random.choice([4,8,16,24,48]),"battery_backup":random.choice([True,True,False]),"install_date":self._date_from_days(-random.randint(0,700)).isoformat(),"warranty_expiry":self._date_from_days(random.randint(0,700)).isoformat(),"system_health":random.choice(["Excellent","Good","Fair","Needs service"]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["online","online","online","armed","disarmed","offline","maintenance"]),"notes":random.choice(["","Cloud backup enabled","Remote viewing configured","Battery backup","Needs camera cleaning"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Security Quote")
    def generate_security_quote(self,company=None,customer=None,service_type=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a security quote with equipment, installation, materials, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``estimated_hours``, ``equipment_cost``, ``materials_cost``, ``labor_rate``, ``labor_cost``, ``callout_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``system_type``, ``monitoring_included``, ``warranty_months``, ``approved``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Quote |
        """
        company=company or self.generate_security_company(); customer=customer or self.generate_security_customer(company=company); service=service_type or random.choice(company.get("service_types",self.SERVICE_TYPES)); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); hours=random.choice([2,3,4,6,8,12,16]); equip=round(random.uniform(500,18000),2) if service in ("Installation","System Upgrade","Access Control Setup","Cloud Video Setup") else round(random.uniform(0,1200),2); mat=round(random.uniform(50,1500),2); labor=round(float(company.get("hourly_rate",160.0))*hours,2); callout=float(company.get("callout_fee",120.0)); sub=round(equip+mat+labor+callout,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"quote_id":f"secq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service,"estimated_hours":hours,"equipment_cost":equip,"materials_cost":mat,"labor_rate":float(company.get("hourly_rate",160.0)),"labor_cost":labor,"callout_fee":callout,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"system_type":random.choice(company.get("system_types",self.SYSTEM_TYPES)),"monitoring_included":random.choice([True,False]),"warranty_months":int(company.get("workmanship_warranty_months",12) or 12),"approved":random.choice([True,True,False]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Includes equipment","Warranty included","Valid for 14 days","Monitoring option available"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Security Installation Job")
    def generate_security_installation_job(self,company=None,quote=None,technician=None,start_date=None,hours=None,status=None,overrides=None):
        """Generates a security installation or service job with costs, testing, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``technician_id``, ``technician_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``equipment_cost``, ``material_cost``, ``labor_cost``, ``callout_fee``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``cameras_installed``, ``sensors_installed``, ``cables_meters``, ``testing_passed``, ``remote_access_configured``, ``customer_training_done``, ``photos_count``, ``warranty_expiry``, ``company``, ``quote``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Installation Job |
        """
        company=company or self.generate_security_company(); quote=quote or self.generate_security_quote(company=company); tech=technician or self.generate_security_technician(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=float(hours) if hours is not None else float(quote.get("estimated_hours",4) or 4); equip=round(float(quote.get("equipment_cost",0.0)),2); mat=round(float(quote.get("materials_cost",100.0)),2); labor=round(float(tech.get("hourly_rate",160.0))*dur,2); callout=float(quote.get("callout_fee",120.0)); sub=round(equip+mat+labor+callout,2); vat=round(sub*0.15,2)
        record={"job_id":f"secj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"technician_id":tech.get("technician_id"),"technician_name":tech.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["07:00","08:00","09:00","10:00","13:00","15:00"]),"duration_hours":dur,"equipment_cost":equip,"material_cost":mat,"labor_cost":labor,"callout_fee":callout,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"cameras_installed":random.randint(0,20),"sensors_installed":random.randint(0,15),"cables_meters":random.randint(0,300),"testing_passed":random.choice([True,True,True,False]),"remote_access_configured":random.choice([True,True,False]),"customer_training_done":random.choice([True,True,False]),"photos_count":random.randint(0,10),"warranty_expiry":(day+timedelta(days=30*int(company.get("workmanship_warranty_months",12) or 12))).isoformat(),"company":company,"quote":quote,"technician":tech,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","System tested","Customer trained","Remote access configured","Follow-up advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Security Monitoring Plan")
    def generate_security_monitoring_plan(self,company=None,customer=None,plan=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a monitoring plan with term, monthly fee, discount, VAT, total and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_number``, ``company_id``, ``customer_id``, ``customer_name``, ``plan``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``response_minutes``, ``patrol_response``, ``video_verification``, ``mobile_app_access``, ``cloud_recording``, ``cellular_backup``, ``battery_backup``, ``auto_renew``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Monitoring Plan |
        """
        company=company or self.generate_security_company(); customer=customer or self.generate_security_customer(company=company); plan=plan or random.choice(["Basic Monitoring","Home Secure","Business Secure","Premium 24/7","Video Verification","Fire Monitoring"]); dur=int(months) if months is not None else random.choice([6,12,24,36]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base={"Basic Monitoring":150.0,"Home Secure":250.0,"Business Secure":550.0,"Premium 24/7":950.0,"Video Verification":450.0,"Fire Monitoring":650.0}.get(plan,300.0); monthly=round(base*random.uniform(1.0,1.2),2); sub=round(monthly*dur,2); dp=15 if dur>=24 else (10 if dur>=12 else (5 if dur>=6 else 0)); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"secmp_{secrets.token_hex(4)}","plan_number":f"PLAN-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"monthly_fee":monthly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"response_minutes":random.choice([2,3,5,10,15]),"patrol_response":random.choice([True,True,False]),"video_verification":random.choice([True,True,False]),"mobile_app_access":True,"cloud_recording":random.choice([True,True,False]),"cellular_backup":random.choice([True,False]),"battery_backup":random.choice([True,False]),"auto_renew":random.choice([True,False]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","24/7 monitoring","Patrol response included","Cloud recording included","Auto-renew enabled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Security Alarm Event")
    def generate_security_alarm_event(self,company=None,customer=None,system=None,event_date=None,event_type=None,severity=None,response_minutes=None,status=None,overrides=None):
        """Generates an alarm event with type, severity, response time, actions and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``event_type`` (default ``None``): Optional event type override; a realistic value is chosen when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``response_minutes`` (default ``None``): Optional duration/value for response minutes; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``alarm_id``, ``alarm_code``, ``company_id``, ``customer_id``, ``customer_name``, ``system_id``, ``date``, ``event_time``, ``event_type``, ``severity``, ``zone``, ``triggered_by``, ``auto_verified``, ``response_minutes``, ``sla_minutes``, ``sla_met``, ``police_called``, ``owner_called``, ``false_alarm``, ``dispatched``, ``response_outcome``, ``recording_clip_saved``, ``notes_text``, ``company``, ``customer``, ``system``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Alarm Event |
        """
        company=company or self.generate_security_company(); customer=customer or self.generate_security_customer(company=company); system=system or self.generate_security_system(company=company,customer=customer); day=date.fromisoformat(str(event_date)) if event_date else self._date_from_days(0); etype=event_type or random.choice(["Intrusion","Door Forced","Motion Detected","Glass Break","Fire Alarm","Panic Button","Camera Offline","Smart Lock Alert","Loitering"]); sev=severity or random.choice(["Low","Medium","High","Critical"]); resp=int(response_minutes) if response_minutes is not None else random.randint(1,30); sla={"Low":30,"Medium":15,"High":10,"Critical":5}.get(sev,15); met=resp<=sla
        record={"alarm_id":f"seca_{secrets.token_hex(4)}","alarm_code":f"ALM-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"system_id":system.get("system_id"),"date":day.isoformat(),"event_time":random.choice(["00:15","02:30","06:45","09:20","14:10","18:35","22:50"]),"event_type":etype,"severity":sev,"zone":random.choice(["Front Door","Back Door","Garage","Living Room","Office","Warehouse","Perimeter Fence","Fire Panel"]),"triggered_by":random.choice(["Sensor","Manual","Camera Analytics","Panic Button","System Test"]),"auto_verified":random.choice([True,True,False]),"response_minutes":resp,"sla_minutes":sla,"sla_met":met,"police_called":random.choice([False,False,True]) if sev in ("High","Critical") else False,"owner_called":random.choice([True,True,True]),"false_alarm":random.choice([False,False,False,True]),"dispatched":random.choice([True,True,False]),"response_outcome":random.choice(["False alarm","Owner verified","Issue confirmed","Resolved remotely","Patrol dispatched"]),"recording_clip_saved":random.choice([True,True,False]),"notes_text":random.choice(["","Sensor triggered by pet","Door left open","Owner confirmed safe","Camera verified","Patrol sent"]),"company":company,"customer":customer,"system":system,"currency":"SAR","status":status or random.choice(["open","open","investigating","dispatched","resolved","resolved","closed"]),"notes":random.choice(["","Verified by operator","Owner confirmed","Patrol responded","False alarm"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Security Maintenance Visit")
    def generate_security_maintenance_visit(self,company=None,customer=None,technician=None,system=None,visit_date=None,hours=None,status=None,overrides=None):
        """Generates a maintenance visit with tasks, labor, parts, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``system`` (default ``None``): Optional solar system dictionary used to link production/maintenance/permit fields.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_code``, ``company_id``, ``customer_id``, ``customer_name``, ``system_id``, ``technician_id``, ``technician_name``, ``date``, ``duration_hours``, ``visit_type``, ``tasks``, ``cameras_tested``, ``sensors_tested``, ``firmware_updated``, ``faults_found``, ``parts_cost``, ``labor_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``next_service_months``, ``customer_signoff``, ``company``, ``customer``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Maintenance Visit |
        """
        company=company or self.generate_security_company(); customer=customer or self.generate_security_customer(company=company); tech=technician or self.generate_security_technician(company=company); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3]); labor=round(float(tech.get("hourly_rate",160.0))*dur,2); parts=round(random.choice([0,80,150,250,450,800]),2); sub=round(labor+parts,2); vat=round(sub*0.15,2)
        record={"visit_id":f"secmv_{secrets.token_hex(4)}","visit_code":f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"system_id":system.get("system_id") if system else None,"technician_id":tech.get("technician_id"),"technician_name":tech.get("name"),"date":day.isoformat(),"duration_hours":dur,"visit_type":random.choice(["Preventive Maintenance","Camera Cleaning","Battery Replacement","Firmware Update","Alarm Test","System Inspection","Fault Diagnosis"]),"tasks":random.sample(["Clean camera lenses","Test alarm sensors","Replace backup battery","Update firmware","Check wiring","Verify remote access","Test sirens"],k=random.randint(2,5)),"cameras_tested":random.randint(0,30),"sensors_tested":random.randint(0,20),"firmware_updated":random.choice([True,True,False]),"faults_found":random.randint(0,3),"parts_cost":parts,"labor_cost":labor,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"next_service_months":random.choice([3,6,12]),"customer_signoff":random.choice([True,True,False]),"company":company,"customer":customer,"technician":tech,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","System checked","Battery replaced","Cameras cleaned","Next visit scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Security Invoice")
    def generate_security_invoice(self,company=None,quote=None,job=None,monitoring_plan=None,maintenance_visit=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled security invoice from quotes, jobs, monitoring plans and maintenance visits.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``monitoring_plan`` (default ``None``): Optional monitoring plan value; the default or a generated value is used when omitted.
        - ``maintenance_visit`` (default ``None``): Optional maintenance visit value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Security Invoice |
        """
        company=company or self.generate_security_company(); items=[]
        if job: items.append({"description":f"{job.get('service_type','Security job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','Security quote')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if monitoring_plan: items.append({"description":f"Monitoring plan: {monitoring_plan.get('plan','')} ({monitoring_plan.get('months',1)} months)","quantity":1,"unit_price":float(monitoring_plan.get("subtotal",0.0))})
        if maintenance_visit: items.append({"description":f"Maintenance: {maintenance_visit.get('visit_type','')}","quantity":1,"unit_price":float(maintenance_visit.get("subtotal",0.0))})
        if not items: items.append({"description":"Security service callout","quantity":1,"unit_price":float(company.get("callout_fee",120.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"seci_{secrets.token_hex(4)}","invoice_number":f"INV-SEC-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Monitoring included","Maintenance included"])}
        return self._merge_overrides(record,overrides)
