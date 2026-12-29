import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class FarmParkDataGenerator:
    """Robot Framework library for farm-park test data: parks, guides, visitors, ticket orders, activity bookings, memberships, pony rides, workshops, food orders and invoices.

    Generators are dynamic, derive ticket, activity, pony ride, workshop and food totals from visitors and participants, membership discounts and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${park}= | Generate Farm Park | city=Riyadh |
    | ${ticket}= | Generate Farm Ticket Order | ticket_type=Family |
    | ${ride}= | Generate Pony Ride Booking | riders=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    ACTIVITIES=["Farm Tour","Animal Feeding","Pony Riding","Milking Demo","Fruit Picking","Hay Ride","Kids Playground","Farm Workshop","Petting Zoo","Farm Market","Birthday Party","School Trip"]
    TICKET_TYPES=["Adult","Child","Family","Senior","Group","School","Season","VIP"]
    TICKET_PRICES={"Adult":45.0,"Child":25.0,"Family":140.0,"Senior":25.0,"Group":35.0,"School":20.0,"Season":350.0,"VIP":120.0}
    TIERS={"Individual":300.0,"Family":700.0,"Patron":1500.0,"School":2000.0,"Corporate":5000.0}
    ACTIVITY_PRICES={"Farm Tour":40.0,"Animal Feeding":25.0,"Pony Riding":50.0,"Milking Demo":30.0,"Fruit Picking":35.0,"Hay Ride":30.0,"Kids Playground":20.0,"Farm Workshop":60.0,"Petting Zoo":30.0,"Farm Market":15.0,"Birthday Party":180.0,"School Trip":25.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PARKS=["Green Farm Park","Al Noor Farm","Sunny Acres","Falcon Farm","Oasis Farm Park","Crescent Farm","Happy Barn","Desert Farm"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(FarmParkDataGenerator.NAMES)} {random.choice(FarmParkDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Farm Park Activities")
    def get_farm_park_activities(self):
        """Returns supported farm park activities.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Farm Park Activities |
        """
        return list(self.ACTIVITIES)
    @keyword("Get Farm Park Ticket Types")
    def get_farm_park_ticket_types(self):
        """Returns supported farm park ticket types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Farm Park Ticket Types |
        """
        return list(self.TICKET_TYPES)
    @keyword("Generate Farm Park")
    def generate_farm_park(self,name=None,city=None,status=None,overrides=None):
        """Generates a farm park with animals, activities, guides, cafe, market and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``park_id``, ``park_code``, ``name``, ``owner_name``, ``park_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``area_hectares``, ``animals_count``, ``animal_types``, ``guides_count``, ``activities``, ``ticket_types``, ``ticket_prices``, ``cafe``, ``farm_market``, ``petting_zoo``, ``pony_rides``, ``fruit_picking``, ``birthday_parties``, ``school_trips``, ``wheelchair_accessible``, ``parking_spaces``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Farm Park |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PARKS)} {city}"
        record={"park_id":f"frp_{secrets.token_hex(4)}","park_code":f"FRM-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"park_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['Farm Road','North Road','Valley Road','Desert Road'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"visit_{secrets.token_hex(3)}@farmpark.example.sa","website":f"https://www.farmpark_{secrets.token_hex(2)}.example.sa","area_hectares":round(random.uniform(2,50),1),"animals_count":random.randint(15,250),"animal_types":random.sample(["Sheep","Goat","Cow","Horse","Pony","Chicken","Rabbit","Camel","Duck"],k=random.randint(4,8)),"guides_count":random.randint(2,25),"activities":random.sample(self.ACTIVITIES,k=random.randint(6,10)),"ticket_types":list(self.TICKET_PRICES.keys()),"ticket_prices":{"adult":45.0,"child":25.0,"family":140.0},"cafe":random.choice([True,True,False]),"farm_market":random.choice([True,True,False]),"petting_zoo":random.choice([True,True,True]),"pony_rides":random.choice([True,True,False]),"fruit_picking":random.choice([True,True,False]),"birthday_parties":random.choice([True,True,False]),"school_trips":random.choice([True,True,False]),"wheelchair_accessible":random.choice([True,True,False]),"parking_spaces":random.randint(20,400),"opening_hours":random.choice(["08:00-18:00","09:00-19:00","07:00-20:00","Weekends 08:00-21:00"]),"staff_count":random.randint(8,120),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2200),"currency":"SAR","status":status or random.choice(["open","open","busy","event","maintenance","closed"]),"notes":random.choice(["","Family friendly","School trips","Pony rides","Farm market"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Farm Guide")
    def generate_farm_guide(self,park=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a farm guide with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``guide_id``, ``guide_code``, ``park_id``, ``park_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``hourly_rate``, ``rating``, ``park``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Farm Guide |
        """
        park=park or self.generate_farm_park(); name=name or self._person()
        record={"guide_id":f"frg_{secrets.token_hex(4)}","guide_code":f"GUIDE-{random.randint(10000,99999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@guide.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Farm Tours","Animal Care","Pony Rides","Kids Activities","Fruit Picking","Milking Demo","School Groups","Workshops"]),"certifications":random.sample(["Tour Guide License","Animal Handling","First Aid","Child Safety","Farm Safety","Horse Handling"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(80,260),2),"rating":round(random.uniform(4.1,5.0),1),"park":park,"currency":"SAR","status":status or random.choice(["active","active","on_tour","on_leave","training","inactive"]),"notes":random.choice(["","Great with kids","Animal expert","Bilingual","School groups"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Farm Visitor")
    def generate_farm_visitor(self,park=None,name=None,visitor_type=None,status=None,overrides=None):
        """Generates a farm visitor with type, contact, preferences, visit history and status.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``visitor_type`` (default ``None``): Optional visitor type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_code``, ``park_id``, ``park_name``, ``name``, ``email``, ``phone``, ``visitor_type``, ``city``, ``favorite_activity``, ``kids_count``, ``membership_active``, ``animal_friend``, ``birthday_month``, ``visits_count``, ``lifetime_spend``, ``loyalty_points``, ``park``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Farm Visitor |
        """
        park=park or self.generate_farm_park(); name=name or self._person()
        record={"visitor_id":f"frv_{secrets.token_hex(4)}","visitor_code":f"VIS-{random.randint(100000,999999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@visitor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","visitor_type":visitor_type or random.choice(["Individual","Family","School Group","Tourist","Senior","Corporate","VIP"]),"city":random.choice(self.CITIES),"favorite_activity":random.choice(park.get("activities",self.ACTIVITIES)),"kids_count":random.randint(0,5),"membership_active":random.choice([True,False]),"animal_friend":random.choice([True,True,False]),"birthday_month":random.randint(1,12),"visits_count":random.randint(1,30),"lifetime_spend":round(random.uniform(30,12000),2),"loyalty_points":random.randint(0,1500),"park":park,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Family regular","Loves pony rides","School trip","Animal lover"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Farm Ticket Order")
    def generate_farm_ticket_order(self,park=None,visitor=None,ticket_type=None,visit_date=None,visitors=None,discount_percent=None,status=None,overrides=None):
        """Generates a farm ticket order with ticket type, visitors, discount, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``visitors`` (default ``None``): Optional visitors value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_order_id``, ``order_number``, ``park_id``, ``park_name``, ``visitor_id``, ``visitor_name``, ``date``, ``ticket_type``, ``visitors``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``activity_addon``, ``farm_map_included``, ``animal_feed_cup``, ``parking_included``, ``payment_method``, ``paid``, ``park``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Farm Ticket Order |
        """
        park=park or self.generate_farm_park(); visitor=visitor or self.generate_farm_visitor(park=park); ttype=ticket_type if ticket_type in self.TICKET_PRICES else random.choice(list(self.TICKET_PRICES.keys())); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); count=int(visitors) if visitors is not None else (4 if ttype=="Family" else random.randint(1,12)); unit=float(self.TICKET_PRICES[ttype]); sub=round(unit if ttype=="Family" else unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if ttype=="Group" or count>=10 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"ticket_order_id":f"frtk_{secrets.token_hex(4)}","order_number":f"TKT-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"date":day.isoformat(),"ticket_type":ttype,"visitors":1 if ttype=="Family" else count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"activity_addon":random.choice([True,False]),"farm_map_included":True,"animal_feed_cup":random.choice([True,True,False]),"parking_included":random.choice([True,True,False]),"payment_method":random.choice(["Card","Apple Pay","Online","Cash"]),"paid":random.choice([True,True,False]),"park":park,"visitor":visitor,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Family visit","School group","Animal feeding","Online ticket"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Farm Activity Booking")
    def generate_farm_activity_booking(self,park=None,visitor=None,guide=None,activity=None,activity_date=None,participants=None,unit_price=None,discount_percent=None,status=None,overrides=None):
        """Generates an activity booking with participants, unit price, discount, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``guide`` (default ``None``): Optional guide value; the default or a generated value is used when omitted.
        - ``activity`` (default ``None``): Optional activity value; the default or a generated value is used when omitted.
        - ``activity_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``unit_price`` (default ``None``): Optional unit price override; calculated when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``activity_booking_id``, ``booking_code``, ``park_id``, ``park_name``, ``visitor_id``, ``visitor_name``, ``guide_id``, ``guide_name``, ``activity``, ``date``, ``start_time``, ``duration_minutes``, ``participants``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``materials_included``, ``animal_encounter``, ``safety_briefing``, ``park``, ``visitor``, ``guide``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Farm Activity Booking |
        """
        park=park or self.generate_farm_park(); visitor=visitor or self.generate_farm_visitor(park=park); guide=guide or self.generate_farm_guide(park=park); act=activity or random.choice([a for a in park.get("activities",self.ACTIVITIES) if a in self.ACTIVITY_PRICES] or list(self.ACTIVITY_PRICES.keys())); day=date.fromisoformat(str(activity_date)) if activity_date else self._date_from_days(0); count=int(participants) if participants is not None else random.randint(1,10); unit=float(unit_price) if unit_price is not None else float(self.ACTIVITY_PRICES[act]); sub=round(unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=4 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"activity_booking_id":f"fra_{secrets.token_hex(4)}","booking_code":f"ACT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"guide_id":guide.get("guide_id"),"guide_name":guide.get("name"),"activity":act,"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:00","13:00","14:00","15:00","16:00"]),"duration_minutes":random.choice([30,45,60,90]),"participants":count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"materials_included":random.choice([True,True,False]),"animal_encounter":act in ("Animal Feeding","Petting Zoo","Milking Demo"),"safety_briefing":True,"park":park,"visitor":visitor,"guide":guide,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","in_progress","completed","cancelled"]),"notes":random.choice(["","Animal feeding","Kids activity","School group","Guided activity"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Farm Membership")
    def generate_farm_membership(self,park=None,visitor=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a farm membership with tier, benefits, fees, discount, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``park_id``, ``park_name``, ``visitor_id``, ``visitor_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``free_entries_per_month``, ``activity_discount_percent``, ``guest_passes``, ``pony_ride_discount``, ``park``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Farm Membership |
        """
        park=park or self.generate_farm_park(); visitor=visitor or self.generate_farm_visitor(park=park); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"frm_{secrets.token_hex(4)}","membership_number":f"MEM-{random.randint(100000,999999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"free_entries_per_month":{"Individual":2,"Family":4,"Patron":8,"School":20,"Corporate":30}.get(tier,2),"activity_discount_percent":{"Individual":10,"Family":15,"Patron":25,"School":20,"Corporate":20}.get(tier,10),"guest_passes":{"Individual":1,"Family":4,"Patron":8,"School":10,"Corporate":20}.get(tier,1),"pony_ride_discount":{"Individual":10,"Family":10,"Patron":20,"School":15,"Corporate":15}.get(tier,10),"park":park,"visitor":visitor,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Unlimited visits","Pony ride discount","Guest passes","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pony Ride Booking")
    def generate_pony_ride_booking(self,park=None,visitor=None,ride_date=None,riders=None,duration_minutes=None,discount_percent=None,status=None,overrides=None):
        """Generates a pony ride booking with riders, duration, discount, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``ride_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``riders`` (default ``None``): Optional riders value; the default or a generated value is used when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ride_id``, ``ride_code``, ``park_id``, ``park_name``, ``visitor_id``, ``visitor_name``, ``date``, ``start_time``, ``riders``, ``duration_minutes``, ``rate_per_rider``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``pony_name``, ``helmet_included``, ``guide_name``, ``age_limit_min``, ``park``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pony Ride Booking |
        """
        park=park or self.generate_farm_park(); visitor=visitor or self.generate_farm_visitor(park=park); day=date.fromisoformat(str(ride_date)) if ride_date else self._date_from_days(0); count=int(riders) if riders is not None else random.randint(1,6); dur=int(duration_minutes) if duration_minutes is not None else random.choice([10,15,20,30]); rate=round(25.0+dur*0.5,2); sub=round(rate*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=3 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"ride_id":f"frpr_{secrets.token_hex(4)}","ride_code":f"PONY-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:00","13:00","14:00","15:00","16:00"]),"riders":count,"duration_minutes":dur,"rate_per_rider":rate,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"pony_name":random.choice(["Bella","Star","Coco","Buttercup","Daisy","Rocket"]),"helmet_included":True,"guide_name":self._person(),"age_limit_min":4,"park":park,"visitor":visitor,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","in_progress","completed","cancelled"]),"notes":random.choice(["","Helmet included","First ride","Kids favorite","Guide assigned"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Farm Workshop")
    def generate_farm_workshop(self,park=None,guide=None,title=None,workshop_date=None,participants=None,unit_price=None,discount_percent=None,status=None,overrides=None):
        """Generates a farm workshop with participants, unit price, discount, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``guide`` (default ``None``): Optional guide value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``workshop_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``unit_price`` (default ``None``): Optional unit price override; calculated when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``workshop_id``, ``workshop_code``, ``park_id``, ``park_name``, ``guide_id``, ``guide_name``, ``title``, ``date``, ``start_time``, ``duration_minutes``, ``participants``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``materials_included``, ``certificate_provided``, ``language``, ``park``, ``guide``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Farm Workshop |
        """
        park=park or self.generate_farm_park(); guide=guide or self.generate_farm_guide(park=park); title=title or random.choice(["Milking Workshop","Gardening for Kids","Animal Care Basics","Baking with Honey","Fruit Jam Making","Composting","Planting Seeds","Farm Science"]); day=date.fromisoformat(str(workshop_date)) if workshop_date else self._date_from_days(0); count=int(participants) if participants is not None else random.randint(5,30); unit=float(unit_price) if unit_price is not None else round(random.uniform(35,90),2); sub=round(unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=10 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"workshop_id":f"frw_{secrets.token_hex(4)}","workshop_code":f"WS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"guide_id":guide.get("guide_id"),"guide_name":guide.get("name"),"title":title,"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:00","13:00","14:00","15:00"]),"duration_minutes":random.choice([60,90,120]),"participants":count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"materials_included":random.choice([True,True,False]),"certificate_provided":random.choice([True,False]),"language":random.choice(["Arabic","English","Bilingual"]),"park":park,"guide":guide,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","in_progress","completed","completed","cancelled"]),"notes":random.choice(["","Hands-on workshop","School group","Materials included","Certificate issued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Farm Food Order")
    def generate_farm_food_order(self,park=None,visitor=None,items_count=None,item_price=None,order_date=None,status=None,overrides=None):
        """Generates a farm food order with items, service fee, VAT and total.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``item_price`` (default ``None``): Optional item price override; calculated when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``food_order_id``, ``order_number``, ``park_id``, ``visitor_id``, ``visitor_name``, ``date``, ``items_count``, ``item_price``, ``subtotal``, ``service_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``items``, ``served_to_table``, ``payment_method``, ``park``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Farm Food Order |
        """
        park=park or self.generate_farm_park(); visitor=visitor or self.generate_farm_visitor(park=park); count=int(items_count) if items_count is not None else random.randint(1,6); unit=float(item_price) if item_price is not None else round(random.uniform(10,35),2); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); sub=round(count*unit,2); service=round(sub*0.05,2); vat=round((sub+service)*0.15,2)
        record={"food_order_id":f"frf_{secrets.token_hex(4)}","order_number":f"FOOD-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","park_id":park.get("park_id"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"date":day.isoformat(),"items_count":count,"item_price":unit,"subtotal":sub,"service_fee":service,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+service+vat,2),"items":random.sample(["Fresh Juice","Sandwich","Milk","Cheese","Dates","Honey","Ice Cream","Coffee"],k=random.randint(1,4)),"served_to_table":random.choice([True,True,False]),"payment_method":random.choice(["Card","Cash","Apple Pay","Online"]),"park":park,"visitor":visitor,"currency":"SAR","status":status or random.choice(["ordered","preparing","served","served","cancelled"]),"notes":random.choice(["","Farm fresh","Kids meal","Cafe order","Picnic order"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Farm Park Invoice")
    def generate_farm_park_invoice(self,park=None,ticket_order=None,activity_booking=None,membership=None,pony_ride=None,workshop=None,food_order=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled farm park invoice from tickets, activities, memberships, pony rides, workshops and food orders.

        Arguments:
        - ``park`` (default ``None``): Optional park value; the default or a generated value is used when omitted.
        - ``ticket_order`` (default ``None``): Optional ticket order value; the default or a generated value is used when omitted.
        - ``activity_booking`` (default ``None``): Optional activity booking value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``pony_ride`` (default ``None``): Optional pony ride value; the default or a generated value is used when omitted.
        - ``workshop`` (default ``None``): Optional workshop value; the default or a generated value is used when omitted.
        - ``food_order`` (default ``None``): Optional food order value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``park_id``, ``park_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``park``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Farm Park Invoice |
        """
        park=park or self.generate_farm_park(); items=[]
        if ticket_order: items.append({"description":f"Tickets: {ticket_order.get('ticket_type','')}","quantity":1,"unit_price":float(ticket_order.get("subtotal",0.0))})
        if activity_booking: items.append({"description":f"Activity: {activity_booking.get('activity','')}","quantity":1,"unit_price":float(activity_booking.get("subtotal",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if pony_ride: items.append({"description":f"Pony ride ({pony_ride.get('riders',0)} riders)","quantity":1,"unit_price":float(pony_ride.get("subtotal",0.0))})
        if workshop: items.append({"description":f"Workshop: {workshop.get('title','')}","quantity":1,"unit_price":float(workshop.get("subtotal",0.0))})
        if food_order: items.append({"description":f"Food order ({food_order.get('items_count',0)} items)","quantity":1,"unit_price":float(food_order.get("subtotal",0.0))+float(food_order.get("service_fee",0.0))})
        if not items: items.append({"description":"Farm park admission","quantity":1,"unit_price":float(self.TICKET_PRICES["Adult"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"fri_{secrets.token_hex(4)}","invoice_number":f"INV-FRM-{random.randint(100000,999999)}","park_id":park.get("park_id"),"park_name":park.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"park":park,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Tickets included","Membership included","Activity included"])}
        return self._merge_overrides(record,overrides)
