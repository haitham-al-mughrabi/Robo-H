import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class HockeyClubDataGenerator:
    """Robot Framework library for hockey-club test data: clubs, players, coaches, teams, games, tournaments, entries, training sessions, memberships, rink bookings and invoices.

    Generators are dynamic, derive game results, tournament totals, training and rink booking fees, membership discounts and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Hockey Club | city=Riyadh |
    | ${game}= | Generate Hockey Game | goals_home=4 | goals_away=2 |
    | ${booking}= | Generate Hockey Rink Booking | duration_minutes=90 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    POSITIONS=["Goalie","Left Wing","Center","Right Wing","Left Defense","Right Defense","Defenseman","Forward","Enforcer","Utility"]
    FORMATS=["Ice Hockey","Street Hockey","Field Hockey","Youth","League","Cup","Friendly","Tournament"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Sports City","Al Sahafah"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLUBS=["Riyadh Ice Wolves","Desert Blades","Gulf Warriors","Al Noor Hockey","Falcon HC","Capital Ice","Red Sea Rangers","Crescent Hockey"]
    TIERS={"Social":350.0,"Recreational":950.0,"Competitive":2300.0,"Junior":750.0,"Elite":4300.0}
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(HockeyClubDataGenerator.NAMES)} {random.choice(HockeyClubDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Hockey Positions")
    def get_hockey_positions(self):
        """Returns supported hockey positions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Hockey Positions |
        """
        return list(self.POSITIONS)
    @keyword("Get Hockey Match Formats")
    def get_hockey_match_formats(self):
        """Returns supported hockey match formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Hockey Match Formats |
        """
        return list(self.FORMATS)
    @keyword("Generate Hockey Club")
    def generate_hockey_club(self,name=None,city=None,status=None,overrides=None):
        """Generates a hockey club with rinks, teams, players, coaches, facilities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``rinks_count``, ``teams_count``, ``players_count``, ``coaches_count``, ``members_count``, ``formats``, ``levels``, ``membership_tiers``, ``ice_rink``, ``bleachers_seats``, ``pro_shop``, ``skate_sharpening``, ``gym``, ``changing_rooms``, ``parking_spaces``, ``coaching_price_per_hour``, ``rink_hourly_rate``, ``tournaments_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hockey Club |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLUBS)} {city}"
        record={"club_id":f"hkc_{secrets.token_hex(4)}","club_code":f"HKC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"president_name":self._person(),"head_coach":self._person(),"club_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Sports City Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@hockey.example.sa","website":f"https://www.hockey_{secrets.token_hex(2)}.example.sa","rinks_count":random.randint(1,5),"teams_count":random.randint(1,12),"players_count":random.randint(30,450),"coaches_count":random.randint(1,15),"members_count":random.randint(40,1000),"formats":random.sample(self.FORMATS,k=random.randint(3,6)),"levels":["Youth","Junior","Senior","Competitive","Elite","Masters"],"membership_tiers":list(self.TIERS.keys()),"ice_rink":random.choice([True,True,True]),"bleachers_seats":random.randint(50,1800),"pro_shop":random.choice([True,True,False]),"skate_sharpening":random.choice([True,True,False]),"gym":random.choice([True,True,False]),"changing_rooms":True,"parking_spaces":random.randint(20,260),"coaching_price_per_hour":round(random.uniform(140,480),2),"rink_hourly_rate":round(random.uniform(180,600),2),"tournaments_per_year":random.randint(2,12),"opening_hours":random.choice(["06:00-23:00","07:00-23:00","08:00-22:00","24 hours"]),"staff_count":random.randint(5,90),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1200),"currency":"SAR","status":status or random.choice(["open","open","busy","game_day","training","maintenance","closed"]),"notes":random.choice(["","Youth academy","Pro shop","Skate sharpening","Tournaments"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hockey Player")
    def generate_hockey_player(self,club=None,name=None,position=None,level=None,status=None,overrides=None):
        """Generates a hockey player with position, level, physical stats, scoring stats and contacts.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``position`` (default ``None``): Optional position value; the default or a generated value is used when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``position``, ``level``, ``age``, ``height_cm``, ``weight_kg``, ``shoots``, ``jersey_number``, ``games_played``, ``goals``, ``assists``, ``points``, ``penalty_minutes``, ``save_percent``, ``membership_tier``, ``joined_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hockey Player |
        """
        club=club or self.generate_hockey_club(); name=name or self._person(); pos=position or random.choice(self.POSITIONS); level=level or random.choice(club.get("levels",["Senior"]))
        record={"player_id":f"hkp_{secrets.token_hex(4)}","player_code":f"PLR-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@player.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","position":pos,"level":level,"age":random.randint(15,40),"height_cm":random.randint(160,205),"weight_kg":random.randint(60,130),"shoots":random.choice(["Left","Right"]),"jersey_number":random.randint(1,99),"games_played":random.randint(0,400),"goals":random.randint(0,350),"assists":random.randint(0,450),"points":0,"penalty_minutes":random.randint(0,180),"save_percent":round(random.uniform(85,95),1) if pos=="Goalie" else 0.0,"membership_tier":random.choice(list(self.TIERS.keys())),"joined_date":(self._now().date()-timedelta(days=random.randint(20,1800))).isoformat(),"club":club,"currency":"SAR","status":status or random.choice(["active","active","game_fit","injured","training","inactive"]),"notes":random.choice(["","Team captain","Playmaker","Top scorer","Strong defender"])}
        record["points"]=int(record["goals"])+int(record["assists"])
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hockey Coach")
    def generate_hockey_coach(self,club=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a hockey coach with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``teams_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hockey Coach |
        """
        club=club or self.generate_hockey_club(); name=name or self._person()
        record={"coach_id":f"hkg_{secrets.token_hex(4)}","coach_code":f"COACH-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@coach.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Offense","Defense","Goalie","Power Play","Penalty Kill","Skating","Youth Development","Fitness","Conditioning"]),"certifications":random.sample(["Hockey Coach Level 1","Hockey Coach Level 2","Hockey Coach Level 3","First Aid","Strength & Conditioning","Goalie Coaching"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"teams_coached":random.randint(1,35),"languages":random.sample(["Arabic","English","French","Russian","Swedish"],k=random.randint(1,3)),"hourly_rate":float(club.get("coaching_price_per_hour",260.0)),"rating":round(random.uniform(4.1,5.0),1),"club":club,"currency":"SAR","status":status or random.choice(["active","coaching","on_leave","training","inactive"]),"notes":random.choice(["","Power play expert","Youth academy","Goalie coach","Bilingual"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hockey Team")
    def generate_hockey_team(self,club=None,coach=None,name=None,division=None,players_count=None,status=None,overrides=None):
        """Generates a hockey team with division, roster size, coach, format and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``division`` (default ``None``): Optional division value; the default or a generated value is used when omitted.
        - ``players_count`` (default ``None``): Optional number of players items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``team_id``, ``team_code``, ``club_id``, ``club_name``, ``name``, ``division``, ``format``, ``level``, ``coach_id``, ``coach_name``, ``players_count``, ``captain_name``, ``home_rink``, ``founded_year``, ``wins``, ``losses``, ``overtime_losses``, ``training_sessions_per_week``, ``kit_colors``, ``club``, ``coach``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hockey Team |
        """
        club=club or self.generate_hockey_club(); coach=coach or self.generate_hockey_coach(club=club); name=name or f"{club.get('name','Club')} {random.choice(['First Team','Youth','Junior','Senior','Development','Masters'])}"; count=int(players_count) if players_count is not None else random.choice([12,15,18,20,23])
        record={"team_id":f"hkt_{secrets.token_hex(4)}","team_code":f"TEAM-{random.randint(100,999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"division":division or random.choice(["Premier","Division 1","Division 2","Youth League","Ice Cup"]),"format":random.choice(club.get("formats",self.FORMATS)),"level":random.choice(club.get("levels",["Senior"])),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"players_count":count,"captain_name":self._person(),"home_rink":random.choice(["Rink 1","Rink 2","Main Arena","Practice Rink"]),"founded_year":random.randint(1990,self._now().year),"wins":random.randint(0,50),"losses":random.randint(0,50),"overtime_losses":random.randint(0,15),"training_sessions_per_week":random.randint(2,6),"kit_colors":random.sample(["Red","Blue","Green","Black","Gold","White","Maroon"],k=2),"club":club,"coach":coach,"currency":"SAR","status":status or random.choice(["active","active","in_season","training","off_season","inactive"]),"notes":random.choice(["","League leaders","Youth development","Strong defense","New kit"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hockey Game")
    def generate_hockey_game(self,club=None,home_team=None,away_team=None,game_date=None,goals_home=None,goals_away=None,status=None,overrides=None):
        """Generates a hockey game with teams, goals, winner, margin and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``home_team`` (default ``None``): Optional home team value; the default or a generated value is used when omitted.
        - ``away_team`` (default ``None``): Optional away team value; the default or a generated value is used when omitted.
        - ``game_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``goals_home`` (default ``None``): Optional goals home value; the default or a generated value is used when omitted.
        - ``goals_away`` (default ``None``): Optional goals away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``game_id``, ``game_code``, ``club_id``, ``home_team_id``, ``home_team_name``, ``away_team_id``, ``away_team_name``, ``date``, ``start_time``, ``venue``, ``goals_home``, ``goals_away``, ``winner``, ``result``, ``margin``, ``shots_home``, ``shots_away``, ``power_play_goals_home``, ``power_play_goals_away``, ``penalty_minutes_home``, ``penalty_minutes_away``, ``attendance``, ``referee_name``, ``overtime``, ``club``, ``home_team``, ``away_team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hockey Game |
        """
        club=club or self.generate_hockey_club(); ht=home_team or self.generate_hockey_team(club=club); at=away_team or self.generate_hockey_team(club=club); day=date.fromisoformat(str(game_date)) if game_date else self._date_from_days(0); gh=int(goals_home) if goals_home is not None else random.randint(0,8); ga=int(goals_away) if goals_away is not None else random.randint(0,8)
        if gh==ga: gh+=1
        record={"game_id":f"hkm_{secrets.token_hex(4)}","game_code":f"GAME-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"home_team_id":ht.get("team_id"),"home_team_name":ht.get("name"),"away_team_id":at.get("team_id"),"away_team_name":at.get("name"),"date":day.isoformat(),"start_time":random.choice(["16:00","17:00","18:00","19:00","20:00"]),"venue":random.choice(["Main Arena","Away Rink","Sports City","Practice Rink"]),"goals_home":gh,"goals_away":ga,"winner":ht.get("name") if gh>ga else at.get("name"),"result":"Home Win" if gh>ga else "Away Win","margin":abs(gh-ga),"shots_home":random.randint(15,45),"shots_away":random.randint(15,45),"power_play_goals_home":random.randint(0,4),"power_play_goals_away":random.randint(0,4),"penalty_minutes_home":random.randint(0,20),"penalty_minutes_away":random.randint(0,20),"attendance":random.randint(50,2500),"referee_name":self._person(),"overtime":random.choice([False,False,False,True]),"club":club,"home_team":ht,"away_team":at,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Close game","Power play goals","League fixture","Rivalry game"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hockey Tournament")
    def generate_hockey_tournament(self,club=None,name=None,format=None,start_date=None,days=None,teams=None,status=None,overrides=None):
        """Generates a hockey tournament with dates, teams, entry fees, prize pool and status.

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
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``format``, ``start_date``, ``end_date``, ``days``, ``teams_count``, ``players_per_team``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``rinks_used``, ``referees_count``, ``streamed``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hockey Tournament |
        """
        club=club or self.generate_hockey_club(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(days) if days is not None else random.choice([1,2,3]); count=int(teams) if teams is not None else random.choice([8,12,16,24]); entry=round(random.uniform(150,900),2)
        record={"tournament_id":f"hktn_{secrets.token_hex(4)}","tournament_code":f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name or f"{random.choice(['Open','Club','National','Youth','Ramadan','Corporate'])} Hockey Tournament","format":format or random.choice(club.get("formats",self.FORMATS)),"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur-1)).isoformat(),"days":dur,"teams_count":count,"players_per_team":random.choice([10,12,15,20]),"entry_fee":entry,"total_entry_fees":round(entry*count,2),"prize_pool":round(entry*count*random.uniform(0.4,0.7),2),"rinks_used":random.randint(1,max(1,int(club.get("rinks_count",2) or 2))),"referees_count":random.randint(2,16),"streamed":random.choice([True,False]),"club":club,"currency":"SAR","status":status or random.choice(["planned","entries_open","in_progress","completed","cancelled"]),"notes":random.choice(["","Ranking event","Finals on main rink","Sponsor supported","Youth tournament"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hockey Tournament Entry")
    def generate_hockey_tournament_entry(self,club=None,tournament=None,team=None,entry_date=None,status=None,overrides=None):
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
        | ${result}= | Generate Hockey Tournament Entry |
        """
        club=club or self.generate_hockey_club(); tournament=tournament or self.generate_hockey_tournament(club=club); team=team or self.generate_hockey_team(club=club); day=date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record={"entry_id":f"hke_{secrets.token_hex(4)}","entry_code":f"ENT-{random.randint(100000,999999)}","club_id":club.get("club_id"),"tournament_id":tournament.get("tournament_id"),"tournament_name":tournament.get("name"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"seed":random.randint(1,max(2,int(tournament.get("teams_count",16) or 16))),"entry_fee":float(tournament.get("entry_fee",300.0)),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Bank Transfer","Cash","Online"]),"roster_submitted":random.choice([True,True,False]),"club":club,"tournament":tournament,"team":team,"currency":"SAR","status":status or random.choice(["registered","confirmed","confirmed","withdrawn","no_show"]),"notes":random.choice(["","Paid entry","Seeded team","Roster submitted","Needs ice slot"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hockey Training Session")
    def generate_hockey_training_session(self,club=None,coach=None,team=None,session_date=None,duration_minutes=None,attendees=None,status=None,overrides=None):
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
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``team_id``, ``team_name``, ``date``, ``start_time``, ``duration_minutes``, ``attendees``, ``focus``, ``drills_count``, ``intensity``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``club``, ``coach``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hockey Training Session |
        """
        club=club or self.generate_hockey_club(); coach=coach or self.generate_hockey_coach(club=club); team=team or self.generate_hockey_team(club=club); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,75,90,120]); count=int(attendees) if attendees is not None else random.randint(8,22); cost=round(float(coach.get("hourly_rate",260.0))*dur/60.0*(1 if count<=12 else 1.25),2); vat=round(cost*0.15,2)
        record={"session_id":f"hkts_{secrets.token_hex(4)}","session_code":f"SES-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"start_time":random.choice(["06:00","07:00","16:00","17:00","18:00","19:00"]),"duration_minutes":dur,"attendees":count,"focus":random.choice(["Skating","Shooting","Power Play","Penalty Kill","Goalie","Defense","Fitness","Scrimmage"]),"drills_count":random.randint(4,16),"intensity":random.choice(["Low","Moderate","High","Very High"]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"club":club,"coach":coach,"team":team,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","completed","completed","cancelled"]),"notes":random.choice(["","Skating drills","Shooting practice","Scrimmage night","Fitness focus"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hockey Membership")
    def generate_hockey_membership(self,club=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a hockey membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``training_sessions_monthly``, ``coaching_included``, ``guest_passes``, ``game_ticket_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hockey Membership |
        """
        club=club or self.generate_hockey_club(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); monthly=round(self.TIERS[tier]/12.0,2); sub=round(monthly*dur,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"hkmm_{secrets.token_hex(4)}","membership_number":f"HKM-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"monthly_fee":monthly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"training_sessions_monthly":{"Social":4,"Recreational":8,"Competitive":20,"Junior":8,"Elite":30}.get(tier,4),"coaching_included":tier in ("Competitive","Junior","Elite"),"guest_passes":{"Social":1,"Recreational":2,"Competitive":4,"Junior":1,"Elite":6}.get(tier,1),"game_ticket_discount_percent":{"Social":0,"Recreational":10,"Competitive":20,"Junior":15,"Elite":30}.get(tier,5),"club":club,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Skate sharpening discount","Training access","Renewal reminder set","Youth academy"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hockey Rink Booking")
    def generate_hockey_rink_booking(self,club=None,team=None,booking_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a rink booking with date, duration, hourly rate, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``team_id``, ``team_name``, ``date``, ``start_time``, ``duration_minutes``, ``rink``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``ice_resurfaced``, ``changing_rooms``, ``scoreboard_requested``, ``club``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hockey Rink Booking |
        """
        club=club or self.generate_hockey_club(); team=team or self.generate_hockey_team(club=club); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,90,120]); hourly=float(club.get("rink_hourly_rate",300.0)); sub=round(hourly*dur/60.0,2); dp=10 if dur>=120 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"hkb_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"start_time":random.choice(["15:00","16:00","17:00","18:00","19:00","20:00"]),"duration_minutes":dur,"rink":random.choice(["Rink 1","Rink 2","Main Arena","Practice Rink"]),"hourly_rate":hourly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"ice_resurfaced":random.choice([True,True,False]),"changing_rooms":True,"scoreboard_requested":random.choice([True,False]),"club":club,"team":team,"currency":"SAR","status":status or random.choice(["booked","confirmed","in_use","completed","completed","cancelled"]),"notes":random.choice(["","Evening training","Game prep","Scoreboard requested","Ice resurfaced"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hockey Club Invoice")
    def generate_hockey_club_invoice(self,club=None,rink_booking=None,tournament_entry=None,training_session=None,membership=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled hockey invoice from rink bookings, entries, training and memberships.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``rink_booking`` (default ``None``): Optional rink booking value; the default or a generated value is used when omitted.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``training_session`` (default ``None``): Optional training session value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hockey Club Invoice |
        """
        club=club or self.generate_hockey_club(); items=[]
        if rink_booking: items.append({"description":f"Rink booking ({rink_booking.get('duration_minutes',0)} min)","quantity":1,"unit_price":float(rink_booking.get("subtotal",0.0))})
        if tournament_entry: items.append({"description":f"Tournament entry: {tournament_entry.get('tournament_name','')}","quantity":1,"unit_price":float(tournament_entry.get("entry_fee",0.0))})
        if training_session: items.append({"description":f"Training session: {training_session.get('focus','Coaching')}","quantity":1,"unit_price":float(training_session.get("cost",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} hockey membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if not items: items.append({"description":"Hockey rink session","quantity":1,"unit_price":float(club.get("rink_hourly_rate",300.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"hki_{secrets.token_hex(4)}","invoice_number":f"INV-HKC-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Cash","Apple Pay"]),"club":club,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Member discount applied","Rink booking included","Tournament entry included"])}
        return self._merge_overrides(record,overrides)
