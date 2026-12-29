import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class ScavengerHuntDataGenerator:
    """Robot Framework library for scavenger-hunt test data: companies, game masters, venues, packages, customers, bookings, teams, clues, hunt sessions and invoices.

    Generators are dynamic, derive booking totals from player counts, clue counts, duration-based costs and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${company}= | Generate Hunt Company | city=Riyadh |
    | ${booking}= | Generate Hunt Booking | players=10 |
    | ${clue}= | Generate Hunt Clue | clue_type=Riddle |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    THEMES=["City Exploration","Museum Mystery","Desert Adventure","Historical Trail","Team Building","Kids Party","School Trip","Corporate Challenge","Night Hunt","Cultural Tour","Food Trail","Nature Hunt"]
    CLUE_TYPES=["Riddle","Photo Challenge","QR Code","Physical Task","Puzzle","Trivia","Location Hunt","Team Challenge"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    COMPANIES=["Quest Masters","Al Noor Hunts","Clue Tracker","Treasure Trails","City Quest","Desert Puzzle","Escape Explorers","Hunt Arabia"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(ScavengerHuntDataGenerator.NAMES)} {random.choice(ScavengerHuntDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Scavenger Hunt Themes")
    def get_scavenger_hunt_themes(self):
        """Returns supported scavenger hunt themes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Scavenger Hunt Themes |
        """
        return list(self.THEMES)
    @keyword("Get Scavenger Hunt Clue Types")
    def get_scavenger_hunt_clue_types(self):
        """Returns supported scavenger hunt clue types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Scavenger Hunt Clue Types |
        """
        return list(self.CLUE_TYPES)
    @keyword("Generate Hunt Company")
    def generate_hunt_company(self,name=None,city=None,status=None,overrides=None):
        """Generates a scavenger-hunt company with game masters, venues, themes, packages and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``company_id``, ``company_code``, ``name``, ``owner_name``, ``operations_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``game_masters_count``, ``venues_count``, ``themes``, ``clue_types``, ``max_players``, ``min_players``, ``packages_count``, ``app_based``, ``physical_kit``, ``school_programs``, ``corporate_events``, ``kids_parties``, ``team_building``, ``arabic_available``, ``english_available``, ``delivery_kit``, ``custom_themes``, ``prizes_included``, ``duration_options``, ``base_price_per_player``, ``custom_theme_fee``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hunt Company |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.COMPANIES)} {city}"
        record={"company_id":f"shc_{secrets.token_hex(4)}","company_code":f"HNT-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"operations_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"hello_{secrets.token_hex(3)}@hunts.example.sa","website":f"https://www.hunts_{secrets.token_hex(2)}.example.sa","game_masters_count":random.randint(2,30),"venues_count":random.randint(1,25),"themes":random.sample(self.THEMES,k=random.randint(4,8)),"clue_types":random.sample(self.CLUE_TYPES,k=random.randint(3,6)),"max_players":random.choice([20,40,60,100,200]),"min_players":random.choice([2,4,6]),"packages_count":random.randint(3,15),"app_based":random.choice([True,True,True]),"physical_kit":random.choice([True,True,False]),"school_programs":random.choice([True,True,False]),"corporate_events":random.choice([True,True,False]),"kids_parties":random.choice([True,True,False]),"team_building":random.choice([True,True,False]),"arabic_available":random.choice([True,True,True]),"english_available":True,"delivery_kit":random.choice([True,True,False]),"custom_themes":random.choice([True,True,False]),"prizes_included":random.choice([True,True,False]),"duration_options":random.sample([60,90,120,150,180],k=random.randint(2,4)),"base_price_per_player":round(random.uniform(35,150),2),"custom_theme_fee":round(random.uniform(500,3500),2),"opening_hours":random.choice(["09:00-22:00","10:00-23:00","08:00-21:00","Weekends 09:00-23:00"]),"staff_count":random.randint(4,60),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1300),"currency":"SAR","status":status or random.choice(["active","active","busy","inactive"]),"notes":random.choice(["","App-based clues","Corporate events","Custom themes","Prizes included"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hunt Game Master")
    def generate_hunt_game_master(self,company=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a game master with specialty, certifications, languages, rating and rate.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``game_master_id``, ``game_master_code``, ``company_id``, ``company_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``hourly_rate``, ``hunts_hosted``, ``rating``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hunt Game Master |
        """
        company=company or self.generate_hunt_company(); name=name or self._person()
        record={"game_master_id":f"shg_{secrets.token_hex(4)}","game_master_code":f"GM-{random.randint(10000,99999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@gamemaster.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["City Hunts","Museum Hunts","Team Building","Kids Parties","Corporate Events","Outdoor Adventure","Arabic Storytelling","Night Hunts"]),"certifications":random.sample(["Event Safety","First Aid","Group Facilitation","Storytelling","Tour Guide License","Kids Activities"],k=random.randint(1,4)),"experience_years":random.randint(1,20),"languages":random.sample(["Arabic","English","French","Spanish","Hindi"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(80,300),2),"hunts_hosted":random.randint(10,600),"rating":round(random.uniform(4.1,5.0),1),"company":company,"currency":"SAR","status":status or random.choice(["active","active","on_hunt","on_leave","training","inactive"]),"notes":random.choice(["","Great with kids","Bilingual","Corporate specialist","Night hunt expert"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hunt Venue")
    def generate_hunt_venue(self,company=None,name=None,venue_type=None,city=None,status=None,overrides=None):
        """Generates a hunt venue with type, address, capacity, accessibility and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``venue_type`` (default ``None``): Optional venue type override; a realistic value is chosen when omitted.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``venue_id``, ``venue_code``, ``company_id``, ``name``, ``venue_type``, ``city``, ``district``, ``address``, ``indoor``, ``outdoor``, ``area_sqkm``, ``max_players``, ``route_length_km``, ``clue_stations``, ``wheelchair_accessible``, ``parking_available``, ``restrooms``, ``cafe_on_site``, ``permit_required``, ``permit_number``, ``opening_hours``, ``weather_dependent``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hunt Venue |
        """
        company=company or self.generate_hunt_company(); vtype=venue_type or random.choice(["City Center","Museum","Historic District","Park","Mall","University","Desert Camp","Cultural Village"]); city=city or company.get("city",random.choice(self.CITIES)); name=name or f"{vtype} Venue"
        record={"venue_id":f"shv_{secrets.token_hex(4)}","venue_code":f"VEN-{random.randint(1000,9999)}","company_id":company.get("company_id"),"name":name,"venue_type":vtype,"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Historic Center','Corniche Road'])}, {city}","indoor":vtype in ("Museum","Mall","Cultural Village"),"outdoor":vtype not in ("Museum","Mall"),"area_sqkm":round(random.uniform(0.1,15.0),2),"max_players":random.choice([30,50,100,200,500]),"route_length_km":round(random.uniform(0.5,8.0),1),"clue_stations":random.randint(5,40),"wheelchair_accessible":random.choice([True,True,False]),"parking_available":random.choice([True,True,False]),"restrooms":True,"cafe_on_site":random.choice([True,False]),"permit_required":random.choice([True,False]),"permit_number":f"PRM-{random.randint(1000,9999)}" if random.choice([True,False]) else None,"opening_hours":random.choice(["08:00-22:00","09:00-23:00","24 hours","By permission"]),"weather_dependent":vtype in ("Desert Camp","Park","Historic District"),"company":company,"currency":"SAR","status":status or random.choice(["active","active","active","restricted","maintenance","closed"]),"notes":random.choice(["","Great photo spots","Historic area","Shaded route","Night friendly"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hunt Package")
    def generate_hunt_package(self,company=None,name=None,theme=None,duration_minutes=None,max_players=None,price_per_player=None,status=None,overrides=None):
        """Generates a hunt package with theme, duration, player limits, clue count, price and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``theme`` (default ``None``): Optional theme value; the default or a generated value is used when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``max_players`` (default ``None``): Maximum allowed value for max players.
        - ``price_per_player`` (default ``None``): Optional price per player value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``package_id``, ``package_code``, ``company_id``, ``name``, ``theme``, ``duration_minutes``, ``min_players``, ``max_players``, ``clues_count``, ``clue_types``, ``difficulty``, ``language``, ``app_version``, ``prize_pack``, ``photo_challenge``, ``customizable``, ``price_per_player``, ``group_discount_percent``, ``extra_clue_pack_price``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hunt Package |
        """
        company=company or self.generate_hunt_company(); theme=theme or random.choice(company.get("themes",self.THEMES)); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,90,120,150,180]); maxp=int(max_players) if max_players is not None else random.choice([6,10,15,20,30]); price=float(price_per_player) if price_per_player is not None else round(float(company.get("base_price_per_player",80.0))*random.uniform(0.85,1.25),2)
        record={"package_id":f"shp_{secrets.token_hex(4)}","package_code":f"PKG-{random.randint(1000,9999)}","company_id":company.get("company_id"),"name":name or f"{theme} Package","theme":theme,"duration_minutes":dur,"min_players":int(company.get("min_players",4) or 4),"max_players":maxp,"clues_count":random.randint(8,30),"clue_types":random.sample(company.get("clue_types",self.CLUE_TYPES),k=min(len(company.get("clue_types",self.CLUE_TYPES)), random.randint(2,4))),"difficulty":random.choice(["Easy","Easy","Medium","Hard"]),"language":random.choice(["Arabic","English","Bilingual"]),"app_version":random.choice(["Standard","Premium","Offline Kit"]),"prize_pack":random.choice([True,True,False]),"photo_challenge":random.choice([True,True,False]),"customizable":random.choice([True,True,False]),"price_per_player":price,"group_discount_percent":random.choice([5,10,15]),"extra_clue_pack_price":round(random.uniform(20,80),2),"company":company,"currency":"SAR","status":status or random.choice(["active","active","active","seasonal","archived"]),"notes":random.choice(["","Best seller","Great for teams","Kids friendly","Photo challenges"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hunt Customer")
    def generate_hunt_customer(self,company=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates a hunt customer with type, contact, preferences, history and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``company_id``, ``name``, ``email``, ``phone``, ``customer_type``, ``city``, ``district``, ``preferred_theme``, ``preferred_language``, ``group_size``, ``bookings_count``, ``lifetime_spend``, ``loyalty_points``, ``referred_by``, ``company``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hunt Customer |
        """
        company=company or self.generate_hunt_company(); name=name or self._person()
        record={"customer_id":f"shcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","company_id":company.get("company_id"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","customer_type":customer_type or random.choice(["Individual","Family","Corporate","School","Tour Group","Birthday Party","Team Building"]),"city":random.choice(self.CITIES),"district":random.choice(self.DISTRICTS),"preferred_theme":random.choice(company.get("themes",self.THEMES)),"preferred_language":random.choice(["Arabic","English","Bilingual"]),"group_size":random.choice([4,6,10,15,20,30,50,100]),"bookings_count":random.randint(1,60),"lifetime_spend":round(random.uniform(100,25000),2),"loyalty_points":random.randint(0,1200),"referred_by":random.choice(["Instagram","Google","Friend","School","Company","Event Planner"]),"company":company,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Corporate account","School trip","Repeat customer","Loves night hunts"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hunt Booking")
    def generate_hunt_booking(self,company=None,package=None,venue=None,customer=None,booking_date=None,players=None,extra_clue_packs=None,discount_percent=None,status=None,overrides=None):
        """Generates a hunt booking with players, extras, discount, VAT, total, deposit and balance.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``players`` (default ``None``): Optional players value; the default or a generated value is used when omitted.
        - ``extra_clue_packs`` (default ``None``): Optional extra clue packs value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``company_id``, ``package_id``, ``package_name``, ``venue_id``, ``venue_name``, ``customer_id``, ``customer_name``, ``date``, ``start_time``, ``duration_minutes``, ``players``, ``extra_clue_packs``, ``base_amount``, ``extra_clue_pack_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``deposit``, ``balance``, ``language``, ``custom_theme``, ``photo_package``, ``cake_addon``, ``payment_method``, ``paid``, ``company``, ``package``, ``venue``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hunt Booking |
        """
        company=company or self.generate_hunt_company(); package=package or self.generate_hunt_package(company=company); venue=venue or self.generate_hunt_venue(company=company); customer=customer or self.generate_hunt_customer(company=company); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); count=int(players) if players is not None else random.randint(int(package.get("min_players",4) or 4),int(package.get("max_players",10) or 10)); extras=int(extra_clue_packs) if extra_clue_packs is not None else random.choice([0,0,1,2]); base=round(count*float(package.get("price_per_player",80.0)),2); extra_cost=round(extras*float(package.get("extra_clue_pack_price",40.0)),2); sub=round(base+extra_cost,2); dp=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2); total=round(sub-disc+vat,2)
        record={"booking_id":f"shb_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"package_id":package.get("package_id"),"package_name":package.get("name"),"venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:00","14:00","16:00","17:00","19:00"]),"duration_minutes":package.get("duration_minutes"),"players":count,"extra_clue_packs":extras,"base_amount":base,"extra_clue_pack_cost":extra_cost,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":total,"deposit":round(total*0.3,2),"balance":round(total-round(total*0.3,2),2),"language":package.get("language"),"custom_theme":random.choice([True,False]),"photo_package":random.choice([True,False]),"cake_addon":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Online"]),"paid":random.choice([True,True,False]),"company":company,"package":package,"venue":venue,"customer":customer,"currency":"SAR","status":status or random.choice(["enquiry","pending","confirmed","confirmed","completed","cancelled"]),"notes":random.choice(["","Deposit received","Custom theme requested","Birthday party","Corporate event"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hunt Team")
    def generate_hunt_team(self,company=None,booking=None,customer=None,name=None,captain_name=None,players=None,status=None,overrides=None):
        """Generates a hunt team with name, captain, players, score and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``captain_name`` (default ``None``): Optional captain name override; a realistic value is chosen when omitted.
        - ``players`` (default ``None``): Optional players value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``team_id``, ``team_code``, ``company_id``, ``booking_id``, ``customer_id``, ``name``, ``captain_name``, ``players``, ``members_names``, ``kit_color``, ``score``, ``clues_solved``, ``penalties``, ``start_time``, ``finish_time``, ``rank``, ``prize_won``, ``photo_taken``, ``company``, ``booking``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hunt Team |
        """
        company=company or self.generate_hunt_company(); booking=booking or self.generate_hunt_booking(company=company); customer=customer or booking.get("customer") or self.generate_hunt_customer(company=company); name=name or random.choice(["Team Falcon","Desert Wolves","Puzzle Pros","Golden Clues","Detectives","Explorers","Clue Masters","Treasure Hunters"]); count=int(players) if players is not None else random.randint(2,8)
        record={"team_id":f"shteam_{secrets.token_hex(4)}","team_code":f"TEAM-{random.randint(1000,9999)}","company_id":company.get("company_id"),"booking_id":booking.get("booking_id"),"customer_id":customer.get("customer_id"),"name":name,"captain_name":captain_name or self._person(),"players":count,"members_names":[self._person() for _ in range(count)],"kit_color":random.choice(["Red","Blue","Green","Yellow","Purple","Orange","Black"]),"score":random.randint(0,1000),"clues_solved":random.randint(0,25),"penalties":random.randint(0,5),"start_time":random.choice(["09:05","10:05","14:05","16:05"]),"finish_time":random.choice(["10:45","11:50","15:45","17:45"]),"rank":random.randint(1,12),"prize_won":random.choice(["None","None","Small Prize","Runner Up","Winner"]),"photo_taken":random.choice([True,True,False]),"company":company,"booking":booking,"customer":customer,"currency":"SAR","status":status or random.choice(["registered","active","finished","finished","disqualified"]),"notes":random.choice(["","Solved all clues","Team spirit award","Fastest team","Needs extra kit"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hunt Clue")
    def generate_hunt_clue(self,company=None,package=None,clue_type=None,clue_text=None,points=None,station_number=None,status=None,overrides=None):
        """Generates a hunt clue with type, text, points, station, location hint and status.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``package`` (default ``None``): Optional lesson package name override.
        - ``clue_type`` (default ``None``): Optional clue type override; a realistic value is chosen when omitted.
        - ``clue_text`` (default ``None``): Optional clue text override; generated when omitted.
        - ``points`` (default ``None``): Optional points value; the default or a generated value is used when omitted.
        - ``station_number`` (default ``None``): Optional station number value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clue_id``, ``clue_code``, ``company_id``, ``package_id``, ``package_name``, ``station_number``, ``clue_type``, ``clue_text``, ``location_hint``, ``latitude``, ``longitude``, ``points``, ``time_limit_minutes``, ``requires_photo``, ``requires_scan``, ``answer``, ``hint_available``, ``indoor``, ``difficulty``, ``company``, ``package``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hunt Clue |
        """
        company=company or self.generate_hunt_company(); package=package or self.generate_hunt_package(company=company); ctype=clue_type or random.choice(package.get("clue_types",self.CLUE_TYPES)); pts=int(points) if points is not None else random.choice([10,20,30,40,50]); station=int(station_number) if station_number is not None else random.randint(1,30)
        record={"clue_id":f"shcl_{secrets.token_hex(4)}","clue_code":f"CLUE-{station:02d}-{random.randint(10,99)}","company_id":company.get("company_id"),"package_id":package.get("package_id"),"package_name":package.get("name"),"station_number":station,"clue_type":ctype,"clue_text":clue_text or random.choice(["Find the oldest door","Count the arches","What is written on the plaque?","Take a team photo","Find the hidden symbol","Solve the riddle"]),"location_hint":random.choice(["Near main entrance","By the fountain","Second floor","Corner shop","Behind the statue","Opposite the cafe"]),"latitude":round(random.uniform(21.0,25.0),6),"longitude":round(random.uniform(39.0,47.0),6),"points":pts,"time_limit_minutes":random.choice([5,10,15,20]),"requires_photo":ctype in ("Photo Challenge",) or random.choice([True,False]),"requires_scan":ctype=="QR Code","answer":random.choice(["CAT","12","Blue Door","1985","Falcon","North"]),"hint_available":random.choice([True,True,False]),"indoor":random.choice([True,False]),"difficulty":random.choice(["Easy","Medium","Hard"]),"company":company,"package":package,"currency":"SAR","status":status or random.choice(["active","active","active","draft","archived"]),"notes":random.choice(["","Great photo spot","Hidden gem","Tricky riddle","Kids friendly"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hunt Session")
    def generate_hunt_session(self,company=None,booking=None,game_master=None,venue=None,session_date=None,duration_minutes=None,teams_count=None,status=None,overrides=None):
        """Generates a hunt session with game master, venue, teams, extra costs, VAT and total.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``game_master`` (default ``None``): Optional game master value; the default or a generated value is used when omitted.
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``teams_count`` (default ``None``): Optional number of teams items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``company_id``, ``booking_id``, ``customer_id``, ``customer_name``, ``game_master_id``, ``game_master_name``, ``venue_id``, ``venue_name``, ``date``, ``start_time``, ``duration_minutes``, ``teams_count``, ``players``, ``clues_solved``, ``hints_given``, ``extra_kit_cost``, ``vat_percent``, ``vat_amount``, ``total``, ``weather``, ``incident_reported``, ``photos_count``, ``live_leaderboard``, ``prizes_awarded``, ``company``, ``booking``, ``game_master``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hunt Session |
        """
        company=company or self.generate_hunt_company(); booking=booking or self.generate_hunt_booking(company=company); gm=game_master or self.generate_hunt_game_master(company=company); venue=venue or booking.get("venue") or self.generate_hunt_venue(company=company); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else int(booking.get("duration_minutes",90) or 90); teams=int(teams_count) if teams_count is not None else max(1,int(booking.get("players",8) or 8)//4); extras=round(random.choice([0,0,100,250,500]),2); vat=round(extras*0.15,2)
        record={"session_id":f"shs_{secrets.token_hex(4)}","session_code":f"SES-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","company_id":company.get("company_id"),"booking_id":booking.get("booking_id"),"customer_id":booking.get("customer_id"),"customer_name":booking.get("customer_name"),"game_master_id":gm.get("game_master_id"),"game_master_name":gm.get("name"),"venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"date":day.isoformat(),"start_time":booking.get("start_time"),"duration_minutes":dur,"teams_count":teams,"players":booking.get("players"),"clues_solved":random.randint(0,int(booking.get("package",{}).get("clues_count",10) or 10)),"hints_given":random.randint(0,8),"extra_kit_cost":extras,"vat_percent":15.0,"vat_amount":vat,"total":round(extras+vat,2),"weather":random.choice(["Clear","Hot","Windy","Cloudy","Light Rain"]),"incident_reported":random.choice([False,False,False,True]),"photos_count":random.randint(5,80),"live_leaderboard":random.choice([True,True,False]),"prizes_awarded":random.choice([True,True,False]),"company":company,"booking":booking,"game_master":gm,"venue":venue,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Great feedback","Smooth session","Photo package sold","Weather held"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hunt Invoice")
    def generate_hunt_invoice(self,company=None,booking=None,session=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled hunt invoice from bookings and session extras.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``company_id``, ``company_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``company``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hunt Invoice |
        """
        company=company or self.generate_hunt_company(); items=[]
        if booking: items.append({"description":f"Hunt booking: {booking.get('package_name','')} ({booking.get('players',0)} players)","quantity":1,"unit_price":float(booking.get("subtotal",0.0))})
        if session and float(session.get("extra_kit_cost",0.0) or 0.0)>0: items.append({"description":"Session extra kit/add-ons","quantity":1,"unit_price":float(session.get("extra_kit_cost",0.0))})
        if not items: items.append({"description":"Scavenger hunt package","quantity":1,"unit_price":float(company.get("base_price_per_player",80.0))*4})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"shi_{secrets.token_hex(4)}","invoice_number":f"INV-HNT-{random.randint(100000,999999)}","company_id":company.get("company_id"),"company_name":company.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Cash"]),"company":company,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Booking included","Extras included","Group discount applied"])}
        return self._merge_overrides(record,overrides)
