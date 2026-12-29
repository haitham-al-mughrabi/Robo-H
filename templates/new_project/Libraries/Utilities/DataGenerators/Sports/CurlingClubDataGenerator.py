import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class CurlingClubDataGenerator:
    """Robot Framework library for curling-club test data: clubs, curlers, coaches, teams, games, bonspiels, entries, training sessions, memberships, sheet bookings and invoices.

    Generators are dynamic, derive game results, bonspiel totals, training and sheet booking fees, membership discounts and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Curling Club | city=Riyadh |
    | ${game}= | Generate Curling Game | points_home=6 | points_away=4 |
    | ${booking}= | Generate Curling Sheet Booking | duration_minutes=90 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    POSITIONS=["Lead","Second","Third","Skip","Vice Skip","Alternate","Coach","Spare","Youth","Junior"]
    FORMATS=["4-Person","Mixed Doubles","Wheelchair Curling","Youth","League","Bonspiel","Friendly","Tournament"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Sports City","Al Sahafah"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLUBS=["Riyadh Curling Club","Desert Stones","Gulf Sweepers","Al Noor Curling","Falcon CC","Capital Ice","Red Sea Curlers","Crescent Curling"]
    TIERS={"Social":350.0,"Recreational":950.0,"Competitive":2200.0,"Junior":750.0,"Elite":4200.0}
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(CurlingClubDataGenerator.NAMES)} {random.choice(CurlingClubDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Curling Positions")
    def get_curling_positions(self):
        """Returns supported curling positions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Curling Positions |
        """
        return list(self.POSITIONS)
    @keyword("Get Curling Match Formats")
    def get_curling_match_formats(self):
        """Returns supported curling match formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Curling Match Formats |
        """
        return list(self.FORMATS)
    @keyword("Generate Curling Club")
    def generate_curling_club(self,name=None,city=None,status=None,overrides=None):
        """Generates a curling club with sheets, teams, curlers, coaches, facilities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``sheets_count``, ``teams_count``, ``members_count``, ``coaches_count``, ``formats``, ``levels``, ``membership_tiers``, ``ice_plant``, ``warm_room``, ``pro_shop``, ``stone_rental``, ``slider_rental``, ``bleachers_seats``, ``changing_rooms``, ``parking_spaces``, ``coaching_price_per_hour``, ``sheet_hourly_rate``, ``bonspiels_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Curling Club |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLUBS)} {city}"
        record={"club_id":f"cuc_{secrets.token_hex(4)}","club_code":f"CUC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"president_name":self._person(),"head_coach":self._person(),"club_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Sports City Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@curling.example.sa","website":f"https://www.curling_{secrets.token_hex(2)}.example.sa","sheets_count":random.randint(1,8),"teams_count":random.randint(1,15),"members_count":random.randint(30,500),"coaches_count":random.randint(1,12),"formats":random.sample(self.FORMATS,k=random.randint(3,6)),"levels":["Youth","Junior","Senior","Competitive","Elite","Masters"],"membership_tiers":list(self.TIERS.keys()),"ice_plant":True,"warm_room":random.choice([True,True,False]),"pro_shop":random.choice([True,True,False]),"stone_rental":True,"slider_rental":random.choice([True,True,False]),"bleachers_seats":random.randint(20,500),"changing_rooms":True,"parking_spaces":random.randint(10,160),"coaching_price_per_hour":round(random.uniform(120,420),2),"sheet_hourly_rate":round(random.uniform(160,520),2),"bonspiels_per_year":random.randint(2,10),"opening_hours":random.choice(["06:00-23:00","07:00-23:00","08:00-22:00","24 hours"]),"staff_count":random.randint(5,70),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,900),"currency":"SAR","status":status or random.choice(["open","open","busy","game_day","training","maintenance","closed"]),"notes":random.choice(["","Learn to curl","Bonspiel venue","Stone rental","Youth academy"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Curling Player")
    def generate_curling_player(self,club=None,name=None,position=None,level=None,status=None,overrides=None):
        """Generates a curler with position, level, delivery hand, stats and contacts.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``position`` (default ``None``): Optional position value; the default or a generated value is used when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``position``, ``level``, ``age``, ``delivery_hand``, ``slider_foot``, ``broom``, ``games_played``, ``games_won``, ``stones_delivered``, ``shot_percent``, ``membership_tier``, ``joined_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Curling Player |
        """
        club=club or self.generate_curling_club(); name=name or self._person(); pos=position or random.choice(self.POSITIONS); level=level or random.choice(club.get("levels",["Senior"]))
        record={"player_id":f"cup_{secrets.token_hex(4)}","player_code":f"CUR-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@curler.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","position":pos,"level":level,"age":random.randint(10,65),"delivery_hand":random.choice(["Right","Left"]),"slider_foot":random.choice(["Right","Left"]),"broom":random.choice(["Brush","Push Broom","Hair Broom"]),"games_played":random.randint(0,300),"games_won":random.randint(0,220),"stones_delivered":random.randint(0,5000),"shot_percent":round(random.uniform(55,95),1),"membership_tier":random.choice(list(self.TIERS.keys())),"joined_date":(self._now().date()-timedelta(days=random.randint(20,1800))).isoformat(),"club":club,"currency":"SAR","status":status or random.choice(["active","active","game_fit","injured","training","inactive"]),"notes":random.choice(["","Team skip","Strong sweeper","Accurate draws","Youth talent"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Curling Coach")
    def generate_curling_coach(self,club=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a curling coach with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``teams_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Curling Coach |
        """
        club=club or self.generate_curling_club(); name=name or self._person()
        record={"coach_id":f"cug_{secrets.token_hex(4)}","coach_code":f"COACH-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@coach.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Delivery","Sweeping","Strategy","Skip Training","Youth Development","Mixed Doubles","Wheelchair Curling","Fitness"]),"certifications":random.sample(["Curling Coach Level 1","Curling Coach Level 2","Curling Coach Level 3","First Aid","Strength & Conditioning","Ice Safety"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"teams_coached":random.randint(1,35),"languages":random.sample(["Arabic","English","French","Swedish","Canadian"],k=random.randint(1,3)),"hourly_rate":float(club.get("coaching_price_per_hour",220.0)),"rating":round(random.uniform(4.1,5.0),1),"club":club,"currency":"SAR","status":status or random.choice(["active","coaching","on_leave","training","inactive"]),"notes":random.choice(["","Sweeping expert","Youth academy","Strategy coach","Bilingual"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Curling Team")
    def generate_curling_team(self,club=None,coach=None,name=None,format=None,players_count=None,status=None,overrides=None):
        """Generates a curling team with format, coach, roster size, wins and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``format`` (default ``None``): Optional screening format override.
        - ``players_count`` (default ``None``): Optional number of players items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``team_id``, ``team_code``, ``club_id``, ``club_name``, ``name``, ``format``, ``level``, ``coach_id``, ``coach_name``, ``players_count``, ``skip_name``, ``home_sheet``, ``founded_year``, ``wins``, ``losses``, ``training_sessions_per_week``, ``club``, ``coach``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Curling Team |
        """
        club=club or self.generate_curling_club(); coach=coach or self.generate_curling_coach(club=club); fmt=format or random.choice(club.get("formats",self.FORMATS)); name=name or f"{club.get('name','Club')} {random.choice(['Team A','Team B','Youth Team','Mixed Team','Senior Team'])}"; count=int(players_count) if players_count is not None else random.choice([4,5,6,8])
        record={"team_id":f"cut_{secrets.token_hex(4)}","team_code":f"TEAM-{random.randint(100,999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"format":fmt,"level":random.choice(club.get("levels",["Senior"])),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"players_count":count,"skip_name":self._person(),"home_sheet":random.choice(["Sheet 1","Sheet 2","Sheet 3","Main Ice"]),"founded_year":random.randint(1990,self._now().year),"wins":random.randint(0,50),"losses":random.randint(0,50),"training_sessions_per_week":random.randint(2,5),"club":club,"coach":coach,"currency":"SAR","status":status or random.choice(["active","active","in_season","training","off_season","inactive"]),"notes":random.choice(["","League leaders","Youth development","Mixed doubles","New team"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Curling Game")
    def generate_curling_game(self,club=None,home_team=None,away_team=None,game_date=None,points_home=None,points_away=None,status=None,overrides=None):
        """Generates a curling game with teams, points, winner, margin and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``home_team`` (default ``None``): Optional home team value; the default or a generated value is used when omitted.
        - ``away_team`` (default ``None``): Optional away team value; the default or a generated value is used when omitted.
        - ``game_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``points_home`` (default ``None``): Optional points home value; the default or a generated value is used when omitted.
        - ``points_away`` (default ``None``): Optional points away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``game_id``, ``game_code``, ``club_id``, ``home_team_id``, ``home_team_name``, ``away_team_id``, ``away_team_name``, ``date``, ``start_time``, ``venue``, ``points_home``, ``points_away``, ``winner``, ``result``, ``margin``, ``ends_played``, ``hammer_team``, ``blank_ends``, ``stolen_ends``, ``attendance``, ``official_name``, ``club``, ``home_team``, ``away_team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Curling Game |
        """
        club=club or self.generate_curling_club(); ht=home_team or self.generate_curling_team(club=club); at=away_team or self.generate_curling_team(club=club); day=date.fromisoformat(str(game_date)) if game_date else self._date_from_days(0); ph=int(points_home) if points_home is not None else random.randint(0,10); pa=int(points_away) if points_away is not None else random.randint(0,10)
        if ph==pa: ph+=1
        record={"game_id":f"cum_{secrets.token_hex(4)}","game_code":f"GAME-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"home_team_id":ht.get("team_id"),"home_team_name":ht.get("name"),"away_team_id":at.get("team_id"),"away_team_name":at.get("name"),"date":day.isoformat(),"start_time":random.choice(["16:00","17:00","18:00","19:00","20:00"]),"venue":random.choice(["Main Ice","Sheet 2","Away Rink","Sports City"]),"points_home":ph,"points_away":pa,"winner":ht.get("name") if ph>pa else at.get("name"),"result":"Home Win" if ph>pa else "Away Win","margin":abs(ph-pa),"ends_played":random.choice([6,8,8,10]),"hammer_team":random.choice([ht.get("name"),at.get("name")]),"blank_ends":random.randint(0,3),"stolen_ends":random.randint(0,3),"attendance":random.randint(20,800),"official_name":self._person(),"club":club,"home_team":ht,"away_team":at,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Close game","Strong sweeping","League fixture","Rivalry game"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Curling Bonspiel")
    def generate_curling_bonspiel(self,club=None,name=None,format=None,start_date=None,days=None,teams=None,status=None,overrides=None):
        """Generates a bonspiel/tournament with dates, teams, entry fees, prize pool and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``format`` (default ``None``): Optional screening format override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``teams`` (default ``None``): Optional teams value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``bonspiel_id``, ``bonspiel_code``, ``club_id``, ``club_name``, ``name``, ``format``, ``start_date``, ``end_date``, ``days``, ``teams_count``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``sheets_used``, ``officials_count``, ``streamed``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Curling Bonspiel |
        """
        club=club or self.generate_curling_club(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(days) if days is not None else random.choice([1,2,3]); count=int(teams) if teams is not None else random.choice([8,12,16,24]); entry=round(random.uniform(150,700),2)
        record={"bonspiel_id":f"cub_{secrets.token_hex(4)}","bonspiel_code":f"BON-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name or f"{random.choice(['Open','Club','Mixed Doubles','Youth','Ramadan','Regional'])} Bonspiel","format":format or random.choice(club.get("formats",self.FORMATS)),"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur-1)).isoformat(),"days":dur,"teams_count":count,"entry_fee":entry,"total_entry_fees":round(entry*count,2),"prize_pool":round(entry*count*random.uniform(0.4,0.7),2),"sheets_used":random.randint(1,max(1,int(club.get("sheets_count",2) or 2))),"officials_count":random.randint(2,16),"streamed":random.choice([True,False]),"club":club,"currency":"SAR","status":status or random.choice(["planned","entries_open","in_progress","completed","cancelled"]),"notes":random.choice(["","Ranking event","Finals on main ice","Sponsor supported","Youth bonspiel"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Curling Bonspiel Entry")
    def generate_curling_bonspiel_entry(self,club=None,bonspiel=None,team=None,entry_date=None,status=None,overrides=None):
        """Generates a bonspiel entry with seed, fee, payment state and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``bonspiel`` (default ``None``): Optional bonspiel value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``club_id``, ``bonspiel_id``, ``bonspiel_name``, ``team_id``, ``team_name``, ``date``, ``seed``, ``entry_fee``, ``paid``, ``payment_method``, ``roster_submitted``, ``club``, ``bonspiel``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Curling Bonspiel Entry |
        """
        club=club or self.generate_curling_club(); bonspiel=bonspiel or self.generate_curling_bonspiel(club=club); team=team or self.generate_curling_team(club=club); day=date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record={"entry_id":f"cue_{secrets.token_hex(4)}","entry_code":f"ENT-{random.randint(100000,999999)}","club_id":club.get("club_id"),"bonspiel_id":bonspiel.get("bonspiel_id"),"bonspiel_name":bonspiel.get("name"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"seed":random.randint(1,max(2,int(bonspiel.get("teams_count",16) or 16))),"entry_fee":float(bonspiel.get("entry_fee",300.0)),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Bank Transfer","Cash","Online"]),"roster_submitted":random.choice([True,True,False]),"club":club,"bonspiel":bonspiel,"team":team,"currency":"SAR","status":status or random.choice(["registered","confirmed","confirmed","withdrawn","no_show"]),"notes":random.choice(["","Paid entry","Seeded team","Roster submitted","Needs sheet slot"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Curling Training Session")
    def generate_curling_training_session(self,club=None,coach=None,team=None,session_date=None,duration_minutes=None,attendees=None,status=None,overrides=None):
        """Generates a training session with coach, team, duration, attendees, cost, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``team_id``, ``team_name``, ``date``, ``start_time``, ``duration_minutes``, ``attendees``, ``focus``, ``delivery_drills``, ``sweeping_drills``, ``intensity``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``club``, ``coach``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Curling Training Session |
        """
        club=club or self.generate_curling_club(); coach=coach or self.generate_curling_coach(club=club); team=team or self.generate_curling_team(club=club); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,75,90,120]); count=int(attendees) if attendees is not None else random.randint(4,12); cost=round(float(coach.get("hourly_rate",220.0))*dur/60.0*(1 if count<=6 else 1.2),2); vat=round(cost*0.15,2)
        record={"session_id":f"cuts_{secrets.token_hex(4)}","session_code":f"SES-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"start_time":random.choice(["06:00","07:00","16:00","17:00","18:00","19:00"]),"duration_minutes":dur,"attendees":count,"focus":random.choice(["Delivery","Sweeping","Draws","Takeouts","Strategy","Fitness","Mixed Doubles","Scrimmage"]),"delivery_drills":random.randint(4,20),"sweeping_drills":random.randint(4,20),"intensity":random.choice(["Low","Moderate","High","Very High"]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"club":club,"coach":coach,"team":team,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","completed","completed","cancelled"]),"notes":random.choice(["","Delivery practice","Sweeping drills","Strategy session","Fitness focus"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Curling Membership")
    def generate_curling_membership(self,club=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a curling membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``training_sessions_monthly``, ``coaching_included``, ``guest_passes``, ``sheet_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Curling Membership |
        """
        club=club or self.generate_curling_club(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); monthly=round(self.TIERS[tier]/12.0,2); sub=round(monthly*dur,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"cumm_{secrets.token_hex(4)}","membership_number":f"CUM-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"monthly_fee":monthly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"training_sessions_monthly":{"Social":4,"Recreational":8,"Competitive":20,"Junior":8,"Elite":30}.get(tier,4),"coaching_included":tier in ("Competitive","Junior","Elite"),"guest_passes":{"Social":1,"Recreational":2,"Competitive":4,"Junior":1,"Elite":6}.get(tier,1),"sheet_discount_percent":{"Social":0,"Recreational":10,"Competitive":20,"Junior":15,"Elite":30}.get(tier,5),"club":club,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Learn to curl","Training access","Sheet discount","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Curling Sheet Booking")
    def generate_curling_sheet_booking(self,club=None,team=None,booking_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates an ice sheet booking with date, duration, hourly rate, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``team_id``, ``team_name``, ``date``, ``start_time``, ``duration_minutes``, ``sheet``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``stones_included``, ``sliders_included``, ``scoreboard_requested``, ``club``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Curling Sheet Booking |
        """
        club=club or self.generate_curling_club(); team=team or self.generate_curling_team(club=club); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,90,120]); hourly=float(club.get("sheet_hourly_rate",260.0)); sub=round(hourly*dur/60.0,2); dp=10 if dur>=120 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"cubk_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"start_time":random.choice(["15:00","16:00","17:00","18:00","19:00","20:00"]),"duration_minutes":dur,"sheet":random.choice(["Sheet 1","Sheet 2","Sheet 3","Main Ice"]),"hourly_rate":hourly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"stones_included":random.choice([True,True,False]),"sliders_included":random.choice([True,False]),"scoreboard_requested":random.choice([True,False]),"club":club,"team":team,"currency":"SAR","status":status or random.choice(["booked","confirmed","in_use","completed","completed","cancelled"]),"notes":random.choice(["","Evening training","Game prep","Stones included","Scoreboard requested"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Curling Club Invoice")
    def generate_curling_club_invoice(self,club=None,sheet_booking=None,bonspiel_entry=None,training_session=None,membership=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled curling invoice from sheet bookings, entries, training and memberships.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``sheet_booking`` (default ``None``): Optional sheet booking value; the default or a generated value is used when omitted.
        - ``bonspiel_entry`` (default ``None``): Optional bonspiel entry value; the default or a generated value is used when omitted.
        - ``training_session`` (default ``None``): Optional training session value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Curling Club Invoice |
        """
        club=club or self.generate_curling_club(); items=[]
        if sheet_booking: items.append({"description":f"Sheet booking ({sheet_booking.get('duration_minutes',0)} min)","quantity":1,"unit_price":float(sheet_booking.get("subtotal",0.0))})
        if bonspiel_entry: items.append({"description":f"Bonspiel entry: {bonspiel_entry.get('bonspiel_name','')}","quantity":1,"unit_price":float(bonspiel_entry.get("entry_fee",0.0))})
        if training_session: items.append({"description":f"Training session: {training_session.get('focus','Coaching')}","quantity":1,"unit_price":float(training_session.get("cost",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} curling membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if not items: items.append({"description":"Curling sheet session","quantity":1,"unit_price":float(club.get("sheet_hourly_rate",260.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"cui_{secrets.token_hex(4)}","invoice_number":f"INV-CUC-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Cash","Apple Pay"]),"club":club,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Member discount applied","Sheet booking included","Bonspiel entry included"])}
        return self._merge_overrides(record,overrides)
