import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class BumperCarsDataGenerator:
    """Robot Framework library for bumper-car test data: venues, arenas, attendants, drivers, ticket orders, bookings, memberships, safety inspections, party events and invoices.

    Generators are dynamic, derive ticket, booking, membership and party totals from participants and discounts, inspection grades, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${venue}= | Generate Bumper Cars Venue | city=Riyadh |
    | ${booking}= | Generate Bumper Cars Booking | participants=4 |
    | ${party}= | Generate Bumper Cars Party Event | guests=20 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    TICKET_TYPES=["Standard","Child","Family","Group","VIP","Student","Couple","Event"]
    TICKET_PRICES={"Standard":60.0,"Child":40.0,"Family":180.0,"Group":50.0,"VIP":140.0,"Student":45.0,"Couple":110.0,"Event":55.0}
    MODES=["Classic","Battle","Glow","Team","Kids","Reverse","Obstacle","Tournament"]
    TIERS={"Rider":250.0,"Regular":650.0,"Competitive":1500.0,"Family":1300.0,"VIP":2400.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    VENUES=["Bumper City","Al Noor Bumper Cars","Crash Arena","Gulf Bumper Cars","Crescent Fun Park","Falcon Bumper Cars","Oasis Fun Center","Prime Bumper Cars"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(BumperCarsDataGenerator.NAMES)} {random.choice(BumperCarsDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Bumper Car Ticket Types")
    def get_bumper_car_ticket_types(self):
        """Returns supported bumper car ticket types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bumper Car Ticket Types |
        """
        return list(self.TICKET_TYPES)
    @keyword("Get Bumper Car Modes")
    def get_bumper_car_modes(self):
        """Returns supported bumper car arena modes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bumper Car Modes |
        """
        return list(self.MODES)
    @keyword("Generate Bumper Cars Venue")
    def generate_bumper_cars_venue(self,name=None,city=None,status=None,overrides=None):
        """Generates a bumper car venue with arenas, modes, ticket types, party rooms and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``venue_id``, ``venue_code``, ``name``, ``owner_name``, ``venue_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``arenas_count``, ``total_cars``, ``arena_capacity``, ``modes``, ``ticket_types``, ``membership_tiers``, ``party_rooms_count``, ``indoor``, ``glow_mode``, ``kids_cars``, ``safety_belts``, ``safety_barriers``, ``cafe``, ``parking_spaces``, ``ticket_price``, ``ride_minutes``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bumper Cars Venue |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.VENUES)} {city}"
        record={"venue_id":f"bcv_{secrets.token_hex(4)}","venue_code":f"BC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"venue_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"play_{secrets.token_hex(3)}@bumpercars.example.sa","website":f"https://www.bumper_{secrets.token_hex(2)}.example.sa","arenas_count":random.randint(1,4),"total_cars":random.randint(6,60),"arena_capacity":random.randint(6,40),"modes":random.sample(self.MODES,k=random.randint(4,7)),"ticket_types":list(self.TICKET_PRICES.keys()),"membership_tiers":list(self.TIERS.keys()),"party_rooms_count":random.randint(0,4),"indoor":random.choice([True,True,True]),"glow_mode":random.choice([True,True,False]),"kids_cars":random.choice([True,True,False]),"safety_belts":True,"safety_barriers":True,"cafe":random.choice([True,True,False]),"parking_spaces":random.randint(10,150),"ticket_price":round(random.uniform(40,80),2),"ride_minutes":random.choice([3,4,5,6]),"opening_hours":random.choice(["12:00-00:00","14:00-01:00","15:00-23:00","Weekends 11:00-01:00"]),"staff_count":random.randint(6,70),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1400),"currency":"SAR","status":status or random.choice(["open","open","busy","party_event","maintenance","closed"]),"notes":random.choice(["","Glow mode","Kids cars","Party rooms","Family friendly"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bumper Cars Arena")
    def generate_bumper_cars_arena(self,venue=None,name=None,mode=None,capacity=None,ride_minutes=None,price_per_ride=None,status=None,overrides=None):
        """Generates a bumper car arena with mode, capacity, ride duration, price and status.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``mode`` (default ``None``): Optional mode value; the default or a generated value is used when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``ride_minutes`` (default ``None``): Optional duration/value for ride minutes; generated when omitted.
        - ``price_per_ride`` (default ``None``): Optional price per ride value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``arena_id``, ``arena_code``, ``venue_id``, ``venue_name``, ``name``, ``mode``, ``capacity``, ``cars_count``, ``ride_minutes``, ``price_per_ride``, ``price_per_minute``, ``glow_lights``, ``obstacles``, ``kids_only``, ``safety_features``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bumper Cars Arena |
        """
        venue=venue or self.generate_bumper_cars_venue(); name=name or f"Arena {random.randint(1,max(2,int(venue.get('arenas_count',1) or 1)))}"; mode=mode or random.choice(venue.get("modes",self.MODES)); cap=int(capacity) if capacity is not None else random.randint(6,max(6,int(venue.get("arena_capacity",20) or 20))); dur=int(ride_minutes) if ride_minutes is not None else int(venue.get("ride_minutes",5) or 5); price=float(price_per_ride) if price_per_ride is not None else round(float(venue.get("ticket_price",60.0))*random.uniform(0.9,1.4),2)
        record={"arena_id":f"bca_{secrets.token_hex(4)}","arena_code":f"ARENA-{random.randint(100,999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name,"mode":mode,"capacity":cap,"cars_count":cap,"ride_minutes":dur,"price_per_ride":price,"price_per_minute":round(price/dur,2) if dur else 0.0,"glow_lights":mode=="Glow" or random.choice([True,False]),"obstacles":random.choice([True,True,False]),"kids_only":mode=="Kids","safety_features":random.sample(["Seat belts","Safety barriers","Emergency stop","Non-marking tires","Padding","First aid kit"],k=random.randint(3,5)),"venue":venue,"currency":"SAR","status":status or random.choice(["available","available","occupied","reserved","maintenance","closed"]),"notes":random.choice(["","Glow arena","Kids arena","Obstacle mode","Tournament arena"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bumper Cars Attendant")
    def generate_bumper_cars_attendant(self,venue=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a bumper car attendant with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``attendant_id``, ``attendant_code``, ``venue_id``, ``venue_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``shift``, ``hourly_rate``, ``rating``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bumper Cars Attendant |
        """
        venue=venue or self.generate_bumper_cars_venue(); name=name or self._person()
        record={"attendant_id":f"bcat_{secrets.token_hex(4)}","attendant_code":f"ATT-{random.randint(10000,99999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@attendant.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Ride Operations","Safety Briefing","Kids Arena","Glow Mode","Group Events","Party Host","Maintenance","First Aid"]),"certifications":random.sample(["Ride Operator","First Aid","Safety Officer","Fire Safety","Customer Service","Emergency Response"],k=random.randint(1,4)),"experience_years":random.randint(1,20),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Late Night","Rotating"]),"hourly_rate":round(random.uniform(70,200),2),"rating":round(random.uniform(4.1,5.0),1),"venue":venue,"currency":"SAR","status":status or random.choice(["active","active","on_shift","on_leave","training","inactive"]),"notes":random.choice(["","Safety trained","Bilingual","Party host","Glow mode"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bumper Cars Driver")
    def generate_bumper_cars_driver(self,venue=None,name=None,level=None,status=None,overrides=None):
        """Generates a bumper car driver with level, age, height, rides count and contacts.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``driver_id``, ``driver_code``, ``venue_id``, ``venue_name``, ``name``, ``email``, ``phone``, ``level``, ``age``, ``height_cm``, ``rides_count``, ``favorite_mode``, ``favorite_arena``, ``membership_tier``, ``waiver_signed``, ``visited_count``, ``loyalty_points``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bumper Cars Driver |
        """
        venue=venue or self.generate_bumper_cars_venue(); name=name or self._person(); level=level or random.choice(["Beginner","Intermediate","Advanced","Expert"])
        record={"driver_id":f"bcd_{secrets.token_hex(4)}","driver_code":f"DRV-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@driver.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","level":level,"age":random.randint(6,65),"height_cm":random.randint(90,200),"rides_count":random.randint(1,100),"favorite_mode":random.choice(self.MODES),"favorite_arena":random.choice(venue.get("modes",self.MODES)),"membership_tier":random.choice(list(self.TIERS.keys())),"waiver_signed":random.choice([True,True,True]),"visited_count":random.randint(1,80),"loyalty_points":random.randint(0,1200),"venue":venue,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Glow fan","Family regular","Party guest","Junior driver"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bumper Cars Ticket Order")
    def generate_bumper_cars_ticket_order(self,venue=None,driver=None,ticket_type=None,visit_date=None,visitors=None,discount_percent=None,status=None,overrides=None):
        """Generates a bumper car ticket order with type, visitors, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``visitors`` (default ``None``): Optional visitors value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_order_id``, ``order_number``, ``venue_id``, ``venue_name``, ``driver_id``, ``driver_name``, ``date``, ``visit_time``, ``ticket_type``, ``visitors``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``safety_briefing``, ``locker_addon``, ``drink_addon``, ``payment_method``, ``paid``, ``venue``, ``driver``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bumper Cars Ticket Order |
        """
        venue=venue or self.generate_bumper_cars_venue(); driver=driver or self.generate_bumper_cars_driver(venue=venue); ttype=ticket_type if ticket_type in self.TICKET_PRICES else random.choice(list(self.TICKET_PRICES.keys())); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); count=int(visitors) if visitors is not None else (4 if ttype=="Family" else random.randint(1,12)); unit=float(self.TICKET_PRICES[ttype]); sub=round(unit if ttype=="Family" else unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if ttype in ("Group","Event") or count>=8 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"ticket_order_id":f"bct_{secrets.token_hex(4)}","order_number":f"TKT-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"driver_id":driver.get("driver_id"),"driver_name":driver.get("name"),"date":day.isoformat(),"visit_time":random.choice(["14:00","16:00","18:00","19:00","20:00","21:00","22:00"]),"ticket_type":ttype,"visitors":1 if ttype=="Family" else count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"safety_briefing":True,"locker_addon":random.choice([True,False]),"drink_addon":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Online","Cash"]),"paid":random.choice([True,True,False]),"venue":venue,"driver":driver,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Family visit","Group booking","Party group","Online ticket"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bumper Cars Booking")
    def generate_bumper_cars_booking(self,venue=None,arena=None,driver=None,booking_date=None,participants=None,discount_percent=None,status=None,overrides=None):
        """Generates a bumper car booking with participants, ride price, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``arena`` (default ``None``): Optional arena value; the default or a generated value is used when omitted.
        - ``driver`` (default ``None``): Optional driver value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``venue_id``, ``venue_name``, ``arena_id``, ``arena_name``, ``driver_id``, ``driver_name``, ``date``, ``start_time``, ``participants``, ``unit_price``, ``ride_minutes``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``safety_briefing``, ``private_arena``, ``venue``, ``arena``, ``driver``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bumper Cars Booking |
        """
        venue=venue or self.generate_bumper_cars_venue(); arena=arena or self.generate_bumper_cars_arena(venue=venue); driver=driver or self.generate_bumper_cars_driver(venue=venue); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); count=int(participants) if participants is not None else random.randint(1,int(arena.get("capacity",10) or 10)); unit=float(arena.get("price_per_ride",venue.get("ticket_price",60.0))); sub=round(unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"bcb_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"arena_id":arena.get("arena_id"),"arena_name":arena.get("name"),"driver_id":driver.get("driver_id"),"driver_name":driver.get("name"),"date":day.isoformat(),"start_time":random.choice(["14:00","16:00","18:00","19:00","20:00","21:00","22:00"]),"participants":count,"unit_price":unit,"ride_minutes":arena.get("ride_minutes"),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"safety_briefing":True,"private_arena":random.choice([True,False]),"venue":venue,"arena":arena,"driver":driver,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","in_progress","completed","cancelled"]),"notes":random.choice(["","Private ride","Arena reserved","Group booking","Safety briefing done"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bumper Cars Membership")
    def generate_bumper_cars_membership(self,venue=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a bumper car membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``venue_id``, ``venue_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``rides_per_month``, ``guest_passes``, ``ticket_discount_percent``, ``priority_booking``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bumper Cars Membership |
        """
        venue=venue or self.generate_bumper_cars_venue(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"bcmm_{secrets.token_hex(4)}","membership_number":f"BCM-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"rides_per_month":{"Rider":4,"Regular":10,"Competitive":20,"Family":16,"VIP":30}.get(tier,4),"guest_passes":{"Rider":1,"Regular":2,"Competitive":4,"Family":4,"VIP":6}.get(tier,1),"ticket_discount_percent":{"Rider":10,"Regular":15,"Competitive":25,"Family":20,"VIP":35}.get(tier,10),"priority_booking":tier in ("Competitive","VIP"),"venue":venue,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Free rides","Ticket discount","Guest passes","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bumper Cars Safety Inspection")
    def generate_bumper_cars_safety_inspection(self,venue=None,arena=None,inspector=None,inspection_date=None,issues=None,status=None,overrides=None):
        """Generates a safety inspection with issues, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``arena`` (default ``None``): Optional arena value; the default or a generated value is used when omitted.
        - ``inspector`` (default ``None``): Optional inspector value; the default or a generated value is used when omitted.
        - ``inspection_date`` (default ``None``): Optional inspection date override (ISO date).
        - ``issues`` (default ``None``): Optional issues value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``inspection_code``, ``venue_id``, ``arena_id``, ``arena_name``, ``inspector_name``, ``date``, ``inspection_type``, ``cars_checked``, ``issues_found``, ``findings``, ``score``, ``grade``, ``passed``, ``corrective_action``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``next_inspection_days``, ``venue``, ``arena``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bumper Cars Safety Inspection |
        """
        venue=venue or self.generate_bumper_cars_venue(); arena=arena or self.generate_bumper_cars_arena(venue=venue); inspector=inspector or self._person(); day=date.fromisoformat(str(inspection_date)) if inspection_date else self._date_from_days(0); count=int(issues) if issues is not None else random.randint(0,6); score=max(0,100-count*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(200,700),2); vat=round(fee*0.15,2)
        record={"inspection_id":f"bcsi_{secrets.token_hex(4)}","inspection_code":f"SAFE-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","venue_id":venue.get("venue_id"),"arena_id":arena.get("arena_id"),"arena_name":arena.get("name"),"inspector_name":inspector,"date":day.isoformat(),"inspection_type":random.choice(["Daily Safety","Cars Check","Seat Belts","Barriers","Floor Check","Electrical Check","Emergency Stop","Monthly Audit"]),"cars_checked":random.randint(4,max(4,int(venue.get("total_cars",10) or 10))),"issues_found":count,"findings":random.sample(["Worn tire","Loose seat belt","Damaged bumper","Floor debris","Weak battery","Emergency stop fault","Barrier damage"],k=min(count,7)),"score":score,"grade":grade,"passed":score>=80,"corrective_action":"None" if score>=80 else random.choice(["Replace tire","Fix seat belt","Replace bumper","Clear floor","Replace battery","Service stop button"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"next_inspection_days":random.choice([1,7,30]),"venue":venue,"arena":arena,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","failed"]),"notes":random.choice(["","Inspection passed","Cars checked","Barriers inspected","Repairs required"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bumper Cars Party Event")
    def generate_bumper_cars_party_event(self,venue=None,customer_name=None,event_date=None,guests=None,per_guest=None,discount_percent=None,status=None,overrides=None):
        """Generates a bumper car party event with guests, per-guest price, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``event_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``per_guest`` (default ``None``): Optional per guest value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``event_id``, ``event_code``, ``venue_id``, ``venue_name``, ``customer_name``, ``date``, ``start_time``, ``guests``, ``per_guest_price``, ``party_room``, ``cake_included``, ``food_platter``, ``decorations``, ``private_arena``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``deposit``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bumper Cars Party Event |
        """
        venue=venue or self.generate_bumper_cars_venue(); customer_name=customer_name or random.choice(["Al Noor School","Saudi International School","Crescent Academy","Falcon Company","Oasis Group","Green Valley School"])+" "+self._person(); day=date.fromisoformat(str(event_date)) if event_date else self._date_from_days(0); count=int(guests) if guests is not None else random.randint(8,80); pp=float(per_guest) if per_guest is not None else round(float(venue.get("ticket_price",60.0))*random.uniform(1.1,1.7),2); sub=round(count*pp,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=15 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"event_id":f"bcev_{secrets.token_hex(4)}","event_code":f"PTY-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"customer_name":customer_name,"date":day.isoformat(),"start_time":random.choice(["14:00","16:00","18:00","19:00","20:00"]),"guests":count,"per_guest_price":pp,"party_room":random.choice([True,True,False]),"cake_included":random.choice([True,False]),"food_platter":random.choice([True,True,False]),"decorations":random.choice([True,True,False]),"private_arena":random.choice([True,True,False]),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"deposit":round((sub-disc+vat)*0.3,2),"venue":venue,"currency":"SAR","status":status or random.choice(["enquiry","confirmed","confirmed","in_progress","completed","completed","cancelled"]),"notes":random.choice(["","Birthday party","School group","Party room reserved","Deposit received"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bumper Cars Venue Invoice")
    def generate_bumper_cars_venue_invoice(self,venue=None,ticket_order=None,booking=None,membership=None,safety_inspection=None,party_event=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled bumper car invoice from ticket orders, bookings, memberships, inspections and party events.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``ticket_order`` (default ``None``): Optional ticket order value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``safety_inspection`` (default ``None``): Optional safety inspection value; the default or a generated value is used when omitted.
        - ``party_event`` (default ``None``): Optional party event value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``venue_id``, ``venue_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``venue``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bumper Cars Venue Invoice |
        """
        venue=venue or self.generate_bumper_cars_venue(); items=[]
        if ticket_order: items.append({"description":f"Tickets: {ticket_order.get('ticket_type','')}","quantity":1,"unit_price":float(ticket_order.get("subtotal",0.0))})
        if booking: items.append({"description":f"Arena booking: {booking.get('arena_name','')}","quantity":1,"unit_price":float(booking.get("subtotal",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} bumper cars membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if safety_inspection: items.append({"description":f"Safety inspection: {safety_inspection.get('inspection_type','')}","quantity":1,"unit_price":float(safety_inspection.get("fee",0.0))})
        if party_event: items.append({"description":f"Party event ({party_event.get('guests',0)} guests)","quantity":1,"unit_price":float(party_event.get("subtotal",0.0))})
        if not items: items.append({"description":"Bumper car ride","quantity":1,"unit_price":float(self.TICKET_PRICES["Standard"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"bci_{secrets.token_hex(4)}","invoice_number":f"INV-BC-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"venue":venue,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Booking included","Membership included","Party event included"])}
        return self._merge_overrides(record,overrides)
