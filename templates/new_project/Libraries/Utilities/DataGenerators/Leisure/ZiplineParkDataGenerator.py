import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class ZiplineParkDataGenerator:
    """Robot Framework library for zipline-park test data: parks, courses, guides, riders, ticket orders, ride bookings, memberships, group events, safety inspections and invoices.

    Generators are dynamic, derive ticket and booking totals from participants and discounts, membership fees, group event deposits, inspection grades, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${park}= | Generate Zipline Park | city=Riyadh |
    | ${booking}= | Generate Zipline Ride Booking | participants=4 |
    | ${event}= | Generate Zipline Group Event | guests=20 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    COURSES=["Canopy Course","Canyon Course","Valley Course","Sunset Course","Night Course","Kids Course","Mountain Course","Oasis Course"]
    LEVELS=["Kids","Beginner","Intermediate","Advanced","Expert"]
    TICKET_TYPES=["Adult","Child","Family","Group","VIP","Night","Sunset","Kids"]
    TICKET_PRICES={"Adult":120.0,"Child":70.0,"Family":380.0,"Group":95.0,"VIP":260.0,"Night":150.0,"Sunset":140.0,"Kids":65.0}
    TIERS={"Rider":350.0,"Explorer":900.0,"Thrill":1800.0,"Family":2200.0,"VIP":4200.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim","Abha"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PARKS=["SkyBridge Zipline Park","Al Noor Adventure Park","Canyon Thrills","Falcon Zipline","Oasis Sky Park","Mountain Rush","Crescent Aerial Park","Red Sea Zipline"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(ZiplineParkDataGenerator.NAMES)} {random.choice(ZiplineParkDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Zipline Park Courses")
    def get_zipline_park_courses(self):
        """Returns supported zipline park course types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Zipline Park Courses |
        """
        return list(self.COURSES)
    @keyword("Get Zipline Rider Levels")
    def get_zipline_rider_levels(self):
        """Returns supported zipline rider levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Zipline Rider Levels |
        """
        return list(self.LEVELS)
    @keyword("Generate Zipline Park")
    def generate_zipline_park(self,name=None,city=None,status=None,overrides=None):
        """Generates a zipline park with courses, lines, guides, safety features and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``park_id``, ``park_code``, ``name``, ``owner_name``, ``park_manager``, ``safety_officer``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``courses_count``, ``lines_count``, ``guides_count``, ``riders_capacity_daily``, ``courses``, ``levels``, ``ticket_types``, ``membership_tiers``, ``max_weight_kg``, ``min_age``, ``helmet_included``, ``harness_included``, ``lockers``, ``photo_service``, ``night_rides``, ``kids_course``, ``cafe``, ``parking_spaces``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Zipline Park |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PARKS)} {city}"
        record={"park_id":f"zlp_{secrets.token_hex(4)}","park_code":f"ZIP-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"park_manager":self._person(),"safety_officer":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['Mountain Road','Valley Road','Oasis Road','North Road'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@zipline.example.sa","website":f"https://www.zipline_{secrets.token_hex(2)}.example.sa","courses_count":random.randint(2,8),"lines_count":random.randint(3,20),"guides_count":random.randint(4,40),"riders_capacity_daily":random.randint(30,400),"courses":random.sample(self.COURSES,k=random.randint(4,7)),"levels":list(self.LEVELS),"ticket_types":list(self.TICKET_PRICES.keys()),"membership_tiers":list(self.TIERS.keys()),"max_weight_kg":random.choice([100,120,135,150]),"min_age":random.choice([6,8,10,12]),"helmet_included":True,"harness_included":True,"lockers":random.choice([True,True,False]),"photo_service":random.choice([True,True,False]),"night_rides":random.choice([True,True,False]),"kids_course":random.choice([True,True,False]),"cafe":random.choice([True,True,False]),"parking_spaces":random.randint(20,300),"opening_hours":random.choice(["09:00-18:00","09:00-22:00","10:00-21:00","Sunrise to sunset"]),"staff_count":random.randint(10,150),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2400),"currency":"SAR","status":status or random.choice(["open","open","busy","event","maintenance","closed"]),"notes":random.choice(["","Night rides","Kids course","Photo service","Sunset rides"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Zipline Course")
    def generate_zipline_course(self,park=None,name=None,length_m=None,lines_count=None,height_m=None,duration_minutes=None,difficulty=None,price=None,status=None,overrides=None):
        """Generates a zipline course with lines, length, height, duration, difficulty, price and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``length_m`` (default ``None``): Optional length m value; the default or a generated value is used when omitted.
        - ``lines_count`` (default ``None``): Optional number of lines items; randomized when omitted.
        - ``height_m`` (default ``None``): Optional height m value; the default or a generated value is used when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``difficulty`` (default ``None``): Optional difficulty value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``course_id``, ``course_code``, ``park_id``, ``park_name``, ``name``, ``length_m``, ``lines_count``, ``height_m``, ``duration_minutes``, ``difficulty``, ``price``, ``average_line_length_m``, ``max_speed_kmh``, ``landing_zones``, ``guides_required``, ``helmet_required``, ``harness_required``, ``night_friendly``, ``min_age``, ``max_weight_kg``, ``park``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Zipline Course |
        """
        park=park or self.generate_zipline_park(); name=name or random.choice(self.COURSES); lines=int(lines_count) if lines_count is not None else random.randint(2,8); length=float(length_m) if length_m is not None else round(lines*random.uniform(120,420),1); height=float(height_m) if height_m is not None else round(random.uniform(10,180),1); dur=int(duration_minutes) if duration_minutes is not None else random.choice([30,45,60,90,120]); diff=difficulty or random.choice(self.LEVELS); p=float(price) if price is not None else round(random.uniform(80,260),2)
        record={"course_id":f"zlc_{secrets.token_hex(4)}","course_code":f"CRS-{random.randint(10000,99999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"name":name,"length_m":length,"lines_count":lines,"height_m":height,"duration_minutes":dur,"difficulty":diff,"price":p,"average_line_length_m":round(length/lines,1) if lines else 0.0,"max_speed_kmh":random.randint(30,110),"landing_zones":lines,"guides_required":max(1,lines//2),"helmet_required":True,"harness_required":True,"night_friendly":random.choice([True,True,False]),"min_age":park.get("min_age",8),"max_weight_kg":park.get("max_weight_kg",120),"park":park,"currency":"SAR","status":status or random.choice(["open","open","open","maintenance","closed"]),"notes":random.choice(["","Longest line","Great views","Night friendly","Family friendly"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Zipline Guide")
    def generate_zipline_guide(self,park=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a zipline guide with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``guide_id``, ``guide_code``, ``park_id``, ``park_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``hourly_rate``, ``rating``, ``park``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Zipline Guide |
        """
        park=park or self.generate_zipline_park(); name=name or self._person()
        record={"guide_id":f"zlg_{secrets.token_hex(4)}","guide_code":f"GUIDE-{random.randint(10000,99999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@guide.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Canopy Course","Canyon Course","Kids Course","Night Course","Sunset Course","Safety Briefing","First Aid","Rescue Operations"]),"certifications":random.sample(["Rope Access","First Aid","Wilderness First Responder","Zipline Rescue","Safety Officer","Emergency Response"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(90,280),2),"rating":round(random.uniform(4.1,5.0),1),"park":park,"currency":"SAR","status":status or random.choice(["active","active","on_course","on_leave","training","inactive"]),"notes":random.choice(["","Rescue certified","Bilingual","Kids specialist","Night guide"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Zipline Rider")
    def generate_zipline_rider(self,park=None,name=None,rider_level=None,status=None,overrides=None):
        """Generates a zipline rider with level, weight, age, safety waiver, history and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``rider_level`` (default ``None``): Optional rider level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rider_id``, ``rider_code``, ``park_id``, ``park_name``, ``name``, ``email``, ``phone``, ``rider_level``, ``age``, ``weight_kg``, ``height_cm``, ``emergency_contact``, ``emergency_phone``, ``waiver_signed``, ``medical_conditions``, ``medical_notes``, ``rides_count``, ``favorite_course``, ``membership_active``, ``loyalty_points``, ``park``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Zipline Rider |
        """
        park=park or self.generate_zipline_park(); name=name or self._person(); level=rider_level or random.choice(self.LEVELS)
        record={"rider_id":f"zlr_{secrets.token_hex(4)}","rider_code":f"RDR-{random.randint(100000,999999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@rider.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","rider_level":level,"age":random.randint(6,70),"weight_kg":round(random.uniform(25,125),1),"height_cm":random.randint(110,200),"emergency_contact":self._person(),"emergency_phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","waiver_signed":random.choice([True,True,True]),"medical_conditions":random.choice([False,False,True]),"medical_notes":random.choice(["","None","Knee injury","Asthma","Height concern"]),"rides_count":random.randint(1,80),"favorite_course":random.choice(park.get("courses",self.COURSES)),"membership_active":random.choice([True,False]),"loyalty_points":random.randint(0,1500),"park":park,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","First ride","Thrill seeker","Family rider","Night rider"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Zipline Ticket Order")
    def generate_zipline_ticket_order(self,park=None,rider=None,ticket_type=None,visit_date=None,visitors=None,discount_percent=None,status=None,overrides=None):
        """Generates a zipline ticket order with ticket type, visitors, discount, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``rider`` (default ``None``): Optional rider value; the default or a generated value is used when omitted.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``visitors`` (default ``None``): Optional visitors value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_order_id``, ``order_number``, ``park_id``, ``park_name``, ``rider_id``, ``rider_name``, ``date``, ``visit_time``, ``ticket_type``, ``visitors``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``helmet_included``, ``harness_included``, ``locker_addon``, ``photo_package``, ``payment_method``, ``paid``, ``park``, ``rider``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Zipline Ticket Order |
        """
        park=park or self.generate_zipline_park(); rider=rider or self.generate_zipline_rider(park=park); ttype=ticket_type if ticket_type in self.TICKET_PRICES else random.choice(list(self.TICKET_PRICES.keys())); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); count=int(visitors) if visitors is not None else (4 if ttype=="Family" else random.randint(1,15)); unit=float(self.TICKET_PRICES[ttype]); sub=round(unit if ttype=="Family" else unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if ttype=="Group" or count>=10 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"ticket_order_id":f"zltk_{secrets.token_hex(4)}","order_number":f"TKT-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"rider_id":rider.get("rider_id"),"rider_name":rider.get("name"),"date":day.isoformat(),"visit_time":random.choice(["09:00","10:00","11:00","13:00","15:00","17:00","19:00"]),"ticket_type":ttype,"visitors":1 if ttype=="Family" else count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"helmet_included":True,"harness_included":True,"locker_addon":random.choice([True,False]),"photo_package":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Online","Cash"]),"paid":random.choice([True,True,False]),"park":park,"rider":rider,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Photo package","Family visit","Night ride","Online ticket"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Zipline Ride Booking")
    def generate_zipline_ride_booking(self,park=None,course=None,rider=None,guide=None,booking_date=None,participants=None,discount_percent=None,status=None,overrides=None):
        """Generates a zipline ride booking with participants, course price, discount, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``rider`` (default ``None``): Optional rider value; the default or a generated value is used when omitted.
        - ``guide`` (default ``None``): Optional guide value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``park_id``, ``course_id``, ``course_name``, ``rider_id``, ``rider_name``, ``guide_id``, ``guide_name``, ``date``, ``start_time``, ``participants``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``safety_briefing``, ``helmet_included``, ``harness_included``, ``photos_included``, ``night_ride``, ``park``, ``course``, ``rider``, ``guide``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Zipline Ride Booking |
        """
        park=park or self.generate_zipline_park(); course=course or self.generate_zipline_course(park=park); rider=rider or self.generate_zipline_rider(park=park); guide=guide or self.generate_zipline_guide(park=park); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); count=int(participants) if participants is not None else random.randint(1,12); unit=float(course.get("price",120.0)); sub=round(unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=5 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"zlb_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","park_id":park.get("park_id"),"course_id":course.get("course_id"),"course_name":course.get("name"),"rider_id":rider.get("rider_id"),"rider_name":rider.get("name"),"guide_id":guide.get("guide_id"),"guide_name":guide.get("name"),"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:00","13:00","15:00","17:00","19:00"]),"participants":count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"safety_briefing":True,"helmet_included":True,"harness_included":True,"photos_included":random.choice([True,False]),"night_ride":course.get("night_friendly",False) and random.choice([True,True,False]),"park":park,"course":course,"rider":rider,"guide":guide,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","in_progress","completed","cancelled"]),"notes":random.choice(["","Ride booked","Guide assigned","Photo package","Night ride"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Zipline Membership")
    def generate_zipline_membership(self,park=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a zipline membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``park_id``, ``park_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``free_rides_per_month``, ``booking_discount_percent``, ``guest_passes``, ``night_access``, ``park``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Zipline Membership |
        """
        park=park or self.generate_zipline_park(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"zlmm_{secrets.token_hex(4)}","membership_number":f"ZIP-{random.randint(100000,999999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"free_rides_per_month":{"Rider":2,"Explorer":5,"Thrill":8,"Family":6,"VIP":12}.get(tier,2),"booking_discount_percent":{"Rider":10,"Explorer":15,"Thrill":25,"Family":20,"VIP":30}.get(tier,10),"guest_passes":{"Rider":1,"Explorer":2,"Thrill":4,"Family":4,"VIP":6}.get(tier,1),"night_access":tier in ("Thrill","VIP") or random.choice([True,False]),"park":park,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Free rides","Booking discount","Guest passes","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Zipline Group Event")
    def generate_zipline_group_event(self,park=None,customer_name=None,event_date=None,guests=None,per_guest=None,discount_percent=None,status=None,overrides=None):
        """Generates a zipline group event with guests, per-guest price, discount, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``per_guest`` (default ``None``): Optional per guest value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``park_id``, ``park_name``, ``customer_name``, ``date``, ``start_time``, ``guests``, ``per_guest_price``, ``guides_count``, ``courses_used``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``deposit``, ``private_event``, ``catering_included``, ``photo_package``, ``park``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Zipline Group Event |
        """
        park=park or self.generate_zipline_park(); customer_name=customer_name or random.choice(["Al Noor School","Saudi International School","Crescent Academy","Falcon Company","Oasis Group","Green Valley School"])+" "+self._person(); day=date.fromisoformat(str(event_date)) if event_date else self._date_from_days(0); count=int(guests) if guests is not None else random.randint(10,120); pp=float(per_guest) if per_guest is not None else round(float(self.TICKET_PRICES["Group"])*random.uniform(1.0,1.6),2); sub=round(count*pp,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=20 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"event_id":f"zlev_{secrets.token_hex(4)}","event_code":f"GRP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"customer_name":customer_name,"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:00","13:00","15:00","17:00"]),"guests":count,"per_guest_price":pp,"guides_count":max(2,count//15),"courses_used":random.randint(1,max(1,int(park.get("courses_count",2) or 2))),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"deposit":round((sub-disc+vat)*0.3,2),"private_event":random.choice([True,True,False]),"catering_included":random.choice([True,False]),"photo_package":random.choice([True,False]),"park":park,"currency":"SAR","status":status or random.choice(["enquiry","confirmed","confirmed","in_progress","completed","completed","cancelled"]),"notes":random.choice(["","School group","Corporate event","Private event","Deposit received"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Zipline Safety Inspection")
    def generate_zipline_safety_inspection(self,park=None,course=None,inspector=None,inspection_date=None,status=None,overrides=None):
        """Generates a safety inspection with issues, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``park_id``, ``course_id``, ``course_name``, ``inspector_name``, ``date``, ``inspection_type``, ``cables_checked``, ``harnesses_checked``, ``helmets_checked``, ``issues_found``, ``findings``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_inspection_days``, ``park``, ``course``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Zipline Safety Inspection |
        """
        park=park or self.generate_zipline_park(); course=course or self.generate_zipline_course(park=park); inspector=inspector or self._person(); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); issues=random.randint(0,6); score=max(0,100-issues*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(300,1500),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"zlsi_{secrets.token_hex(4)}","inspection_code":f"INSP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","park_id":park.get("park_id"),"course_id":course.get("course_id"),"course_name":course.get("name"),"inspector_name":inspector,"date":day.isoformat(),"inspection_type":random.choice(["Daily Safety","Cable Check","Harness Check","Helmet Check","Anchor Check","Rescue Drill","Monthly Audit"]),"cables_checked":random.randint(2,20),"harnesses_checked":random.randint(20,200),"helmets_checked":random.randint(20,200),"issues_found":issues,"findings":random.sample(["Worn cable","Loose anchor","Damaged harness","Cracked helmet","Missing signage","Brake wear","Landing issue"],k=min(issues,7)),"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Replace cable","Retighten anchor","Remove harness","Replace helmet","Add signage","Service brake"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_inspection_days":random.choice([1,7,30]),"park":park,"course":course,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Inspection passed","Cables checked","Harnesses inspected","Repairs required"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Zipline Park Invoice")
    def generate_zipline_park_invoice(self,park=None,ticket_order=None,booking=None,membership=None,event=None,inspection=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled zipline invoice from ticket orders, bookings, memberships, events and inspections.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``ticket_order`` (default ``None``): Optional ticket order value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``event`` (default ``None``): Optional event value; the default or a generated value is used when omitted.
        - ``inspection`` (default ``None``): Optional inspection dictionary used to link findings.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``park_id``, ``park_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``park``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Zipline Park Invoice |
        """
        park=park or self.generate_zipline_park(); items=[]
        if ticket_order: items.append({"description":f"Tickets: {ticket_order.get('ticket_type','')}","quantity":1,"unit_price":float(ticket_order.get("subtotal",0.0))})
        if booking: items.append({"description":f"Ride booking: {booking.get('course_name','')}","quantity":1,"unit_price":float(booking.get("subtotal",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} zipline membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if event: items.append({"description":f"Group event: {event.get('customer_name','')} ({event.get('guests',0)} guests)","quantity":1,"unit_price":float(event.get("subtotal",0.0))})
        if inspection: items.append({"description":f"Safety inspection: {inspection.get('inspection_type','')}","quantity":1,"unit_price":float(inspection.get("fee",0.0))})
        if not items: items.append({"description":"Zipline park admission","quantity":1,"unit_price":float(self.TICKET_PRICES["Adult"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"zli_{secrets.token_hex(4)}","invoice_number":f"INV-ZIP-{random.randint(100000,999999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"park":park,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Tickets included","Booking included","Group event included"])}
        return self._merge_overrides(record,overrides)
