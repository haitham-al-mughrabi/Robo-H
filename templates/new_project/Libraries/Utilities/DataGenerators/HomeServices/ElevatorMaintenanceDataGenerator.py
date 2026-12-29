import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class ElevatorMaintenanceDataGenerator:
    """Robot Framework library for elevator-maintenance test data: companies, technicians, customers, crews, inspections, quotes, jobs, safety certificates, maintenance visits and invoices.

    Generators are dynamic, derive inspection grades, quote totals, job labor and material totals, certificate validity dates, maintenance visit totals, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Elevator Company | city=Riyadh |
    | ${quote}= | Generate Elevator Maintenance Quote | elevators_count=3 | floors=12 |
    | ${job}= | Generate Elevator Maintenance Job | hours=4 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SERVICES=["Preventive Maintenance","Emergency Repair","Modernization","Installation","Inspection","Safety Certification","Door Repair","Motor Service","Controller Repair","Cabin Cleaning","Cable Replacement","Rescue Training"]
    ELEVATOR_TYPES=["Passenger","Freight","Service","Hospital Bed","Home Lift","Dumbwaiter","Escalator","Moving Walkway"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["ElevatePro","Al Noor Elevators","LiftCare","Gulf Elevator Services","Crescent Lifts","Prime Elevator","Desert Lift Maintenance","FreshLift"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(ElevatorMaintenanceDataGenerator.NAMES)} {random.choice(ElevatorMaintenanceDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Elevator Services")
    def get_elevator_services(self):
        """Returns supported elevator maintenance service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Elevator Services |
        """
        return list(self.SERVICES)
    @keyword("Get Elevator Types")
    def get_elevator_types(self):
        """Returns supported elevator and lift types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Elevator Types |
        """
        return list(self.ELEVATOR_TYPES)
    @keyword("Generate Elevator Company")
    def generate_elevator_company(self,name=None,city=None,status=None,overrides=None):
        """Generates an elevator maintenance company with crews, services, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``technicians_count``, ``crews_count``, ``service_types``, ``elevator_types``, ``emergency_24_7``, ``licensed``, ``safety_certified``, ``modernization_service``, ``installation_service``, ``rescue_training``, ``maintenance_contracts``, ``workmanship_warranty_months``, ``service_radius_km``, ``hourly_rate``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elevator Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"elc_{secrets.token_hex(4)}","company_code":f"ELV-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"service_{secrets.token_hex(3)}@elevator.example.sa","website":f"https://www.elevator_{secrets.token_hex(2)}.example.sa","technicians_count":random.randint(3,90),"crews_count":random.randint(1,16),"service_types":random.sample(self.SERVICES,k=random.randint(5,10)),"elevator_types":random.sample(self.ELEVATOR_TYPES,k=random.randint(4,7)),"emergency_24_7":random.choice([True,True,True]),"licensed":True,"safety_certified":random.choice([True,True,False]),"modernization_service":random.choice([True,True,False]),"installation_service":random.choice([True,True,False]),"rescue_training":random.choice([True,True,False]),"maintenance_contracts":random.choice([True,True,True]),"workmanship_warranty_months":random.choice([3,6,12,24]),"service_radius_km":random.randint(10,150),"hourly_rate":round(random.uniform(150,420),2),"working_hours":random.choice(["24/7","07:00-19:00","08:00-18:00","Emergency 24/7"]),"staff_count":random.randint(5,120),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1200),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","24/7 emergency","Safety certified","Modernization","Rescue training"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Elevator Technician")
    def generate_elevator_technician(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an elevator technician with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elevator Technician |
        """
        company=company or self.generate_elevator_company(); name=name or self._person()
        record={"technician_id":f"elt_{secrets.token_hex(4)}","technician_code":f"ELV-T-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@technician.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Preventive Maintenance","Emergency Repair","Modernization","Door Repair","Motor Service","Controller Repair","Cable Replacement","Rescue Operations"]),"certifications":random.sample(["Elevator Technician","Electrical Safety","Mechanical Safety","Rescue Operations","First Aid","Confined Space","Lift Inspection"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Motorbike"]),"tools":random.sample(["Multimeter","Torque wrench","Door gauge","Controller tester","Safety harness","Rescue key","Lubrication kit"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2000),"hourly_rate":round(random.uniform(110,360),2),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_call","on_leave","training","inactive"]),"notes":random.choice(["","Emergency certified","Rescue expert","Bilingual","Modernization trained"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Elevator Customer")
    def generate_elevator_customer(self,company=None,name=None,building_type=None,status=None,overrides=None):
        """Generates an elevator customer with building type, floors, elevator count, contract and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``building_type`` (default ``None``): Optional building type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``contact_name``, ``contact_email``, ``phone``, ``building_type``, ``city``, ``district``, ``address``, ``floors_count``, ``elevators_count``, ``elevator_types``, ``annual_inspections``, ``contract_active``, ``contract_months``, ``emergency_contact``, ``access_instructions``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elevator Customer |
        """
        company=company or self.generate_elevator_company(); name=name or random.choice(["Al Noor Tower","Saudi Business Center","Gulf Residency","Crescent Mall","Falcon Hospital","Oasis Hotel","Cedar Plaza","Green Tower"])+" "+self._person(); elevators=random.randint(1,40)
        record={"customer_id":f"elcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"contact_name":self._person(),"contact_email":f"facilities_{secrets.token_hex(3)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","building_type":building_type or random.choice(["Residential Tower","Office Tower","Mall","Hospital","Hotel","School","Warehouse","Mixed-Use"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","floors_count":random.randint(2,60),"elevators_count":elevators,"elevator_types":random.sample(self.ELEVATOR_TYPES,k=random.randint(1,3)),"annual_inspections":random.choice([1,2,4]),"contract_active":random.choice([True,True,False]),"contract_months":random.choice([6,12,24,36]),"emergency_contact":self._person(),"access_instructions":random.choice(["","Security desk","Call on arrival","Service entrance","Parking available"]),"company":company,"currency":"SAR","status":status or random.choice(["active","active","contract","new","inactive"]),"notes":random.choice(["","Annual contract","Emergency line","Multiple elevators","Modernization planned"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Elevator Crew")
    def generate_elevator_crew(self,company=None,name=None,leader=None,members=None,status=None,overrides=None):
        """Generates an elevator maintenance crew with leader, member count, skills, vehicle, capacity and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``leader`` (default ``None``): Optional leader value; the default or a generated value is used when omitted.
        - ``members`` (default ``None``): Optional members value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``crew_id``, ``crew_code``, ``company_id``, ``company_name``, ``name``, ``leader_name``, ``members_count``, ``member_names``, ``specialties``, ``vehicle``, ``equipment``, ``daily_capacity_elevators``, ``hourly_rate``, ``jobs_completed``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elevator Crew |
        """
        company=company or self.generate_elevator_company(); leader=leader or self._person(); count=int(members) if members is not None else random.randint(2,6); name=name or f"Crew {random.choice(['A','B','C','D','Alpha','Bravo','Delta','North','South'])}-{random.randint(1,99)}"
        record={"crew_id":f"elcw_{secrets.token_hex(4)}","crew_code":f"CREW-{random.randint(1000,9999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"leader_name":leader,"members_count":count,"member_names":[self._person() for _ in range(count)],"specialties":random.sample(company.get("service_types",self.SERVICES),k=min(3,len(company.get("service_types",self.SERVICES)))),"vehicle":random.choice(["Crew Van","Pickup Truck","Service Truck","Trailer"]),"equipment":random.sample(["Multimeters","Torque wrenches","Door gauges","Controller testers","Safety harnesses","Rescue keys","Lubrication kits"],k=random.randint(2,5)),"daily_capacity_elevators":random.randint(2,25),"hourly_rate":round(random.uniform(220,750),2),"jobs_completed":random.randint(5,350),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["available","on_job","emergency","scheduled","training","inactive"]),"notes":random.choice(["","Emergency ready","Modernization team","Rescue trained","Commercial contracts"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Elevator Inspection")
    def generate_elevator_inspection(self,company=None,customer=None,technician=None,inspection_date=None,status=None,overrides=None):
        """Generates an elevator inspection with issues, score, grade, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``technician_id``, ``technician_name``, ``date``, ``inspection_type``, ``elevators_inspected``, ``issues_found``, ``findings``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_inspection_days``, ``company``, ``customer``, ``technician``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elevator Inspection |
        """
        company=company or self.generate_elevator_company(); customer=customer or self.generate_elevator_customer(company=company); technician=technician or self.generate_elevator_technician(company=company); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(200,700),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"eli_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"date":day.isoformat(),"inspection_type":random.choice(["Annual Safety","Monthly","Preventive","Emergency","Modernization Assessment","Door Check","Controller Check","Rescue Drill"]),"elevators_inspected":random.randint(1,max(1,int(customer.get("elevators_count",1) or 1))),"issues_found":issues,"findings":random.sample(["Door alignment","Worn cable","Motor noise","Leveling issue","Controller alarm","Loose handrail","Lighting fault","Brake wear"],k=min(issues,8)),"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Adjust door","Replace cable","Service motor","Re-level car","Reset controller","Replace brake"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_inspection_days":random.choice([30,90,180,365]),"company":company,"customer":customer,"technician":technician,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Inspection passed","Door alignment noted","Cable check due","Controller reset"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Elevator Maintenance Quote")
    def generate_elevator_maintenance_quote(self,company=None,customer=None,service_type=None,elevators_count=None,floors=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates an elevator maintenance quote with elevators, floors, materials, labor, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``elevators_count`` (default ``None``): Optional number of elevators items; randomized when omitted.
        - ``floors`` (default ``None``): Optional floors value; the default or a generated value is used when omitted.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``elevators_count``, ``floors``, ``material_cost``, ``labor_cost``, ``equipment_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_hours``, ``warranty_months``, ``contract_months``, ``emergency_service_included``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elevator Maintenance Quote |
        """
        company=company or self.generate_elevator_company(); customer=customer or self.generate_elevator_customer(company=company); service=service_type or random.choice(company.get("service_types",self.SERVICES)); count=int(elevators_count) if elevators_count is not None else int(customer.get("elevators_count",2) or 2); flrs=int(floors) if floors is not None else int(customer.get("floors_count",5) or 5); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); material=round(count*random.uniform(250,900),2); labor=round(count*(flrs*random.uniform(15,40)+random.uniform(150,400)),2); equipment=round(count*random.uniform(50,180),2); sub=round(material+labor+equipment,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); warranty=int(company.get("workmanship_warranty_months",6) or 6)
        record={"quote_id":f"elq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service,"elevators_count":count,"floors":flrs,"material_cost":material,"labor_cost":labor,"equipment_cost":equipment,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"estimated_hours":max(1,int(count*random.uniform(1.5,4))),"warranty_months":warranty,"contract_months":random.choice([6,12,24]),"emergency_service_included":random.choice([True,True,False]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Annual contract","Warranty included","Emergency service included","Valid for 14 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Elevator Maintenance Job")
    def generate_elevator_maintenance_job(self,company=None,quote=None,technician=None,crew=None,start_date=None,hours=None,emergency_call=None,status=None,overrides=None):
        """Generates an elevator maintenance job with schedule, crew, materials, labor, emergency fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``technician`` (default ``None``): Optional pest technician dictionary used to link fields.
        - ``crew`` (default ``None``): Optional crew value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``emergency_call`` (default ``None``): Optional emergency call value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``technician_id``, ``technician_name``, ``crew_id``, ``crew_name``, ``service_type``, ``date``, ``start_time``, ``duration_hours``, ``elevators_count``, ``floors``, ``material_cost``, ``labor_cost``, ``emergency_call``, ``emergency_fee``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``elevator_shutdown``, ``safety_signage_placed``, ``parts_replaced``, ``report_delivered``, ``warranty_expiry``, ``company``, ``quote``, ``technician``, ``crew``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elevator Maintenance Job |
        """
        company=company or self.generate_elevator_company(); quote=quote or self.generate_elevator_maintenance_quote(company=company); technician=technician or self.generate_elevator_technician(company=company); crew=crew or self.generate_elevator_crew(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=float(hours) if hours is not None else max(1.0,float(quote.get("estimated_hours",2) or 2)); material=round(float(quote.get("material_cost",0.0))*random.uniform(0.75,1.15),2); labor=round(float(technician.get("hourly_rate",160.0))*dur,2); emergency=bool(emergency_call) if emergency_call is not None else random.choice([False,False,True]); emergency_fee=650.0 if emergency else 0.0; sub=round(material+labor+emergency_fee,2); vat=round(sub*0.15,2); warranty=int(quote.get("warranty_months",6) or 6)
        record={"job_id":f"elj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"technician_id":technician.get("technician_id"),"technician_name":technician.get("name"),"crew_id":crew.get("crew_id"),"crew_name":crew.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["07:00","08:00","09:00","10:00","13:00","15:00","20:00"]),"duration_hours":dur,"elevators_count":quote.get("elevators_count"),"floors":quote.get("floors"),"material_cost":material,"labor_cost":labor,"emergency_call":emergency,"emergency_fee":emergency_fee,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"elevator_shutdown":random.choice([True,False]),"safety_signage_placed":True,"parts_replaced":random.randint(0,5),"report_delivered":random.choice([True,True,False]),"warranty_expiry":(day+timedelta(days=30*warranty)).isoformat(),"company":company,"quote":quote,"technician":technician,"crew":crew,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Parts replaced","Emergency call-out","Safety signage placed","Report delivered"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Elevator Safety Certificate")
    def generate_elevator_safety_certificate(self,company=None,job=None,quote=None,customer=None,valid_months=None,start_date=None,status=None,overrides=None):
        """Generates an elevator safety certificate with dates, coverage, fee, VAT and total.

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
        Dictionary with keys: ``certificate_id``, ``certificate_number``, ``company_id``, ``job_id``, ``quote_id``, ``customer_id``, ``customer_name``, ``building_type``, ``start_date``, ``end_date``, ``valid_months``, ``elevators_count``, ``inspection_passed``, ``safety_compliant``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``renewal_reminder_days``, ``company``, ``job``, ``quote``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elevator Safety Certificate |
        """
        company=company or self.generate_elevator_company(); job=job or self.generate_elevator_maintenance_job(company=company); quote=quote or job.get("quote") or self.generate_elevator_maintenance_quote(company=company); customer=customer or job.get("customer") or self.generate_elevator_customer(company=company); months=int(valid_months) if valid_months is not None else random.choice([6,12,24]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); fee=round(random.uniform(250,900),2); vat=round(fee*0.15,2)
        record={"certificate_id":f"elcert_{secrets.token_hex(4)}","certificate_number":f"CERT-{random.randint(100000,999999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"quote_id":quote.get("quote_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"building_type":customer.get("building_type"),"start_date":day.isoformat(),"end_date":(day+timedelta(days=30*months)).isoformat(),"valid_months":months,"elevators_count":quote.get("elevators_count"),"inspection_passed":True,"safety_compliant":True,"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"renewal_reminder_days":30,"company":company,"job":job,"quote":quote,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","void"]),"notes":random.choice(["","Certificate issued","Safety compliant","Renewal reminder set","Valid for 12 months"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Elevator Maintenance Visit")
    def generate_elevator_maintenance_visit(self,company=None,job=None,customer=None,visit_date=None,hours=None,status=None,overrides=None):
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
        Dictionary with keys: ``visit_id``, ``visit_code``, ``company_id``, ``job_id``, ``customer_id``, ``customer_name``, ``date``, ``duration_hours``, ``visit_type``, ``material_cost``, ``labor_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``elevators_checked``, ``faults_found``, ``customer_signoff``, ``next_service_months``, ``company``, ``job``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Elevator Maintenance Visit |
        """
        company=company or self.generate_elevator_company(); job=job or self.generate_elevator_maintenance_job(company=company); customer=customer or job.get("customer") or self.generate_elevator_customer(company=company); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3,4]); labor=round(float(company.get("hourly_rate",180.0))*dur,2); material=round(random.choice([0,120,250,400,650,900]),2); sub=round(labor+material,2); vat=round(sub*0.15,2)
        record={"visit_id":f"elv_{secrets.token_hex(4)}","visit_code":f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"duration_hours":dur,"visit_type":random.choice(["Monthly Maintenance","Quarterly Maintenance","Annual Maintenance","Door Lubrication","Cabin Cleaning","Controller Check","Emergency Callback","Motor Inspection"]),"material_cost":material,"labor_cost":labor,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"elevators_checked":random.randint(1,max(1,int(customer.get("elevators_count",1) or 1))),"faults_found":random.randint(0,4),"customer_signoff":random.choice([True,True,False]),"next_service_months":random.choice([1,3,6]),"company":company,"job":job,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Visit completed","Faults logged","Customer signoff","Next service scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Elevator Company Invoice")
    def generate_elevator_company_invoice(self,company=None,quote=None,job=None,inspection=None,certificate=None,maintenance_visit=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled elevator invoice from quotes, jobs, inspections, certificates and maintenance visits.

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
        | ${result}= | Generate Elevator Company Invoice |
        """
        company=company or self.generate_elevator_company(); items=[]
        if job: items.append({"description":f"{job.get('service_type','Elevator job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','Elevator maintenance quote')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if inspection: items.append({"description":f"Inspection: {inspection.get('inspection_type','')}","quantity":1,"unit_price":float(inspection.get("fee",0.0))})
        if certificate: items.append({"description":f"Safety certificate ({certificate.get('valid_months',1)} months)","quantity":1,"unit_price":float(certificate.get("fee",0.0))})
        if maintenance_visit: items.append({"description":f"Maintenance visit: {maintenance_visit.get('visit_type','')}","quantity":1,"unit_price":float(maintenance_visit.get("subtotal",0.0))})
        if not items: items.append({"description":"Elevator service","quantity":1,"unit_price":float(company.get("hourly_rate",180.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"eli2_{secrets.token_hex(4)}","invoice_number":f"INV-ELV-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Certificate included","Maintenance visit included"])}
        return self._merge_overrides(record,overrides)
