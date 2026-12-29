import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class GlowGolfDataGenerator:
    """Robot Framework library for glow-golf test data: venues, courses, players, ticket orders, bookings, memberships, tournaments, entries, party events and invoices.

    Generators are dynamic, derive ticket, booking, membership and party totals from participants and discounts, tournament prize pools and entry fees, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${venue}= | Generate GlowGolf Venue | city=Riyadh |
    | ${booking}= | Generate GlowGolf Booking | participants=4 |
    | ${party}= | Generate GlowGolf Party Event | guests=20 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    FORMATS=["Classic","Adventure","Glow","Neon","Team","Family","Date Night","Tournament"]
    BALL_TYPES=["Glow Ball","Standard","Foam","LED","UV Reactive","Mini"]
    TICKET_TYPES=["Adult","Child","Family","VIP","Group","Student","Date Night","Glow"]
    TICKET_PRICES={"Adult":85.0,"Child":55.0,"Family":220.0,"VIP":180.0,"Group":70.0,"Student":65.0,"Date Night":160.0,"Glow":95.0}
    TIERS={"Social":250.0,"Recreational":650.0,"Competitive":1500.0,"Family":1400.0,"VIP":2600.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    VENUES=["Glow Golf Club","Al Noor Glow Golf","Neon Putts","Gulf Glow Golf","Crescent Mini Golf","Falcon Glow Golf","Oasis Golf","Prime Glow"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(GlowGolfDataGenerator.NAMES)} {random.choice(GlowGolfDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get GlowGolf Formats")
    def get_glowgolf_formats(self):
        """Returns supported glow-golf formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get GlowGolf Formats |
        """
        return list(self.FORMATS)
    @keyword("Get GlowGolf Ball Types")
    def get_glowgolf_ball_types(self):
        """Returns supported glow-golf ball types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get GlowGolf Ball Types |
        """
        return list(self.BALL_TYPES)
    @keyword("Generate GlowGolf Venue")
    def generate_glowgolf_venue(self,name=None,city=None,status=None,overrides=None):
        """Generates a glow-golf venue with courses, party rooms, ball types, formats and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``venue_id``, ``venue_code``, ``name``, ``owner_name``, ``venue_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``courses_count``, ``holes_count``, ``party_rooms_count``, ``ball_types``, ``formats``, ``ticket_types``, ``membership_tiers``, ``indoor``, ``blacklight_course``, ``neon_features``, ``cafe``, ``party_events``, ``parking_spaces``, ``ticket_price``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate GlowGolf Venue |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.VENUES)} {city}"
        record={"venue_id":f"ggv_{secrets.token_hex(4)}","venue_code":f"GG-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"venue_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','North Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"play_{secrets.token_hex(3)}@glowgolf.example.sa","website":f"https://www.glowgolf_{secrets.token_hex(2)}.example.sa","courses_count":random.randint(1,4),"holes_count":random.choice([9,18,27,36]),"party_rooms_count":random.randint(0,4),"ball_types":random.sample(self.BALL_TYPES,k=random.randint(4,6)),"formats":random.sample(self.FORMATS,k=random.randint(4,7)),"ticket_types":list(self.TICKET_PRICES.keys()),"membership_tiers":list(self.TIERS.keys()),"indoor":random.choice([True,True,True]),"blacklight_course":random.choice([True,True,True]),"neon_features":random.choice([True,True,False]),"cafe":random.choice([True,True,False]),"party_events":random.choice([True,True,True]),"parking_spaces":random.randint(10,150),"ticket_price":round(random.uniform(60,120),2),"opening_hours":random.choice(["12:00-00:00","14:00-01:00","15:00-23:00","Weekends 11:00-01:00"]),"staff_count":random.randint(6,70),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1400),"currency":"SAR","status":status or random.choice(["open","open","busy","party_event","maintenance","closed"]),"notes":random.choice(["","Blacklight course","Neon features","Party rooms","Family friendly"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate GlowGolf Course")
    def generate_glowgolf_course(self,venue=None,name=None,holes=None,par=None,length_m=None,difficulty=None,price=None,status=None,overrides=None):
        """Generates a glow-golf course with holes, par, length, difficulty, price and status.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``holes`` (default ``None``): Optional holes value; the default or a generated value is used when omitted.
        - ``par`` (default ``None``): Optional par value; the default or a generated value is used when omitted.
        - ``length_m`` (default ``None``): Optional length m value; the default or a generated value is used when omitted.
        - ``difficulty`` (default ``None``): Optional difficulty value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``course_id``, ``course_code``, ``venue_id``, ``venue_name``, ``name``, ``holes``, ``par``, ``length_m``, ``average_hole_length_m``, ``difficulty``, ``price``, ``max_players``, ``glow_effects``, ``theme``, ``blacklight``, ``club_rental_included``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate GlowGolf Course |
        """
        venue=venue or self.generate_glowgolf_venue(); holes=int(holes) if holes is not None else random.choice([9,18,27]); par=int(par) if par is not None else holes*random.choice([2,3]); length=float(length_m) if length_m is not None else round(holes*random.uniform(10,25),1); p=float(price) if price is not None else float(venue.get("ticket_price",85.0)); diff=difficulty or random.choice(["Easy","Medium","Hard","Expert"])
        record={"course_id":f"ggc_{secrets.token_hex(4)}","course_code":f"CRS-{random.randint(10000,99999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name or f"{random.choice(['Neon','Galaxy','Jungle','Ocean','Space','Candy'])} Glow Course","holes":holes,"par":par,"length_m":length,"average_hole_length_m":round(length/holes,1) if holes else 0.0,"difficulty":diff,"price":p,"max_players":random.choice([4,5,6,8]),"glow_effects":random.choice(["Blacklight","Neon","UV Paint","Projection","Laser","Mixed"]),"theme":random.choice(["Space","Jungle","Ocean","Candy","Underwater","Aliens"]),"blacklight":venue.get("blacklight_course",True),"club_rental_included":random.choice([True,True,False]),"venue":venue,"currency":"SAR","status":status or random.choice(["open","open","open","maintenance","event","closed"]),"notes":random.choice(["","Blacklight course","Family friendly","Night course","Interactive holes"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate GlowGolf Player")
    def generate_glowgolf_player(self,venue=None,name=None,level=None,status=None,overrides=None):
        """Generates a glow-golf player with level, win percentage, scoring stats and contacts.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``venue_id``, ``venue_name``, ``name``, ``email``, ``phone``, ``level``, ``age``, ``dominant_hand``, ``rounds_played``, ``rounds_won``, ``win_percent``, ``best_score``, ``aces_count``, ``favorite_ball``, ``favorite_course``, ``membership_tier``, ``visits_count``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate GlowGolf Player |
        """
        venue=venue or self.generate_glowgolf_venue(); name=name or self._person(); level=level or random.choice(["Beginner","Intermediate","Advanced","Expert"]); rounds=random.randint(5,200); wins=random.randint(0,rounds)
        record={"player_id":f"ggp_{secrets.token_hex(4)}","player_code":f"PLR-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@player.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","level":level,"age":random.randint(6,75),"dominant_hand":random.choice(["Right","Left"]),"rounds_played":rounds,"rounds_won":wins,"win_percent":round(wins/rounds*100.0,1) if rounds else 0.0,"best_score":random.randint(18,70),"aces_count":random.randint(0,25),"favorite_ball":random.choice(self.BALL_TYPES),"favorite_course":random.choice(venue.get("formats",self.FORMATS)),"membership_tier":random.choice(list(self.TIERS.keys())),"visits_count":random.randint(1,100),"club":venue,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Glow fan","Family regular","Party guest","Junior player"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate GlowGolf Ticket Order")
    def generate_glowgolf_ticket_order(self,venue=None,player=None,ticket_type=None,visit_date=None,visitors=None,discount_percent=None,status=None,overrides=None):
        """Generates a glow-golf ticket order with type, visitors, discount, VAT and total.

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
        Dictionary with keys: ``ticket_order_id``, ``order_number``, ``venue_id``, ``venue_name``, ``player_id``, ``player_name``, ``date``, ``visit_time``, ``ticket_type``, ``visitors``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``glow_ball_included``, ``club_rental``, ``locker_addon``, ``drink_addon``, ``payment_method``, ``paid``, ``venue``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate GlowGolf Ticket Order |
        """
        venue=venue or self.generate_glowgolf_venue(); player=player or self.generate_glowgolf_player(venue=venue); ttype=ticket_type if ticket_type in self.TICKET_PRICES else random.choice(list(self.TICKET_PRICES.keys())); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); count=int(visitors) if visitors is not None else (4 if ttype=="Family" else random.randint(1,12)); unit=float(self.TICKET_PRICES[ttype]); sub=round(unit if ttype=="Family" else unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if ttype=="Group" or count>=8 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"ticket_order_id":f"ggt_{secrets.token_hex(4)}","order_number":f"TKT-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"visit_time":random.choice(["14:00","16:00","18:00","19:00","20:00","21:00","22:00"]),"ticket_type":ttype,"visitors":1 if ttype=="Family" else count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"glow_ball_included":True,"club_rental":random.choice([True,True,False]),"locker_addon":random.choice([True,False]),"drink_addon":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Online","Cash"]),"paid":random.choice([True,True,False]),"venue":venue,"player":player,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Glow ball included","Family visit","Date night","Online ticket"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate GlowGolf Booking")
    def generate_glowgolf_booking(self,venue=None,course=None,player=None,booking_date=None,participants=None,discount_percent=None,status=None,overrides=None):
        """Generates a glow-golf booking with participants, course price, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``venue_id``, ``venue_name``, ``course_id``, ``course_name``, ``player_id``, ``player_name``, ``date``, ``start_time``, ``participants``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``glow_balls_included``, ``clubs_included``, ``party_room``, ``venue``, ``course``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate GlowGolf Booking |
        """
        venue=venue or self.generate_glowgolf_venue(); course=course or self.generate_glowgolf_course(venue=venue); player=player or self.generate_glowgolf_player(venue=venue); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); count=int(participants) if participants is not None else random.randint(1,8); unit=float(course.get("price",venue.get("ticket_price",85.0))); sub=round(unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=5 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"ggb_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"course_id":course.get("course_id"),"course_name":course.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"start_time":random.choice(["14:00","16:00","18:00","19:00","20:00","21:00","22:00"]),"participants":count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"glow_balls_included":True,"clubs_included":course.get("club_rental_included",True),"party_room":random.choice([True,False]),"venue":venue,"course":course,"player":player,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","in_progress","completed","cancelled"]),"notes":random.choice(["","Glow round","Party room","Clubs included","Evening booking"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate GlowGolf Membership")
    def generate_glowgolf_membership(self,venue=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a glow-golf membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``venue_id``, ``venue_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``rounds_per_month``, ``guest_passes``, ``ticket_discount_percent``, ``priority_booking``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate GlowGolf Membership |
        """
        venue=venue or self.generate_glowgolf_venue(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"ggmm_{secrets.token_hex(4)}","membership_number":f"GGM-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"rounds_per_month":{"Social":2,"Recreational":4,"Competitive":12,"Family":8,"VIP":20}.get(tier,2),"guest_passes":{"Social":1,"Recreational":2,"Competitive":4,"Family":4,"VIP":6}.get(tier,1),"ticket_discount_percent":{"Social":10,"Recreational":15,"Competitive":25,"Family":20,"VIP":35}.get(tier,10),"priority_booking":tier in ("Competitive","VIP"),"venue":venue,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Free rounds","Ticket discount","Guest passes","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate GlowGolf Tournament")
    def generate_glowgolf_tournament(self,venue=None,name=None,format=None,start_date=None,days=None,players=None,entry_fee=None,status=None,overrides=None):
        """Generates a glow-golf tournament with dates, players, entry fees, prize pool and status.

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
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``venue_id``, ``venue_name``, ``name``, ``format``, ``start_date``, ``end_date``, ``days``, ``players_count``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``courses_used``, ``referees_count``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate GlowGolf Tournament |
        """
        venue=venue or self.generate_glowgolf_venue(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(days) if days is not None else random.choice([1,2]); count=int(players) if players is not None else random.choice([24,36,48,72]); entry=float(entry_fee) if entry_fee is not None else round(random.uniform(80,250),2)
        record={"tournament_id":f"ggtr_{secrets.token_hex(4)}","tournament_code":f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"name":name or f"{random.choice(['Open','Club','Neon','Family','Corporate','Ramadan'])} Glow Golf Tournament","format":format or random.choice(venue.get("formats",self.FORMATS)),"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur-1)).isoformat(),"days":dur,"players_count":count,"entry_fee":entry,"total_entry_fees":round(entry*count,2),"prize_pool":round(entry*count*random.uniform(0.4,0.7),2),"courses_used":random.randint(1,max(1,int(venue.get("courses_count",1) or 1))),"referees_count":random.randint(1,8),"venue":venue,"currency":"SAR","status":status or random.choice(["planned","entries_open","in_progress","completed","cancelled"]),"notes":random.choice(["","Night event","Glow prizes","Finals on main course","Sponsor supported"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate GlowGolf Tournament Entry")
    def generate_glowgolf_tournament_entry(self,venue=None,tournament=None,player=None,entry_date=None,status=None,overrides=None):
        """Generates a tournament entry with seed, fee, payment state and status.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``venue_id``, ``tournament_id``, ``tournament_name``, ``player_id``, ``player_name``, ``date``, ``seed``, ``entry_fee``, ``paid``, ``payment_method``, ``gift_bag_included``, ``venue``, ``tournament``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate GlowGolf Tournament Entry |
        """
        venue=venue or self.generate_glowgolf_venue(); tournament=tournament or self.generate_glowgolf_tournament(venue=venue); player=player or self.generate_glowgolf_player(venue=venue); day=date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record={"entry_id":f"gge_{secrets.token_hex(4)}","entry_code":f"ENT-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"tournament_id":tournament.get("tournament_id"),"tournament_name":tournament.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"seed":random.randint(1,max(2,int(tournament.get("players_count",48) or 48))),"entry_fee":float(tournament.get("entry_fee",120.0)),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Bank Transfer","Cash","Online"]),"gift_bag_included":random.choice([True,True,False]),"venue":venue,"tournament":tournament,"player":player,"currency":"SAR","status":status or random.choice(["registered","confirmed","confirmed","withdrawn","no_show"]),"notes":random.choice(["","Paid entry","Seeded player","Gift bag reserved","Needs course slot"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate GlowGolf Party Event")
    def generate_glowgolf_party_event(self,venue=None,customer_name=None,event_date=None,guests=None,per_guest=None,discount_percent=None,status=None,overrides=None):
        """Generates a glow-golf party event with guests, per-guest price, discount, VAT and total.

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
        Dictionary with keys: ``event_id``, ``event_code``, ``venue_id``, ``venue_name``, ``customer_name``, ``date``, ``start_time``, ``guests``, ``per_guest_price``, ``party_room``, ``cake_included``, ``food_platter``, ``decorations``, ``host_included``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``deposit``, ``venue``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate GlowGolf Party Event |
        """
        venue=venue or self.generate_glowgolf_venue(); customer_name=customer_name or random.choice(["Al Noor School","Saudi International School","Crescent Academy","Falcon Company","Oasis Group","Green Valley School"])+" "+self._person(); day=date.fromisoformat(str(event_date)) if event_date else self._date_from_days(0); count=int(guests) if guests is not None else random.randint(8,80); pp=float(per_guest) if per_guest is not None else round(float(venue.get("ticket_price",85.0))*random.uniform(1.1,1.6),2); sub=round(count*pp,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=15 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"event_id":f"ggev_{secrets.token_hex(4)}","event_code":f"PTY-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"customer_name":customer_name,"date":day.isoformat(),"start_time":random.choice(["14:00","16:00","18:00","19:00","20:00"]),"guests":count,"per_guest_price":pp,"party_room":random.choice([True,True,False]),"cake_included":random.choice([True,False]),"food_platter":random.choice([True,True,False]),"decorations":random.choice([True,True,False]),"host_included":random.choice([True,True,False]),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"deposit":round((sub-disc+vat)*0.3,2),"venue":venue,"currency":"SAR","status":status or random.choice(["enquiry","confirmed","confirmed","in_progress","completed","completed","cancelled"]),"notes":random.choice(["","Birthday party","School group","Party room reserved","Deposit received"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate GlowGolf Venue Invoice")
    def generate_glowgolf_venue_invoice(self,venue=None,ticket_order=None,booking=None,membership=None,tournament_entry=None,party_event=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled glow-golf invoice from ticket orders, bookings, memberships, entries and party events.

        Arguments:
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``ticket_order`` (default ``None``): Optional ticket order value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``party_event`` (default ``None``): Optional party event value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``venue_id``, ``venue_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``venue``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate GlowGolf Venue Invoice |
        """
        venue=venue or self.generate_glowgolf_venue(); items=[]
        if ticket_order: items.append({"description":f"Tickets: {ticket_order.get('ticket_type','')}","quantity":1,"unit_price":float(ticket_order.get("subtotal",0.0))})
        if booking: items.append({"description":f"Glow golf booking: {booking.get('course_name','')}","quantity":1,"unit_price":float(booking.get("subtotal",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} glow golf membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if tournament_entry: items.append({"description":f"Tournament entry: {tournament_entry.get('tournament_name','')}","quantity":1,"unit_price":float(tournament_entry.get("entry_fee",0.0))})
        if party_event: items.append({"description":f"Party event ({party_event.get('guests',0)} guests)","quantity":1,"unit_price":float(party_event.get("subtotal",0.0))})
        if not items: items.append({"description":"Glow golf admission","quantity":1,"unit_price":float(self.TICKET_PRICES["Adult"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"ggi_{secrets.token_hex(4)}","invoice_number":f"INV-GG-{random.randint(100000,999999)}","venue_id":venue.get("venue_id"),"venue_name":venue.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"venue":venue,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Booking included","Membership included","Party event included"])}
        return self._merge_overrides(record,overrides)
