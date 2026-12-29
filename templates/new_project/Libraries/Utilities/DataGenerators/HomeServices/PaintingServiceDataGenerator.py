import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class PaintingServiceDataGenerator:
    """Robot Framework library for painting-service test data: companies, painters, customers, color consultations, surface inspections, quotes, jobs, warranties, maintenance visits and invoices.

    Generators are dynamic, derive quote and job totals from areas and rates, warranty dates, inspection scores and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Painting Company | city=Riyadh |
    | ${quote}= | Generate Painting Quote | area_sqm=120 |
    | ${job}= | Generate Painting Job | days=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SERVICE_TYPES=["Interior Painting","Exterior Painting","Wallpaper Removal","Wallpaper Installation","Wood Painting","Metal Painting","Roof Painting","Concrete Sealing","Decorative Finishes","Epoxy Flooring","Fence Painting","Apartment Repaint"]
    PAINT_TYPES=["Water-Based Acrylic","Oil-Based Enamel","Latex","Weatherproof Exterior","Primer","Epoxy","Anti-Mold","Chalk Paint","Limewash","Duco"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["ColorPro Painting","Al Noor Painters","Fresh Coat","Gulf Paint Works","Perfect Finish","Brush Masters","Desert Colors","Pro Paint"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(PaintingServiceDataGenerator.NAMES)} {random.choice(PaintingServiceDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Painting Service Types")
    def get_painting_service_types(self):
        """Returns supported painting service types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Painting Service Types |
        """
        return list(self.SERVICE_TYPES)
    @keyword("Get Painting Paint Types")
    def get_painting_paint_types(self):
        """Returns supported paint types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Painting Paint Types |
        """
        return list(self.PAINT_TYPES)
    @keyword("Generate Painting Company")
    def generate_painting_company(self,name=None,city=None,status=None,overrides=None):
        """Generates a painting company with crews, services, paint brands, pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``painters_count``, ``crews_count``, ``service_types``, ``paint_types``, ``paint_brands``, ``licensed``, ``insured``, ``color_consultation``, ``wallpaper_services``, ``exterior_projects``, ``commercial_projects``, ``epoxy_flooring``, ``roof_painting``, ``waterproofing``, ``free_quote``, ``workmanship_warranty_months``, ``service_radius_km``, ``callout_fee``, ``hourly_rate``, ``price_per_sqm_from``, ``price_per_sqm_to``, ``working_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Painting Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"ptc_{secrets.token_hex(4)}","company_code":f"PNT-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Industrial Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"service_{secrets.token_hex(3)}@painting.example.sa","website":f"https://www.painting_{secrets.token_hex(2)}.example.sa","painters_count":random.randint(2,80),"crews_count":random.randint(1,18),"service_types":random.sample(self.SERVICE_TYPES,k=random.randint(5,10)),"paint_types":random.sample(self.PAINT_TYPES,k=random.randint(4,8)),"paint_brands":random.sample(["Jotun","Dulux","Hempel","Sipes","Al Jazeera","Caparol","Sherwin-Williams"],k=random.randint(2,5)),"licensed":True,"insured":True,"color_consultation":random.choice([True,True,False]),"wallpaper_services":random.choice([True,True,False]),"exterior_projects":random.choice([True,True,False]),"commercial_projects":random.choice([True,True,False]),"epoxy_flooring":random.choice([True,False]),"roof_painting":random.choice([True,False]),"waterproofing":random.choice([True,True,False]),"free_quote":random.choice([True,True,False]),"workmanship_warranty_months":random.choice([6,12,24]),"service_radius_km":random.randint(10,150),"callout_fee":round(random.uniform(80,250),2),"hourly_rate":round(random.uniform(90,280),2),"price_per_sqm_from":round(random.uniform(12,28),2),"price_per_sqm_to":round(random.uniform(35,75),2),"working_hours":random.choice(["07:00-19:00","08:00-18:00","07:00-22:00","24/7"]),"staff_count":random.randint(5,120),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1300),"currency":"SAR","status":status or random.choice(["active","active","busy","on_call","inactive"]),"notes":random.choice(["","Color consultation","Jotun certified","Free quote","12-month warranty"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Painter")
    def generate_painter(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a painter with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``painter_id``, ``painter_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``vehicle``, ``tools``, ``jobs_completed``, ``hourly_rate``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Painter |
        """
        company=company or self.generate_painting_company(); name=name or self._person()
        record={"painter_id":f"pttech_{secrets.token_hex(4)}","painter_code":f"PNT-T-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@painter.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Interior Painting","Exterior Painting","Wallpaper","Decorative Finishes","Epoxy","Roof Coating","Wood Finishing","Metal Painting","Color Consultancy","Spray Painting"]),"certifications":random.sample(["Painting Level 1","Painting Level 2","Working at Height","Scaffolding","First Aid","Color Consultant","Epoxy Certification"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"vehicle":random.choice(["Service Van","Pickup","Truck","Motorbike"]),"tools":random.sample(["Spray gun","Rollers","Brushes","Sanding machine","Ladder","Scaffold","Color mixer"],k=random.randint(2,5)),"jobs_completed":random.randint(30,2500),"hourly_rate":round(random.uniform(80,260),2),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","on_job","on_leave","training","inactive"]),"notes":random.choice(["","Decorative specialist","Wallpaper expert","Bilingual","Spray painter"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Painting Customer")
    def generate_painting_customer(self,company=None,name=None,property_type=None,status=None,overrides=None):
        """Generates a painting customer with property type, address, area, preferences and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``property_type`` (default ``None``): Optional property type override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``phone``, ``email``, ``property_type``, ``city``, ``district``, ``address``, ``buildings_count``, ``floors_count``, ``rooms_count``, ``wall_area_sqm``, ``ceiling_area_sqm``, ``exterior_area_sqm``, ``preferred_time``, ``color_preference``, ``access_instructions``, ``loyalty_points``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Painting Customer |
        """
        company=company or self.generate_painting_company(); name=name or self._person()
        record={"customer_id":f"ptcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","property_type":property_type or random.choice(["Villa","Apartment","Apartment Building","Office","Warehouse","School","Hospital","Mosque","Factory","Restaurant"]),"city":company.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"address":f"Building {random.randint(1,999)}, {random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}","buildings_count":random.randint(1,4),"floors_count":random.randint(1,8),"rooms_count":random.randint(2,40),"wall_area_sqm":round(random.uniform(50,1500),1),"ceiling_area_sqm":round(random.uniform(30,500),1),"exterior_area_sqm":round(random.uniform(50,1200),1),"preferred_time":random.choice(["Morning","Afternoon","Evening","Any"]),"color_preference":random.choice(["Warm neutrals","Cool tones","Bold accents","Pastels","Monochrome","Earthy"]),"access_instructions":random.choice(["","Gate code provided","Call on arrival","Security desk","Parking available"]),"loyalty_points":random.randint(0,900),"company":company,"currency":"SAR","status":status or random.choice(["active","active","new","overdue","inactive"]),"notes":random.choice(["","Repeat customer","Large property","Needs annual touch-up","Commercial contract"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Color Consultation")
    def generate_color_consultation(self,company=None,customer=None,consultant=None,consultation_date=None,duration_minutes=None,rooms_count=None,status=None,overrides=None):
        """Generates a color consultation with palette, rooms, duration, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``consultant`` (default ``None``): Optional consultant value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``rooms_count`` (default ``None``): Optional number of rooms items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``company_id``, ``customer_id``, ``customer_name``, ``consultant_name``, ``date``, ``duration_minutes``, ``rooms_count``, ``style_preference``, ``palette``, ``finish``, ``accent_wall``, ``samples_provided``, ``visual_mockup``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Color Consultation |
        """
        company=company or self.generate_painting_company(); customer=customer or self.generate_painting_customer(company=company); consult=consultant or self._person(); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([30,45,60,90]); rooms=int(rooms_count) if rooms_count is not None else random.randint(1,8); fee=round(random.uniform(150,500),2); vat=round(fee*0.15,2)
        record={"consultation_id":f"ptcc_{secrets.token_hex(4)}","consultation_code":f"COL-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"consultant_name":consult,"date":day.isoformat(),"duration_minutes":dur,"rooms_count":rooms,"style_preference":random.choice(["Modern","Classic","Minimal","Scandinavian","Bohemian","Industrial","Traditional"]),"palette":random.sample(["Warm White","Sage Green","Navy Blue","Terracotta","Dusty Pink","Warm Gray","Charcoal","Cream","Teal","Mustard"],k=2),"finish":random.choice(["Matte","Eggshell","Satin","Semi-Gloss","Gloss"]),"accent_wall":random.choice([True,True,False]),"samples_provided":random.choice([True,True,False]),"visual_mockup":random.choice([True,False]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Palette approved","Accent wall discussed","Samples provided","Mockup shared"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Surface Inspection")
    def generate_surface_inspection(self,company=None,customer=None,painter=None,inspection_date=None,status=None,overrides=None):
        """Generates a surface inspection with condition, moisture, repairs, score, grade, fee, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``painter`` (default ``None``): Optional painter value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``company_id``, ``customer_id``, ``customer_name``, ``painter_id``, ``painter_name``, ``date``, ``inspection_type``, ``moisture_percent``, ``ph_level``, ``issues_found``, ``findings``, ``repair_estimate``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``company``, ``customer``, ``painter``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Surface Inspection |
        """
        company=company or self.generate_painting_company(); customer=customer or self.generate_painting_customer(company=company); painter=painter or self.generate_painter(company=company); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,5); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(150,450),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"ptsi_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"painter_id":painter.get("painter_id"),"painter_name":painter.get("name"),"date":day.isoformat(),"inspection_type":random.choice(["Pre-paint","Moisture","Crack Check","Peeling Check","Mold Check","Final Inspection"]),"moisture_percent":round(random.uniform(5,18),1),"ph_level":round(random.uniform(6,10),1),"issues_found":issues,"findings":random.sample(["Hairline cracks","Damp patch","Peeling paint","Mold spots","Chalky surface","Nail holes","Efflorescence"],k=min(issues,7)),"repair_estimate":round(random.uniform(100,2500),2) if issues else 0.0,"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Fill cracks","Treat moisture","Remove mold","Apply primer","Scrape loose paint"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"company":company,"customer":customer,"painter":painter,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Surface prepared","Damp issue noted","Repairs required","Ready for painting"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Painting Quote")
    def generate_painting_quote(self,company=None,customer=None,service_type=None,area_sqm=None,quote_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a painting quote with area, paint, labor, preparation, discount, VAT and total.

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
        Dictionary with keys: ``quote_id``, ``quote_number``, ``company_id``, ``customer_id``, ``customer_name``, ``date``, ``valid_until``, ``service_type``, ``area_sqm``, ``price_per_sqm``, ``paint_type``, ``paint_brand``, ``coats``, ``paint_cost``, ``labor_cost``, ``preparation_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``estimated_days``, ``warranty_months``, ``furniture_moving``, ``approved``, ``company``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Painting Quote |
        """
        company=company or self.generate_painting_company(); customer=customer or self.generate_painting_customer(company=company); service=service_type or random.choice(company.get("service_types",self.SERVICE_TYPES)); area=float(area_sqm) if area_sqm is not None else round(float(customer.get("wall_area_sqm",200.0) or 200.0),1); day=date.fromisoformat(str(quote_date)) if quote_date else self._date_from_days(0); rate=round(random.uniform(float(company.get("price_per_sqm_from",15.0)),float(company.get("price_per_sqm_to",55.0))),2); paint=round(area*rate,2); labor=round(area*random.uniform(12,32),2); prep=round(area*random.uniform(3,10),2); sub=round(paint+labor+prep,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"quote_id":f"ptq_{secrets.token_hex(4)}","quote_number":f"QUO-{random.randint(100000,999999)}","company_id":company.get("company_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"valid_until":(day+timedelta(days=random.choice([7,14,30]))).isoformat(),"service_type":service,"area_sqm":area,"price_per_sqm":rate,"paint_type":random.choice(company.get("paint_types",self.PAINT_TYPES)),"paint_brand":random.choice(company.get("paint_brands",["Jotun","Dulux","Hempel"])),"coats":random.choice([2,2,2,3]),"paint_cost":paint,"labor_cost":labor,"preparation_cost":prep,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"estimated_days":max(1,int(area/random.uniform(35,80))),"warranty_months":int(company.get("workmanship_warranty_months",12) or 12),"furniture_moving":random.choice([True,True,False]),"approved":random.choice([True,True,False]),"company":company,"customer":customer,"currency":"SAR","status":status or random.choice(["draft","sent","sent","approved","accepted","declined","expired"]),"notes":random.choice(["","Includes primer","Furniture covered","Warranty included","Valid for 14 days"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Painting Job")
    def generate_painting_job(self,company=None,quote=None,painter=None,start_date=None,days=None,status=None,overrides=None):
        """Generates a painting job with schedule, crew, labor, material costs, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``painter`` (default ``None``): Optional painter value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``job_id``, ``job_code``, ``company_id``, ``customer_id``, ``customer_name``, ``quote_id``, ``painter_id``, ``painter_name``, ``service_type``, ``date``, ``start_time``, ``duration_days``, ``crew_size``, ``area_sqm``, ``material_cost``, ``labor_cost``, ``preparation_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``paint_liters_used``, ``primer_used``, ``furniture_covered``, ``floors_protected``, ``cleanup_done``, ``final_inspection_passed``, ``photos_count``, ``warranty_expiry``, ``company``, ``quote``, ``painter``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Painting Job |
        """
        company=company or self.generate_painting_company(); quote=quote or self.generate_painting_quote(company=company); painter=painter or self.generate_painter(company=company); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(days) if days is not None else int(quote.get("estimated_days",2) or 2); material=round(float(quote.get("paint_cost",0.0)),2); labor=round(float(painter.get("hourly_rate",160.0))*8*dur,2); prep=round(float(quote.get("preparation_cost",0.0)),2); sub=round(material+labor+prep,2); vat=round(sub*0.15,2)
        record={"job_id":f"ptj_{secrets.token_hex(4)}","job_code":f"JOB-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","company_id":company.get("company_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"quote_id":quote.get("quote_id"),"painter_id":painter.get("painter_id"),"painter_name":painter.get("name"),"service_type":quote.get("service_type"),"date":day.isoformat(),"start_time":random.choice(["07:00","08:00","09:00","10:00","13:00","15:00"]),"duration_days":dur,"crew_size":random.randint(1,6),"area_sqm":quote.get("area_sqm"),"material_cost":material,"labor_cost":labor,"preparation_cost":prep,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"paint_liters_used":round(float(quote.get("area_sqm",100.0) or 100.0)*random.uniform(0.15,0.3),1),"primer_used":random.choice([True,True,False]),"furniture_covered":random.choice([True,True,False]),"floors_protected":True,"cleanup_done":random.choice([True,True,False]),"final_inspection_passed":random.choice([True,True,False]),"photos_count":random.randint(0,10),"warranty_expiry":(day+timedelta(days=30*int(company.get("workmanship_warranty_months",12) or 12))).isoformat(),"company":company,"quote":quote,"painter":painter,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Clean finish","Customer satisfied","Furniture protected","Follow-up touch-up planned"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Painting Warranty")
    def generate_painting_warranty(self,company=None,quote=None,job=None,warranty_years=None,start_date=None,status=None,overrides=None):
        """Generates a painting warranty with coverage, exclusions, dates, claim state and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``warranty_years`` (default ``None``): Optional duration/value for warranty years; generated when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``warranty_id``, ``warranty_number``, ``company_id``, ``job_id``, ``customer_id``, ``customer_name``, ``service_type``, ``paint_brand``, ``warranty_years``, ``start_date``, ``end_date``, ``coverage``, ``exclusions``, ``transferable``, ``annual_inspection_required``, ``claim_active``, ``claim_description``, ``company``, ``quote``, ``job``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Painting Warranty |
        """
        company=company or self.generate_painting_company(); quote=quote or self.generate_painting_quote(company=company); job=job or self.generate_painting_job(company=company,quote=quote); years=int(warranty_years) if warranty_years is not None else max(1,int(company.get("workmanship_warranty_months",12) or 12)//12); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0)
        record={"warranty_id":f"ptw_{secrets.token_hex(4)}","warranty_number":f"WAR-{random.randint(100000,999999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":quote.get("customer_id"),"customer_name":quote.get("customer_name"),"service_type":quote.get("service_type"),"paint_brand":quote.get("paint_brand"),"warranty_years":years,"start_date":day.isoformat(),"end_date":(day+timedelta(days=365*years)).isoformat(),"coverage":random.sample(["Peeling","Cracking","Blistering","Fading","Labor","Adhesion"],k=random.randint(2,4)),"exclusions":random.sample(["Acts of God","Water leaks","Physical damage","Unauthorized modifications","Lack of maintenance"],k=random.randint(1,3)),"transferable":random.choice([True,True,False]),"annual_inspection_required":random.choice([True,True,False]),"claim_active":random.choice([False,False,True]),"claim_description":random.choice(["None","Peeling on wall","Cracking near ceiling",None]),"company":company,"quote":quote,"job":job,"currency":"SAR","status":status or random.choice(["active","active","claim_open","expired","void"]),"notes":random.choice(["","Register on portal","Annual inspection advised","Keep receipt safe","Coverage active"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Painting Maintenance Visit")
    def generate_painting_maintenance_visit(self,company=None,job=None,quote=None,customer=None,visit_date=None,hours=None,status=None,overrides=None):
        """Generates a painting maintenance visit with touch-ups, labor, materials, VAT and total.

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
        Dictionary with keys: ``visit_id``, ``visit_code``, ``company_id``, ``job_id``, ``customer_id``, ``customer_name``, ``date``, ``duration_hours``, ``visit_type``, ``rooms_touched``, ``paint_liters_used``, ``material_cost``, ``labor_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``surface_prepared``, ``customer_signoff``, ``next_service_months``, ``company``, ``job``, ``quote``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Painting Maintenance Visit |
        """
        company=company or self.generate_painting_company(); quote=quote or self.generate_painting_quote(company=company); job=job or self.generate_painting_job(company=company,quote=quote); customer=customer or quote.get("customer") or self.generate_painting_customer(company=company); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3]); labor=round(float(company.get("hourly_rate",160.0))*dur,2); material=round(random.choice([0,50,100,200,350,600]),2); sub=round(labor+material,2); vat=round(sub*0.15,2)
        record={"visit_id":f"ptm_{secrets.token_hex(4)}","visit_code":f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"job_id":job.get("job_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"duration_hours":dur,"visit_type":random.choice(["Touch-up","Inspection","Peeling Repair","Mold Treatment","Scratch Repair","Annual Refresh"]),"rooms_touched":random.randint(1,6),"paint_liters_used":round(random.uniform(0.5,8),1),"material_cost":material,"labor_cost":labor,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"surface_prepared":random.choice([True,True,False]),"customer_signoff":random.choice([True,True,False]),"next_service_months":random.choice([6,12,24]),"company":company,"job":job,"quote":quote,"customer":customer,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Touch-ups completed","Customer satisfied","Paint matched","Next service scheduled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Painting Invoice")
    def generate_painting_invoice(self,company=None,quote=None,job=None,color_consultation=None,surface_inspection=None,maintenance_visit=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled painting invoice from quotes, jobs, consultations, inspections and maintenance visits.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``quote`` (default ``None``): Optional moving quote dictionary used to link fields and totals.
        - ``job`` (default ``None``): Optional moving job dictionary used to link fields.
        - ``color_consultation`` (default ``None``): Optional color consultation value; the default or a generated value is used when omitted.
        - ``surface_inspection`` (default ``None``): Optional surface inspection value; the default or a generated value is used when omitted.
        - ``maintenance_visit`` (default ``None``): Optional maintenance visit value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Painting Invoice |
        """
        company=company or self.generate_painting_company(); items=[]
        if job: items.append({"description":f"{job.get('service_type','Painting job')}","quantity":1,"unit_price":float(job.get("subtotal",0.0))})
        elif quote: items.append({"description":f"{quote.get('service_type','Painting quote')}","quantity":1,"unit_price":float(quote.get("subtotal",0.0))})
        if color_consultation: items.append({"description":f"Color consultation ({color_consultation.get('rooms_count',0)} rooms)","quantity":1,"unit_price":float(color_consultation.get("fee",0.0))})
        if surface_inspection: items.append({"description":f"Surface inspection: {surface_inspection.get('inspection_type','')}","quantity":1,"unit_price":float(surface_inspection.get("fee",0.0))})
        if maintenance_visit: items.append({"description":f"Maintenance: {maintenance_visit.get('visit_type','')}","quantity":1,"unit_price":float(maintenance_visit.get("subtotal",0.0))})
        if not items: items.append({"description":"Painting service callout","quantity":1,"unit_price":float(company.get("callout_fee",120.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"pti_{secrets.token_hex(4)}","invoice_number":f"INV-PNT-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Cash","Bank Transfer","Apple Pay"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Job completed","Consultation included","Maintenance included"])}
        return self._merge_overrides(record,overrides)
