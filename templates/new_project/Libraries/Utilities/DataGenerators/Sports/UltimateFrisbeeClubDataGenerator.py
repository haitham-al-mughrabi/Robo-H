import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class UltimateFrisbeeClubDataGenerator:
    """Robot Framework library for ultimate-frisbee test data: clubs, players, coaches, teams, games, tournaments, entries, training sessions, memberships, field bookings and invoices.

    Generators are dynamic, derive win percentages, game results, tournament totals, session and field costs, membership discounts, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Ultimate Frisbee Club | city=Riyadh |
    | ${game}= | Generate Ultimate Frisbee Game | scores_home=15 | scores_away=11 |
    | ${booking}= | Generate Ultimate Frisbee Field Booking | duration_minutes=120 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    DISC_TYPES=["Distance Driver","Fairway Driver","Midrange","Putter","Approach","Utility","Glow","Wind Fighter"]
    FORMATS=["5v5","7v7","Mixed","Beach","Indoor","League","Tournament","Hat"]
    POSITIONS=["Handler","Cutter","Deep","Wing","Center","Captain","Utility","Defender"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Sports City","Al Sahafah"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLUBS=["Riyadh Ultimate Club","Desert Flyers Ultimate","Gulf Ultimate","Al Noor Ultimate","Falcon Ultimate","Capital Frisbee","Red Sea Ultimate","Crescent Ultimate"]
    TIERS={"Social":300.0,"Recreational":850.0,"Competitive":2000.0,"University":1600.0,"Elite":3600.0}
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(UltimateFrisbeeClubDataGenerator.NAMES)} {random.choice(UltimateFrisbeeClubDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Ultimate Frisbee Disc Types")
    def get_ultimate_frisbee_disc_types(self):
        """Returns supported ultimate frisbee disc types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ultimate Frisbee Disc Types |
        """
        return list(self.DISC_TYPES)
    @keyword("Get Ultimate Frisbee Formats")
    def get_ultimate_frisbee_formats(self):
        """Returns supported ultimate frisbee match formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ultimate Frisbee Formats |
        """
        return list(self.FORMATS)
    @keyword("Generate Ultimate Frisbee Club")
    def generate_ultimate_frisbee_club(self,name=None,city=None,status=None,overrides=None):
        """Generates an ultimate frisbee club with fields, teams, players, coaches, facilities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``fields_count``, ``teams_count``, ``players_count``, ``coaches_count``, ``members_count``, ``formats``, ``levels``, ``membership_tiers``, ``indoor_field``, ``beach_field``, ``night_lights``, ``pro_shop``, ``disc_rental``, ``tournaments_per_year``, ``coaching_price_per_hour``, ``field_hourly_rate``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ultimate Frisbee Club |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLUBS)} {city}"
        record={"club_id":f"ufc_{secrets.token_hex(4)}","club_code":f"UFC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"president_name":self._person(),"head_coach":self._person(),"club_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Sports City Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@ultimate.example.sa","website":f"https://www.ultimate_{secrets.token_hex(2)}.example.sa","fields_count":random.randint(1,8),"teams_count":random.randint(1,16),"players_count":random.randint(30,700),"coaches_count":random.randint(1,14),"members_count":random.randint(40,1200),"formats":random.sample(self.FORMATS,k=random.randint(4,7)),"levels":["Youth","Recreational","Competitive","University","Elite","Masters"],"membership_tiers":list(self.TIERS.keys()),"indoor_field":random.choice([True,True,False]),"beach_field":random.choice([True,True,False]),"night_lights":random.choice([True,True,False]),"pro_shop":random.choice([True,True,False]),"disc_rental":random.choice([True,True,False]),"tournaments_per_year":random.randint(2,15),"coaching_price_per_hour":round(random.uniform(120,420),2),"field_hourly_rate":round(random.uniform(100,360),2),"opening_hours":random.choice(["06:00-23:00","07:00-23:00","08:00-22:00","24 hours"]),"staff_count":random.randint(5,70),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1500),"currency":"SAR","status":status or random.choice(["open","open","busy","game_day","training","maintenance","closed"]),"notes":random.choice(["","Indoor field","Beach ultimate","Tournaments","Night lights"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ultimate Frisbee Player")
    def generate_ultimate_frisbee_player(self,club=None,name=None,position=None,level=None,status=None,overrides=None):
        """Generates an ultimate frisbee player with position, level, win percentage, stats and contacts.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``position`` (default ``None``): Optional position value; the default or a generated value is used when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``position``, ``level``, ``age``, ``dominant_hand``, ``throw_accuracy_percent``, ``catch_rate_percent``, ``goals_count``, ``assists_count``, ``games_played``, ``games_won``, ``win_percent``, ``best_disc_type``, ``membership_tier``, ``joined_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ultimate Frisbee Player |
        """
        club=club or self.generate_ultimate_frisbee_club(); name=name or self._person(); pos=position or random.choice(self.POSITIONS); level=level or random.choice(club.get("levels",["Competitive"])); games=random.randint(10,300); wins=random.randint(0,games)
        record={"player_id":f"ufp_{secrets.token_hex(4)}","player_code":f"PLR-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@player.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","position":pos,"level":level,"age":random.randint(14,55),"dominant_hand":random.choice(["Right","Left"]),"throw_accuracy_percent":round(random.uniform(55,96),1),"catch_rate_percent":round(random.uniform(60,98),1),"goals_count":random.randint(0,500),"assists_count":random.randint(0,600),"games_played":games,"games_won":wins,"win_percent":round(wins/games*100.0,1) if games else 0.0,"best_disc_type":random.choice(self.DISC_TYPES),"membership_tier":random.choice(list(self.TIERS.keys())),"joined_date":(self._now().date()-timedelta(days=random.randint(20,1800))).isoformat(),"club":club,"currency":"SAR","status":status or random.choice(["active","active","game_fit","injured","training","inactive"]),"notes":random.choice(["","Team captain","Great handler","Deep threat","University star"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ultimate Frisbee Coach")
    def generate_ultimate_frisbee_coach(self,club=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an ultimate frisbee coach with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``teams_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ultimate Frisbee Coach |
        """
        club=club or self.generate_ultimate_frisbee_club(); name=name or self._person()
        record={"coach_id":f"ufg_{secrets.token_hex(4)}","coach_code":f"COACH-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@coach.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Throwing","Catching","Cutting","Offense","Defense","Team Strategy","Beach Ultimate","Youth Coaching"]),"certifications":random.sample(["Ultimate Coach Level 1","Ultimate Coach Level 2","First Aid","Strength & Conditioning","Youth Coaching","Tournament Official"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"teams_coached":random.randint(1,30),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"hourly_rate":float(club.get("coaching_price_per_hour",220.0)),"rating":round(random.uniform(4.1,5.0),1),"club":club,"currency":"SAR","status":status or random.choice(["active","coaching","on_field","on_leave","training","inactive"]),"notes":random.choice(["","Throwing expert","Bilingual","Youth academy","Team strategy"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ultimate Frisbee Team")
    def generate_ultimate_frisbee_team(self,club=None,coach=None,name=None,division=None,players_count=None,status=None,overrides=None):
        """Generates an ultimate frisbee team with division, roster size, coach, format and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``division`` (default ``None``): Optional division value; the default or a generated value is used when omitted.
        - ``players_count`` (default ``None``): Optional number of players items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``team_id``, ``team_code``, ``club_id``, ``club_name``, ``name``, ``division``, ``format``, ``level``, ``coach_id``, ``coach_name``, ``players_count``, ``captain_name``, ``home_field``, ``founded_year``, ``wins``, ``losses``, ``training_sessions_per_week``, ``club``, ``coach``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ultimate Frisbee Team |
        """
        club=club or self.generate_ultimate_frisbee_club(); coach=coach or self.generate_ultimate_frisbee_coach(club=club); name=name or f"{club.get('name','Club')} {random.choice(['Team A','Team B','Mixed Team','Youth Team','University Team'])}"; count=int(players_count) if players_count is not None else random.choice([7,10,12,15,20,25])
        record={"team_id":f"uft_{secrets.token_hex(4)}","team_code":f"TEAM-{random.randint(100,999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"division":division or random.choice(["Premier","Division 1","Division 2","Mixed League","University League"]),"format":random.choice(club.get("formats",self.FORMATS)),"level":random.choice(club.get("levels",["Senior"])),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"players_count":count,"captain_name":self._person(),"home_field":random.choice(["Field 1","Field 2","Main Field","Indoor Field"]),"founded_year":random.randint(1990,self._now().year),"wins":random.randint(0,50),"losses":random.randint(0,50),"training_sessions_per_week":random.randint(2,5),"club":club,"coach":coach,"currency":"SAR","status":status or random.choice(["active","active","in_season","training","off_season","inactive"]),"notes":random.choice(["","League leaders","Youth development","Strong handlers","New team"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ultimate Frisbee Game")
    def generate_ultimate_frisbee_game(self,club=None,home_team=None,away_team=None,game_date=None,scores_home=None,scores_away=None,status=None,overrides=None):
        """Generates an ultimate frisbee game with teams, scores, winner, margin and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``home_team`` (default ``None``): Optional home team value; the default or a generated value is used when omitted.
        - ``away_team`` (default ``None``): Optional away team value; the default or a generated value is used when omitted.
        - ``game_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``scores_home`` (default ``None``): Optional scores home value; the default or a generated value is used when omitted.
        - ``scores_away`` (default ``None``): Optional scores away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``game_id``, ``game_code``, ``club_id``, ``home_team_id``, ``home_team_name``, ``away_team_id``, ``away_team_name``, ``date``, ``start_time``, ``field``, ``format``, ``scores_home``, ``scores_away``, ``winner``, ``result``, ``margin``, ``total_goals``, ``points_played``, ``spirit_score_home``, ``spirit_score_away``, ``attendance``, ``referee_name``, ``club``, ``home_team``, ``away_team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ultimate Frisbee Game |
        """
        club=club or self.generate_ultimate_frisbee_club(); ht=home_team or self.generate_ultimate_frisbee_team(club=club); at=away_team or self.generate_ultimate_frisbee_team(club=club); day=date.fromisoformat(str(game_date)) if game_date else self._date_from_days(0); ph=int(scores_home) if scores_home is not None else random.randint(5,25); pa=int(scores_away) if scores_away is not None else random.randint(5,25)
        if ph==pa: ph+=1
        record={"game_id":f"ufm_{secrets.token_hex(4)}","game_code":f"GAME-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"home_team_id":ht.get("team_id"),"home_team_name":ht.get("name"),"away_team_id":at.get("team_id"),"away_team_name":at.get("name"),"date":day.isoformat(),"start_time":random.choice(["16:00","17:00","18:00","19:00","20:00"]),"field":random.choice(["Field 1","Field 2","Main Field","Away Field"]),"format":random.choice(club.get("formats",self.FORMATS)),"scores_home":ph,"scores_away":pa,"winner":ht.get("name") if ph>pa else at.get("name"),"result":"Home Win" if ph>pa else "Away Win","margin":abs(ph-pa),"total_goals":ph+pa,"points_played":random.randint(0,60),"spirit_score_home":round(random.uniform(8,10),1),"spirit_score_away":round(random.uniform(8,10),1),"attendance":random.randint(10,500),"referee_name":self._person(),"club":club,"home_team":ht,"away_team":at,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Close game","Great defense","League fixture","Spirit award"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ultimate Frisbee Tournament")
    def generate_ultimate_frisbee_tournament(self,club=None,name=None,format=None,start_date=None,days=None,teams=None,entry_fee=None,status=None,overrides=None):
        """Generates an ultimate frisbee tournament with dates, teams, entry fees, prize pool and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``format`` (default ``None``): Optional screening format override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``teams`` (default ``None``): Optional teams value; the default or a generated value is used when omitted.
        - ``entry_fee`` (default ``None``): Optional entry fee value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``format``, ``start_date``, ``end_date``, ``days``, ``teams_count``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``fields_used``, ``referees_count``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ultimate Frisbee Tournament |
        """
        club=club or self.generate_ultimate_frisbee_club(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(days) if days is not None else random.choice([1,2,3]); count=int(teams) if teams is not None else random.choice([8,12,16,24,32]); entry=float(entry_fee) if entry_fee is not None else round(random.uniform(100,350),2)
        record={"tournament_id":f"uftr_{secrets.token_hex(4)}","tournament_code":f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name or f"{random.choice(['Open','Club','National','University','Beach','Corporate'])} Ultimate Tournament","format":format or random.choice(club.get("formats",self.FORMATS)),"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur-1)).isoformat(),"days":dur,"teams_count":count,"entry_fee":entry,"total_entry_fees":round(entry*count,2),"prize_pool":round(entry*count*random.uniform(0.4,0.7),2),"fields_used":random.randint(1,max(1,int(club.get("fields_count",2) or 2))),"referees_count":random.randint(2,12),"club":club,"currency":"SAR","status":status or random.choice(["planned","entries_open","in_progress","completed","cancelled"]),"notes":random.choice(["","Ranking event","Finals on main field","Sponsor supported","Beach tournament"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ultimate Frisbee Tournament Entry")
    def generate_ultimate_frisbee_tournament_entry(self,club=None,tournament=None,team=None,entry_date=None,status=None,overrides=None):
        """Generates a tournament entry with seed, fee, payment state and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``club_id``, ``tournament_id``, ``tournament_name``, ``team_id``, ``team_name``, ``date``, ``seed``, ``entry_fee``, ``paid``, ``payment_method``, ``roster_submitted``, ``club``, ``tournament``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ultimate Frisbee Tournament Entry |
        """
        club=club or self.generate_ultimate_frisbee_club(); tournament=tournament or self.generate_ultimate_frisbee_tournament(club=club); team=team or self.generate_ultimate_frisbee_team(club=club); day=date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record={"entry_id":f"ufe_{secrets.token_hex(4)}","entry_code":f"ENT-{random.randint(100000,999999)}","club_id":club.get("club_id"),"tournament_id":tournament.get("tournament_id"),"tournament_name":tournament.get("name"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"seed":random.randint(1,max(2,int(tournament.get("teams_count",16) or 16))),"entry_fee":float(tournament.get("entry_fee",150.0)),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Bank Transfer","Cash","Online"]),"roster_submitted":random.choice([True,True,False]),"club":club,"tournament":tournament,"team":team,"currency":"SAR","status":status or random.choice(["registered","confirmed","confirmed","withdrawn","no_show"]),"notes":random.choice(["","Paid entry","Seeded team","Roster submitted","Needs field slot"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ultimate Frisbee Training Session")
    def generate_ultimate_frisbee_training_session(self,club=None,coach=None,team=None,session_date=None,duration_minutes=None,attendees=None,status=None,overrides=None):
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
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``team_id``, ``team_name``, ``date``, ``start_time``, ``duration_minutes``, ``attendees``, ``focus``, ``drills_count``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``club``, ``coach``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ultimate Frisbee Training Session |
        """
        club=club or self.generate_ultimate_frisbee_club(); coach=coach or self.generate_ultimate_frisbee_coach(club=club); team=team or self.generate_ultimate_frisbee_team(club=club); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,75,90,120]); count=int(attendees) if attendees is not None else random.randint(6,18); cost=round(float(coach.get("hourly_rate",220.0))*dur/60.0*(1 if count<=10 else 1.2),2); vat=round(cost*0.15,2)
        record={"session_id":f"ufts_{secrets.token_hex(4)}","session_code":f"SES-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"start_time":random.choice(["06:00","07:00","16:00","17:00","18:00","19:00"]),"duration_minutes":dur,"attendees":count,"focus":random.choice(["Throwing","Catching","Cutting","Offense","Defense","Team Strategy","Beach Drills","Fitness"]),"drills_count":random.randint(4,16),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"club":club,"coach":coach,"team":team,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","completed","completed","cancelled"]),"notes":random.choice(["","Throwing drills","Catching practice","Offense work","Scrimmage night"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ultimate Frisbee Membership")
    def generate_ultimate_frisbee_membership(self,club=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates an ultimate frisbee membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``training_sessions_monthly``, ``coaching_included``, ``guest_passes``, ``field_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ultimate Frisbee Membership |
        """
        club=club or self.generate_ultimate_frisbee_club(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); monthly=round(self.TIERS[tier]/12.0,2); sub=round(monthly*dur,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"ufmm_{secrets.token_hex(4)}","membership_number":f"UFM-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"monthly_fee":monthly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"training_sessions_monthly":{"Social":4,"Recreational":8,"Competitive":20,"University":12,"Elite":30}.get(tier,4),"coaching_included":tier in ("Competitive","University","Elite"),"guest_passes":{"Social":1,"Recreational":2,"Competitive":4,"University":2,"Elite":6}.get(tier,1),"field_discount_percent":{"Social":10,"Recreational":15,"Competitive":20,"University":15,"Elite":30}.get(tier,10),"club":club,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Field discount","Training access","Guest passes","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ultimate Frisbee Field Booking")
    def generate_ultimate_frisbee_field_booking(self,club=None,team=None,booking_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a field booking with date, duration, hourly rate, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``club_name``, ``team_id``, ``team_name``, ``date``, ``start_time``, ``duration_minutes``, ``field``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``discs_included``, ``lights_requested``, ``club``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ultimate Frisbee Field Booking |
        """
        club=club or self.generate_ultimate_frisbee_club(); team=team or self.generate_ultimate_frisbee_team(club=club); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,90,120]); hourly=float(club.get("field_hourly_rate",220.0)); sub=round(hourly*dur/60.0,2); dp=10 if dur>=120 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"ufb_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"start_time":random.choice(["15:00","16:00","17:00","18:00","19:00","20:00"]),"duration_minutes":dur,"field":random.choice(["Field 1","Field 2","Main Field","Indoor Field"]),"hourly_rate":hourly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"discs_included":random.choice([True,True,False]),"lights_requested":random.choice([True,False]),"club":club,"team":team,"currency":"SAR","status":status or random.choice(["booked","confirmed","in_use","completed","completed","cancelled"]),"notes":random.choice(["","Evening training","Discs included","Lights requested","Field ready"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ultimate Frisbee Club Invoice")
    def generate_ultimate_frisbee_club_invoice(self,club=None,field_booking=None,tournament_entry=None,training_session=None,membership=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled ultimate frisbee invoice from field bookings, entries, training and memberships.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``field_booking`` (default ``None``): Optional field booking value; the default or a generated value is used when omitted.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``training_session`` (default ``None``): Optional training session value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ultimate Frisbee Club Invoice |
        """
        club=club or self.generate_ultimate_frisbee_club(); items=[]
        if field_booking: items.append({"description":f"Field booking ({field_booking.get('duration_minutes',0)} min)","quantity":1,"unit_price":float(field_booking.get("subtotal",0.0))})
        if tournament_entry: items.append({"description":f"Tournament entry: {tournament_entry.get('tournament_name','')}","quantity":1,"unit_price":float(tournament_entry.get("entry_fee",0.0))})
        if training_session: items.append({"description":f"Training session: {training_session.get('focus','Coaching')}","quantity":1,"unit_price":float(training_session.get("cost",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} ultimate membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if not items: items.append({"description":"Ultimate frisbee field session","quantity":1,"unit_price":float(club.get("field_hourly_rate",220.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"ufi_{secrets.token_hex(4)}","invoice_number":f"INV-UFC-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Cash","Apple Pay"]),"club":club,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Member discount applied","Field booking included","Tournament entry included"])}
        return self._merge_overrides(record,overrides)
