import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class StarDomeDataGenerator:
    """Robot Framework library for planetarium test data: planetariums, astronomers, visitors, shows, ticket orders, memberships, education programs, dome rentals, audio guides and invoices.

    Generators are dynamic, derive ticket totals from visitor types and discounts, membership and program totals, dome rental and audio guide fees and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${planetarium}= | Generate Planetarium | city=Riyadh |
    | ${ticket}= | Generate Planetarium Ticket Order | ticket_type=Family |
    | ${show}= | Generate Planetarium Show | show_name=Black Holes |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SHOWS=["Solar System","Deep Sky","Black Holes","Mars Mission","Constellation Tour","Kids Universe","Laser Music Show","Astronomy Live","Space Exploration","Northern Lights","Exoplanets","Cosmic Origins"]
    TICKET_TYPES=["Adult","Child","Student","Family","Senior","VIP","Group"]
    TICKET_PRICES={"Adult":65.0,"Child":35.0,"Student":45.0,"Family":220.0,"Senior":35.0,"VIP":150.0,"Group":55.0}
    TIERS={"Individual":150.0,"Student":80.0,"Family":350.0,"Senior":80.0,"Patron":900.0,"Corporate":2500.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLANETARIUMS=["Star Dome","Al Noor Planetarium","Cosmos Center","Crescent Space Dome","Falcon Observatory","Galaxy Theater","Sky Dome","Astronomy Hub"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(StarDomeDataGenerator.NAMES)} {random.choice(StarDomeDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Star Dome Shows")
    def get_planetarium_shows(self):
        """Returns supported planetarium show names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Star Dome Shows |
        """
        return list(self.SHOWS)
    @keyword("Get Star Dome Ticket Types")
    def get_planetarium_ticket_types(self):
        """Returns supported planetarium ticket types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Star Dome Ticket Types |
        """
        return list(self.TICKET_TYPES)
    @keyword("Generate Star Dome")
    def generate_planetarium(self,name=None,city=None,status=None,overrides=None):
        """Generates a planetarium with dome, seat capacity, shows, astronomers, facilities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``planetarium_id``, ``planetarium_code``, ``name``, ``director_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``dome_diameter_m``, ``seats_count``, ``shows``, ``ticket_types``, ``astronomers_count``, ``projection_system``, ``surround_sound``, ``3d_glasses``, ``live_astronomy``, ``education_programs``, ``dome_rental``, ``gift_shop``, ``cafe``, ``wheelchair_accessible``, ``parking_spaces``, ``adult_ticket_price``, ``child_ticket_price``, ``family_ticket_price``, ``dome_rental_hourly_rate``, ``audio_guide_rate``, ``program_fee_per_student``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Star Dome |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLANETARIUMS)} {city}"
        record={"planetarium_id":f"pln_{secrets.token_hex(4)}","planetarium_code":f"PLN-{city[:3].upper()}-{random.randint(10,99)}","name":name,"director_name":self._person(),"manager_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"visit_{secrets.token_hex(3)}@planetarium.example.sa","website":f"https://www.planetarium_{secrets.token_hex(2)}.example.sa","dome_diameter_m":round(random.uniform(8,25),1),"seats_count":random.choice([60,80,100,150,200,250,300]),"shows":random.sample(self.SHOWS,k=random.randint(6,10)),"ticket_types":list(self.TICKET_PRICES.keys()),"astronomers_count":random.randint(2,20),"projection_system":random.choice(["8K Laser","4K Laser","Optical-Mechanical","Hybrid","Digital 6K"]),"surround_sound":True,"3d_glasses":random.choice([True,True,False]),"live_astronomy":random.choice([True,True,False]),"education_programs":random.choice([True,True,False]),"dome_rental":random.choice([True,True,False]),"gift_shop":random.choice([True,True,False]),"cafe":random.choice([True,True,False]),"wheelchair_accessible":random.choice([True,True,False]),"parking_spaces":random.randint(10,300),"adult_ticket_price":self.TICKET_PRICES["Adult"],"child_ticket_price":self.TICKET_PRICES["Child"],"family_ticket_price":self.TICKET_PRICES["Family"],"dome_rental_hourly_rate":round(random.uniform(700,1800),2),"audio_guide_rate":round(random.uniform(15,35),2),"program_fee_per_student":round(random.uniform(50,130),2),"opening_hours":random.choice(["09:00-22:00","10:00-23:00","09:00-18:00","Sun-Thu 09:00-20:00"]),"staff_count":random.randint(8,120),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2200),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","School programs","Live astronomy nights","Dome rental","Family friendly"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Star Dome Astronomer")
    def generate_planetarium_astronomer(self,planetarium=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an astronomer/presenter with specialty, certifications, languages and presentation rate.

        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``astronomer_id``, ``astronomer_code``, ``planetarium_id``, ``planetarium_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``shows_presented``, ``languages``, ``hourly_rate``, ``rating``, ``planetarium``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Star Dome Astronomer |
        """
        planetarium=planetarium or self.generate_planetarium(); name=name or self._person()
        record={"astronomer_id":f"plna_{secrets.token_hex(4)}","astronomer_code":f"AST-{random.randint(10000,99999)}","planetarium_id":planetarium.get("planetarium_id"),"planetarium_name":planetarium.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@astronomer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Solar System","Deep Sky","Astrophysics","Planetary Science","Cosmology","Kids Shows","Laser Shows","Constellations","Space Exploration"]),"certifications":random.sample(["Astronomy Degree","Science Communication","Planetarium Operations","Laser Safety","First Aid","Teaching Certification"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"shows_presented":random.randint(20,2000),"languages":random.sample(["Arabic","English","French","Spanish"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(150,500),2),"rating":round(random.uniform(4.1,5.0),1),"planetarium":planetarium,"currency":"SAR","status":status or random.choice(["active","presenting","on_leave","research","training","inactive"]),"notes":random.choice(["","Great with kids","Bilingual","Live show host","Cosmology expert"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Star Dome Visitor")
    def generate_planetarium_visitor(self,planetarium=None,name=None,visitor_type=None,status=None,overrides=None):
        """Generates a visitor with type, contact, preferences, visit history and status.

        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``visitor_type`` (default ``None``): Optional visitor type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_code``, ``planetarium_id``, ``planetarium_name``, ``name``, ``email``, ``phone``, ``visitor_type``, ``city``, ``preferred_language``, ``favorite_show``, ``audio_guide_preferred``, ``membership_active``, ``visits_count``, ``lifetime_spend``, ``loyalty_points``, ``birthday_month``, ``referred_by``, ``planetarium``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Star Dome Visitor |
        """
        planetarium=planetarium or self.generate_planetarium(); name=name or self._person()
        record={"visitor_id":f"plnv_{secrets.token_hex(4)}","visitor_code":f"VIS-{random.randint(100000,999999)}","planetarium_id":planetarium.get("planetarium_id"),"planetarium_name":planetarium.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@visitor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","visitor_type":visitor_type or random.choice(["Individual","Family","Student","School Group","Tourist","Senior","Corporate","VIP"]),"city":random.choice(self.CITIES),"preferred_language":random.choice(["Arabic","English","Bilingual"]),"favorite_show":random.choice(planetarium.get("shows",self.SHOWS)),"audio_guide_preferred":random.choice([True,True,False]),"membership_active":random.choice([True,False]),"visits_count":random.randint(1,30),"lifetime_spend":round(random.uniform(50,8000),2),"loyalty_points":random.randint(0,1200),"birthday_month":random.randint(1,12),"referred_by":random.choice(["Website","School","Friend","Tourism Office","Social Media","Hotel"]),"planetarium":planetarium,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Space enthusiast","School group","Tourist visit","Member"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Star Dome Show")
    def generate_planetarium_show(self,planetarium=None,astronomer=None,show_name=None,show_date=None,start_time=None,duration_minutes=None,status=None,overrides=None):
        """Generates a scheduled show with presenter, time, duration, language, seats and status.

        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``astronomer`` (default ``None``): Optional astronomer value; the default or a generated value is used when omitted.
        - ``show_name`` (default ``None``): Optional show name override; a realistic value is chosen when omitted.
        - ``show_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``start_time`` (default ``None``): Optional start time override (``HH:MM``).
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``show_id``, ``show_code``, ``planetarium_id``, ``planetarium_name``, ``show_name``, ``astronomer_id``, ``astronomer_name``, ``date``, ``start_time``, ``duration_minutes``, ``language``, ``seats_total``, ``seats_booked``, ``seats_available``, ``ticket_price``, ``live_narration``, ``laser_show``, ``kids_friendly``, ``rating``, ``planetarium``, ``astronomer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Star Dome Show |
        """
        planetarium=planetarium or self.generate_planetarium(); astronomer=astronomer or self.generate_planetarium_astronomer(planetarium=planetarium); sname=show_name or random.choice(planetarium.get("shows",self.SHOWS)); day=date.fromisoformat(str(show_date)) if show_date else self._date_from_days(0); st=start_time or random.choice(["10:00","11:30","13:00","14:30","16:00","17:30","19:00","20:30"]); dur=int(duration_minutes) if duration_minutes is not None else random.choice([25,30,35,40,45,50]); seats=int(planetarium.get("seats_count",120) or 120); booked=random.randint(0,seats)
        record={"show_id":f"plnsh_{secrets.token_hex(4)}","show_code":f"SHOW-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","planetarium_id":planetarium.get("planetarium_id"),"planetarium_name":planetarium.get("name"),"show_name":sname,"astronomer_id":astronomer.get("astronomer_id"),"astronomer_name":astronomer.get("name"),"date":day.isoformat(),"start_time":st,"duration_minutes":dur,"language":random.choice(["Arabic","English","Bilingual"]),"seats_total":seats,"seats_booked":booked,"seats_available":max(0,seats-booked),"ticket_price":float(self.TICKET_PRICES.get("Adult",65.0)),"live_narration":random.choice([True,True,False]),"laser_show":"Laser" in sname,"kids_friendly":"Kids" in sname or random.choice([True,False]),"rating":round(random.uniform(4.0,5.0),1),"planetarium":planetarium,"astronomer":astronomer,"currency":"SAR","status":status or random.choice(["scheduled","open","open","sold_out","completed","cancelled"]),"notes":random.choice(["","Live narration","Family favorite","New show","Limited seats"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Star Dome Ticket Order")
    def generate_planetarium_ticket_order(self,planetarium=None,visitor=None,show=None,visit_date=None,ticket_type=None,visitors=None,discount_percent=None,status=None,overrides=None):
        """Generates a ticket order with visitor type, ticket prices, discount, VAT and total.

        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``show`` (default ``None``): Optional show value; the default or a generated value is used when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``visitors`` (default ``None``): Optional visitors value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_order_id``, ``order_number``, ``planetarium_id``, ``planetarium_name``, ``visitor_id``, ``visitor_name``, ``show_id``, ``show_name``, ``date``, ``show_time``, ``ticket_type``, ``visitors``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``audio_guide_addon``, ``3d_glasses_included``, ``payment_method``, ``paid``, ``planetarium``, ``visitor``, ``show``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Star Dome Ticket Order |
        """
        planetarium=planetarium or self.generate_planetarium(); visitor=visitor or self.generate_planetarium_visitor(planetarium=planetarium); ttype=ticket_type if ticket_type in self.TICKET_PRICES else random.choice(list(self.TICKET_PRICES.keys())); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); count=int(visitors) if visitors is not None else (4 if ttype=="Family" else random.randint(1,12)); unit=float(self.TICKET_PRICES[ttype]); sub=round(unit if ttype=="Family" else unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if ttype=="Group" or count>=10 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"ticket_order_id":f"plntk_{secrets.token_hex(4)}","order_number":f"TKT-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","planetarium_id":planetarium.get("planetarium_id"),"planetarium_name":planetarium.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"show_id":show.get("show_id") if show else None,"show_name":show.get("show_name") if show else None,"date":day.isoformat(),"show_time":show.get("start_time") if show else random.choice(["10:00","11:30","13:00","14:30","16:00","17:30","19:00"]),"ticket_type":ttype,"visitors":1 if ttype=="Family" else count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"audio_guide_addon":random.choice([True,False]),"3d_glasses_included":random.choice([True,True,False]),"payment_method":random.choice(["Card","Apple Pay","Online","Cash"]),"paid":random.choice([True,True,False]),"planetarium":planetarium,"visitor":visitor,"show":show,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Online booking","Family visit","School group","Show included"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Star Dome Membership")
    def generate_planetarium_membership(self,planetarium=None,visitor=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a planetarium membership with tier, benefits, fees, discount, VAT and total.

        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``planetarium_id``, ``planetarium_name``, ``visitor_id``, ``visitor_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``free_tickets_per_visit``, ``guest_passes``, ``show_discount_percent``, ``private_showings``, ``planetarium``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Star Dome Membership |
        """
        planetarium=planetarium or self.generate_planetarium(); visitor=visitor or self.generate_planetarium_visitor(planetarium=planetarium); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"plnm_{secrets.token_hex(4)}","membership_number":f"MEM-{random.randint(100000,999999)}","planetarium_id":planetarium.get("planetarium_id"),"planetarium_name":planetarium.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"free_tickets_per_visit":{"Individual":1,"Student":1,"Family":4,"Senior":1,"Patron":6,"Corporate":10}.get(tier,1),"guest_passes":{"Individual":1,"Student":0,"Family":2,"Senior":1,"Patron":4,"Corporate":8}.get(tier,1),"show_discount_percent":{"Individual":10,"Student":20,"Family":10,"Senior":20,"Patron":0,"Corporate":0}.get(tier,10),"private_showings":{"Individual":False,"Student":False,"Family":False,"Senior":False,"Patron":True,"Corporate":True}.get(tier,False),"planetarium":planetarium,"visitor":visitor,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Member previews","Show discount","Guest passes","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Star Dome Education Program")
    def generate_planetarium_education_program(self,planetarium=None,astronomer=None,program_name=None,program_date=None,students=None,duration_minutes=None,status=None,overrides=None):
        """Generates an education program with students, duration, materials, fee, VAT and total.

        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``astronomer`` (default ``None``): Optional astronomer value; the default or a generated value is used when omitted.
        - ``program_name`` (default ``None``): Optional program name override; a realistic value is chosen when omitted.
        - ``program_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``students`` (default ``None``): Optional students value; the default or a generated value is used when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``program_id``, ``program_code``, ``planetarium_id``, ``planetarium_name``, ``astronomer_id``, ``astronomer_name``, ``program_name``, ``date``, ``start_time``, ``duration_minutes``, ``audience``, ``students``, ``min_students``, ``max_students``, ``language``, ``show_included``, ``materials_included``, ``certificate_provided``, ``fee_per_student``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``planetarium``, ``astronomer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Star Dome Education Program |
        """
        planetarium=planetarium or self.generate_planetarium(); astronomer=astronomer or self.generate_planetarium_astronomer(planetarium=planetarium); pname=program_name or random.choice(["Space Explorers","Solar System Lab","Rocket Workshop","Constellation Class","Astronaut Training","Mars Mission","Universe Storytime","Star Gazing"]); day=date.fromisoformat(str(program_date)) if program_date else self._date_from_days(0); count=int(students) if students is not None else random.randint(5,50); dur=int(duration_minutes) if duration_minutes is not None else random.choice([45,60,90,120]); fee=round(float(planetarium.get("program_fee_per_student",80.0))*random.uniform(0.9,1.3),2); sub=round(fee*count,2); dp=10 if count>=20 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"program_id":f"plnp_{secrets.token_hex(4)}","program_code":f"EDU-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","planetarium_id":planetarium.get("planetarium_id"),"planetarium_name":planetarium.get("name"),"astronomer_id":astronomer.get("astronomer_id"),"astronomer_name":astronomer.get("name"),"program_name":pname,"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:00","12:30","14:00"]),"duration_minutes":dur,"audience":random.choice(["Kids","Teens","Adults","Families","Schools","Teachers"]),"students":count,"min_students":5,"max_students":random.choice([20,25,30,50]),"language":random.choice(["Arabic","English","Bilingual"]),"show_included":random.choice([True,True,False]),"materials_included":random.choice([True,True,False]),"certificate_provided":random.choice([True,False]),"fee_per_student":fee,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"planetarium":planetarium,"astronomer":astronomer,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","in_progress","completed","completed","cancelled"]),"notes":random.choice(["","School visit","Show included","Hands-on activity","Certificate issued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Star Dome Dome Rental")
    def generate_planetarium_dome_rental(self,planetarium=None,customer_name=None,event_name=None,rental_date=None,hours=None,guests=None,discount_percent=None,status=None,overrides=None):
        """Generates a dome rental with date, hours, guests, hourly rate, discount, VAT and total.

        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``event_name`` (default ``None``): JavaScript event name to dispatch (for example ``click``).
        - ``rental_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``planetarium_id``, ``planetarium_name``, ``customer_name``, ``event_name``, ``date``, ``start_time``, ``duration_hours``, ``guests``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``show_included``, ``custom_content``, ``technician_included``, ``audio_system``, ``catering_addon``, ``deposit``, ``planetarium``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Star Dome Dome Rental |
        """
        planetarium=planetarium or self.generate_planetarium(); customer_name=customer_name or random.choice(["Al Noor Group","Saudi Tech","Crescent School","Falcon Events","Oasis Corporate","Private Client"]); ename=event_name or random.choice(["Corporate Event","School Event","Private Screening","Birthday Party","Science Night","Product Launch"]); day=date.fromisoformat(str(rental_date)) if rental_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3,4,6]); count=int(guests) if guests is not None else random.randint(10,int(planetarium.get("seats_count",100) or 100)); rate=float(planetarium.get("dome_rental_hourly_rate",1000.0)); sub=round(rate*dur,2); dp=float(discount_percent) if discount_percent is not None else (10 if dur>=4 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"rental_id":f"plnr_{secrets.token_hex(4)}","rental_code":f"DOME-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","planetarium_id":planetarium.get("planetarium_id"),"planetarium_name":planetarium.get("name"),"customer_name":customer_name,"event_name":ename,"date":day.isoformat(),"start_time":random.choice(["09:00","11:00","13:00","15:00","17:00","19:00"]),"duration_hours":dur,"guests":count,"hourly_rate":rate,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"show_included":random.choice([True,True,False]),"custom_content":random.choice([True,False]),"technician_included":True,"audio_system":True,"catering_addon":random.choice([True,False]),"deposit":round((sub-disc+vat)*0.3,2),"planetarium":planetarium,"currency":"SAR","status":status or random.choice(["enquiry","pending","confirmed","confirmed","completed","cancelled"]),"notes":random.choice(["","Custom show requested","Technician included","Deposit received","Private event"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Star Dome Audio Guide")
    def generate_planetarium_audio_guide(self,planetarium=None,visitor=None,show=None,language=None,devices=None,rental_date=None,status=None,overrides=None):
        """Generates an audio guide rental with language, devices, daily rate, discount, VAT and total.

        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``show`` (default ``None``): Optional show value; the default or a generated value is used when omitted.
        - ``language`` (default ``None``): Optional movie language override.
        - ``devices`` (default ``None``): Optional devices value; the default or a generated value is used when omitted.
        - ``rental_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``audio_guide_id``, ``rental_code``, ``planetarium_id``, ``visitor_id``, ``visitor_name``, ``show_id``, ``show_name``, ``language``, ``devices``, ``date``, ``daily_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``headphones_included``, ``returned``, ``deposit``, ``planetarium``, ``visitor``, ``show``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Star Dome Audio Guide |
        """
        planetarium=planetarium or self.generate_planetarium(); visitor=visitor or self.generate_planetarium_visitor(planetarium=planetarium); show=show or self.generate_planetarium_show(planetarium=planetarium); lang=language or random.choice(["Arabic","English","French","Spanish","Chinese"]); count=int(devices) if devices is not None else random.randint(1,10); day=date.fromisoformat(str(rental_date)) if rental_date else self._date_from_days(0); rate=float(planetarium.get("audio_guide_rate",25.0)); sub=round(rate*count,2); dp=10 if count>=4 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"audio_guide_id":f"plnag_{secrets.token_hex(4)}","rental_code":f"AG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","planetarium_id":planetarium.get("planetarium_id"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"show_id":show.get("show_id"),"show_name":show.get("show_name"),"language":lang,"devices":count,"date":day.isoformat(),"daily_rate":rate,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"headphones_included":random.choice([True,True,False]),"returned":random.choice([True,True,False]),"deposit":round(rate*count*0.5,2),"planetarium":planetarium,"visitor":visitor,"show":show,"currency":"SAR","status":status or random.choice(["rented","rented","returned","overdue","damaged"]),"notes":random.choice(["","Headphones included","Returned on time","Deposit released","Group rental"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Star Dome Invoice")
    def generate_planetarium_invoice(self,planetarium=None,ticket_order=None,membership=None,education_program=None,dome_rental=None,audio_guide=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled planetarium invoice from ticket orders, memberships, programs, dome rentals and audio guides.

        Arguments:
        - ``planetarium`` (default ``None``): Optional planetarium value; the default or a generated value is used when omitted.
        - ``ticket_order`` (default ``None``): Optional ticket order value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``education_program`` (default ``None``): Optional education program value; the default or a generated value is used when omitted.
        - ``dome_rental`` (default ``None``): Optional dome rental value; the default or a generated value is used when omitted.
        - ``audio_guide`` (default ``None``): Optional audio guide value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``planetarium_id``, ``planetarium_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``planetarium``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Star Dome Invoice |
        """
        planetarium=planetarium or self.generate_planetarium(); items=[]
        if ticket_order: items.append({"description":f"Tickets: {ticket_order.get('ticket_type','')}","quantity":1,"unit_price":float(ticket_order.get("subtotal",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if education_program: items.append({"description":f"Education program: {education_program.get('program_name','')}","quantity":1,"unit_price":float(education_program.get("subtotal",0.0))})
        if dome_rental: items.append({"description":f"Dome rental: {dome_rental.get('event_name','')}","quantity":1,"unit_price":float(dome_rental.get("subtotal",0.0))})
        if audio_guide: items.append({"description":f"Audio guide: {audio_guide.get('language','')} ({audio_guide.get('devices',0)} devices)","quantity":1,"unit_price":float(audio_guide.get("subtotal",0.0))})
        if not items: items.append({"description":"Planetarium admission","quantity":1,"unit_price":float(self.TICKET_PRICES["Adult"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"plni_{secrets.token_hex(4)}","invoice_number":f"INV-PLN-{random.randint(100000,999999)}","planetarium_id":planetarium.get("planetarium_id"),"planetarium_name":planetarium.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Online","Cash","Bank Transfer"]),"planetarium":planetarium,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Tickets included","Membership included","Dome rental included"])}
        return self._merge_overrides(record,overrides)
