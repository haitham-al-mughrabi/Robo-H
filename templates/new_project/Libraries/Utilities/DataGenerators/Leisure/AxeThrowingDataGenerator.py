import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class AxeThrowingDataGenerator:
    """Robot Framework library for axe-throwing test data: venues, coaches, players, lanes, ticket orders, bookings, memberships, leagues, league entries and invoices.

    Generators are dynamic, derive ticket and booking totals from participants and discounts, membership fees, league prize pools, entry fees, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${venue}= | Generate Axe Throwing Venue | city=Riyadh |
    | ${booking}= | Generate Axe Throwing Booking | duration_minutes=90 |
    | ${league}= | Generate Axe Throwing League | teams=5 | entry_fee=400 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    AXE_TYPES=["Hatchet","Tomahawk","Competition Axe","Small Axe","Double Bit","Throwing Knife","Big Axe","Splitting Axe"]
    FORMATS=["Open Throw","League Match","Tournament","Team Battle","Target Game","Trick Shot","Beginner Session","Private Event"]
    TICKET_TYPES=["Standard","Group","Student","VIP","Couple","League","Private","Event"]
    TICKET_PRICES={"Standard":90.0,"Group":75.0,"Student":60.0,"VIP":180.0,"Couple":160.0,"League":120.0,"Private":450.0,"Event":85.0}
    TIERS={"Thrower":350.0,"League":900.0,"Competitive":1800.0,"Student":600.0,"VIP":3200.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    VENUES=["Bullseye Axe Club","Al Noor Axe Throwing","Blade House","Gulf Axe Arena","Crescent Throw","Falcon Axe","Oasis Axe Club","Prime Throw"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(AxeThrowingDataGenerator.NAMES)} {random.choice(AxeThrowingDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Axe Throwing Axe Types")
    def get_axe_throwing_axe_types(self):
        """Returns supported axe and throwing tool types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Axe Throwing Axe Types |
        """
        return list(self.AXE_TYPES)
    @keyword("Get Axe Throwing Formats")
    def get_axe_throwing_formats(self):
        """Returns supported axe throwing game formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Axe Throwing Formats |
        """
        return list(self.FORMATS)
    @keyword("Generate Axe Throwing Venue")
    def generate_axe_throwing_venue(self,name=None,city=None,status=None,overrides=None):
        """Generates an axe throwing venue with lanes, coaches, axes, amenities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``venue_id``, ``venue_code``, ``name``, ``owner_name``, ``venue_manager``, ``head_coach``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``lanes_count``, ``targets_count``, ``coaches_count``, ``players_capacity``, ``axe_types``, ``formats``, ``ticket_types``, ``membership_tiers``, ``coaches_included``, ``safety_briefing``, ``closed_toe_axes``, ``league_nights``, ``private_events``, ``lounge``, ``lockers``, ``parking_spaces``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Axe Throwing Venue |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.VENUES)} {city}"
        record={"venue_id":f"atv_{secrets.token_hex(4)}","venue_code":f"AXE-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"venue_manager":self._person(),"head_coach":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"play_{secrets.token_hex(3)}@axethrowing.example.sa","website":f"https://www.axe_{secrets.token_hex(2)}.example.sa","lanes_count":random.randint(2,16),"targets_count":random.randint(2,32),"coaches_count":random.randint(2,20),"players_capacity":random.randint(20,200),"axe_types":random.sample(self.AXE_TYPES,k=random.randint(4,7)),"formats":random.sample(self.FORMATS,k=random.randint(4,7)),"ticket_types":list(self.TICKET_PRICES.keys()),"membership_tiers":list(self.TIERS.keys()),"coaches_included":random.choice([True,True,False]),"safety_briefing":True,"closed_toe_axes":True,"league_nights":random.choice(["Monday","Tuesday","Wednesday","Thursday","Weekend"]),"private_events":random.choice([True,True,False]),"lounge":random.choice([True,True,False]),"lockers":random.choice([True,False]),"parking_spaces":random.randint(10,150),"opening_hours":random.choice(["14:00-23:00","12:00-00:00","15:00-23:30","Weekends 11:00-23:00"]),"staff_count":random.randint(6,70),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"currency":"SAR","status":status or random.choice(["open","open","busy","league_night","private_event","maintenance","closed"]),"notes":random.choice(["","League nights","Private events","Coach included","Closed-toe axes"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Axe Throwing Coach")
    def generate_axe_throwing_coach(self,venue=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an axe throwing coach with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``venue_id``, ``venue_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``players_coached``, ``languages``, ``hourly_rate``, ``rating``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Axe Throwing Coach |
        """
        venue=venue or self.generate_axe_throwing_venue(); name=name or self._person()
        record={"coach_id":f"atg_{secrets.token_hex(4)}","coach_code":f"COACH-{random.randint(10000,99999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@coach.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Beginner Coaching","Competition Throwing","Trick Shots","League Coaching","Team Building","Target Games","Safety Briefing","Youth Sessions"]),"certifications":random.sample(["Axe Coach Level 1","Axe Coach Level 2","First Aid","Safety Officer","Event Host","League Official"],k=random.randint(1,4)),"experience_years":random.randint(1,20),"players_coached":random.randint(20,1500),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(90,260),2),"rating":round(random.uniform(4.1,5.0),1),"venue":venue,"currency":"SAR","status":status or random.choice(["active","coaching","on_lanes","on_leave","training","inactive"]),"notes":random.choice(["","Trick shot expert","Safety focused","Bilingual","League coach"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Axe Throwing Player")
    def generate_axe_throwing_player(self,venue=None,name=None,throwing_level=None,status=None,overrides=None):
        """Generates an axe throwing player with level, accuracy, bullseyes, league wins and contacts.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``throwing_level`` (default ``None``): Optional throwing level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``venue_id``, ``venue_name``, ``name``, ``email``, ``phone``, ``throwing_level``, ``age``, ``dominant_hand``, ``throws_count``, ``bullseyes_count``, ``bullseye_percent``, ``best_score``, ``league_wins``, ``favorite_axe``, ``favorite_format``, ``membership_active``, ``waiver_signed``, ``visited_count``, ``loyalty_points``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Axe Throwing Player |
        """
        venue=venue or self.generate_axe_throwing_venue(); name=name or self._person(); level=throwing_level or random.choice(["Beginner","Intermediate","Advanced","Expert"]); throws=random.randint(20,1000); bullseyes=random.randint(0,throws)
        record={"player_id":f"atp_{secrets.token_hex(4)}","player_code":f"PLR-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@player.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","throwing_level":level,"age":random.randint(18,65),"dominant_hand":random.choice(["Right","Left"]),"throws_count":throws,"bullseyes_count":bullseyes,"bullseye_percent":round(bullseyes/throws*100.0,1) if throws else 0.0,"best_score":random.randint(20,100),"league_wins":random.randint(0,60),"favorite_axe":random.choice(self.AXE_TYPES),"favorite_format":random.choice(self.FORMATS),"membership_active":random.choice([True,False]),"waiver_signed":random.choice([True,True,True]),"visited_count":random.randint(1,80),"loyalty_points":random.randint(0,1800),"venue":venue,"currency":"SAR","status":status or random.choice(["active","active","new","league_player","vip","inactive"]),"notes":random.choice(["","League player","Bullseye machine","Beginner friendly","Private group"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Axe Throwing Lane")
    def generate_axe_throwing_lane(self,venue=None,name=None,distance_m=None,capacity=None,hourly_rate=None,status=None,overrides=None):
        """Generates an axe throwing lane with distance, capacity, hourly rate and status.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``distance_m`` (default ``None``): Optional distance m value; the default or a generated value is used when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``hourly_rate`` (default ``None``): Optional hourly rate value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``lane_id``, ``lane_code``, ``venue_id``, ``venue_name``, ``name``, ``distance_m``, ``target_count``, ``capacity``, ``hourly_rate``, ``axe_types``, ``digital_target``, ``covered``, ``spectator_seating``, ``accessible``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Axe Throwing Lane |
        """
        venue=venue or self.generate_axe_throwing_venue(); name=name or f"Lane {random.randint(1,max(2,int(venue.get('lanes_count',4) or 4)))}"; dist=float(distance_m) if distance_m is not None else round(random.uniform(3.5,7.0),1); cap=int(capacity) if capacity is not None else random.choice([4,6,8,10]); rate=float(hourly_rate) if hourly_rate is not None else round(random.uniform(140,320),2)
        record={"lane_id":f"atl_{secrets.token_hex(4)}","lane_code":f"LANE-{random.randint(100,999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name,"distance_m":dist,"target_count":random.choice([1,1,2,2,3]),"capacity":cap,"hourly_rate":rate,"axe_types":random.sample(venue.get("axe_types",self.AXE_TYPES),k=min(2,len(venue.get("axe_types",self.AXE_TYPES)))),"digital_target":random.choice([True,True,False]),"covered":random.choice([True,True,False]),"spectator_seating":random.choice([True,True,False]),"accessible":random.choice([True,True,False]),"venue":venue,"currency":"SAR","status":status or random.choice(["available","available","occupied","reserved","maintenance","closed"]),"notes":random.choice(["","Digital target","Covered lane","Spectator seating","Tournament lane"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Axe Throwing Ticket Order")
    def generate_axe_throwing_ticket_order(self,venue=None,player=None,ticket_type=None,visit_date=None,visitors=None,discount_percent=None,status=None,overrides=None):
        """Generates an axe throwing ticket order with type, visitors, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``visitors`` (default ``None``): Optional visitors value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_order_id``, ``order_number``, ``venue_id``, ``venue_name``, ``player_id``, ``player_name``, ``date``, ``visit_time``, ``ticket_type``, ``visitors``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``coach_included``, ``safety_briefing``, ``locker_addon``, ``non_alcoholic_drink``, ``payment_method``, ``paid``, ``venue``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Axe Throwing Ticket Order |
        """
        venue=venue or self.generate_axe_throwing_venue(); player=player or self.generate_axe_throwing_player(venue=venue); ttype=ticket_type if ticket_type in self.TICKET_PRICES else random.choice(list(self.TICKET_PRICES.keys())); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); count=int(visitors) if visitors is not None else (2 if ttype=="Couple" else random.randint(1,15)); unit=float(self.TICKET_PRICES[ttype]); sub=round(unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if ttype in ("Group","League") or count>=8 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"ticket_order_id":f"att_{secrets.token_hex(4)}","order_number":f"TKT-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"visit_time":random.choice(["14:00","15:00","16:00","17:00","18:00","19:00","20:00","21:00"]),"ticket_type":ttype,"visitors":count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"coach_included":ttype in ("VIP","Private","Event") or random.choice([True,False]),"safety_briefing":True,"locker_addon":random.choice([True,False]),"non_alcoholic_drink":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Online","Cash"]),"paid":random.choice([True,True,False]),"venue":venue,"player":player,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Coach included","Group booking","Private lane","Walk-in"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Axe Throwing Booking")
    def generate_axe_throwing_booking(self,venue=None,lane=None,player=None,coach=None,booking_date=None,duration_minutes=None,participants=None,discount_percent=None,status=None,overrides=None):
        """Generates an axe throwing booking with duration, participants, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``lane`` (default ``None``): Optional lane value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``venue_id``, ``venue_name``, ``lane_id``, ``lane_name``, ``player_id``, ``player_name``, ``coach_id``, ``coach_name``, ``date``, ``start_time``, ``duration_minutes``, ``participants``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``coach_included``, ``safety_briefing``, ``axe_types``, ``private_lane``, ``venue``, ``lane``, ``player``, ``coach``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Axe Throwing Booking |
        """
        venue=venue or self.generate_axe_throwing_venue(); lane=lane or self.generate_axe_throwing_lane(venue=venue); player=player or self.generate_axe_throwing_player(venue=venue); coach=coach or self.generate_axe_throwing_coach(venue=venue); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,90,120]); count=int(participants) if participants is not None else random.randint(2,int(lane.get("capacity",6) or 6)); hourly=float(lane.get("hourly_rate",200.0)); sub=round(hourly*dur/60.0,2); dp=float(discount_percent) if discount_percent is not None else (10 if dur>=90 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"atb_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"lane_id":lane.get("lane_id"),"lane_name":lane.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"date":day.isoformat(),"start_time":random.choice(["14:00","15:00","16:00","17:00","18:00","19:00","20:00","21:00"]),"duration_minutes":dur,"participants":count,"hourly_rate":hourly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"coach_included":random.choice([True,True,False]),"safety_briefing":True,"axe_types":random.sample(venue.get("axe_types",self.AXE_TYPES),k=min(2,len(venue.get("axe_types",self.AXE_TYPES)))),"private_lane":random.choice([True,False]),"venue":venue,"lane":lane,"player":player,"coach":coach,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","in_progress","completed","cancelled"]),"notes":random.choice(["","Lane reserved","Coach assigned","Private session","Group event"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Axe Throwing Membership")
    def generate_axe_throwing_membership(self,venue=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates an axe throwing membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``venue_id``, ``venue_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``throws_per_month``, ``coach_included``, ``guest_passes``, ``lane_discount_percent``, ``league_access``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Axe Throwing Membership |
        """
        venue=venue or self.generate_axe_throwing_venue(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"atmm_{secrets.token_hex(4)}","membership_number":f"AXM-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"throws_per_month":{"Thrower":4,"League":8,"Competitive":20,"Student":10,"VIP":30}.get(tier,4),"coach_included":tier in ("Competitive","VIP"),"guest_passes":{"Thrower":1,"League":2,"Competitive":4,"Student":1,"VIP":6}.get(tier,1),"lane_discount_percent":{"Thrower":15,"League":20,"Competitive":25,"Student":20,"VIP":35}.get(tier,15),"league_access":tier in ("League","Competitive","VIP"),"venue":venue,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Lane discount","Coach included","Guest passes","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Axe Throwing League")
    def generate_axe_throwing_league(self,venue=None,name=None,start_date=None,weeks=None,teams=None,entry_fee=None,status=None,overrides=None):
        """Generates an axe throwing league with dates, teams, entry fees, prize pool and status.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``teams`` (default ``None``): Optional teams value; the default or a generated value is used when omitted.
        - ``entry_fee`` (default ``None``): Optional entry fee value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``league_id``, ``league_code``, ``venue_id``, ``venue_name``, ``name``, ``start_date``, ``end_date``, ``weeks``, ``teams_count``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``night``, ``matches_per_week``, ``referees_count``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Axe Throwing League |
        """
        venue=venue or self.generate_axe_throwing_venue(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(weeks) if weeks is not None else random.choice([4,6,8,10]); count=int(teams) if teams is not None else random.choice([4,6,8,10,12]); fee=float(entry_fee) if entry_fee is not None else round(random.uniform(250,600),2)
        record={"league_id":f"atl2_{secrets.token_hex(4)}","league_code":f"LEAGUE-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name or f"{random.choice(['Season','Winter','Summer','Ramadan','Open','Corporate'])} Axe League","start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*7)).isoformat(),"weeks":dur,"teams_count":count,"entry_fee":fee,"total_entry_fees":round(fee*count,2),"prize_pool":round(fee*count*random.uniform(0.4,0.7),2),"night":random.choice(["Monday","Tuesday","Wednesday","Thursday","Weekend"]),"matches_per_week":random.choice([2,3,4]),"referees_count":random.randint(1,8),"venue":venue,"currency":"SAR","status":status or random.choice(["planned","registration_open","in_progress","completed","cancelled"]),"notes":random.choice(["","Season league","Prize pool","Corporate teams","Finals night"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Axe Throwing League Entry")
    def generate_axe_throwing_league_entry(self,venue=None,league=None,player=None,team_name=None,entry_date=None,status=None,overrides=None):
        """Generates a league entry with team, seed, fee, payment state and status.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``league`` (default ``None``): Optional league value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``team_name`` (default ``None``): Optional team name override; a realistic value is chosen when omitted.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``venue_id``, ``league_id``, ``league_name``, ``player_id``, ``player_name``, ``team_name``, ``date``, ``seed``, ``entry_fee``, ``paid``, ``payment_method``, ``team_roster_submitted``, ``venue``, ``league``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Axe Throwing League Entry |
        """
        venue=venue or self.generate_axe_throwing_venue(); league=league or self.generate_axe_throwing_league(venue=venue); player=player or self.generate_axe_throwing_player(venue=venue); team=team_name or f"{random.choice(['Timber','Blades','Axions','Bullseye','Hatchet','Vikings','Crescent','Falcons'])} {random.randint(1,99)}"; day=date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record={"entry_id":f"ate_{secrets.token_hex(4)}","entry_code":f"ENT-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"league_id":league.get("league_id"),"league_name":league.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"team_name":team,"date":day.isoformat(),"seed":random.randint(1,max(2,int(league.get("teams_count",8) or 8))),"entry_fee":float(league.get("entry_fee",400.0)),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Bank Transfer","Cash","Online"]),"team_roster_submitted":random.choice([True,True,False]),"venue":venue,"league":league,"player":player,"currency":"SAR","status":status or random.choice(["registered","confirmed","confirmed","withdrawn","no_show"]),"notes":random.choice(["","Paid entry","Team registered","Roster submitted","Needs lane slot"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Axe Throwing Venue Invoice")
    def generate_axe_throwing_venue_invoice(self,venue=None,ticket_order=None,booking=None,membership=None,league_entry=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled axe throwing invoice from ticket orders, bookings, memberships and league entries.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``ticket_order`` (default ``None``): Optional ticket order value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``league_entry`` (default ``None``): Optional league entry value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``venue_id``, ``venue_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``venue``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Axe Throwing Venue Invoice |
        """
        venue=venue or self.generate_axe_throwing_venue(); items=[]
        if ticket_order: items.append({"description":f"Tickets: {ticket_order.get('ticket_type','')}","quantity":1,"unit_price":float(ticket_order.get("subtotal",0.0))})
        if booking: items.append({"description":f"Lane booking ({booking.get('duration_minutes',0)} min)","quantity":1,"unit_price":float(booking.get("subtotal",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} axe membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if league_entry: items.append({"description":f"League entry: {league_entry.get('league_name','')}","quantity":1,"unit_price":float(league_entry.get("entry_fee",0.0))})
        if not items: items.append({"description":"Axe throwing session","quantity":1,"unit_price":float(self.TICKET_PRICES["Standard"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"ati_{secrets.token_hex(4)}","invoice_number":f"INV-AXE-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"venue":venue,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Tickets included","Booking included","League entry included"])}
        return self._merge_overrides(record,overrides)
