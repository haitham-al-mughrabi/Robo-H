import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class MuseumDataGenerator:
    """Robot Framework library for museum test data: museums, curators, visitors, exhibits, guided tours, ticket orders, artifact loans, memberships, education programs and invoices.

    Generators are dynamic, derive ticket totals from visitor counts and ticket types, membership discounts, program and loan totals, attendance capacity and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${museum}= | Generate Museum | city=Riyadh |
    | ${ticket}= | Generate Museum Ticket Order | visitors=4 |
    | ${invoice}= | Generate Museum Invoice | ticket_order=${ticket} |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    MUSEUM_TYPES=["National Museum","History Museum","Art Museum","Science Museum","Natural History Museum","Children's Museum","Archaeology Museum","Heritage Museum","Maritime Museum","Military Museum","Islamic Art Museum","Contemporary Art Museum"]
    COLLECTION_TYPES=["Ancient Artifacts","Islamic Manuscripts","Contemporary Art","Sculptures","Coins and Medals","Traditional Crafts","Photography","Natural History Specimens","Ceramics","Textiles","Calligraphy","Historical Documents"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    MUSEUMS=["Crescent Museum","Al Noor Heritage Museum","Desert Museum","Royal Art Museum","Falcon History Museum","Pearl Museum","Oasis Museum","Saudi Science Museum"]
    TIERS={"Individual":120.0,"Student":60.0,"Family":280.0,"Senior":60.0,"Patron":750.0,"Corporate":2200.0}
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(MuseumDataGenerator.NAMES)} {random.choice(MuseumDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Museum Types")
    def get_museum_types(self):
        """Returns supported museum types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Museum Types |
        """
        return list(self.MUSEUM_TYPES)
    @keyword("Get Museum Collection Types")
    def get_museum_collection_types(self):
        """Returns supported museum collection types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Museum Collection Types |
        """
        return list(self.COLLECTION_TYPES)
    @keyword("Generate Museum")
    def generate_museum(self,name=None,city=None,status=None,overrides=None):
        """Generates a museum with galleries, collections, curators, exhibits, facilities, ticket pricing and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``museum_id``, ``museum_code``, ``name``, ``director_name``, ``curator_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``museum_type``, ``galleries_count``, ``exhibits_count``, ``collection_types``, ``curators_count``, ``exhibits_on_loan``, ``visitors_daily_capacity``, ``guided_tours``, ``audio_guide``, ``school_programs``, ``research_library``, ``cafe``, ``gift_shop``, ``wheelchair_accessible``, ``parking_spaces``, ``membership_tiers``, ``adult_ticket_price``, ``child_ticket_price``, ``student_ticket_price``, ``family_ticket_price``, ``guided_tour_fee``, ``program_fee``, ``membership_annual``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Museum |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.MUSEUMS)} {city}"
        record={"museum_id":f"mus_{secrets.token_hex(4)}","museum_code":f"MUS-{city[:3].upper()}-{random.randint(10,99)}","name":name,"director_name":self._person(),"curator_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"visit_{secrets.token_hex(3)}@museum.example.sa","website":f"https://www.museum_{secrets.token_hex(2)}.example.sa","museum_type":random.choice(self.MUSEUM_TYPES),"galleries_count":random.randint(3,35),"exhibits_count":random.randint(10,400),"collection_types":random.sample(self.COLLECTION_TYPES,k=random.randint(3,7)),"curators_count":random.randint(1,20),"exhibits_on_loan":random.randint(0,12),"visitors_daily_capacity":random.randint(100,5000),"guided_tours":random.choice([True,True,False]),"audio_guide":random.choice([True,True,False]),"school_programs":random.choice([True,True,False]),"research_library":random.choice([True,True,False]),"cafe":random.choice([True,True,False]),"gift_shop":random.choice([True,True,False]),"wheelchair_accessible":random.choice([True,True,False]),"parking_spaces":random.randint(10,500),"membership_tiers":list(self.TIERS.keys()),"adult_ticket_price":round(random.uniform(20,70),2),"child_ticket_price":round(random.uniform(10,40),2),"student_ticket_price":round(random.uniform(15,45),2),"family_ticket_price":round(random.uniform(60,200),2),"guided_tour_fee":round(random.uniform(50,180),2),"program_fee":round(random.uniform(40,160),2),"membership_annual":self.TIERS["Individual"],"opening_hours":random.choice(["09:00-21:00","09:00-22:00","10:00-20:00","Sun-Thu 09:00-17:00"]),"staff_count":random.randint(10,220),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2000),"currency":"SAR","status":status or random.choice(["open","open","open","busy","maintenance","closed"]),"notes":random.choice(["","School programs","Guided tours","Audio guide","New exhibit"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Museum Curator")
    def generate_museum_curator(self,museum=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a museum curator with specialty, certifications, languages, experience and salary.

        Arguments:
        - ``museum`` (default ``None``): Optional museum value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``curator_id``, ``curator_code``, ``museum_id``, ``museum_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``exhibits_curated``, ``publications``, ``monthly_salary``, ``museum``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Museum Curator |
        """
        museum=museum or self.generate_museum(); name=name or self._person()
        record={"curator_id":f"musc_{secrets.token_hex(4)}","curator_code":f"CUR-{random.randint(10000,99999)}","museum_id":museum.get("museum_id"),"museum_name":museum.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@curator.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Islamic Art","Archaeology","Modern Art","Rare Manuscripts","Ceramics","Coins","Textiles","Archival Research","Education","Conservation"]),"certifications":random.sample(["Museum Studies Diploma","Art History Degree","Conservation Certification","Archaeology License","First Aid","Education Certification"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"languages":random.sample(["Arabic","English","French","German","Turkish","Spanish"],k=random.randint(1,3)),"exhibits_curated":random.randint(1,60),"publications":random.randint(0,40),"monthly_salary":round(random.uniform(8000,40000),2),"museum":museum,"currency":"SAR","status":status or random.choice(["active","active","on_leave","research","training","inactive"]),"notes":random.choice(["","Exhibition lead","Bilingual","Conservation expert","Research active"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Museum Visitor")
    def generate_museum_visitor(self,museum=None,name=None,visitor_type=None,status=None,overrides=None):
        """Generates a museum visitor with type, contact, preferences, visit history and status.

        Arguments:
        - ``museum`` (default ``None``): Optional museum value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``visitor_type`` (default ``None``): Optional visitor type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_code``, ``museum_id``, ``museum_name``, ``name``, ``email``, ``phone``, ``visitor_type``, ``city``, ``preferred_language``, ``favorite_collection``, ``guided_tour_preferred``, ``audio_guide_preferred``, ``accessibility_needs``, ``visits_count``, ``lifetime_spend``, ``loyalty_points``, ``membership_active``, ``referred_by``, ``museum``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Museum Visitor |
        """
        museum=museum or self.generate_museum(); name=name or self._person()
        record={"visitor_id":f"musv_{secrets.token_hex(4)}","visitor_code":f"VIS-{random.randint(100000,999999)}","museum_id":museum.get("museum_id"),"museum_name":museum.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@visitor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","visitor_type":visitor_type or random.choice(["Individual","Family","Student","School Group","Tourist","Senior","Corporate","Researcher"]),"city":random.choice(self.CITIES),"preferred_language":random.choice(["Arabic","English","Bilingual"]),"favorite_collection":random.choice(museum.get("collection_types",self.COLLECTION_TYPES)),"guided_tour_preferred":random.choice([True,True,False]),"audio_guide_preferred":random.choice([True,True,False]),"accessibility_needs":random.choice(["None","None","Wheelchair","Hearing loop","Quiet hours"]),"visits_count":random.randint(1,40),"lifetime_spend":round(random.uniform(50,6000),2),"loyalty_points":random.randint(0,900),"membership_active":random.choice([True,False]),"referred_by":random.choice(["Website","Friend","School","Tourism Office","Social Media","Hotel"]),"museum":museum,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Interested in membership","School group contact","Tourist visit","Art lover"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Museum Exhibit")
    def generate_museum_exhibit(self,museum=None,curator=None,name=None,collection_type=None,status=None,overrides=None):
        """Generates a museum exhibit with collection type, period, artifacts, insurance, installation and status.

        Arguments:
        - ``museum`` (default ``None``): Optional museum value; the default or a generated value is used when omitted.
        - ``curator`` (default ``None``): Optional curator value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``collection_type`` (default ``None``): Optional collection type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``exhibit_id``, ``exhibit_code``, ``museum_id``, ``museum_name``, ``curator_id``, ``curator_name``, ``name``, ``collection_type``, ``period``, ``artifacts_count``, ``nationality``, ``gallery``, ``start_date``, ``end_date``, ``insurance_value``, ``loan_status``, ``installation_cost``, ``interactive_elements``, ``audio_guide_points``, ``guided_tour_included``, ``school_program_linked``, ``ticket_surcharge``, ``visitors_count``, ``rating``, ``museum``, ``curator``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Museum Exhibit |
        """
        museum=museum or self.generate_museum(); curator=curator or self.generate_museum_curator(museum=museum); ctype=collection_type or random.choice(museum.get("collection_types",self.COLLECTION_TYPES)); name=name or f"{random.choice(['Treasures of','Stories from','Art of','Discover','Journey through','Legacy of'])} {ctype}"
        record={"exhibit_id":f"muse_{secrets.token_hex(4)}","exhibit_code":f"EXH-{random.randint(10000,99999)}","museum_id":museum.get("museum_id"),"museum_name":museum.get("name"),"curator_id":curator.get("curator_id"),"curator_name":curator.get("name"),"name":name,"collection_type":ctype,"period":random.choice(["Pre-Islamic","Early Islamic","Ottoman","Modern","Contemporary","Ancient","Medieval","19th Century"]),"artifacts_count":random.randint(5,120),"nationality":random.choice(["Saudi","Regional","International","Mixed"]),"gallery":random.choice(["Gallery 1","Gallery 2","Main Hall","Heritage Wing","Special Exhibition Hall"]),"start_date":self._date_from_days(0).isoformat(),"end_date":self._date_from_days(random.randint(30,240)).isoformat(),"insurance_value":round(random.uniform(10000,5000000),2),"loan_status":random.choice(["Owned","On Loan In","On Loan Out","In Conservation"]),"installation_cost":round(random.uniform(1000,80000),2),"interactive_elements":random.choice([True,True,False]),"audio_guide_points":random.randint(0,15),"guided_tour_included":random.choice([True,True,False]),"school_program_linked":random.choice([True,False]),"ticket_surcharge":random.choice([0,0,10,20,30]),"visitors_count":random.randint(0,50000),"rating":round(random.uniform(4.0,5.0),1),"museum":museum,"curator":curator,"currency":"SAR","status":status or random.choice(["planned","installing","open","open","open","closed"]),"notes":random.choice(["","Interactive displays","Audio guide available","Photography allowed","Special exhibition"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Museum Guided Tour")
    def generate_museum_guided_tour(self,museum=None,guide=None,tour_name=None,tour_date=None,duration_minutes=None,visitors=None,status=None,overrides=None):
        """Generates a guided tour with guide, timing, capacity, fee, VAT and total.

        Arguments:
        - ``museum`` (default ``None``): Optional museum value; the default or a generated value is used when omitted.
        - ``guide`` (default ``None``): Optional guide value; the default or a generated value is used when omitted.
        - ``tour_name`` (default ``None``): Optional tour name override; a realistic value is chosen when omitted.
        - ``tour_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``visitors`` (default ``None``): Optional visitors value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tour_id``, ``tour_code``, ``museum_id``, ``museum_name``, ``tour_name``, ``guide_name``, ``date``, ``start_time``, ``duration_minutes``, ``language``, ``visitors``, ``min_visitors``, ``max_visitors``, ``exhibits_visited``, ``fee_per_visitor``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``audio_heads``, ``wheelchair_access``, ``photo_stops``, ``museum``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Museum Guided Tour |
        """
        museum=museum or self.generate_museum(); guide=guide or self._person(); tour_name=tour_name or random.choice(["Highlights Tour","Family Tour","Art Tour","History Tour","Architecture Tour","VIP Tour","School Tour","Night Tour"]); day=date.fromisoformat(str(tour_date)) if tour_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([30,45,60,90]); count=int(visitors) if visitors is not None else random.randint(1,25); fee=float(museum.get("guided_tour_fee",90.0)); sub=round(fee*count,2); vat=round(sub*0.15,2)
        record={"tour_id":f"must_{secrets.token_hex(4)}","tour_code":f"TOUR-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","museum_id":museum.get("museum_id"),"museum_name":museum.get("name"),"tour_name":tour_name,"guide_name":guide,"date":day.isoformat(),"start_time":random.choice(["09:30","10:30","11:30","13:30","14:30","16:00","17:30"]),"duration_minutes":dur,"language":random.choice(["Arabic","English","Bilingual"]),"visitors":count,"min_visitors":1,"max_visitors":random.choice([10,15,20,25,30]),"exhibits_visited":random.sample(museum.get("collection_types",self.COLLECTION_TYPES),k=min(3,len(museum.get("collection_types",self.COLLECTION_TYPES)))),"fee_per_visitor":fee,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"audio_heads":count,"wheelchair_access":museum.get("wheelchair_accessible",True),"photo_stops":random.randint(2,8),"museum":museum,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","in_progress","completed","completed","cancelled","no_show"]),"notes":random.choice(["","Highlights tour","School group","VIP tour","Evening tour"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Museum Ticket Order")
    def generate_museum_ticket_order(self,museum=None,visitor=None,visit_date=None,ticket_type=None,visitors=None,discount_percent=None,status=None,overrides=None):
        """Generates a museum ticket order with visitor type, ticket prices, discount, VAT and total.

        Arguments:
        - ``museum`` (default ``None``): Optional museum value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``visitors`` (default ``None``): Optional visitors value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_order_id``, ``order_number``, ``museum_id``, ``museum_name``, ``visitor_id``, ``visitor_name``, ``date``, ``visit_time``, ``ticket_type``, ``visitors``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``guided_tour_addon``, ``audio_guide_addon``, ``exhibit_id``, ``payment_method``, ``paid``, ``museum``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Museum Ticket Order |
        """
        museum=museum or self.generate_museum(); visitor=visitor or self.generate_museum_visitor(museum=museum); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); ttype=ticket_type or random.choice(["Adult","Child","Student","Family","Senior","Group"]); count=int(visitors) if visitors is not None else (4 if ttype=="Family" else random.randint(1,12)); unit=round(float(museum.get({"Adult":"adult_ticket_price","Child":"child_ticket_price","Student":"student_ticket_price","Family":"family_ticket_price","Senior":"child_ticket_price","Group":"adult_ticket_price"}.get(ttype,"adult_ticket_price"),40.0)),2); sub=round(unit if ttype=="Family" else unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if ttype=="Group" or count>=10 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"ticket_order_id":f"mustk_{secrets.token_hex(4)}","order_number":f"TKT-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","museum_id":museum.get("museum_id"),"museum_name":museum.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"date":day.isoformat(),"visit_time":random.choice(["09:00","10:00","11:00","13:00","14:00","16:00","18:00"]),"ticket_type":ttype,"visitors":1 if ttype=="Family" else count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"guided_tour_addon":random.choice([True,False]),"audio_guide_addon":random.choice([True,False]),"exhibit_id":None,"payment_method":random.choice(["Card","Apple Pay","Online","Cash"]),"paid":random.choice([True,True,False]),"museum":museum,"visitor":visitor,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Online booking","Group booking","Family visit","Includes audio guide"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Museum Artifact Loan")
    def generate_museum_artifact_loan(self,museum=None,exhibit=None,lender_name=None,start_date=None,duration_days=None,insurance_value=None,status=None,overrides=None):
        """Generates an artifact loan with lender, dates, insurance, borrowing fee, VAT and total.

        Arguments:
        - ``museum`` (default ``None``): Optional museum value; the default or a generated value is used when omitted.
        - ``exhibit`` (default ``None``): Optional exhibit value; the default or a generated value is used when omitted.
        - ``lender_name`` (default ``None``): Optional lender name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``duration_days`` (default ``None``): Optional trip or billing duration in days.
        - ``insurance_value`` (default ``None``): Optional insurance value override; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``loan_id``, ``loan_number``, ``museum_id``, ``museum_name``, ``exhibit_id``, ``exhibit_name``, ``lender_name``, ``start_date``, ``end_date``, ``duration_days``, ``artifacts_count``, ``insurance_value``, ``borrowing_fee``, ``transport_cost``, ``crate_count``, ``climate_controlled_transport``, ``security_escort``, ``condition_report_done``, ``return_condition_ok``, ``vat_percent``, ``vat_amount``, ``total``, ``museum``, ``exhibit``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Museum Artifact Loan |
        """
        museum=museum or self.generate_museum(); exhibit=exhibit or self.generate_museum_exhibit(museum=museum); lender=lender_name or random.choice(["National Museum","Regional Heritage Center","Private Collection","University Museum","International Museum","Cultural Foundation"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(duration_days) if duration_days is not None else random.choice([30,60,90,180]); ins=float(insurance_value) if insurance_value is not None else round(random.uniform(10000,2000000),2); fee=round(ins*random.uniform(0.005,0.02),2); vat=round(fee*0.15,2)
        record={"loan_id":f"musl_{secrets.token_hex(4)}","loan_number":f"LOAN-{random.randint(100000,999999)}","museum_id":museum.get("museum_id"),"museum_name":museum.get("name"),"exhibit_id":exhibit.get("exhibit_id"),"exhibit_name":exhibit.get("name"),"lender_name":lender,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur)).isoformat(),"duration_days":dur,"artifacts_count":random.randint(1,25),"insurance_value":ins,"borrowing_fee":fee,"transport_cost":round(random.uniform(500,15000),2),"crate_count":random.randint(1,10),"climate_controlled_transport":random.choice([True,True,True,False]),"security_escort":random.choice([True,True,False]),"condition_report_done":random.choice([True,True,False]),"return_condition_ok":random.choice([True,True,False]),"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"museum":museum,"exhibit":exhibit,"currency":"SAR","status":status or random.choice(["requested","approved","in_transit","on_display","on_display","returned","overdue"]),"notes":random.choice(["","Condition checked","Climatically controlled","Security escort","Insured transport"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Museum Membership")
    def generate_museum_membership(self,museum=None,visitor=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a museum membership with tier, benefits, fees, discount, VAT and total.

        Arguments:
        - ``museum`` (default ``None``): Optional museum value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``museum_id``, ``museum_name``, ``visitor_id``, ``visitor_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``free_tickets_per_visit``, ``guest_passes``, ``guided_tour_discount_percent``, ``museum_shop_discount_percent``, ``private_viewings``, ``museum``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Museum Membership |
        """
        museum=museum or self.generate_museum(); visitor=visitor or self.generate_museum_visitor(museum=museum); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"musm_{secrets.token_hex(4)}","membership_number":f"MEM-{random.randint(100000,999999)}","museum_id":museum.get("museum_id"),"museum_name":museum.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"free_tickets_per_visit":{"Individual":1,"Student":1,"Family":4,"Senior":1,"Patron":6,"Corporate":10}.get(tier,1),"guest_passes":{"Individual":1,"Student":0,"Family":2,"Senior":1,"Patron":6,"Corporate":10}.get(tier,1),"guided_tour_discount_percent":{"Individual":10,"Student":20,"Family":10,"Senior":20,"Patron":0,"Corporate":0}.get(tier,10),"museum_shop_discount_percent":{"Individual":5,"Student":10,"Family":10,"Senior":10,"Patron":15,"Corporate":20}.get(tier,5),"private_viewings":{"Individual":False,"Student":False,"Family":False,"Senior":False,"Patron":True,"Corporate":True}.get(tier,False),"museum":museum,"visitor":visitor,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Free guided tour","Members preview","Shop discount","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Museum Education Program")
    def generate_museum_education_program(self,museum=None,curator=None,program_name=None,program_date=None,students=None,duration_minutes=None,status=None,overrides=None):
        """Generates an education program with audience, students, duration, materials, fee, VAT and total.

        Arguments:
        - ``museum`` (default ``None``): Optional museum value; the default or a generated value is used when omitted.
        - ``curator`` (default ``None``): Optional curator value; the default or a generated value is used when omitted.
        - ``program_name`` (default ``None``): Optional program name override; a realistic value is chosen when omitted.
        - ``program_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``students`` (default ``None``): Optional students value; the default or a generated value is used when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``program_id``, ``program_code``, ``museum_id``, ``museum_name``, ``curator_id``, ``curator_name``, ``program_name``, ``date``, ``start_time``, ``duration_minutes``, ``audience``, ``students``, ``min_students``, ``max_students``, ``language``, ``materials_included``, ``certificate_provided``, ``fee_per_student``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``instructor_ratio``, ``museum``, ``curator``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Museum Education Program |
        """
        museum=museum or self.generate_museum(); curator=curator or self.generate_museum_curator(museum=museum); program_name=program_name or random.choice(["School Discovery","Young Artists","History Workshop","Archaeology Dig","Storytelling","Art Class","Science Lab","Heritage Tour"]); day=date.fromisoformat(str(program_date)) if program_date else self._date_from_days(0); count=int(students) if students is not None else random.randint(5,40); dur=int(duration_minutes) if duration_minutes is not None else random.choice([45,60,90,120]); fee=round(float(museum.get("program_fee",90.0))*random.uniform(0.8,1.5),2); sub=round(fee*count,2); dp=10 if count>=20 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"program_id":f"musp_{secrets.token_hex(4)}","program_code":f"EDU-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","museum_id":museum.get("museum_id"),"museum_name":museum.get("name"),"curator_id":curator.get("curator_id"),"curator_name":curator.get("name"),"program_name":program_name,"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:00","12:30","14:00"]),"duration_minutes":dur,"audience":random.choice(["Kids","Teens","Adults","Families","Schools","Teachers","Seniors"]),"students":count,"min_students":5,"max_students":random.choice([20,25,30,40]),"language":random.choice(["Arabic","English","Bilingual"]),"materials_included":random.choice([True,True,False]),"certificate_provided":random.choice([True,False]),"fee_per_student":fee,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"instructor_ratio":f"1:{max(1,count//3)}","museum":museum,"curator":curator,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","in_progress","completed","completed","cancelled"]),"notes":random.choice(["","School visit","Hands-on activity","Materials included","Certificate issued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Museum Invoice")
    def generate_museum_invoice(self,museum=None,ticket_order=None,guided_tour=None,membership=None,education_program=None,artifact_loan=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled museum invoice from ticket orders, tours, memberships, programs and loans.

        Arguments:
        - ``museum`` (default ``None``): Optional museum value; the default or a generated value is used when omitted.
        - ``ticket_order`` (default ``None``): Optional ticket order value; the default or a generated value is used when omitted.
        - ``guided_tour`` (default ``None``): Optional guided tour value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``education_program`` (default ``None``): Optional education program value; the default or a generated value is used when omitted.
        - ``artifact_loan`` (default ``None``): Optional artifact loan value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``museum_id``, ``museum_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``museum``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Museum Invoice |
        """
        museum=museum or self.generate_museum(); items=[]
        if ticket_order: items.append({"description":f"Museum tickets: {ticket_order.get('ticket_type','')}","quantity":1,"unit_price":float(ticket_order.get("subtotal",0.0))})
        if guided_tour: items.append({"description":f"Guided tour: {guided_tour.get('tour_name','')}","quantity":1,"unit_price":float(guided_tour.get("subtotal",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if education_program: items.append({"description":f"Education program: {education_program.get('program_name','')}","quantity":1,"unit_price":float(education_program.get("subtotal",0.0))})
        if artifact_loan: items.append({"description":f"Artifact loan: {artifact_loan.get('exhibit_name','')}","quantity":1,"unit_price":float(artifact_loan.get("borrowing_fee",0.0))})
        if not items: items.append({"description":"Museum admission","quantity":1,"unit_price":float(museum.get("adult_ticket_price",40.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"musi_{secrets.token_hex(4)}","invoice_number":f"INV-MUS-{random.randint(100000,999999)}","museum_id":museum.get("museum_id"),"museum_name":museum.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Online","Cash","Bank Transfer"]),"museum":museum,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Member discount applied","Group booking","Education program included"])}
        return self._merge_overrides(record,overrides)
