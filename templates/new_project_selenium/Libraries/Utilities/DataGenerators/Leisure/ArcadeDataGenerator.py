import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class ArcadeDataGenerator:
    """Robot Framework library for arcade test data: arcades, technicians, customers, games, game cards, party packages, tournaments, prize redemptions, visits and invoices.

    Generators are dynamic, derive card totals from tokens and bonuses, party and visit costs from duration and players, tournament entry totals, prize values from tickets and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${arcade}= | Generate Arcade | city=Riyadh |
    | ${card}= | Generate Arcade Card | tokens=200 |
    | ${party}= | Generate Arcade Party Package | guests=12 | hours=2 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    GAME_TYPES=["Racing","Shooter","Puzzle","Fighting","Dance","Basketball","Air Hockey","Pinball","Claw Machine","VR","Bowling","Rhythm","Sports","Action"]
    PRIZE_TIERS=["Small","Medium","Large","Premium","Plush","Electronics","Collectible","Candy"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    ARCADES=["Pixel Play","Al Noor Arcade","GameZone","Fun Factory","Tomorrowland","PlayHub","Crescent Arcade","Retro Arena"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(ArcadeDataGenerator.NAMES)} {random.choice(ArcadeDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Arcade Game Types")
    def get_arcade_game_types(self):
        """Returns supported arcade game types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Arcade Game Types |
        """
        return list(self.GAME_TYPES)
    @keyword("Get Arcade Prize Tiers")
    def get_arcade_prize_tiers(self):
        """Returns supported arcade prize tiers.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Arcade Prize Tiers |
        """
        return list(self.PRIZE_TIERS)
    @keyword("Generate Arcade")
    def generate_arcade(self,name=None,city=None,status=None,overrides=None):
        """Generates an arcade with machines, games, prizes, party rooms, services and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``arcade_id``, ``arcade_code``, ``name``, ``owner_name``, ``manager_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``machines_count``, ``game_types``, ``prize_tiers``, ``party_rooms``, ``vr_zone``, ``bowling_lanes``, ``claw_machines``, ``ticket_system``, ``card_system``, ``snack_bar``, ``birthday_parties``, ``tournaments``, ``prize_shop``, ``max_capacity``, ``token_price``, ``hourly_rate``, ``party_rate_per_guest_hour``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Arcade |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.ARCADES)} {city}"
        record={"arcade_id":f"arc_{secrets.token_hex(4)}","arcade_code":f"ARC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"manager_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"play_{secrets.token_hex(3)}@arcade.example.sa","website":f"https://www.arcade_{secrets.token_hex(2)}.example.sa","machines_count":random.randint(10,180),"game_types":random.sample(self.GAME_TYPES,k=random.randint(5,10)),"prize_tiers":random.sample(self.PRIZE_TIERS,k=random.randint(4,7)),"party_rooms":random.randint(0,6),"vr_zone":random.choice([True,True,False]),"bowling_lanes":random.randint(0,12),"claw_machines":random.randint(0,20),"ticket_system":True,"card_system":True,"snack_bar":random.choice([True,True,False]),"birthday_parties":random.choice([True,True,True]),"tournaments":random.choice([True,True,False]),"prize_shop":random.choice([True,True,False]),"max_capacity":random.choice([80,120,200,300,500]),"token_price":round(random.uniform(1.0,3.0),2),"hourly_rate":round(random.uniform(20,80),2),"party_rate_per_guest_hour":round(random.uniform(20,65),2),"opening_hours":random.choice(["10:00-23:00","11:00-00:00","12:00-01:00","Weekends 10:00-02:00"]),"staff_count":random.randint(5,80),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1800),"currency":"SAR","status":status or random.choice(["open","open","busy","event","maintenance","closed"]),"notes":random.choice(["","Birthday parties","Ticket prizes","VR zone","Family friendly"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Arcade Technician")
    def generate_arcade_technician(self,arcade=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an arcade technician with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``technician_id``, ``technician_code``, ``arcade_id``, ``arcade_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``machines_maintained``, ``languages``, ``shift``, ``hourly_rate``, ``rating``, ``arcade``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Arcade Technician |
        """
        arcade=arcade or self.generate_arcade(); name=name or self._person()
        record={"technician_id":f"arct_{secrets.token_hex(4)}","technician_code":f"TECH-{random.randint(10000,99999)}","arcade_id":arcade.get("arcade_id"),"arcade_name":arcade.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@technician.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Arcade Machines","VR Systems","Bowling Lanes","Claw Machines","Ticket Systems","Card Readers","Power Systems","Network Systems","Prize Shop"]),"certifications":random.sample(["Electronics Technician","Electrical Safety","VR Maintenance","Network Basics","First Aid","Machine Calibration"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"machines_maintained":random.randint(10,800),"languages":random.sample(["Arabic","English","Urdu","Hindi","Tagalog"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Night","Rotating"]),"hourly_rate":round(random.uniform(80,280),2),"rating":round(random.uniform(4.1,5.0),1),"arcade":arcade,"currency":"SAR","status":status or random.choice(["active","active","on_duty","repairing","on_leave","inactive"]),"notes":random.choice(["","Electronics expert","VR certified","Fast responder","Preventive maintenance"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Arcade Customer")
    def generate_arcade_customer(self,arcade=None,name=None,customer_type=None,status=None,overrides=None):
        """Generates an arcade customer with type, contact, preferences, loyalty and status.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``customer_type`` (default ``None``): Optional customer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``customer_id``, ``customer_code``, ``arcade_id``, ``name``, ``phone``, ``email``, ``customer_type``, ``city``, ``district``, ``favorite_game``, ``favorite_prize_tier``, ``card_active``, ``card_balance_tokens``, ``tickets_balance``, ``visits_count``, ``lifetime_spend``, ``loyalty_points``, ``birthday_month``, ``party_booked``, ``arcade``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Arcade Customer |
        """
        arcade=arcade or self.generate_arcade(); name=name or self._person()
        record={"customer_id":f"arcu_{secrets.token_hex(4)}","customer_code":f"CUST-{random.randint(100000,999999)}","arcade_id":arcade.get("arcade_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","customer_type":customer_type or random.choice(["Individual","Family","Birthday Party","School Group","Corporate","Youth Club","Tournament Player","VIP"]),"city":arcade.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"favorite_game":random.choice(arcade.get("game_types",self.GAME_TYPES)),"favorite_prize_tier":random.choice(arcade.get("prize_tiers",self.PRIZE_TIERS)),"card_active":random.choice([True,True,False]),"card_balance_tokens":random.randint(0,2000),"tickets_balance":random.randint(0,5000),"visits_count":random.randint(1,100),"lifetime_spend":round(random.uniform(50,12000),2),"loyalty_points":random.randint(0,1500),"birthday_month":random.randint(1,12),"party_booked":random.choice([True,False]),"arcade":arcade,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Birthday party","Tournament player","Prize collector","Family regular"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Arcade Game")
    def generate_arcade_game(self,arcade=None,name=None,game_type=None,tokens_per_play=None,status=None,overrides=None):
        """Generates an arcade game machine with type, token cost, payout tickets, revenue and status.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``game_type`` (default ``None``): Optional game type override; a realistic value is chosen when omitted.
        - ``tokens_per_play`` (default ``None``): Optional tokens per play value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``game_id``, ``game_code``, ``arcade_id``, ``arcade_name``, ``name``, ``game_type``, ``manufacturer``, ``tokens_per_play``, ``token_price``, ``cost_per_play``, ``average_tickets_won``, ``two_player``, ``vr``, ``prize_game``, ``difficulty``, ``location_zone``, ``purchase_price``, ``maintenance_cost_monthly``, ``plays_per_day``, ``revenue_per_day``, ``last_maintenance``, ``condition``, ``arcade``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Arcade Game |
        """
        arcade=arcade or self.generate_arcade(); gtype=game_type or random.choice(arcade.get("game_types",self.GAME_TYPES)); name=name or f"{gtype} Machine {random.randint(1,99)}"; tokens=int(tokens_per_play) if tokens_per_play is not None else random.choice([1,2,3,4,5]); token_price=float(arcade.get("token_price",2.0)); cost_per_play=round(tokens*token_price,2)
        record={"game_id":f"arcg_{secrets.token_hex(4)}","game_code":f"GAME-{random.randint(1000,9999)}","arcade_id":arcade.get("arcade_id"),"arcade_name":arcade.get("name"),"name":name,"game_type":gtype,"manufacturer":random.choice(["Sega","Namco","Raw Thrills","Bandai","Konami","Custom"]),"tokens_per_play":tokens,"token_price":token_price,"cost_per_play":cost_per_play,"average_tickets_won":random.randint(0,80),"two_player":random.choice([True,True,False]),"vr":gtype=="VR","prize_game":gtype in ("Claw Machine","Basketball","Air Hockey"),"difficulty":random.choice(["Easy","Medium","Hard"]),"location_zone":random.choice(["Main Floor","VR Zone","Bowling Area","Kids Zone","Prize Corner"]),"purchase_price":round(random.uniform(5000,120000),2),"maintenance_cost_monthly":round(random.uniform(100,1500),2),"plays_per_day":random.randint(10,350),"revenue_per_day":0.0,"last_maintenance":self._date_from_days(-random.randint(0,90)).isoformat(),"condition":random.choice(["Excellent","Good","Needs Repair"]),"arcade":arcade,"currency":"SAR","status":status or random.choice(["active","active","active","maintenance","out_of_service"]),"notes":random.choice(["","High earner","Popular with kids","New machine","Needs sensor check"])}
        record["revenue_per_day"]=round((cost_per_play*int(record["plays_per_day"]))-(float(record["maintenance_cost_monthly"])/30.0),2)
        return self._merge_overrides(record,overrides)
    @keyword("Generate Arcade Card")
    def generate_arcade_card(self,arcade=None,customer=None,tokens=None,card_date=None,status=None,overrides=None):
        """Generates an arcade game card with tokens, bonus tokens, price per token, VAT and total.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``tokens`` (default ``None``): Optional tokens value; the default or a generated value is used when omitted.
        - ``card_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``card_id``, ``card_number``, ``arcade_id``, ``arcade_name``, ``customer_id``, ``customer_name``, ``date``, ``tokens``, ``bonus_tokens``, ``total_tokens``, ``token_price``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``card_type``, ``expiry_date``, ``reloadable``, ``tickets_balance``, ``payment_method``, ``arcade``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Arcade Card |
        """
        arcade=arcade or self.generate_arcade(); customer=customer or self.generate_arcade_customer(arcade=arcade); count=int(tokens) if tokens is not None else random.choice([50,100,200,500]); unit=float(arcade.get("token_price",2.0)); sub=round(count*unit,2); bonus=round(count*0.1) if count>=200 else (round(count*0.05) if count>=100 else 0); vat=round(sub*0.15,2); day=date.fromisoformat(str(card_date)) if card_date else self._date_from_days(0)
        record={"card_id":f"arcc_{secrets.token_hex(4)}","card_number":f"CARD-{random.randint(100000,999999)}","arcade_id":arcade.get("arcade_id"),"arcade_name":arcade.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"tokens":count,"bonus_tokens":bonus,"total_tokens":count+bonus,"token_price":unit,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"card_type":random.choice(["Standard","VIP","Kids","Party","Birthday"]),"expiry_date":(day+timedelta(days=random.choice([180,365,730]))).isoformat(),"reloadable":True,"tickets_balance":random.randint(0,500),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"arcade":arcade,"customer":customer,"currency":"SAR","status":status or random.choice(["active","active","active","depleted","expired","blocked"]),"notes":random.choice(["","Reloaded online","Bonus tokens added","Gift card","VIP card"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Arcade Party Package")
    def generate_arcade_party_package(self,arcade=None,customer=None,package_name=None,party_date=None,guests=None,hours=None,discount_percent=None,status=None,overrides=None):
        """Generates an arcade party package with guests, hours, add-ons, discount, VAT and total.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``package_name`` (default ``None``): Optional package name override; a realistic value is chosen when omitted.
        - ``party_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``party_id``, ``booking_code``, ``arcade_id``, ``arcade_name``, ``customer_id``, ``customer_name``, ``package_name``, ``date``, ``start_time``, ``duration_hours``, ``guests``, ``room``, ``base_cost``, ``addons_cost``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``tokens_per_guest``, ``pizza_platters``, ``drinks_included``, ``cake_included``, ``decorations``, ``host_included``, ``deposit``, ``arcade``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Arcade Party Package |
        """
        arcade=arcade or self.generate_arcade(); customer=customer or self.generate_arcade_customer(arcade=arcade); pname=package_name or random.choice(["Birthday Bash","Kids Party","School Outing","Corporate Fun","VIP Party","Family Package","Tournament Party"]); day=date.fromisoformat(str(party_date)) if party_date else self._date_from_days(0); count=int(guests) if guests is not None else random.randint(5,30); dur=float(hours) if hours is not None else random.choice([1.5,2.0,2.5,3.0]); rate=float(arcade.get("party_rate_per_guest_hour",35.0)); base=round(count*dur*rate,2); addons=round(random.choice([0,50,100,200,350]),2); sub=round(base+addons,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=10 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"party_id":f"arcp_{secrets.token_hex(4)}","booking_code":f"PARTY-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","arcade_id":arcade.get("arcade_id"),"arcade_name":arcade.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"package_name":pname,"date":day.isoformat(),"start_time":random.choice(["11:00","12:00","13:00","14:00","15:00","16:00","17:00","18:00"]),"duration_hours":dur,"guests":count,"room":random.choice(["Party Room 1","Party Room 2","VIP Room","Main Floor"]),"base_cost":base,"addons_cost":addons,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"tokens_per_guest":random.choice([20,30,50,80,100]),"pizza_platters":random.randint(1,4),"drinks_included":random.choice([True,True,False]),"cake_included":random.choice([True,True,False]),"decorations":random.choice([True,True,False]),"host_included":random.choice([True,True,False]),"deposit":round((sub-disc+vat)*0.3,2),"arcade":arcade,"customer":customer,"currency":"SAR","status":status or random.choice(["enquiry","pending","confirmed","confirmed","completed","cancelled"]),"notes":random.choice(["","Birthday cake requested","Party room reserved","Deposit received","Host assigned"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Arcade Tournament")
    def generate_arcade_tournament(self,arcade=None,name=None,game_type=None,start_date=None,days=None,players=None,entry_fee=None,status=None,overrides=None):
        """Generates an arcade tournament with game type, dates, players, entry fees, prize pool and status.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``game_type`` (default ``None``): Optional game type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``players`` (default ``None``): Optional players value; the default or a generated value is used when omitted.
        - ``entry_fee`` (default ``None``): Optional entry fee value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``arcade_id``, ``arcade_name``, ``name``, ``game_type``, ``start_date``, ``end_date``, ``days``, ``players_count``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``prize_tiers``, ``sponsor``, ``streamed``, ``arcade``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Arcade Tournament |
        """
        arcade=arcade or self.generate_arcade(); gtype=game_type or random.choice(arcade.get("game_types",self.GAME_TYPES)); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(days) if days is not None else random.choice([1,1,2]); count=int(players) if players is not None else random.choice([16,32,64,128]); fee=float(entry_fee) if entry_fee is not None else round(random.uniform(20,150),2); total_fees=round(fee*count,2)
        record={"tournament_id":f"arctn_{secrets.token_hex(4)}","tournament_code":f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","arcade_id":arcade.get("arcade_id"),"arcade_name":arcade.get("name"),"name":name or f"{gtype} {random.choice(['Open','Weekend','Championship','Community','Youth'])} Tournament","game_type":gtype,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur-1)).isoformat(),"days":dur,"players_count":count,"entry_fee":fee,"total_entry_fees":total_fees,"prize_pool":round(total_fees*0.5,2),"prize_tiers":len(self.PRIZE_TIERS),"sponsor":random.choice(["None","Gaming Store","Snack Bar","Local Brand","Game Publisher"]),"streamed":random.choice([True,False]),"arcade":arcade,"currency":"SAR","status":status or random.choice(["planned","registration_open","in_progress","completed","cancelled"]),"notes":random.choice(["","Ranking event","Trophies awarded","Live stream","Free entry for winners"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Arcade Prize Redemption")
    def generate_arcade_prize_redemption(self,arcade=None,customer=None,prize_name=None,prize_tier=None,tickets_redeemed=None,redemption_date=None,status=None,overrides=None):
        """Generates a prize redemption with ticket cost, prize value, VAT and total.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``prize_name`` (default ``None``): Optional prize name override; a realistic value is chosen when omitted.
        - ``prize_tier`` (default ``None``): Optional prize tier value; the default or a generated value is used when omitted.
        - ``tickets_redeemed`` (default ``None``): Optional tickets redeemed value; the default or a generated value is used when omitted.
        - ``redemption_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``redemption_id``, ``redemption_code``, ``arcade_id``, ``customer_id``, ``customer_name``, ``date``, ``prize_name``, ``prize_tier``, ``tickets_redeemed``, ``tickets_remaining``, ``prize_value``, ``vat_percent``, ``vat_amount``, ``total``, ``stock_remaining``, ``handled_by``, ``gift_wrapped``, ``arcade``, ``customer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Arcade Prize Redemption |
        """
        arcade=arcade or self.generate_arcade(); customer=customer or self.generate_arcade_customer(arcade=arcade); tier=prize_tier or random.choice(arcade.get("prize_tiers",self.PRIZE_TIERS)); pname=prize_name or random.choice(["Plush Toy","Keychain","Board Game","Headphones","Mini Fan","Candy Bag","Toy Car","Water Bottle"]); tickets=int(tickets_redeemed) if tickets_redeemed is not None else random.choice([100,250,500,1000,2500]); day=date.fromisoformat(str(redemption_date)) if redemption_date else self._date_from_days(0); value=round(tickets*0.05,2); vat=round(value*0.15,2)
        record={"redemption_id":f"arcpr_{secrets.token_hex(4)}","redemption_code":f"RED-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","arcade_id":arcade.get("arcade_id"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"date":day.isoformat(),"prize_name":pname,"prize_tier":tier,"tickets_redeemed":tickets,"tickets_remaining":max(0,int(customer.get("tickets_balance",0) or 0)-tickets),"prize_value":value,"vat_percent":15.0,"vat_amount":vat,"total":round(value+vat,2),"stock_remaining":random.randint(0,50),"handled_by":self._person(),"gift_wrapped":random.choice([True,False]),"arcade":arcade,"customer":customer,"currency":"SAR","status":status or random.choice(["requested","approved","handed_over","completed","cancelled"]),"notes":random.choice(["","Picked at counter","Gift wrapped","Stock replenished","VIP redemption"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Arcade Visit")
    def generate_arcade_visit(self,arcade=None,customer=None,card=None,visit_date=None,duration_minutes=None,players=None,status=None,overrides=None):
        """Generates an arcade visit with players, duration, play cost, snacks, VAT and total.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``customer`` (default ``None``): Optional customer value; the default or a generated value is used when omitted.
        - ``card`` (default ``None``): Optional card value; the default or a generated value is used when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``players`` (default ``None``): Optional players value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visit_id``, ``visit_code``, ``arcade_id``, ``arcade_name``, ``customer_id``, ``customer_name``, ``card_id``, ``date``, ``start_time``, ``duration_minutes``, ``players``, ``games_played``, ``tokens_spent``, ``play_cost``, ``snacks_cost``, ``vat_percent``, ``vat_amount``, ``total``, ``party_room_used``, ``prize_redeemed``, ``arcade``, ``customer``, ``card``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Arcade Visit |
        """
        arcade=arcade or self.generate_arcade(); customer=customer or self.generate_arcade_customer(arcade=arcade); card=card or self.generate_arcade_card(arcade=arcade,customer=customer); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,90,120,180,240]); count=int(players) if players is not None else random.randint(1,6); rate=float(arcade.get("hourly_rate",45.0)); base=round(rate*(dur/60.0)*count,2); snacks=round(random.choice([0,15,25,40,60,90]),2); vat=round((base+snacks)*0.15,2)
        record={"visit_id":f"arcv_{secrets.token_hex(4)}","visit_code":f"VIS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","arcade_id":arcade.get("arcade_id"),"arcade_name":arcade.get("name"),"customer_id":customer.get("customer_id"),"customer_name":customer.get("name"),"card_id":card.get("card_id"),"date":day.isoformat(),"start_time":random.choice(["11:00","12:00","14:00","16:00","17:00","18:00","19:00"]),"duration_minutes":dur,"players":count,"games_played":random.randint(1,25),"tokens_spent":random.randint(0,int(card.get("total_tokens",100) or 100)),"play_cost":base,"snacks_cost":snacks,"vat_percent":15.0,"vat_amount":vat,"total":round(base+snacks+vat,2),"party_room_used":random.choice([True,False]),"prize_redeemed":random.choice([True,False]),"arcade":arcade,"customer":customer,"card":card,"currency":"SAR","status":status or random.choice(["checked_in","active","completed","completed","completed","cancelled"]),"notes":random.choice(["","Family visit","Birthday group","Tournament practice","Snack bar order"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Arcade Invoice")
    def generate_arcade_invoice(self,arcade=None,card=None,party_package=None,tournament=None,visit=None,prize_redemption=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled arcade invoice from cards, parties, tournaments, visits and prize redemptions.

        Arguments:
        - ``arcade`` (default ``None``): Optional arcade value; the default or a generated value is used when omitted.
        - ``card`` (default ``None``): Optional card value; the default or a generated value is used when omitted.
        - ``party_package`` (default ``None``): Optional party package value; the default or a generated value is used when omitted.
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``visit`` (default ``None``): Optional visit value; the default or a generated value is used when omitted.
        - ``prize_redemption`` (default ``None``): Optional prize redemption value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``arcade_id``, ``arcade_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``arcade``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Arcade Invoice |
        """
        arcade=arcade or self.generate_arcade(); items=[]
        if card: items.append({"description":f"Game card: {card.get('total_tokens',0)} tokens","quantity":1,"unit_price":float(card.get("subtotal",0.0))})
        if party_package: items.append({"description":f"Party package: {party_package.get('package_name','')}","quantity":1,"unit_price":float(party_package.get("subtotal",0.0))})
        if tournament: items.append({"description":f"Tournament entry: {tournament.get('name','')}","quantity":1,"unit_price":float(tournament.get("entry_fee",0.0))})
        if visit: items.append({"description":f"Arcade visit ({visit.get('players',0)} players)","quantity":1,"unit_price":float(visit.get("play_cost",0.0))+float(visit.get("snacks_cost",0.0))})
        if prize_redemption: items.append({"description":f"Prize: {prize_redemption.get('prize_name','')}","quantity":1,"unit_price":float(prize_redemption.get("prize_value",0.0))})
        if not items: items.append({"description":"Arcade game tokens","quantity":1,"unit_price":float(arcade.get("token_price",2.0))*10})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"arci_{secrets.token_hex(4)}","invoice_number":f"INV-ARC-{random.randint(100000,999999)}","arcade_id":arcade.get("arcade_id"),"arcade_name":arcade.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"arcade":arcade,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Party included","Card reload included","Prize redemption included"])}
        return self._merge_overrides(record,overrides)
