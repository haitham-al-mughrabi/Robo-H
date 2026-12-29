import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class CornMazeDataGenerator:
    """Robot Framework library for corn-maze test data: mazes, guides, visitors, ticket orders, attraction bookings, memberships, pumpkin picking, school trips, food orders and invoices.

    Generators are dynamic, derive ticket, attraction, pumpkin and food totals from visitors and participants, membership discounts and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${maze}= | Generate Corn Maze | city=Riyadh |
    | ${ticket}= | Generate Corn Maze Ticket Order | ticket_type=Family |
    | ${booking}= | Generate Corn Maze Attraction Booking | participants=4 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    ATTRACTIONS=["Corn Maze","Pumpkin Patch","Hay Ride","Sunflower Field","Petting Zoo","Corn Cannon","Kids Play Area","Farm Market","Haunted Maze","Night Maze","School Field Trip","Fall Festival"]
    TICKET_TYPES=["Adult","Child","Family","Senior","Group","School","Season","VIP"]
    TICKET_PRICES={"Adult":50.0,"Child":30.0,"Family":160.0,"Senior":30.0,"Group":40.0,"School":25.0,"Season":400.0,"VIP":130.0}
    ATTRACTION_PRICES={"Corn Maze":45.0,"Pumpkin Patch":20.0,"Hay Ride":25.0,"Sunflower Field":20.0,"Petting Zoo":30.0,"Corn Cannon":15.0,"Kids Play Area":15.0,"Farm Market":10.0,"Haunted Maze":70.0,"Night Maze":55.0,"School Field Trip":25.0,"Fall Festival":40.0}
    TIERS={"Individual":250.0,"Family":600.0,"Patron":1200.0,"School":1800.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    MAZES=["Golden Corn Maze","Al Noor Corn Maze","Harvest Maze","Sunny Acres Maze","Falcon Corn Maze","Autumn Maze","Oasis Maze","Prairie Maze"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(CornMazeDataGenerator.NAMES)} {random.choice(CornMazeDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Corn Maze Attractions")
    def get_corn_maze_attractions(self):
        """Returns supported corn maze attractions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Corn Maze Attractions |
        """
        return list(self.ATTRACTIONS)
    @keyword("Get Corn Maze Ticket Types")
    def get_corn_maze_ticket_types(self):
        """Returns supported corn maze ticket types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Corn Maze Ticket Types |
        """
        return list(self.TICKET_TYPES)
    @keyword("Generate Corn Maze")
    def generate_corn_maze(self,name=None,city=None,status=None,overrides=None):
        """Generates a corn maze venue with acreage, attractions, guides, shop, café and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``maze_id``, ``maze_code``, ``name``, ``owner_name``, ``maze_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``area_acres``, ``maze_path_km``, ``attractions``, ``ticket_types``, ``haunted_nights``, ``night_maze``, ``pumpkin_patch``, ``sunflower_field``, ``petting_zoo``, ``hay_rides``, ``corn_cannon``, ``farm_market``, ``cafe``, ``school_trips``, ``parking_spaces``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Corn Maze |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.MAZES)} {city}"
        record={"maze_id":f"crm_{secrets.token_hex(4)}","maze_code":f"CRM-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"maze_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['Farm Road','North Road','Valley Road','Desert Road'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"visit_{secrets.token_hex(3)}@cornmaze.example.sa","website":f"https://www.cornmaze_{secrets.token_hex(2)}.example.sa","area_acres":round(random.uniform(5,60),1),"maze_path_km":round(random.uniform(1.5,12.0),1),"attractions":random.sample(self.ATTRACTIONS,k=random.randint(7,11)),"ticket_types":list(self.TICKET_PRICES.keys()),"haunted_nights":random.choice([True,True,False]),"night_maze":random.choice([True,True,False]),"pumpkin_patch":random.choice([True,True,True]),"sunflower_field":random.choice([True,True,False]),"petting_zoo":random.choice([True,True,False]),"hay_rides":random.choice([True,True,True]),"corn_cannon":random.choice([True,True,False]),"farm_market":random.choice([True,True,False]),"cafe":random.choice([True,True,False]),"school_trips":random.choice([True,True,True]),"parking_spaces":random.randint(20,400),"opening_hours":random.choice(["09:00-18:00","10:00-19:00","09:00-22:00","Weekends 09:00-23:00"]),"staff_count":random.randint(8,120),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2000),"currency":"SAR","status":status or random.choice(["open","open","busy","event","maintenance","closed"]),"notes":random.choice(["","Pumpkin patch","Night maze","School trips","Fall festival"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Corn Maze Guide")
    def generate_corn_maze_guide(self,maze=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a corn maze guide with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``maze`` (default ``None``): Optional maze value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``guide_id``, ``guide_code``, ``maze_id``, ``maze_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``hourly_rate``, ``rating``, ``maze``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Corn Maze Guide |
        """
        maze=maze or self.generate_corn_maze(); name=name or self._person()
        record={"guide_id":f"crg_{secrets.token_hex(4)}","guide_code":f"GUIDE-{random.randint(10000,99999)}","maze_id":maze.get("maze_id"),"maze_name":maze.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@guide.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Maze Navigation","Kids Activities","Hay Rides","Pumpkin Patch","School Groups","Haunted Maze","Farm Tours","Safety"]),"certifications":random.sample(["Tour Guide License","First Aid","Child Safety","Farm Safety","Emergency Response","Haunted Attraction Safety"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(80,240),2),"rating":round(random.uniform(4.1,5.0),1),"maze":maze,"currency":"SAR","status":status or random.choice(["active","active","on_tour","on_leave","training","inactive"]),"notes":random.choice(["","Great with kids","Night maze specialist","Bilingual","School groups"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Corn Maze Visitor")
    def generate_corn_maze_visitor(self,maze=None,name=None,visitor_type=None,status=None,overrides=None):
        """Generates a corn maze visitor with type, preferences, visit history and status.

        Arguments:
        - ``maze`` (default ``None``): Optional maze value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``visitor_type`` (default ``None``): Optional visitor type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_code``, ``maze_id``, ``maze_name``, ``name``, ``email``, ``phone``, ``visitor_type``, ``city``, ``favorite_attraction``, ``kids_count``, ``membership_active``, ``pumpkin_picker``, ``night_visitor``, ``visits_count``, ``lifetime_spend``, ``loyalty_points``, ``maze``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Corn Maze Visitor |
        """
        maze=maze or self.generate_corn_maze(); name=name or self._person()
        record={"visitor_id":f"crv_{secrets.token_hex(4)}","visitor_code":f"VIS-{random.randint(100000,999999)}","maze_id":maze.get("maze_id"),"maze_name":maze.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@visitor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","visitor_type":visitor_type or random.choice(["Individual","Family","School Group","Tourist","Senior","Corporate","VIP"]),"city":random.choice(self.CITIES),"favorite_attraction":random.choice(maze.get("attractions",self.ATTRACTIONS)),"kids_count":random.randint(0,5),"membership_active":random.choice([True,False]),"pumpkin_picker":random.choice([True,True,False]),"night_visitor":random.choice([True,False]),"visits_count":random.randint(1,30),"lifetime_spend":round(random.uniform(30,10000),2),"loyalty_points":random.randint(0,1500),"maze":maze,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Family regular","Pumpkin patch fan","Night maze","School trip"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Corn Maze Ticket Order")
    def generate_corn_maze_ticket_order(self,maze=None,visitor=None,ticket_type=None,visit_date=None,visitors=None,discount_percent=None,status=None,overrides=None):
        """Generates a ticket order with ticket type, visitors, discount, VAT and total.

        Arguments:
        - ``maze`` (default ``None``): Optional maze value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``ticket_type`` (default ``None``): Optional ticket type override; a realistic value is chosen when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``visitors`` (default ``None``): Optional visitors value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_order_id``, ``order_number``, ``maze_id``, ``maze_name``, ``visitor_id``, ``visitor_name``, ``date``, ``visit_time``, ``ticket_type``, ``visitors``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``maze_map_included``, ``hay_ride_addon``, ``pumpkin_patch_addon``, ``payment_method``, ``paid``, ``maze``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Corn Maze Ticket Order |
        """
        maze=maze or self.generate_corn_maze(); visitor=visitor or self.generate_corn_maze_visitor(maze=maze); ttype=ticket_type if ticket_type in self.TICKET_PRICES else random.choice(list(self.TICKET_PRICES.keys())); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); count=int(visitors) if visitors is not None else (4 if ttype=="Family" else random.randint(1,12)); unit=float(self.TICKET_PRICES[ttype]); sub=round(unit if ttype=="Family" else unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if ttype=="Group" or count>=10 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"ticket_order_id":f"crtk_{secrets.token_hex(4)}","order_number":f"TKT-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","maze_id":maze.get("maze_id"),"maze_name":maze.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"date":day.isoformat(),"visit_time":random.choice(["09:00","10:00","11:00","13:00","15:00","17:00","19:00"]),"ticket_type":ttype,"visitors":1 if ttype=="Family" else count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"maze_map_included":True,"hay_ride_addon":random.choice([True,False]),"pumpkin_patch_addon":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Online","Cash"]),"paid":random.choice([True,True,False]),"maze":maze,"visitor":visitor,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Family visit","School group","Pumpkin patch add-on","Online ticket"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Corn Maze Attraction Booking")
    def generate_corn_maze_attraction_booking(self,maze=None,visitor=None,guide=None,attraction=None,attraction_date=None,participants=None,unit_price=None,discount_percent=None,status=None,overrides=None):
        """Generates an attraction booking with participants, unit price, discount, VAT and total.

        Arguments:
        - ``maze`` (default ``None``): Optional maze value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``guide`` (default ``None``): Optional guide value; the default or a generated value is used when omitted.
        - ``attraction`` (default ``None``): Optional attraction value; the default or a generated value is used when omitted.
        - ``attraction_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``unit_price`` (default ``None``): Optional unit price override; calculated when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``attraction_booking_id``, ``booking_code``, ``maze_id``, ``maze_name``, ``visitor_id``, ``visitor_name``, ``guide_id``, ``guide_name``, ``attraction``, ``date``, ``start_time``, ``duration_minutes``, ``participants``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``materials_included``, ``safety_briefing``, ``night_session``, ``maze``, ``visitor``, ``guide``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Corn Maze Attraction Booking |
        """
        maze=maze or self.generate_corn_maze(); visitor=visitor or self.generate_corn_maze_visitor(maze=maze); guide=guide or self.generate_corn_maze_guide(maze=maze); act=attraction or random.choice([a for a in maze.get("attractions",self.ATTRACTIONS) if a in self.ATTRACTION_PRICES] or list(self.ATTRACTION_PRICES.keys())); day=date.fromisoformat(str(attraction_date)) if attraction_date else self._date_from_days(0); count=int(participants) if participants is not None else random.randint(1,10); unit=float(unit_price) if unit_price is not None else float(self.ATTRACTION_PRICES[act]); sub=round(unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=4 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"attraction_booking_id":f"cra_{secrets.token_hex(4)}","booking_code":f"ATTR-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","maze_id":maze.get("maze_id"),"maze_name":maze.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"guide_id":guide.get("guide_id"),"guide_name":guide.get("name"),"attraction":act,"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:00","13:00","14:00","15:00","17:00"]),"duration_minutes":random.choice([20,30,45,60,90]),"participants":count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"materials_included":random.choice([True,True,False]),"safety_briefing":True,"night_session":act in ("Night Maze","Haunted Maze"),"maze":maze,"visitor":visitor,"guide":guide,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","in_progress","completed","cancelled"]),"notes":random.choice(["","Hay ride fun","Kids activity","Night attraction","School group"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Corn Maze Membership")
    def generate_corn_maze_membership(self,maze=None,visitor=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a corn maze membership with tier, benefits, fees, discount, VAT and total.

        Arguments:
        - ``maze`` (default ``None``): Optional maze value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``maze_id``, ``maze_name``, ``visitor_id``, ``visitor_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``free_entries_per_month``, ``attraction_discount_percent``, ``guest_passes``, ``haunted_night_access``, ``maze``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Corn Maze Membership |
        """
        maze=maze or self.generate_corn_maze(); visitor=visitor or self.generate_corn_maze_visitor(maze=maze); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"crmm_{secrets.token_hex(4)}","membership_number":f"MEM-{random.randint(100000,999999)}","maze_id":maze.get("maze_id"),"maze_name":maze.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"free_entries_per_month":{"Individual":2,"Family":4,"Patron":8,"School":20}.get(tier,2),"attraction_discount_percent":{"Individual":10,"Family":15,"Patron":25,"School":20}.get(tier,10),"guest_passes":{"Individual":1,"Family":4,"Patron":8,"School":10}.get(tier,1),"haunted_night_access":tier in ("Patron","School") or random.choice([True,False]),"maze":maze,"visitor":visitor,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Unlimited visits","Attraction discount","Guest passes","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Corn Maze Pumpkin Picking")
    def generate_corn_maze_pumpkin_picking(self,maze=None,visitor=None,visit_date=None,pumpkins=None,weight_kg=None,discount_percent=None,status=None,overrides=None):
        """Generates a pumpkin picking booking with pumpkins, total weight, price per kg, discount, VAT and total.

        Arguments:
        - ``maze`` (default ``None``): Optional maze value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``pumpkins`` (default ``None``): Optional pumpkins value; the default or a generated value is used when omitted.
        - ``weight_kg`` (default ``None``): Optional weight in kilograms.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``picking_id``, ``picking_code``, ``maze_id``, ``maze_name``, ``visitor_id``, ``visitor_name``, ``date``, ``pumpkins``, ``weight_kg``, ``price_per_kg``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``pumpkin_varieties``, ``carving_tools_included``, ``photo_stop``, ``maze``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Corn Maze Pumpkin Picking |
        """
        maze=maze or self.generate_corn_maze(); visitor=visitor or self.generate_corn_maze_visitor(maze=maze); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); count=int(pumpkins) if pumpkins is not None else random.randint(1,8); weight=float(weight_kg) if weight_kg is not None else round(count*random.uniform(2,6),1); rate=round(random.uniform(8,18),2); sub=round(weight*rate,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=5 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"picking_id":f"crpk_{secrets.token_hex(4)}","picking_code":f"PUMP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","maze_id":maze.get("maze_id"),"maze_name":maze.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"date":day.isoformat(),"pumpkins":count,"weight_kg":weight,"price_per_kg":rate,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"pumpkin_varieties":random.sample(["Classic Orange","White","Mini","Giant","Warty","Knucklehead"],k=min(count,6)),"carving_tools_included":random.choice([True,False]),"photo_stop":random.choice([True,True,False]),"maze":maze,"visitor":visitor,"currency":"SAR","status":status or random.choice(["picked","picked","weighed","paid","cancelled"]),"notes":random.choice(["","Great pumpkins","Photo taken","Carving kit added","Kids loved it"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Corn Maze School Trip")
    def generate_corn_maze_school_trip(self,maze=None,guide=None,school_name=None,visit_date=None,students=None,program=None,discount_percent=None,status=None,overrides=None):
        """Generates a school trip with students, teachers, program, discount, VAT and total.

        Arguments:
        - ``maze`` (default ``None``): Optional maze value; the default or a generated value is used when omitted.
        - ``guide`` (default ``None``): Optional guide value; the default or a generated value is used when omitted.
        - ``school_name`` (default ``None``): Optional school name override; a realistic value is chosen when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``students`` (default ``None``): Optional students value; the default or a generated value is used when omitted.
        - ``program`` (default ``None``): Optional program value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``school_trip_id``, ``trip_code``, ``maze_id``, ``maze_name``, ``school_name``, ``guide_id``, ``guide_name``, ``date``, ``start_time``, ``program``, ``students``, ``teachers``, ``free_teacher_tickets``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``lunch_space_reserved``, ``worksheets_included``, ``safety_briefing``, ``maze``, ``guide``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Corn Maze School Trip |
        """
        maze=maze or self.generate_corn_maze(); guide=guide or self.generate_corn_maze_guide(maze=maze); school=school_name or random.choice(["Al Noor School","Saudi International School","Crescent Academy","Falcon School","Oasis School","Green Valley School"]); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); count=int(students) if students is not None else random.randint(15,100); teachers=max(1,count//10); unit=float(self.TICKET_PRICES["School"]); program=program or random.choice(["Maze Adventure","Pumpkin Science","Farm Tour","Hay Ride","Team Challenge","Fall Festival"]); sub=round(count*unit,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=30 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"school_trip_id":f"crst_{secrets.token_hex(4)}","trip_code":f"SCHOOL-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","maze_id":maze.get("maze_id"),"maze_name":maze.get("name"),"school_name":school,"guide_id":guide.get("guide_id"),"guide_name":guide.get("name"),"date":day.isoformat(),"start_time":random.choice(["09:00","09:30","10:00","11:00","13:00"]),"program":program,"students":count,"teachers":teachers,"free_teacher_tickets":teachers,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"lunch_space_reserved":random.choice([True,True,False]),"worksheets_included":random.choice([True,True,False]),"safety_briefing":True,"maze":maze,"guide":guide,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","completed","completed","cancelled"]),"notes":random.choice(["","School group","Worksheets included","Lunch space reserved","Guide assigned"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Corn Maze Food Order")
    def generate_corn_maze_food_order(self,maze=None,visitor=None,items_count=None,item_price=None,order_date=None,status=None,overrides=None):
        """Generates a food order with items, service fee, VAT and total.

        Arguments:
        - ``maze`` (default ``None``): Optional maze value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``item_price`` (default ``None``): Optional item price override; calculated when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``food_order_id``, ``order_number``, ``maze_id``, ``visitor_id``, ``visitor_name``, ``date``, ``items_count``, ``item_price``, ``subtotal``, ``service_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``items``, ``served_to_table``, ``payment_method``, ``maze``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Corn Maze Food Order |
        """
        maze=maze or self.generate_corn_maze(); visitor=visitor or self.generate_corn_maze_visitor(maze=maze); count=int(items_count) if items_count is not None else random.randint(1,6); unit=float(item_price) if item_price is not None else round(random.uniform(10,30),2); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); sub=round(count*unit,2); service=round(sub*0.05,2); vat=round((sub+service)*0.15,2)
        record={"food_order_id":f"crf_{secrets.token_hex(4)}","order_number":f"FOOD-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","maze_id":maze.get("maze_id"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"date":day.isoformat(),"items_count":count,"item_price":unit,"subtotal":sub,"service_fee":service,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+service+vat,2),"items":random.sample(["Pumpkin Spice Latte","Hot Chocolate","Corn Dog","Popcorn","Apple Cider","Pie Slice","Sandwich","Water"],k=random.randint(1,4)),"served_to_table":random.choice([True,True,False]),"payment_method":random.choice(["Card","Cash","Apple Pay","Online"]),"maze":maze,"visitor":visitor,"currency":"SAR","status":status or random.choice(["ordered","preparing","served","served","cancelled"]),"notes":random.choice(["","Pumpkin latte","Kids snack","Cafe order","Picnic order"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Corn Maze Invoice")
    def generate_corn_maze_invoice(self,maze=None,ticket_order=None,attraction_booking=None,membership=None,pumpkin_picking=None,school_trip=None,food_order=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled corn maze invoice from tickets, attractions, memberships, pumpkin picking, school trips and food orders.

        Arguments:
        - ``maze`` (default ``None``): Optional maze value; the default or a generated value is used when omitted.
        - ``ticket_order`` (default ``None``): Optional ticket order value; the default or a generated value is used when omitted.
        - ``attraction_booking`` (default ``None``): Optional attraction booking value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``pumpkin_picking`` (default ``None``): Optional pumpkin picking value; the default or a generated value is used when omitted.
        - ``school_trip`` (default ``None``): Optional school trip value; the default or a generated value is used when omitted.
        - ``food_order`` (default ``None``): Optional food order value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``maze_id``, ``maze_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``maze``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Corn Maze Invoice |
        """
        maze=maze or self.generate_corn_maze(); items=[]
        if ticket_order: items.append({"description":f"Tickets: {ticket_order.get('ticket_type','')}","quantity":1,"unit_price":float(ticket_order.get("subtotal",0.0))})
        if attraction_booking: items.append({"description":f"Attraction: {attraction_booking.get('attraction','')}","quantity":1,"unit_price":float(attraction_booking.get("subtotal",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if pumpkin_picking: items.append({"description":f"Pumpkin picking ({pumpkin_picking.get('pumpkins',0)} pumpkins)","quantity":1,"unit_price":float(pumpkin_picking.get("subtotal",0.0))})
        if school_trip: items.append({"description":f"School trip: {school_trip.get('school_name','')}","quantity":1,"unit_price":float(school_trip.get("subtotal",0.0))})
        if food_order: items.append({"description":f"Food order ({food_order.get('items_count',0)} items)","quantity":1,"unit_price":float(food_order.get("subtotal",0.0))+float(food_order.get("service_fee",0.0))})
        if not items: items.append({"description":"Corn maze admission","quantity":1,"unit_price":float(self.TICKET_PRICES["Adult"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"cri_{secrets.token_hex(4)}","invoice_number":f"INV-CRM-{random.randint(100000,999999)}","maze_id":maze.get("maze_id"),"maze_name":maze.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"maze":maze,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Tickets included","Attraction included","School trip included"])}
        return self._merge_overrides(record,overrides)
