import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class BingoHallDataGenerator:
    """Robot Framework library for bingo-hall test data: halls, callers, players, sessions, card purchases, ticket orders, food orders, memberships, prize payouts and invoices.

    Generators are dynamic, derive session ticket sales and prize pools, card and ticket order totals, food service charges, membership discounts, prize payouts and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${hall}= | Generate Bingo Hall | city=Riyadh |
    | ${cards}= | Generate Bingo Card Purchase | cards_count=6 |
    | ${session}= | Generate Bingo Session | tickets_sold=80 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    GAME_TYPES=["75-Ball","90-Ball","Speed Bingo","Pattern Bingo","Jackpot","Family Bingo","Charity Bingo","Late Night"]
    PRIZE_TIERS=["Small","Medium","Large","Jackpot","Special","Cash","Voucher"]
    TIERS={"Regular":150.0,"Family":280.0,"VIP":650.0,"Student":100.0,"Senior":100.0,"Corporate":1500.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    HALLS=["Lucky Bingo","Al Noor Bingo Hall","Number Nine","Crescent Bingo","Falcon Hall","Golden Balls","Oasis Bingo","Royal Bingo"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(BingoHallDataGenerator.NAMES)} {random.choice(BingoHallDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Bingo Game Types")
    def get_bingo_game_types(self):
        """Returns supported bingo game types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bingo Game Types |
        """
        return list(self.GAME_TYPES)
    @keyword("Get Bingo Prize Tiers")
    def get_bingo_prize_tiers(self):
        """Returns supported bingo prize tiers.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Bingo Prize Tiers |
        """
        return list(self.PRIZE_TIERS)
    @keyword("Generate Bingo Hall")
    def generate_bingo_hall(self,name=None,city=None,status=None,overrides=None):
        """Generates a bingo hall with seating, callers, games, prize shop, café and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``hall_id``, ``hall_code``, ``name``, ``owner_name``, ``hall_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``seats_count``, ``callers_count``, ``game_types``, ``prize_tiers``, ``smoke_free``, ``family_sessions``, ``electronic_cards``, ``paper_cards``, ``prize_shop``, ``cafe``, ``parking_spaces``, ``card_price``, ``ticket_price``, ``food_price``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bingo Hall |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.HALLS)} {city}"
        record={"hall_id":f"bgh_{secrets.token_hex(4)}","hall_code":f"BGO-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"hall_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"play_{secrets.token_hex(3)}@bingo.example.sa","website":f"https://www.bingo_{secrets.token_hex(2)}.example.sa","seats_count":random.choice([80,120,150,200,300,500]),"callers_count":random.randint(1,12),"game_types":random.sample(self.GAME_TYPES,k=random.randint(4,8)),"prize_tiers":random.sample(self.PRIZE_TIERS,k=random.randint(3,6)),"smoke_free":True,"family_sessions":random.choice([True,True,False]),"electronic_cards":random.choice([True,True,False]),"paper_cards":random.choice([True,True,True]),"prize_shop":random.choice([True,True,False]),"cafe":random.choice([True,True,False]),"parking_spaces":random.randint(10,250),"card_price":round(random.uniform(3,10),2),"ticket_price":round(random.uniform(15,45),2),"food_price":round(random.uniform(8,25),2),"opening_hours":random.choice(["16:00-01:00","17:00-02:00","12:00-23:00","Weekends 14:00-02:00"]),"staff_count":random.randint(5,80),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"currency":"SAR","status":status or random.choice(["open","open","busy","session","maintenance","closed"]),"notes":random.choice(["","Family sessions","Electronic cards","Jackpot nights","Free parking"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bingo Caller")
    def generate_bingo_caller(self,hall=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a bingo caller with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``hall`` (default ``None``): Optional hall value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``caller_id``, ``caller_code``, ``hall_id``, ``hall_name``, ``name``, ``email``, ``phone``, ``specialty``, ``experience_years``, ``calls_per_minute``, ``languages``, ``voice_style``, ``shifts``, ``sessions_called``, ``hourly_rate``, ``rating``, ``hall``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bingo Caller |
        """
        hall=hall or self.generate_bingo_hall(); name=name or self._person()
        record={"caller_id":f"bgcl_{secrets.token_hex(4)}","caller_code":f"CALLER-{random.randint(10000,99999)}","hall_id":hall.get("hall_id"),"hall_name":hall.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@caller.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["75-Ball","90-Ball","Speed Bingo","Jackpot","Family Bingo","Charity Bingo","Late Night"]),"experience_years":random.randint(1,25),"calls_per_minute":random.randint(15,45),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"voice_style":random.choice(["Energetic","Calm","Humorous","Classic"]),"shifts":random.sample(["Afternoon","Evening","Late Night","Weekend"],k=random.randint(1,3)),"sessions_called":random.randint(20,2500),"hourly_rate":round(random.uniform(80,260),2),"rating":round(random.uniform(4.1,5.0),1),"hall":hall,"currency":"SAR","status":status or random.choice(["active","active","on_stage","on_leave","training","inactive"]),"notes":random.choice(["","Jackpot specialist","Funny caller","Bilingual","Family friendly"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bingo Player")
    def generate_bingo_player(self,hall=None,name=None,player_type=None,status=None,overrides=None):
        """Generates a bingo player with type, preferences, balances, history and status.

        Arguments:
        - ``hall`` (default ``None``): Optional hall value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``player_type`` (default ``None``): Optional player type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``hall_id``, ``name``, ``phone``, ``email``, ``player_type``, ``city``, ``district``, ``favorite_game``, ``favorite_prize_tier``, ``lucky_number``, ``card_active``, ``tickets_balance``, ``visits_count``, ``wins_count``, ``lifetime_spend``, ``loyalty_points``, ``birthday_month``, ``hall``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bingo Player |
        """
        hall=hall or self.generate_bingo_hall(); name=name or self._person()
        record={"player_id":f"bgpl_{secrets.token_hex(4)}","player_code":f"PLR-{random.randint(100000,999999)}","hall_id":hall.get("hall_id"),"name":name,"phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@player.example.sa","player_type":player_type or random.choice(["Regular","Family","VIP","Student","Senior","Tournament Player","Casual"]),"city":hall.get("city",random.choice(self.CITIES)),"district":random.choice(self.DISTRICTS),"favorite_game":random.choice(hall.get("game_types",self.GAME_TYPES)),"favorite_prize_tier":random.choice(hall.get("prize_tiers",self.PRIZE_TIERS)),"lucky_number":random.randint(1,90),"card_active":random.choice([True,True,False]),"tickets_balance":random.randint(0,1200),"visits_count":random.randint(1,120),"wins_count":random.randint(0,40),"lifetime_spend":round(random.uniform(50,9000),2),"loyalty_points":random.randint(0,1500),"birthday_month":random.randint(1,12),"hall":hall,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Lucky regular","Family player","Jackpot winner","Electronic cards"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bingo Session")
    def generate_bingo_session(self,hall=None,caller=None,session_date=None,game_type=None,tickets_sold=None,status=None,overrides=None):
        """Generates a bingo session with ticket sales, prize pool, house share, VAT and total.

        Arguments:
        - ``hall`` (default ``None``): Optional hall value; the default or a generated value is used when omitted.
        - ``caller`` (default ``None``): Optional caller value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``game_type`` (default ``None``): Optional game type override; a realistic value is chosen when omitted.
        - ``tickets_sold`` (default ``None``): Optional tickets sold value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``hall_id``, ``hall_name``, ``caller_id``, ``caller_name``, ``date``, ``start_time``, ``game_type``, ``tickets_total``, ``tickets_sold``, ``ticket_price``, ``ticket_sales``, ``prize_pool``, ``house_share``, ``games_played``, ``jackpot_rollover``, ``vat_percent``, ``vat_amount``, ``total``, ``hall``, ``caller``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bingo Session |
        """
        hall=hall or self.generate_bingo_hall(); caller=caller or self.generate_bingo_caller(hall=hall); gtype=game_type or random.choice(hall.get("game_types",self.GAME_TYPES)); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); sold=int(tickets_sold) if tickets_sold is not None else random.randint(20,300); price=float(hall.get("ticket_price",25.0)); sales=round(sold*price,2); pool=round(sales*0.5,2); house=round(sales-pool,2); vat=round(sales*0.15,2)
        record={"session_id":f"bgs_{secrets.token_hex(4)}","session_code":f"SES-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","hall_id":hall.get("hall_id"),"hall_name":hall.get("name"),"caller_id":caller.get("caller_id"),"caller_name":caller.get("name"),"date":day.isoformat(),"start_time":random.choice(["17:00","18:00","19:00","20:00","21:00","22:00"]),"game_type":gtype,"tickets_total":sold,"tickets_sold":sold,"ticket_price":price,"ticket_sales":sales,"prize_pool":pool,"house_share":house,"games_played":random.randint(3,12),"jackpot_rollover":random.choice([True,False]),"vat_percent":15.0,"vat_amount":vat,"total":round(sales+vat,2),"hall":hall,"caller":caller,"currency":"SAR","status":status or random.choice(["scheduled","doors_open","in_progress","completed","completed","cancelled"]),"notes":random.choice(["","Jackpot night","Family session","Speed rounds","Sold out"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bingo Card Purchase")
    def generate_bingo_card_purchase(self,hall=None,player=None,cards_count=None,purchase_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a bingo card purchase with card count, discount, VAT and total.

        Arguments:
        - ``hall`` (default ``None``): Optional hall value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``cards_count`` (default ``None``): Optional number of cards items; randomized when omitted.
        - ``purchase_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``purchase_id``, ``purchase_code``, ``hall_id``, ``player_id``, ``player_name``, ``date``, ``cards_count``, ``card_type``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``lucky_dabber_included``, ``electronic_device``, ``payment_method``, ``hall``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bingo Card Purchase |
        """
        hall=hall or self.generate_bingo_hall(); player=player or self.generate_bingo_player(hall=hall); count=int(cards_count) if cards_count is not None else random.randint(1,10); day=date.fromisoformat(str(purchase_date)) if purchase_date else self._date_from_days(0); unit=float(hall.get("card_price",6.0)); sub=round(count*unit,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=5 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"purchase_id":f"bgcp_{secrets.token_hex(4)}","purchase_code":f"CARDS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","hall_id":hall.get("hall_id"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"cards_count":count,"card_type":random.choice(["Paper","Electronic","Strip","Family Pack"]),"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"lucky_dabber_included":random.choice([True,False]),"electronic_device":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"hall":hall,"player":player,"currency":"SAR","status":status or random.choice(["active","active","used","void","refunded"]),"notes":random.choice(["","Family pack","Electronic cards","Lucky dabber","Bulk purchase"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bingo Ticket Order")
    def generate_bingo_ticket_order(self,hall=None,player=None,session=None,tickets_count=None,order_date=None,discount_percent=None,status=None,overrides=None):
        """Generates a bingo ticket order with ticket count, discount, VAT and total.

        Arguments:
        - ``hall`` (default ``None``): Optional hall value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.
        - ``tickets_count`` (default ``None``): Optional number of tickets items; randomized when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_order_id``, ``order_number``, ``hall_id``, ``hall_name``, ``player_id``, ``player_name``, ``session_id``, ``session_date``, ``game_type``, ``date``, ``tickets_count``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``seats_reserved``, ``table_number``, ``payment_method``, ``paid``, ``hall``, ``player``, ``session``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bingo Ticket Order |
        """
        hall=hall or self.generate_bingo_hall(); player=player or self.generate_bingo_player(hall=hall); session=session or self.generate_bingo_session(hall=hall); count=int(tickets_count) if tickets_count is not None else random.randint(1,12); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); unit=float(session.get("ticket_price",hall.get("ticket_price",25.0))); sub=round(count*unit,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=10 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"ticket_order_id":f"bgtk_{secrets.token_hex(4)}","order_number":f"TKT-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","hall_id":hall.get("hall_id"),"hall_name":hall.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"session_id":session.get("session_id"),"session_date":session.get("date"),"game_type":session.get("game_type"),"date":day.isoformat(),"tickets_count":count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"seats_reserved":random.choice([True,True,False]),"table_number":random.randint(1,60),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"hall":hall,"player":player,"session":session,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","checked_in","completed","cancelled"]),"notes":random.choice(["","Table reserved","Group booking","Family night","Paid online"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bingo Food Order")
    def generate_bingo_food_order(self,hall=None,player=None,items_count=None,item_price=None,order_date=None,status=None,overrides=None):
        """Generates a bingo food order with items, service fee, VAT and total.

        Arguments:
        - ``hall`` (default ``None``): Optional hall value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``item_price`` (default ``None``): Optional item price override; calculated when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``food_order_id``, ``order_number``, ``hall_id``, ``player_id``, ``player_name``, ``date``, ``table_number``, ``items_count``, ``item_price``, ``subtotal``, ``service_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``items``, ``served_to_table``, ``payment_method``, ``hall``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bingo Food Order |
        """
        hall=hall or self.generate_bingo_hall(); player=player or self.generate_bingo_player(hall=hall); count=int(items_count) if items_count is not None else random.randint(1,6); unit=float(item_price) if item_price is not None else float(hall.get("food_price",12.0)); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); sub=round(count*unit,2); service=round(sub*0.05,2); vat=round((sub+service)*0.15,2)
        record={"food_order_id":f"bgfd_{secrets.token_hex(4)}","order_number":f"FOOD-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","hall_id":hall.get("hall_id"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"table_number":random.randint(1,60),"items_count":count,"item_price":unit,"subtotal":sub,"service_fee":service,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+service+vat,2),"items":random.sample(["Popcorn","Nachos","Coffee","Tea","Sandwich","Soft Drink","Cake","Nuts"],k=random.randint(1,4)),"served_to_table":random.choice([True,True,False]),"payment_method":random.choice(["Card","Cash","Apple Pay","Online"]),"hall":hall,"player":player,"currency":"SAR","status":status or random.choice(["ordered","preparing","served","served","cancelled"]),"notes":random.choice(["","Served during break","Table service","Popcorn combo","Late snack"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bingo Membership")
    def generate_bingo_membership(self,hall=None,player=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a bingo membership with tier, benefits, fees, discount, VAT and total.

        Arguments:
        - ``hall`` (default ``None``): Optional hall value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``hall_id``, ``hall_name``, ``player_id``, ``player_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``free_cards_per_session``, ``card_discount_percent``, ``food_discount_percent``, ``reserved_seating``, ``hall``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bingo Membership |
        """
        hall=hall or self.generate_bingo_hall(); player=player or self.generate_bingo_player(hall=hall); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([1,3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"bgm_{secrets.token_hex(4)}","membership_number":f"MEM-{random.randint(100000,999999)}","hall_id":hall.get("hall_id"),"hall_name":hall.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"free_cards_per_session":{"Regular":1,"Family":4,"VIP":6,"Student":1,"Senior":1,"Corporate":10}.get(tier,1),"card_discount_percent":{"Regular":10,"Family":10,"VIP":20,"Student":20,"Senior":20,"Corporate":15}.get(tier,10),"food_discount_percent":{"Regular":5,"Family":5,"VIP":15,"Student":10,"Senior":10,"Corporate":10}.get(tier,5),"reserved_seating":tier in ("VIP","Family","Corporate"),"hall":hall,"player":player,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Free cards","Reserved seating","Food discount","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bingo Prize Payout")
    def generate_bingo_prize_payout(self,hall=None,player=None,session=None,prize_tier=None,prize_amount=None,payout_date=None,status=None,overrides=None):
        """Generates a prize payout with prize amount, tax, net payout and status.

        Arguments:
        - ``hall`` (default ``None``): Optional hall value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``session`` (default ``None``): Optional session value; the default or a generated value is used when omitted.
        - ``prize_tier`` (default ``None``): Optional prize tier value; the default or a generated value is used when omitted.
        - ``prize_amount`` (default ``None``): Optional prize amount override; calculated when omitted.
        - ``payout_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``payout_id``, ``payout_code``, ``hall_id``, ``player_id``, ``player_name``, ``session_id``, ``game_type``, ``date``, ``prize_tier``, ``prize_amount``, ``tax_percent``, ``tax_amount``, ``net_payout``, ``total``, ``payment_method``, ``verified``, ``paid_by``, ``hall``, ``player``, ``session``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bingo Prize Payout |
        """
        hall=hall or self.generate_bingo_hall(); player=player or self.generate_bingo_player(hall=hall); session=session or self.generate_bingo_session(hall=hall); tier=prize_tier or random.choice(hall.get("prize_tiers",self.PRIZE_TIERS)); amount=float(prize_amount) if prize_amount is not None else round(random.uniform(100,5000),2); day=date.fromisoformat(str(payout_date)) if payout_date else self._date_from_days(0); tax_pct=random.choice([0,0,5,10,15]); tax=round(amount*tax_pct/100.0,2); net=round(amount-tax,2)
        record={"payout_id":f"bgpp_{secrets.token_hex(4)}","payout_code":f"PRIZE-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","hall_id":hall.get("hall_id"),"player_id":player.get("player_id"),"player_name":player.get("name"),"session_id":session.get("session_id"),"game_type":session.get("game_type"),"date":day.isoformat(),"prize_tier":tier,"prize_amount":amount,"tax_percent":float(tax_pct),"tax_amount":tax,"net_payout":net,"total":net,"payment_method":random.choice(["Cash","Bank Transfer","Voucher"]),"verified":random.choice([True,True,False]),"paid_by":self._person(),"hall":hall,"player":player,"session":session,"currency":"SAR","status":status or random.choice(["pending","approved","paid","paid","cancelled"]),"notes":random.choice(["","Winning card verified","Cash payout","Voucher issued","Tax withheld"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Bingo Hall Invoice")
    def generate_bingo_hall_invoice(self,hall=None,card_purchase=None,ticket_order=None,food_order=None,membership=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled bingo-hall invoice from card purchases, ticket orders, food orders and memberships.

        Arguments:
        - ``hall`` (default ``None``): Optional hall value; the default or a generated value is used when omitted.
        - ``card_purchase`` (default ``None``): Optional card purchase value; the default or a generated value is used when omitted.
        - ``ticket_order`` (default ``None``): Optional ticket order value; the default or a generated value is used when omitted.
        - ``food_order`` (default ``None``): Optional food order value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``hall_id``, ``hall_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``hall``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Bingo Hall Invoice |
        """
        hall=hall or self.generate_bingo_hall(); items=[]
        if card_purchase: items.append({"description":f"Bingo cards ({card_purchase.get('cards_count',0)} cards)","quantity":1,"unit_price":float(card_purchase.get("subtotal",0.0))})
        if ticket_order: items.append({"description":f"Session tickets ({ticket_order.get('tickets_count',0)} tickets)","quantity":1,"unit_price":float(ticket_order.get("subtotal",0.0))})
        if food_order: items.append({"description":f"Food order ({food_order.get('items_count',0)} items)","quantity":1,"unit_price":float(food_order.get("subtotal",0.0))+float(food_order.get("service_fee",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if not items: items.append({"description":"Bingo hall session","quantity":1,"unit_price":float(hall.get("ticket_price",25.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"bgi_{secrets.token_hex(4)}","invoice_number":f"INV-BGO-{random.randint(100000,999999)}","hall_id":hall.get("hall_id"),"hall_name":hall.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"hall":hall,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Cards included","Tickets included","Membership included"])}
        return self._merge_overrides(record,overrides)
