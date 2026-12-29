import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class DrivingRangeDataGenerator:
    """Robot Framework library for driving-range test data: venues, coaches, players, bays, ball bucket orders, bay bookings, memberships, lesson packages, tournaments and invoices.

    Generators are dynamic, derive bucket order totals, bay booking discounts and VAT, membership fees, lesson package totals, tournament prize pools, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${venue}= | Generate Driving Range Venue | city=Riyadh |
    | ${order}= | Generate Driving Range Ball Bucket Order | buckets=2 |
    | ${booking}= | Generate Driving Range Bay Booking | duration_minutes=90 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    BALL_TYPES=["Range Ball","Premium","Limited Flight","Glow","Practice","Competition"]
    SERVICES=["Ball Bucket","Bay Rental","Coaching","Membership","Club Fitting","Junior Program","Tournament","Group Lesson"]
    TIERS={"Starter":350.0,"Regular":900.0,"Competitive":1800.0,"Family":1500.0,"Elite":3600.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Sports City","Al Sahafah"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    VENUES=["Riyadh Driving Range","Desert Swing","Gulf Golf Range","Al Noor Driving Range","Falcon Range","Capital Golf Range","Red Sea Driving Range","Crescent Golf Range"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(DrivingRangeDataGenerator.NAMES)} {random.choice(DrivingRangeDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Driving Range Ball Types")
    def get_driving_range_ball_types(self):
        """Returns supported driving range ball types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Driving Range Ball Types |
        """
        return list(self.BALL_TYPES)
    @keyword("Get Driving Range Services")
    def get_driving_range_services(self):
        """Returns supported driving range services.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Driving Range Services |
        """
        return list(self.SERVICES)
    @keyword("Generate Driving Range Venue")
    def generate_driving_range_venue(self,name=None,city=None,status=None,overrides=None):
        """Generates a driving range venue with bays, coaches, ball types, services and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``venue_id``, ``venue_code``, ``name``, ``owner_name``, ``venue_manager``, ``head_coach``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``bays_count``, ``covered_bays``, ``two_tier``, ``coaches_count``, ``ball_types``, ``services``, ``membership_tiers``, ``floodlights``, ``pro_shop``, ``club_rental``, ``cafe``, ``parking_spaces``, ``bucket_price``, ``balls_per_bucket``, ``bay_hourly_rate``, ``coaching_price_per_hour``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Driving Range Venue |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.VENUES)} {city}"
        record={"venue_id":f"drv_{secrets.token_hex(4)}","venue_code":f"DRV-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"venue_manager":self._person(),"head_coach":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Sports City Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@drivingrange.example.sa","website":f"https://www.range_{secrets.token_hex(2)}.example.sa","bays_count":random.randint(10,120),"covered_bays":random.choice([True,True,False]),"two_tier":random.choice([True,False]),"coaches_count":random.randint(2,25),"ball_types":random.sample(self.BALL_TYPES,k=random.randint(4,6)),"services":random.sample(self.SERVICES,k=random.randint(5,8)),"membership_tiers":list(self.TIERS.keys()),"floodlights":random.choice([True,True,True]),"pro_shop":random.choice([True,True,False]),"club_rental":random.choice([True,True,False]),"cafe":random.choice([True,True,False]),"parking_spaces":random.randint(20,300),"bucket_price":round(random.uniform(15,45),2),"balls_per_bucket":random.choice([40,50,60,80,100]),"bay_hourly_rate":round(random.uniform(60,220),2),"coaching_price_per_hour":round(random.uniform(120,400),2),"opening_hours":random.choice(["06:00-23:00","07:00-23:00","08:00-22:00","24 hours"]),"staff_count":random.randint(6,80),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"currency":"SAR","status":status or random.choice(["open","open","busy","event_day","training","maintenance","closed"]),"notes":random.choice(["","Covered bays","Floodlights","Pro shop","Tournaments"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Driving Range Coach")
    def generate_driving_range_coach(self,venue=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a driving range coach with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``venue_id``, ``venue_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``students_coached``, ``languages``, ``hourly_rate``, ``rating``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Driving Range Coach |
        """
        venue=venue or self.generate_driving_range_venue(); name=name or self._person()
        record={"coach_id":f"drg_{secrets.token_hex(4)}","coach_code":f"COACH-{random.randint(10000,99999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@coach.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Driver","Irons","Putting","Chipping","Course Strategy","Junior Coaching","Group Lessons","Club Fitting"]),"certifications":random.sample(["PGA Level 1","PGA Level 2","First Aid","Strength & Conditioning","Youth Coaching","Club Fitting"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"students_coached":random.randint(5,500),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"hourly_rate":float(venue.get("coaching_price_per_hour",220.0)),"rating":round(random.uniform(4.1,5.0),1),"venue":venue,"currency":"SAR","status":status or random.choice(["active","coaching","on_range","on_leave","training","inactive"]),"notes":random.choice(["","Driver expert","Bilingual","Junior academy","Club fitting"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Driving Range Player")
    def generate_driving_range_player(self,venue=None,name=None,level=None,status=None,overrides=None):
        """Generates a driving range player with level, swing stats, handicap, membership and contacts.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``venue_id``, ``venue_name``, ``name``, ``email``, ``phone``, ``level``, ``handicap``, ``dominant_hand``, ``sessions_count``, ``visits_count``, ``best_drive_m``, ``average_drive_m``, ``clubs_owned``, ``favorite_ball_type``, ``membership_tier``, ``joined_date``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Driving Range Player |
        """
        venue=venue or self.generate_driving_range_venue(); name=name or self._person(); level=level or random.choice(["Beginner","Intermediate","Advanced","Professional"]); sessions=random.randint(5,250); visits=random.randint(1,150)
        record={"player_id":f"drp_{secrets.token_hex(4)}","player_code":f"PLR-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@player.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","level":level,"handicap":round(random.uniform(0,36),1),"dominant_hand":random.choice(["Right","Left"]),"sessions_count":sessions,"visits_count":visits,"best_drive_m":random.randint(120,330),"average_drive_m":random.randint(90,260),"clubs_owned":random.randint(3,14),"favorite_ball_type":random.choice(self.BALL_TYPES),"membership_tier":random.choice(list(self.TIERS.keys())),"joined_date":(self._now().date()-timedelta(days=random.randint(20,1800))).isoformat(),"venue":venue,"currency":"SAR","status":status or random.choice(["active","active","new","regular","vip","inactive"]),"notes":random.choice(["","Regular player","Long hitter","Taking lessons","Junior player"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Driving Range Bay")
    def generate_driving_range_bay(self,venue=None,name=None,bay_type=None,distance_m=None,capacity=None,hourly_rate=None,status=None,overrides=None):
        """Generates a driving range bay with type, distance, capacity, hourly rate and status.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``bay_type`` (default ``None``): Optional bay type override; a realistic value is chosen when omitted.
        - ``distance_m`` (default ``None``): Optional distance m value; the default or a generated value is used when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``hourly_rate`` (default ``None``): Optional hourly rate value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``bay_id``, ``bay_code``, ``venue_id``, ``venue_name``, ``name``, ``bay_type``, ``distance_m``, ``capacity``, ``hourly_rate``, ``covered``, ``floodlight``, ``launch_monitor``, ``seating``, ``left_handed``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Driving Range Bay |
        """
        venue=venue or self.generate_driving_range_venue(); name=name or f"Bay {random.randint(1,max(2,int(venue.get('bays_count',10) or 10)))}"; btype=bay_type or random.choice(["Standard","Covered","Two-Tier","Premium","Junior"]); dist=float(distance_m) if distance_m is not None else round(random.uniform(150,350),1); cap=int(capacity) if capacity is not None else random.choice([1,2,4]); rate=float(hourly_rate) if hourly_rate is not None else float(venue.get("bay_hourly_rate",120.0))
        record={"bay_id":f"drb_{secrets.token_hex(4)}","bay_code":f"BAY-{random.randint(100,999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name,"bay_type":btype,"distance_m":dist,"capacity":cap,"hourly_rate":rate,"covered":btype in ("Covered","Two-Tier","Premium") or random.choice([True,False]),"floodlight":venue.get("floodlights",True),"launch_monitor":random.choice([True,False]),"seating":random.choice([True,True,False]),"left_handed":random.choice([True,False]),"venue":venue,"currency":"SAR","status":status or random.choice(["available","available","occupied","reserved","maintenance","closed"]),"notes":random.choice(["","Covered bay","Launch monitor","Premium bay","Junior friendly"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Driving Range Ball Bucket Order")
    def generate_driving_range_ball_bucket_order(self,venue=None,player=None,ball_type=None,order_date=None,buckets=None,discount_percent=None,status=None,overrides=None):
        """Generates a ball bucket order with buckets, balls, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``ball_type`` (default ``None``): Optional ball type override; a realistic value is chosen when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``buckets`` (default ``None``): Optional buckets value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``bucket_order_id``, ``order_number``, ``venue_id``, ``venue_name``, ``player_id``, ``player_name``, ``date``, ``time``, ``ball_type``, ``buckets``, ``balls_per_bucket``, ``total_balls``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``bay_number``, ``paid``, ``payment_method``, ``venue``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Driving Range Ball Bucket Order |
        """
        venue=venue or self.generate_driving_range_venue(); player=player or self.generate_driving_range_player(venue=venue); btype=ball_type or random.choice(venue.get("ball_types",self.BALL_TYPES)); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); count=int(buckets) if buckets is not None else random.randint(1,5); bpb=int(venue.get("balls_per_bucket",50) or 50); price=float(venue.get("bucket_price",25.0)); sub=round(count*price,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=3 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"bucket_order_id":f"drbo_{secrets.token_hex(4)}","order_number":f"BKT-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"time":random.choice(["07:00","09:00","11:00","15:00","17:00","19:00","21:00"]),"ball_type":btype,"buckets":count,"balls_per_bucket":bpb,"total_balls":count*bpb,"unit_price":price,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"bay_number":random.randint(1,max(2,int(venue.get("bays_count",10) or 10))),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"venue":venue,"player":player,"currency":"SAR","status":status or random.choice(["pending","active","played","played","cancelled"]),"notes":random.choice(["","Warm-up bucket","Practice session","Range balls issued","Junior practice"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Driving Range Bay Booking")
    def generate_driving_range_bay_booking(self,venue=None,bay=None,player=None,coach=None,booking_date=None,duration_minutes=None,participants=None,discount_percent=None,status=None,overrides=None):
        """Generates a bay booking with duration, participants, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``bay`` (default ``None``): Optional bay value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``venue_id``, ``venue_name``, ``bay_id``, ``bay_name``, ``player_id``, ``player_name``, ``coach_id``, ``coach_name``, ``date``, ``start_time``, ``duration_minutes``, ``participants``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``coach_included``, ``clubs_rented``, ``balls_included``, ``venue``, ``bay``, ``player``, ``coach``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Driving Range Bay Booking |
        """
        venue=venue or self.generate_driving_range_venue(); bay=bay or self.generate_driving_range_bay(venue=venue); player=player or self.generate_driving_range_player(venue=venue); coach=coach or self.generate_driving_range_coach(venue=venue); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([30,60,90,120]); count=int(participants) if participants is not None else 1; hourly=float(bay.get("hourly_rate",venue.get("bay_hourly_rate",120.0))); sub=round(hourly*dur/60.0,2); dp=float(discount_percent) if discount_percent is not None else (10 if dur>=90 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"drbb_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"bay_id":bay.get("bay_id"),"bay_name":bay.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"date":day.isoformat(),"start_time":random.choice(["07:00","09:00","11:00","15:00","17:00","19:00","21:00"]),"duration_minutes":dur,"participants":count,"hourly_rate":hourly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"coach_included":random.choice([True,True,False]),"clubs_rented":random.choice([True,True,False]),"balls_included":random.choice([True,True,False]),"venue":venue,"bay":bay,"player":player,"coach":coach,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","in_use","completed","cancelled"]),"notes":random.choice(["","Covered bay","Coach assigned","Clubs rented","Evening session"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Driving Range Membership")
    def generate_driving_range_membership(self,venue=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a driving range membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``venue_id``, ``venue_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``buckets_per_month``, ``coaching_included``, ``guest_passes``, ``bay_discount_percent``, ``priority_booking``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Driving Range Membership |
        """
        venue=venue or self.generate_driving_range_venue(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"drmm_{secrets.token_hex(4)}","membership_number":f"DRM-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"buckets_per_month":{"Starter":4,"Regular":12,"Competitive":24,"Family":16,"Elite":40}.get(tier,4),"coaching_included":tier in ("Competitive","Family","Elite"),"guest_passes":{"Starter":1,"Regular":2,"Competitive":4,"Family":4,"Elite":6}.get(tier,1),"bay_discount_percent":{"Starter":10,"Regular":15,"Competitive":25,"Family":20,"Elite":35}.get(tier,10),"priority_booking":tier in ("Competitive","Elite"),"venue":venue,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Monthly buckets","Bay discount","Priority booking","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Driving Range Lesson Package")
    def generate_driving_range_lesson_package(self,venue=None,coach=None,player=None,purchase_date=None,lessons_count=None,duration_minutes=None,discount_percent=None,status=None,overrides=None):
        """Generates a lesson package with lessons, duration, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``purchase_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``lessons_count`` (default ``None``): Optional number of lessons items; randomized when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``package_id``, ``package_code``, ``venue_id``, ``coach_id``, ``coach_name``, ``player_id``, ``player_name``, ``purchase_date``, ``expiry_date``, ``lessons_count``, ``lessons_remaining``, ``duration_minutes``, ``price_per_lesson``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``range_balls_included``, ``video_analysis``, ``venue``, ``coach``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Driving Range Lesson Package |
        """
        venue=venue or self.generate_driving_range_venue(); coach=coach or self.generate_driving_range_coach(venue=venue); player=player or self.generate_driving_range_player(venue=venue); day=date.fromisoformat(str(purchase_date)) if purchase_date else self._date_from_days(0); count=int(lessons_count) if lessons_count is not None else random.choice([3,5,8,10]); dur=int(duration_minutes) if duration_minutes is not None else random.choice([30,45,60]); per=round(float(coach.get("hourly_rate",220.0))*dur/60.0,2); sub=round(per*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=5 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"package_id":f"drlp_{secrets.token_hex(4)}","package_code":f"LES-{random.randint(1000,9999)}","venue_id":venue.get("venue_id"),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"purchase_date":day.isoformat(),"expiry_date":(day+timedelta(days=180)).isoformat(),"lessons_count":count,"lessons_remaining":count,"duration_minutes":dur,"price_per_lesson":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"range_balls_included":random.choice([True,True,False]),"video_analysis":random.choice([True,True,False]),"venue":venue,"coach":coach,"player":player,"currency":"SAR","status":status or random.choice(["active","active","pending","in_progress","completed","expired","cancelled"]),"notes":random.choice(["","Lessons booked","Video analysis included","Range balls included","Valid for 6 months"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Driving Range Tournament")
    def generate_driving_range_tournament(self,venue=None,name=None,format=None,start_date=None,days=None,players=None,entry_fee=None,status=None,overrides=None):
        """Generates a driving range tournament with dates, players, entry fees, prize pool and status.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``format`` (default ``None``): Optional screening format override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``players`` (default ``None``): Optional players value; the default or a generated value is used when omitted.
        - ``entry_fee`` (default ``None``): Optional entry fee value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``venue_id``, ``venue_name``, ``name``, ``format``, ``start_date``, ``end_date``, ``days``, ``players_count``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``bays_used``, ``staff_count``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Driving Range Tournament |
        """
        venue=venue or self.generate_driving_range_venue(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(days) if days is not None else random.choice([1,2]); count=int(players) if players is not None else random.choice([16,24,36,48,72]); entry=float(entry_fee) if entry_fee is not None else round(random.uniform(80,300),2)
        record={"tournament_id":f"drt_{secrets.token_hex(4)}","tournament_code":f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name or f"{random.choice(['Open','Club','Junior','Charity','Corporate','Night'])} Driving Range Tournament","format":format or random.choice(["Long Drive","Accuracy","Points","Knockout","Team","Scramble"]),"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur-1)).isoformat(),"days":dur,"players_count":count,"entry_fee":entry,"total_entry_fees":round(entry*count,2),"prize_pool":round(entry*count*random.uniform(0.4,0.7),2),"bays_used":random.randint(2,max(2,int(venue.get("bays_count",10) or 10))),"staff_count":random.randint(2,15),"venue":venue,"currency":"SAR","status":status or random.choice(["planned","entries_open","in_progress","completed","cancelled"]),"notes":random.choice(["","Long drive event","Junior tournament","Sponsor supported","Finals night"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Driving Range Venue Invoice")
    def generate_driving_range_venue_invoice(self,venue=None,bucket_order=None,bay_booking=None,membership=None,lesson_package=None,tournament=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled driving range invoice from bucket orders, bookings, memberships, lesson packages and tournaments.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``bucket_order`` (default ``None``): Optional bucket order value; the default or a generated value is used when omitted.
        - ``bay_booking`` (default ``None``): Optional bay booking value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``lesson_package`` (default ``None``): Optional lesson package value; the default or a generated value is used when omitted.
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``venue_id``, ``venue_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``venue``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Driving Range Venue Invoice |
        """
        venue=venue or self.generate_driving_range_venue(); items=[]
        if bucket_order: items.append({"description":f"Ball bucket order: {bucket_order.get('buckets',0)} x {bucket_order.get('ball_type','')}","quantity":1,"unit_price":float(bucket_order.get("subtotal",0.0))})
        if bay_booking: items.append({"description":f"Bay booking: {bay_booking.get('bay_name','')} ({bay_booking.get('duration_minutes',0)} min)","quantity":1,"unit_price":float(bay_booking.get("subtotal",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} driving range membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if lesson_package: items.append({"description":f"Lesson package: {lesson_package.get('lessons_count',0)} lessons","quantity":1,"unit_price":float(lesson_package.get("subtotal",0.0))})
        if tournament: items.append({"description":f"Tournament: {tournament.get('name','')}","quantity":1,"unit_price":float(tournament.get("entry_fee",0.0))})
        if not items: items.append({"description":"Driving range session","quantity":1,"unit_price":float(venue.get("bucket_price",25.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"dri_{secrets.token_hex(4)}","invoice_number":f"INV-DRV-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"venue":venue,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Bucket order included","Lesson package included","Membership included"])}
        return self._merge_overrides(record,overrides)
