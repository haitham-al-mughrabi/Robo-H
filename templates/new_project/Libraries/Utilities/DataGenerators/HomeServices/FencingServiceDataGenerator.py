import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class FencingServiceDataGenerator:
    """Robot Framework library for fencing-service test data: companies, installers, customers, crews, inspections, quotes, jobs, warranties, maintenance visits and invoices.

    Generators are dynamic, derive quote and job totals from linear meters and rates, warranty dates, inspection scores and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Fencing Company | city=Riyadh |
    | ${quote}= | Generate Fencing Quote | linear_meters=120 |
    | ${job}= | Generate Fencing Job | days=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SERVICE_TYPES=["Wood Fence","Metal Fence","Vinyl Fence","Chain Link","Aluminum Fence","Wrought Iron","Composite Fence","Electric Fence","Gate Installation","Fence Repair","Fence Painting","Fence Removal"]
    MATERIALS=["Pressure-Treated Wood","Cedar","Steel","Aluminum","Vinyl","Chain Link","Wrought Iron","Composite","Concrete","Bamboo"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["FencePro","Al Noor Fencing","SecureLine","Gulf Fence Works","Solid Fence","Crescent Fencing","Desert Fencing","Prime Fence"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(FencingServiceDataGenerator.NAMES)} {random.choice(FencingServiceDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Fencing Service Types")
    def get_fencing_service_types(self):
        """Returns supported fencing service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fencing Service Types |
        """
        return list(self.SERVICE_TYPES)
    @keyword("Get Fencing Materials")
    def get_fencing_materials(self):
        """Returns supported fencing materials.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Fencing Materials |
        """
        return list(self.MATERIALS)
    @keyword("Generate Fencing Company")
    def generate_fencing_company(self,name=None,city=None,status=None,overrides=None):
        """Generates a fencing company with crews, services, materials, certifications and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``installers_count``, ``crews_count``, ``service_types``, ``materials``, ``certified``, ``insured``, ``licensed``, ``welding_service``, ``electric_fence``, ``gate_automation``, ``free_inspection``, ``commercial_projects``, ``workmanship_warranty_years``, ``service_radius_km``, ``hourly_rate``, ``price_per_meter_from``, ``price_per_meter_to``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fencing Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"fnc_{secrets.token_hex(4)}","company_code":f"FNC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"service_{secrets.token_hex(3)}@fencing.example.sa","website":f"https://www.fencing_{secrets.token_hex(2)}.example.sa","installers_count":random.randint(2,120),"crews_count":random.randint(1,25),"service_types":random.sample(self.SERVICE_TYPES,k=random.randint(5,10)),"materials":random.sample(self.MATERIALS,k=random.randint(4,8)),"certified":True,"insured":True,"licensed":True,"welding_service":random.choice([True,True,False]),"electric_fence":random.choice([True,False]),"gate_automation":random.choice([True,True,False]),"free_inspection":random.choice([True,True,False]),"commercial_projects":random.choice([True,True,False]),"workmanship_warranty_years":random.choice([2,5,10]),"service_radius_km":random.randint(10,200),"hourly_rate":round(random.uniform(120,380),2),"price_per_meter_from":round(random.uniform(120,350),2),"price_per_meter_to":round(random.uniform(400,1200),2),"working_hours":random.choice(["07:00-19:00","08:00-18:00","07:00-22:00","24/7 emergency"]),"staff_count":random.randint(5,150),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1400),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","Free inspection","Electric fences","5-year warranty","Gate automation"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fence Installer")
    def generate_fence_installer(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a fence installer with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``installer_id``, ``installer_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fence Installer |
        """
        company=company or self.generate_fencing_company(); name=name or self._person()
        record={"installer_id":f"fnt_{secrets.token_hex(4)}","installer_code":f"FNC-T-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@installer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Wood Fence","Metal Fence","Vinyl Fence","Chain Link","Aluminum Fence","Wrought Iron","Gate Installation","Automation","Welding","Repair"]),"certifications":random.sample(["Fencing Level 1","Fencing Level 2","Welding Certification","Electrical Safety","Working at Height","First Aid","Gate Automation"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Motorbike"]),"tools":random.sample(["Welding machine","Post hole digger","Laser level","Cut-off saw","Drill","Crimping tool","Multimeter"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2500),"hourly_rate":round(random.uniform(100,320),2),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_leave","training","inactive"]),"notes":random.choice(["","Wrought iron expert","Gate automation","Bilingual","Welder certified"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fencing Customer")
    def generate_fencing_customer(self,company=None,name=None,property_type=None,status=None,overrides=None):
        """Generates a fencing customer with property type, address, fence details and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``linear_meters``, ``fence_height_m``, ``current_fence``, ``gates_count``, ``previous_fencing``, ``preferred_material``, ``preferred_time``, ``access_instructions``, ``loyalty_points``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fencing Customer |
        """
        company=company or self.generate_fencing_company(); name=name or self._person()
        record={"customer_id":f"fncu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","property_type":property_type or random.choice(["Villa","Apartment","Apartment Building","Office","Warehouse","School","Hospital","Mosque","Factory","Restaurant"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","buildings_count":random.randint(1,4),"linear_meters":round(random.uniform(20,600),1),"fence_height_m":random.choice([1.5,1.8,2.0,2.5,3.0]),"current_fence":random.choice(["Wood","Metal","Vinyl","Chain Link","Concrete","None"]),"gates_count":random.randint(0,4),"previous_fencing":random.choice([True,False]),"preferred_material":random.choice(company.get("materials",self.MATERIALS)),"preferred_time":random.choice(["Morning","Afternoon","Evening","Any"]),"access_instructions":random.choice(["","Gate code provided","Call on arrival","Security desk","Parking available"]),"loyalty_points":random.randint(0,900),"company":company,"currency":"SAR","status":status or random.choice(["active","active","new","overdue","inactive"]),"notes":random.choice(["","Repeat customer","Large property","New gate requested","Annual maintenance"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fencing Crew")
    def generate_fencing_crew(self,company=None,name=None,leader=None,members=None,status=None,overrides=None):
        """Generates a fencing crew with leader, member count, skills, vehicle, capacity and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``leader`` (default ``None``): Optional leader value; the default or a generated value is used when omitted.
        - ``members`` (default ``None``): Optional members value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``crew_id``, ``crew_code``, ``company_id``, ``company_name``, ``name``, ``leader_name``, ``members_count``, ``member_names``, ``specialties``, ``vehicle``, ``equipment``, ``daily_capacity_meters``, ``hourly_rate``, ``jobs_completed``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fencing Crew |
        """
        company=company or self.generate_fencing_company(); leader=leader or self._person(); count=int(members) if members is not None else random.randint(2,10); name=name or f"Crew {random.choice(['A','B','C','D','Alpha','Bravo','Delta','North','South'])}-{random.randint(1,99)}"
        record={"crew_id":f"fncw_{secrets.token_hex(4)}","crew_code":f"CREW-{random.randint(1000,9999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"leader_name":leader,"members_count":count,"member_names":[self._person() for _ in range(count)],"specialties":random.sample(company.get("service_types",self.SERVICE_TYPES),k=min(3,len(company.get("service_types",self.SERVICE_TYPES)))),"vehicle":random.choice(["Crew Van","Pickup Truck","Service Truck","Trailer"]),"equipment":random.sample(["Welding machine","Post hole digger","Laser level","Cut-off saw","Scaffolding","Multimeter"],k=random.randint(2,5)),"daily_capacity_meters":round(random.uniform(40,280),1),"hourly_rate":round(random.uniform(250,800),2),"jobs_completed":random.randint(5,400),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["available","on_job","scheduled","training","inactive"]),"notes":random.choice(["","Large projects","Welding team","Gate specialists","Commercial ready"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fence Inspection")
    def generate_fence_inspection(self,company=None,customer=None,installer=None,inspection_date=None,status=None,overrides=None):
        """Generates a fence inspection with issues, stability score, grade, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``installer`` (default ``None``): Optional installer value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``installer_id``, ``installer_name``, ``date``, ``inspection_type``, ``fence_material``, ``issues_found``, ``findings``, ``repair_estimate``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``customer``, ``installer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fence Inspection |
        """
        company=company or self.generate_fencing_company(); customer=customer or self.generate_fencing_customer(company=company); installer=installer or self.generate_fence_installer(company=company); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(120,450),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"fnsi_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"installer_id":installer.get("installer_id"),"installer_name":installer.get("name"),"date":day.isoformat(),"inspection_type":random.choice(["Pre-Installation","Post-Installation","Stability Check","Rust Check","Gate Check","Boundary Check","Warranty Claim"]),"fence_material":random.choice(company.get("materials",self.MATERIALS)),"issues_found":issues,"findings":random.sample(["Leaning post","Rust spots","Loose hinge","Cracked panel","Broken latch","Damaged concrete","Weathering"],k=min(issues,7)),"repair_estimate":round(random.uniform(150,4500),2) if issues else 0.0,"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Reset post","Replace panel","Repair latch","Rust treatment","Repaint fence"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"company":company,"customer":customer,"installer":installer,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Stable fence","Repair quote advised","Gate checked","Posts reinforced"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fencing Quote")
    def generate_fencing_quote(self,company=None,customer=None,service_type=None,linear_meters=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a fencing quote with length, material, labor and removal costs, discount, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``service_type`` (default ``None``): Optional visit/service type override.
        - ``linear_meters`` (default ``None``): Optional linear meters value; the default or a generated value is used when omitted.
        - ``quote_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``linear_meters``, ``price_per_meter``, ``material``, ``fence_height_m``, ``material_cost``, ``labor_cost``, ``removal_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_days``, ``warranty_years``, ``gate_included``, ``old_fence_removal``, ``approved``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fencing Quote |
        """
        company=company or self.generate_fencing_company(); customer=customer or self.generate_fencing_customer(company=company); service=service_type or random.choice(company.get("service_types",self.SERVICE_TYPES)); length=float(linear_meters) if linear_meters is not None else round(float(customer.get("linear_meters",120.0) or 120.0),1); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); rate=round(random.uniform(float(company.get("price_per_meter_from",150.0)),float(company.get("price_per_meter_to",800.0))),2); material=round(length*rate,2); labor=round(length*random.uniform(40,120),2); removal=round(length*random.uniform(5,25),2); sub=round(material+labor+removal,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); warranty=int(company.get("workmanship_warranty_years",5) or 5)
        record={"quote_id":f"fnq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service,"linear_meters":length,"price_per_meter":rate,"material":random.choice(company.get("materials",self.MATERIALS)),"fence_height_m":customer.get("fence_height_m",2.0),"material_cost":material,"labor_cost":labor,"removal_cost":removal,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"estimated_days":max(1,int(length/random.uniform(25,80))),"warranty_years":warranty,"gate_included":random.choice([True,False]),"old_fence_removal":random.choice([True,True,False]),"approved":random.choice([True,True,False]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Includes removal","Warranty included","Valid for 14 days","Gate included"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fencing Job")
    def generate_fencing_job(self,company=None,quote=None,installer=None,crew=None,start_date=None,days=None,status=None,overrides=None):
        """Generates a fencing job with schedule, crew, material, labor, removal costs, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``installer`` (default ``None``): Optional installer value; the default or a generated value is used when omitted.
        - ``crew`` (default ``None``): Optional crew value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``installer_id``, ``installer_name``, ``crew_id``, ``crew_name``, ``service_type``, ``date``, ``start_time``, ``duration_days``, ``linear_meters``, ``material_cost``, ``labor_cost``, ``removal_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``materials_delivered``, ``old_fence_removed``, ``concrete_set``, ``gate_tested``, ``cleanup_done``, ``photos_count``, ``warranty_expiry``, ``company``, ``quote``, ``installer``, ``crew``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fencing Job |
        """
        company=company or self.generate_fencing_company(); quote=quote or self.generate_fencing_quote(company=company); installer=installer or self.generate_fence_installer(company=company); crew=crew or self.generate_fencing_crew(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(days) if days is not None else int(quote.get("estimated_days",2) or 2); material=round(float(quote.get("material_cost",0.0)),2); labor=round(float(installer.get("hourly_rate",180.0))*8*dur,2); removal=round(float(quote.get("removal_cost",0.0)),2); sub=round(material+labor+removal,2); vat=round(sub*0.15,2); wy=int(quote.get("warranty_years",5) or 5)
        record={"job_id":f"fnj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"installer_id":installer.get("installer_id"),"installer_name":installer.get("name"),"crew_id":crew.get("crew_id"),"crew_name":crew.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["06:30","07:00","08:00","09:00","10:00","13:00"]),"duration_days":dur,"linear_meters":quote.get("linear_meters"),"material_cost":material,"labor_cost":labor,"removal_cost":removal,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"materials_delivered":random.choice([True,True,False]),"old_fence_removed":random.choice([True,True,False]),"concrete_set":random.choice([True,True,False]),"gate_tested":random.choice([True,True,False]),"cleanup_done":random.choice([True,True,False]),"photos_count":random.randint(0,15),"warranty_expiry":(day+timedelta(days=365*wy)).isoformat(),"company":company,"quote":quote,"installer":installer,"crew":crew,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Gate tested","Old fence removed","Customer satisfied","Warranty issued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fence Warranty")
    def generate_fence_warranty(self,company=None,quote=None,job=None,warranty_years=None,start_date=None,status=None,overrides=None):
        """Generates a fence warranty with coverage, exclusions, dates, inspection and claim state.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``warranty_years`` (default ``None``): Optional duration/value for warranty years; generated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``warranty_id``, ``warranty_number``, ``company_id``, ``job_id``, ``customer_id``, ``customer_name``, ``service_type``, ``material``, ``warranty_years``, ``start_date``, ``end_date``, ``coverage``, ``exclusions``, ``transferable``, ``annual_inspection_required``, ``claim_active``, ``claim_description``, ``company``, ``quote``, ``job``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fence Warranty |
        """
        company=company or self.generate_fencing_company(); quote=quote or self.generate_fencing_quote(company=company); job=job or self.generate_fencing_job(company=company,quote=quote); years=int(warranty_years) if warranty_years is not None else int(quote.get("warranty_years",company.get("workmanship_warranty_years",5)) or 5); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        record={"warranty_id":f"fnw_{secrets.token_hex(4)}","warranty_number":f"WAR-{random.randint(100000,999999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"service_type":quote.get("service_type"),"material":quote.get("material"),"warranty_years":years,"start_date":day.isoformat(),"end_date":(day+timedelta(days=365*years)).isoformat(),"coverage":random.sample(["Workmanship","Materials","Posts","Rust","Gate hardware","Panels"],k=random.randint(2,4)),"exclusions":random.sample(["Acts of God","Vehicle damage","Unauthorized modifications","Lack of maintenance","Soil movement"],k=random.randint(1,3)),"transferable":random.choice([True,True,False]),"annual_inspection_required":random.choice([True,True,False]),"claim_active":random.choice([False,False,True]),"claim_description":random.choice(["None","Leaning gate","Rust on post","Loose latch",None]),"company":company,"quote":quote,"job":job,"currency":"SAR","status":status or random.choice(["active","active","claim_open","expired","void"]),"notes":random.choice(["","Register on portal","Annual inspection advised","Keep receipt safe","Coverage active"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fencing Maintenance Visit")
    def generate_fencing_maintenance_visit(self,company=None,job=None,quote=None,customer=None,visit_date=None,hours=None,status=None,overrides=None):
        """Generates a fencing maintenance visit with labor, materials, VAT and total.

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
        Dictionary with keys: ``visit_id``, ``visit_code``, ``company_id``, ``job_id``, ``customer_id``, ``customer_name``, ``date``, ``duration_hours``, ``visit_type``, ``material_cost``, ``labor_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``gate_adjusted``, ``rust_treated``, ``stability_checked``, ``customer_signoff``, ``next_service_months``, ``company``, ``job``, ``quote``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Fencing Maintenance Visit |
        """
        company=company or self.generate_fencing_company(); quote=quote or self.generate_fencing_quote(company=company); job=job or self.generate_fencing_job(company=company,quote=quote); customer=customer or quote.get("customer") or self.generate_fencing_customer(company=company); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3]); labor=round(float(company.get("hourly_rate",180.0))*dur,2); material=round(random.choice([0,80,150,300,500,900]),2); sub=round(labor+material,2); vat=round(sub*0.15,2)
        record={"visit_id":f"fnm_{secrets.token_hex(4)}","visit_code":f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"duration_hours":dur,"visit_type":random.choice(["Gate Adjustment","Rust Treatment","Post Repair","Panel Replacement","Repainting","Latch Repair","Annual Refresh"]),"material_cost":material,"labor_cost":labor,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"gate_adjusted":random.choice([True,True,False]),"rust_treated":random.choice([True,True,False]),"stability_checked":True,"customer_signoff":random.choice([True,True,False]),"next_service_months":random.choice([6,12,24]),"company":company,"job":job,"quote":quote,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Gate adjusted","Rust treated","Customer satisfied","Next service scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Fencing Invoice")
    def generate_fencing_invoice(self,company=None,quote=None,job=None,inspection=None,maintenance_visit=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled fencing invoice from quotes, jobs, inspections and maintenance visits.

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
        | ${result}= | Generate Fencing Invoice |
        """
        company=company or self.generate_fencing_company(); items=[]
        if job: items.append({"description":f"{job.get('service_type','Fencing job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','Fencing quote')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if inspection: items.append({"description":f"Fence inspection: {inspection.get('inspection_type','')}","quantity":1,"unit_price":float(inspection.get("fee",0.0))})
        if maintenance_visit: items.append({"description":f"Maintenance: {maintenance_visit.get('visit_type','')}","quantity":1,"unit_price":float(maintenance_visit.get("subtotal",0.0))})
        if not items: items.append({"description":"Fencing service callout","quantity":1,"unit_price":float(company.get("hourly_rate",180.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"fni_{secrets.token_hex(4)}","invoice_number":f"INV-FNC-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Inspection included","Maintenance included"])}
        return self._merge_overrides(record,overrides)
