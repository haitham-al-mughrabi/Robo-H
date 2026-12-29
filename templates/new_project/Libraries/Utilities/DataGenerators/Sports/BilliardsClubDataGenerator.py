import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class BilliardsClubDataGenerator:
    """Robot Framework library for billiards and pool club test data: clubs, players, coaches, tables, bookings, matches, tournaments, entries, practice sessions, memberships and invoices.

    Generators are dynamic, derive match winners, tournament totals, booking fees, membership discounts and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Billiards Club | city=Riyadh |
    | ${match}= | Generate Billiards Match | rack_home=5 | rack_away=3 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    GAMES=["8-Ball","9-Ball","10-Ball","Snooker","Straight Pool","Blackball","Cutthroat","One Pocket","Bank Pool"]
    TABLE_TYPES=["Pool Table 7ft","Pool Table 8ft","Pool Table 9ft","Snooker Table","Carom Table","Tournament Table","Bar Table"]
    LEVELS=["Beginner","Novice","Intermediate","Advanced","Competitive","Elite","Junior","Masters"]
    TIERS={"Social":350.0,"Recreational":950.0,"Competitive":2200.0,"Junior":750.0,"Elite":4200.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Sports City","Al Sahafah"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLUBS=["Riyadh Billiards Club","Cue & Ball","Break Room","Al Noor Billiards","Corner Pocket","8-Ball House","Royal Cues","Desert Billiards"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(BilliardsClubDataGenerator.NAMES)} {random.choice(BilliardsClubDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days):
        return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Billiards Club Game Types")
    def get_billiards_club_game_types(self):
        """Returns supported billiards and pool game types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Billiards Club Game Types |
        """
        return list(self.GAMES)
    @keyword("Get Billiards Club Table Types")
    def get_billiards_club_table_types(self):
        """Returns supported billiards and pool table types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Billiards Club Table Types |
        """
        return list(self.TABLE_TYPES)
    @keyword("Generate Billiards Club")
    def generate_billiards_club(self,name=None,city=None,status=None,overrides=None):
        """Generates a billiards club with tables, players, coaches, facilities, tiers and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``owner_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``tables_count``, ``table_types``, ``players_count``, ``coaches_count``, ``members_count``, ``games``, ``levels``, ``membership_tiers``, ``cafe``, ``pro_shop``, ``tournament_area``, ``parking_spaces``, ``coaching_price_per_hour``, ``table_hourly_rate``, ``membership_annual``, ``tournaments_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Billiards Club |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLUBS)} {city}"
        record={"club_id":f"bilc_{secrets.token_hex(4)}","club_code":f"BIL-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"head_coach":self._person(),"club_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Sports City Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@billiards.example.sa","website":f"https://www.billiards_{secrets.token_hex(2)}.example.sa","tables_count":random.randint(2,30),"table_types":random.sample(self.TABLE_TYPES,k=random.randint(2,5)),"players_count":random.randint(30,600),"coaches_count":random.randint(1,10),"members_count":random.randint(50,900),"games":random.sample(self.GAMES,k=random.randint(4,7)),"levels":random.sample(self.LEVELS,k=random.randint(4,7)),"membership_tiers":list(self.TIERS.keys()),"cafe":random.choice([True,True,False]),"pro_shop":random.choice([True,True,False]),"tournament_area":random.choice([True,True,False]),"parking_spaces":random.randint(10,150),"coaching_price_per_hour":round(random.uniform(80,350),2),"table_hourly_rate":round(random.uniform(35,160),2),"membership_annual":self.TIERS["Competitive"],"tournaments_per_year":random.randint(2,16),"opening_hours":random.choice(["12:00-02:00","14:00-03:00","10:00-00:00","24 hours"]),"staff_count":random.randint(3,45),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1000),"currency":"SAR","status":status or random.choice(["open","open","open","busy","match_day","maintenance","closed"]),"notes":random.choice(["","Tournament tables","Pro shop on site","Coaching available","League nights"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Billiards Player")
    def generate_billiards_player(self,club=None,name=None,level=None,status=None,overrides=None):
        """Generates a billiards player with level, cue details, match stats and contact details.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``level``, ``preferred_game``, ``cue_brand``, ``cue_weight_oz``, ``break_speed_mph``, ``matches_played``, ``wins``, ``losses``, ``win_percent``, ``ball_run``, ``membership_tier``, ``joined_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Billiards Player |
        """
        club=club or self.generate_billiards_club(); name=name or self._person(); level=level or random.choice(club.get("levels",self.LEVELS))
        record={"player_id":f"bilp_{secrets.token_hex(4)}","player_code":f"PLR-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@player.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","level":level,"preferred_game":random.choice(club.get("games",self.GAMES)),"cue_brand":random.choice(["Predator","Cuetec","McDermott","Mezz","Joss","Custom"]),"cue_weight_oz":round(random.uniform(18.0,21.0),1),"break_speed_mph":round(random.uniform(14,28),1),"matches_played":random.randint(0,450),"wins":0,"losses":0,"win_percent":0.0,"ball_run":random.randint(0,80),"membership_tier":random.choice(["Junior","Social","Recreational","Competitive","Elite"]),"joined_date":(self._now().date()-timedelta(days=random.randint(20,1800))).isoformat(),"club":club,"currency":"SAR","status":status or random.choice(["active","active","active","competing","practicing","inactive"]),"notes":random.choice(["","League team","Break specialist","Trick shot artist","Junior academy"])}
        p=int(record["matches_played"]); w=random.randint(0,p); record["wins"]=w; record["losses"]=p-w; record["win_percent"]=round(w/p*100.0,1) if p else 0.0
        return self._merge_overrides(record,overrides)
    @keyword("Generate Billiards Coach")
    def generate_billiards_coach(self,club=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a billiards coach with specialty, certifications, experience and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``players_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Billiards Coach |
        """
        club=club or self.generate_billiards_club(); name=name or self._person()
        record={"coach_id":f"bilg_{secrets.token_hex(4)}","coach_code":f"COACH-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@coach.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Cue Action","Position Play","Break Building","Safety Play","Bank Shots","Trick Shots","Junior Coaching","Match Tactics"]),"certifications":random.sample(["Billiards Coach Level 1","Billiards Coach Level 2","First Aid","Referee Certification","Youth Coaching"],k=random.randint(1,3)),"experience_years":random.randint(1,28),"players_coached":random.randint(10,400),"languages":random.sample(["Arabic","English","Urdu","Hindi","Chinese"],k=random.randint(1,3)),"hourly_rate":float(club.get("coaching_price_per_hour",180.0)),"rating":round(random.uniform(4.1,5.0),1),"club":club,"currency":"SAR","status":status or random.choice(["active","coaching","on_leave","training","inactive"]),"notes":random.choice(["","Cue action expert","Bilingual","Competition coach"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Billiards Table")
    def generate_billiards_table(self,club=None,name=None,table_type=None,cloth_color=None,status=None,overrides=None):
        """Generates a billiards table with type, cloth, brand, condition and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``table_type`` (default ``None``): Optional table type override; a realistic value is chosen when omitted.
        - ``cloth_color`` (default ``None``): Optional cloth color value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``table_id``, ``table_code``, ``club_id``, ``club_name``, ``name``, ``table_type``, ``size_ft``, ``brand``, ``cloth_brand``, ``cloth_color``, ``condition``, ``last_maintenance_date``, ``next_maintenance_date``, ``hourly_rate``, ``bookings_this_month``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Billiards Table |
        """
        club=club or self.generate_billiards_club(); table_type=table_type or random.choice(club.get("table_types",self.TABLE_TYPES)); name=name or f"Table {random.randint(1,30)}"; lm=self._date_from_days(-random.randint(1,120))
        record={"table_id":f"bilt_{secrets.token_hex(4)}","table_code":f"TBL-{random.randint(1,99):02d}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"table_type":table_type,"size_ft":12.0 if "Snooker" in table_type else (7.0 if "7ft" in table_type else (8.0 if "8ft" in table_type else (9.0 if "9ft" in table_type else random.choice([7.0,8.0,9.0])))),"brand":random.choice(["Brunswick","Diamond","Olhausen","Riley","Star","Shender","Custom"]),"cloth_brand":random.choice(["Simonis 860","Championship","Strachan","Hainsworth"]),"cloth_color":cloth_color or random.choice(["Blue","Green","Burgundy","Gray","Black","Red"]),"condition":random.choice(["Excellent","Excellent","Good","Good","Fair"]),"last_maintenance_date":lm.isoformat(),"next_maintenance_date":(lm+timedelta(days=random.choice([60,120,180]))).isoformat(),"hourly_rate":float(club.get("table_hourly_rate",70.0)),"bookings_this_month":random.randint(0,200),"club":club,"currency":"SAR","status":status or random.choice(["available","available","in_use","booked","maintenance","closed"]),"notes":random.choice(["","Tournament table","New cloth","Match table","Practice table"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Billiards Table Booking")
    def generate_billiards_table_booking(self,club=None,table=None,player=None,booking_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a table booking with duration, hourly rate, subtotal, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``table`` (default ``None``): Optional table value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``table_id``, ``table_name``, ``player_id``, ``player_name``, ``date``, ``start_time``, ``duration_minutes``, ``players_count``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``cues_provided``, ``payment_method``, ``paid``, ``club``, ``table``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Billiards Table Booking |
        """
        club=club or self.generate_billiards_club(); table=table or self.generate_billiards_table(club=club); player=player or self.generate_billiards_player(club=club); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); duration=int(duration_minutes) if duration_minutes is not None else random.choice([60,90,120,180]); hourly=float(table.get("hourly_rate",70.0)); sub=round(hourly*duration/60.0,2); dp=10 if duration>=120 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"bilb_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"table_id":table.get("table_id"),"table_name":table.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"start_time":random.choice(["14:00","16:00","18:00","19:00","20:00","21:00"]),"duration_minutes":duration,"players_count":random.choice([1,2,2,4]),"hourly_rate":hourly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"cues_provided":random.choice([True,True,False]),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"paid":random.choice([True,True,False]),"club":club,"table":table,"player":player,"currency":"SAR","status":status or random.choice(["booked","confirmed","completed","completed","cancelled","no_show"]),"notes":random.choice(["","Practice session","Cues provided","Evening booking","League warm-up"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Billiards Match")
    def generate_billiards_match(self,club=None,table=None,home_player=None,away_player=None,game_type=None,match_date=None,rack_home=None,rack_away=None,status=None,overrides=None):
        """Generates a billiards match with players, rack score, winner, duration and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``table`` (default ``None``): Optional table value; the default or a generated value is used when omitted.
        - ``home_player`` (default ``None``): Optional home player value; the default or a generated value is used when omitted.
        - ``away_player`` (default ``None``): Optional away player value; the default or a generated value is used when omitted.
        - ``game_type`` (default ``None``): Optional game type override; a realistic value is chosen when omitted.
        - ``match_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``rack_home`` (default ``None``): Optional rack home value; the default or a generated value is used when omitted.
        - ``rack_away`` (default ``None``): Optional rack away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``match_id``, ``match_code``, ``club_id``, ``table_id``, ``table_name``, ``home_player_id``, ``home_player_name``, ``away_player_id``, ``away_player_name``, ``game_type``, ``date``, ``start_time``, ``rack_home``, ``rack_away``, ``total_racks``, ``winner``, ``result``, ``break_and_run``, ``highest_run``, ``duration_minutes``, ``club``, ``table``, ``home_player``, ``away_player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Billiards Match |
        """
        club=club or self.generate_billiards_club(); table=table or self.generate_billiards_table(club=club); home_player=home_player or self.generate_billiards_player(club=club); away_player=away_player or self.generate_billiards_player(club=club); day=date.fromisoformat(str(match_date)) if match_date else self._date_from_days(0); home=int(rack_home) if rack_home is not None else random.randint(0,7); away=int(rack_away) if rack_away is not None else random.randint(0,7)
        if home==away: home=7; away=random.choice([0,1,2,3,4,5,6])
        record={"match_id":f"bilm_{secrets.token_hex(4)}","match_code":f"MATCH-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"table_id":table.get("table_id"),"table_name":table.get("name"),"home_player_id":home_player.get("player_id"),"home_player_name":home_player.get("name"),"away_player_id":away_player.get("player_id"),"away_player_name":away_player.get("name"),"game_type":game_type or home_player.get("preferred_game") or random.choice(club.get("games",self.GAMES)),"date":day.isoformat(),"start_time":random.choice(["18:00","19:00","20:00","21:00"]),"rack_home":home,"rack_away":away,"total_racks":home+away,"winner":home_player.get("name") if home>away else away_player.get("name"),"result":"Home Win" if home>away else "Away Win","break_and_run":random.choice([True,False]),"highest_run":random.randint(1,80),"duration_minutes":random.randint(30,120),"club":club,"table":table,"home_player":home_player,"away_player":away_player,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Close match","League fixture","High run","Rematch requested"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Billiards Tournament")
    def generate_billiards_tournament(self,club=None,name=None,game_type=None,start_date=None,days=None,players=None,status=None,overrides=None):
        """Generates a billiards tournament with dates, players, fees, prize pool and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``game_type`` (default ``None``): Optional game type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``players`` (default ``None``): Optional players value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``game_type``, ``format``, ``start_date``, ``end_date``, ``days``, ``players_count``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``tables_used``, ``referees_count``, ``ranking_points``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Billiards Tournament |
        """
        club=club or self.generate_billiards_club(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(days) if days is not None else random.choice([1,2,3]); count=int(players) if players is not None else random.choice([16,32,64,128]); entry=round(random.uniform(40,300),2)
        record={"tournament_id":f"biltn_{secrets.token_hex(4)}","tournament_code":f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name or f"{random.choice(['Open','Club','National','Masters','Ramadan'])} Billiards Championship","game_type":game_type or random.choice(club.get("games",self.GAMES)),"format":random.choice(["Knockout","Double Elimination","Groups + Knockout","League + Playoffs"]),"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur-1)).isoformat(),"days":dur,"players_count":count,"entry_fee":entry,"total_entry_fees":round(entry*count,2),"prize_pool":round(entry*count*random.uniform(0.35,0.65),2),"tables_used":random.randint(1,max(1,int(club.get("tables_count",2) or 2))),"referees_count":random.randint(1,10),"ranking_points":random.choice([100,250,500,1000]),"club":club,"currency":"SAR","status":status or random.choice(["planned","entries_open","in_progress","completed","cancelled"]),"notes":random.choice(["","Ranking event","Final on TV table","Live scoring","Sponsor prizes"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Billiards Tournament Entry")
    def generate_billiards_tournament_entry(self,club=None,tournament=None,player=None,entry_date=None,status=None,overrides=None):
        """Generates a tournament entry with seed, fee, payment state and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``club_id``, ``tournament_id``, ``tournament_name``, ``player_id``, ``player_name``, ``date``, ``seed``, ``entry_fee``, ``paid``, ``payment_method``, ``waiver_signed``, ``club``, ``tournament``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Billiards Tournament Entry |
        """
        club=club or self.generate_billiards_club(); tournament=tournament or self.generate_billiards_tournament(club=club); player=player or self.generate_billiards_player(club=club); day=date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record={"entry_id":f"bile_{secrets.token_hex(4)}","entry_code":f"ENT-{random.randint(100000,999999)}","club_id":club.get("club_id"),"tournament_id":tournament.get("tournament_id"),"tournament_name":tournament.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"seed":random.randint(1,max(2,int(tournament.get("players_count",32) or 32))),"entry_fee":float(tournament.get("entry_fee",100.0)),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Cash"]),"waiver_signed":random.choice([True,True,False]),"club":club,"tournament":tournament,"player":player,"currency":"SAR","status":status or random.choice(["registered","confirmed","confirmed","withdrawn","no_show"]),"notes":random.choice(["","Paid entry","Seeded player","League ranking","Needs table assignment"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Billiards Practice Session")
    def generate_billiards_practice_session(self,club=None,coach=None,table=None,player=None,session_date=None,duration_minutes=None,shots_practiced=None,status=None,overrides=None):
        """Generates a practice session with coach, table, duration, costs, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``table`` (default ``None``): Optional table value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``shots_practiced`` (default ``None``): Optional shots practiced value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``table_id``, ``table_name``, ``player_id``, ``player_name``, ``date``, ``duration_minutes``, ``shots_practiced``, ``focus``, ``pot_success_percent``, ``coaching_cost``, ``table_cost``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``club``, ``coach``, ``table``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Billiards Practice Session |
        """
        club=club or self.generate_billiards_club(); coach=coach or self.generate_billiards_coach(club=club); table=table or self.generate_billiards_table(club=club); player=player or self.generate_billiards_player(club=club); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([45,60,90,120]); shots=int(shots_practiced) if shots_practiced is not None else random.choice([50,100,150,200]); cc=round(float(coach.get("hourly_rate",180.0))*dur/60.0,2); tc=round(float(table.get("hourly_rate",70.0))*dur/60.0,2); sub=round(cc+tc,2); vat=round(sub*0.15,2)
        record={"session_id":f"bilts_{secrets.token_hex(4)}","session_code":f"SES-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"table_id":table.get("table_id"),"table_name":table.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"duration_minutes":dur,"shots_practiced":shots,"focus":random.choice(["Break","Position Play","Safety","Bank Shots","Trick Shots","Cue Action","Match Practice"]),"pot_success_percent":round(random.uniform(40,95),1),"coaching_cost":cc,"table_cost":tc,"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"club":club,"coach":coach,"table":table,"player":player,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","completed","completed","cancelled","no_show"]),"notes":random.choice(["","Focus on break","Position practice","Table reserved","Improved accuracy"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Billiards Membership")
    def generate_billiards_membership(self,club=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a billiards membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``table_hours_monthly``, ``coaching_included``, ``guest_passes``, ``tournament_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Billiards Membership |
        """
        club=club or self.generate_billiards_club(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); monthly=round(self.TIERS[tier]/12.0,2); sub=round(monthly*dur,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"bilmm_{secrets.token_hex(4)}","membership_number":f"BILM-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"monthly_fee":monthly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_amount":vat,"total":round(sub-disc+vat,2),"table_hours_monthly":{"Social":4,"Recreational":8,"Competitive":16,"Junior":6,"Elite":30}.get(tier,4),"coaching_included":tier in ("Competitive","Junior","Elite"),"guest_passes":{"Social":1,"Recreational":2,"Competitive":4,"Junior":1,"Elite":6}.get(tier,1),"tournament_discount_percent":{"Social":5,"Recreational":10,"Competitive":20,"Junior":15,"Elite":30}.get(tier,5),"club":club,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Table access included","Coaching included","Tournament discount","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Billiards Club Invoice")
    def generate_billiards_club_invoice(self,club=None,booking=None,tournament_entry=None,practice_session=None,membership=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled billiards invoice from bookings, entries, practice sessions and memberships.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``booking`` (default ``None``): Optional cinema booking dictionary used to link fields.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``practice_session`` (default ``None``): Optional practice session value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Billiards Club Invoice |
        """
        club=club or self.generate_billiards_club(); items=[]
        if booking: items.append({"description":f"Table booking {booking.get('table_name','')} ({booking.get('duration_minutes',0)} min)","quantity":1,"unit_price":float(booking.get("subtotal",0.0))})
        if tournament_entry: items.append({"description":f"Tournament entry: {tournament_entry.get('tournament_name','')}","quantity":1,"unit_price":float(tournament_entry.get("entry_fee",0.0))})
        if practice_session: items.append({"description":f"Practice session: {practice_session.get('focus','Coaching')}","quantity":1,"unit_price":float(practice_session.get("subtotal",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} billiards membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if not items: items.append({"description":"Billiards table session","quantity":1,"unit_price":float(club.get("table_hourly_rate",70.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"bili_{secrets.token_hex(4)}","invoice_number":f"INV-BIL-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Cash"]),"club":club,"status":status or random.choice(["issued","paid","paid","overdue","void"]),"notes":random.choice(["","Includes VAT","Member discount applied","Table booking included","Tournament entry included"])}
        return self._merge_overrides(record,overrides)
