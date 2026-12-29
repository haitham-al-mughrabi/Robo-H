import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class RugbyClubDataGenerator:
    """Robot Framework library for rugby-club test data: clubs, players, coaches, teams, matches, tournaments, entries, training sessions, memberships, pitch bookings and invoices.

    Generators are dynamic, derive match results, tournament totals, training fees, booking fees, membership discounts and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Rugby Club | city=Riyadh |
    | ${match}= | Generate Rugby Match | points_home=24 | points_away=17 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    POSITIONS=["Prop","Hooker","Lock","Flanker","Number 8","Scrum-Half","Fly-Half","Centre","Wing","Fullback"]
    FORMATS=["15s","7s","10s","Touch Rugby","Tag Rugby","Sevens Tournament","Friendly","League"]
    LEVELS=["Beginner","Junior","Youth","Senior","Competitive","Elite","Masters"]
    TIERS={"Social":400.0,"Recreational":1100.0,"Competitive":2600.0,"Junior":850.0,"Elite":4800.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Sports City","Al Sahafah"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLUBS=["Riyadh Rugby Club","Desert Bulls","Falcon Rugby","Gulf Warriors","Al Noor Rugby","Green Field RFC","Capital Rugby","Red Sea Rugby"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(RugbyClubDataGenerator.NAMES)} {random.choice(RugbyClubDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Rugby Club Positions")
    def get_rugby_club_positions(self):
        """Returns supported rugby positions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Rugby Club Positions |
        """
        return list(self.POSITIONS)
    @keyword("Get Rugby Club Match Formats")
    def get_rugby_club_match_formats(self):
        """Returns supported rugby match formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Rugby Club Match Formats |
        """
        return list(self.FORMATS)
    @keyword("Generate Rugby Club")
    def generate_rugby_club(self,name=None,city=None,status=None,overrides=None):
        """Generates a rugby club with teams, players, coaches, pitches, facilities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``teams_count``, ``pitches_count``, ``players_count``, ``coaches_count``, ``members_count``, ``formats``, ``levels``, ``membership_tiers``, ``clubhouse``, ``gym``, ``physio_room``, ``changing_rooms``, ``floodlights``, ``grandstand_seats``, ``parking_spaces``, ``coaching_price_per_hour``, ``pitch_hourly_rate``, ``membership_annual``, ``tournaments_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rugby Club |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLUBS)} {city}"
        record={"club_id":f"rbyc_{secrets.token_hex(4)}","club_code":f"RBY-{city[:3].upper()}-{random.randint(10,99)}","name":name,"president_name":self._person(),"head_coach":self._person(),"club_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Sports City Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@rugbyclub.example.sa","website":f"https://www.rugby_{secrets.token_hex(2)}.example.sa","teams_count":random.randint(1,10),"pitches_count":random.randint(1,4),"players_count":random.randint(30,400),"coaches_count":random.randint(1,12),"members_count":random.randint(50,900),"formats":random.sample(self.FORMATS,k=random.randint(3,6)),"levels":random.sample(self.LEVELS,k=random.randint(3,6)),"membership_tiers":list(self.TIERS.keys()),"clubhouse":random.choice([True,True,False]),"gym":random.choice([True,True,False]),"physio_room":random.choice([True,True,False]),"changing_rooms":True,"floodlights":random.choice([True,True,False]),"grandstand_seats":random.randint(20,500),"parking_spaces":random.randint(20,250),"coaching_price_per_hour":round(random.uniform(100,450),2),"pitch_hourly_rate":round(random.uniform(80,320),2),"membership_annual":self.TIERS["Competitive"],"tournaments_per_year":random.randint(2,14),"opening_hours":random.choice(["06:00-22:00","07:00-23:00","08:00-21:00","24 hours"]),"staff_count":random.randint(5,80),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1000),"currency":"SAR","status":status or random.choice(["open","open","busy","match_day","training","maintenance","closed"]),"notes":random.choice(["","Youth academy","Floodlit pitch","Clubhouse on site","7s tournaments"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rugby Player")
    def generate_rugby_player(self,club=None,name=None,position=None,level=None,status=None,overrides=None):
        """Generates a rugby player with position, level, physical stats, matches and contact details.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``position`` (default ``None``): Optional position value; the default or a generated value is used when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``position``, ``level``, ``age``, ``height_cm``, ``weight_kg``, ``preferred_foot``, ``nickname``, ``matches_played``, ``tries_scored``, ``tackles_made``, ``membership_tier``, ``joined_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rugby Player |
        """
        club=club or self.generate_rugby_club(); name=name or self._person(); pos=position or random.choice(self.POSITIONS); level=level or random.choice(club.get("levels",self.LEVELS))
        record={"player_id":f"rbyp_{secrets.token_hex(4)}","player_code":f"PLR-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@player.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","position":pos,"level":level,"age":random.randint(16,40),"height_cm":random.randint(165,205),"weight_kg":random.randint(70,130),"preferred_foot":random.choice(["Right","Left"]),"nickname":random.choice(["Bulldozer","Speedy","Tank","Flash","Kicker","Captain"]),"matches_played":random.randint(0,300),"tries_scored":random.randint(0,180),"tackles_made":random.randint(0,900),"membership_tier":random.choice(list(self.TIERS.keys())),"joined_date":(self._now().date()-timedelta(days=random.randint(20,1800))).isoformat(),"club":club,"currency":"SAR","status":status or random.choice(["active","active","active","match_fit","injured","training","inactive"]),"notes":random.choice(["","Team captain","Goal kicker","Lineout specialist","Fast winger"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rugby Coach")
    def generate_rugby_coach(self,club=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a rugby coach with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``teams_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rugby Coach |
        """
        club=club or self.generate_rugby_club(); name=name or self._person()
        record={"coach_id":f"rbyg_{secrets.token_hex(4)}","coach_code":f"COACH-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@coach.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Forwards","Backs","Scrum","Lineout","Defense","Attack","Kicking","7s Specialist","Youth Development","Conditioning"]),"certifications":random.sample(["World Rugby Level 1","World Rugby Level 2","World Rugby Level 3","First Aid","Strength & Conditioning","Referee Certification"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"teams_coached":random.randint(1,30),"languages":random.sample(["Arabic","English","French","Afrikaans","Spanish"],k=random.randint(1,3)),"hourly_rate":float(club.get("coaching_price_per_hour",220.0)),"rating":round(random.uniform(4.1,5.0),1),"club":club,"currency":"SAR","status":status or random.choice(["active","active","coaching","on_leave","training","inactive"]),"notes":random.choice(["","Forwards specialist","7s coach","Bilingual","Youth academy director"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rugby Team")
    def generate_rugby_team(self,club=None,coach=None,name=None,division=None,players_count=None,status=None,overrides=None):
        """Generates a rugby team with division, squad size, coach, format, pitch and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``division`` (default ``None``): Optional division value; the default or a generated value is used when omitted.
        - ``players_count`` (default ``None``): Optional number of players items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``team_id``, ``team_code``, ``club_id``, ``club_name``, ``name``, ``division``, ``format``, ``level``, ``coach_id``, ``coach_name``, ``players_count``, ``captain_name``, ``home_pitch``, ``founded_year``, ``wins``, ``losses``, ``draws``, ``training_sessions_per_week``, ``kit_colors``, ``club``, ``coach``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rugby Team |
        """
        club=club or self.generate_rugby_club(); coach=coach or self.generate_rugby_coach(club=club); name=name or f"{club.get('name','Club')} {random.choice(['First XV','Sevens','Youth','Development','Masters','Women'])}"; count=int(players_count) if players_count is not None else random.choice([12,15,22,25,30])
        record={"team_id":f"rbyt_{secrets.token_hex(4)}","team_code":f"TEAM-{random.randint(100,999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"division":division or random.choice(["Premier","Division 1","Division 2","Youth League","7s Circuit","Social"]),"format":random.choice(club.get("formats",self.FORMATS)),"level":random.choice(club.get("levels",self.LEVELS)),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"players_count":count,"captain_name":self._person(),"home_pitch":random.choice(["Main Pitch","Pitch 2","North Field","South Field"]),"founded_year":random.randint(1990,self._now().year),"wins":random.randint(0,40),"losses":random.randint(0,40),"draws":random.randint(0,8),"training_sessions_per_week":random.randint(2,5),"kit_colors":random.sample(["Red","Blue","Green","Black","Gold","White","Maroon"],k=2),"club":club,"coach":coach,"currency":"SAR","status":status or random.choice(["active","active","in_season","training","off_season","inactive"]),"notes":random.choice(["","League leaders","7s specialists","Youth development","New kit"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rugby Match")
    def generate_rugby_match(self,club=None,home_team=None,away_team=None,match_date=None,points_home=None,points_away=None,status=None,overrides=None):
        """Generates a rugby match with teams, points, winner, bonus points, referee and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``home_team`` (default ``None``): Optional home team value; the default or a generated value is used when omitted.
        - ``away_team`` (default ``None``): Optional away team value; the default or a generated value is used when omitted.
        - ``match_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``points_home`` (default ``None``): Optional points home value; the default or a generated value is used when omitted.
        - ``points_away`` (default ``None``): Optional points away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``match_id``, ``match_code``, ``club_id``, ``home_team_id``, ``home_team_name``, ``away_team_id``, ``away_team_name``, ``date``, ``kickoff_time``, ``venue``, ``points_home``, ``points_away``, ``winner``, ``result``, ``margin``, ``home_tries``, ``away_tries``, ``home_bonus_point``, ``away_bonus_point``, ``referee_name``, ``attendance``, ``duration_minutes``, ``club``, ``home_team``, ``away_team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rugby Match |
        """
        club=club or self.generate_rugby_club(); ht=home_team or self.generate_rugby_team(club=club); at=away_team or self.generate_rugby_team(club=club); day=date.fromisoformat(str(match_date)) if match_date else self._date_from_days(0); hp=int(points_home) if points_home is not None else random.randint(0,45); ap=int(points_away) if points_away is not None else random.randint(0,45)
        if hp==ap: hp+=3
        record={"match_id":f"rbym_{secrets.token_hex(4)}","match_code":f"MATCH-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"home_team_id":ht.get("team_id"),"home_team_name":ht.get("name"),"away_team_id":at.get("team_id"),"away_team_name":at.get("name"),"date":day.isoformat(),"kickoff_time":random.choice(["15:00","16:00","17:00","19:00","20:00"]),"venue":random.choice(["Main Pitch","Away Ground","National Stadium","Sports City"]),"points_home":hp,"points_away":ap,"winner":ht.get("name") if hp>ap else at.get("name"),"result":"Home Win" if hp>ap else "Away Win","margin":abs(hp-ap),"home_tries":random.randint(0,7),"away_tries":random.randint(0,7),"home_bonus_point":hp>=30 or abs(hp-ap)<=7,"away_bonus_point":ap>=30 or abs(hp-ap)<=7,"referee_name":self._person(),"attendance":random.randint(50,2500),"duration_minutes":random.randint(60,100),"club":club,"home_team":ht,"away_team":at,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Close match","Bonus point try","League fixture","Rivalry game"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rugby Tournament")
    def generate_rugby_tournament(self,club=None,name=None,format=None,start_date=None,days=None,teams=None,status=None,overrides=None):
        """Generates a rugby tournament with dates, teams, entry fees, prize pool and status.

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
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``format``, ``start_date``, ``end_date``, ``days``, ``teams_count``, ``players_per_team``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``pitches_used``, ``referees_count``, ``medical_staff_count``, ``streamed``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rugby Tournament |
        """
        club=club or self.generate_rugby_club(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(days) if days is not None else random.choice([1,2,3]); count=int(teams) if teams is not None else random.choice([8,12,16,24,32]); entry=round(random.uniform(100,700),2)
        record={"tournament_id":f"rbyn_{secrets.token_hex(4)}","tournament_code":f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name or f"{random.choice(['Open','Club','National','7s','Youth','Ramadan'])} Rugby Tournament","format":format or random.choice(club.get("formats",self.FORMATS)),"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur-1)).isoformat(),"days":dur,"teams_count":count,"players_per_team":random.choice([7,10,15]),"entry_fee":entry,"total_entry_fees":round(entry*count,2),"prize_pool":round(entry*count*random.uniform(0.4,0.7),2),"pitches_used":random.randint(1,max(1,int(club.get("pitches_count",2) or 2))),"referees_count":random.randint(2,12),"medical_staff_count":random.randint(1,8),"streamed":random.choice([True,False]),"club":club,"currency":"SAR","status":status or random.choice(["planned","entries_open","in_progress","completed","cancelled"]),"notes":random.choice(["","Ranking event","7s format","Finals on main pitch","Sponsor supported"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rugby Tournament Entry")
    def generate_rugby_tournament_entry(self,club=None,tournament=None,team=None,entry_date=None,status=None,overrides=None):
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
        | ${result}= | Generate Rugby Tournament Entry |
        """
        club=club or self.generate_rugby_club(); tournament=tournament or self.generate_rugby_tournament(club=club); team=team or self.generate_rugby_team(club=club); day=date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record={"entry_id":f"rbye_{secrets.token_hex(4)}","entry_code":f"ENT-{random.randint(100000,999999)}","club_id":club.get("club_id"),"tournament_id":tournament.get("tournament_id"),"tournament_name":tournament.get("name"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"seed":random.randint(1,max(2,int(tournament.get("teams_count",16) or 16))),"entry_fee":float(tournament.get("entry_fee",200.0)),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Bank Transfer","Cash","Online"]),"roster_submitted":random.choice([True,True,False]),"club":club,"tournament":tournament,"team":team,"currency":"SAR","status":status or random.choice(["registered","confirmed","confirmed","withdrawn","no_show"]),"notes":random.choice(["","Paid entry","Seeded team","Roster submitted","Needs pitch assignment"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rugby Training Session")
    def generate_rugby_training_session(self,club=None,coach=None,team=None,session_date=None,duration_minutes=None,attendees=None,status=None,overrides=None):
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
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``team_id``, ``team_name``, ``date``, ``start_time``, ``duration_minutes``, ``attendees``, ``focus``, ``drills_count``, ``intensity``, ``contact_session``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``club``, ``coach``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rugby Training Session |
        """
        club=club or self.generate_rugby_club(); coach=coach or self.generate_rugby_coach(club=club); team=team or self.generate_rugby_team(club=club); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,75,90,120]); count=int(attendees) if attendees is not None else random.randint(8,30); cost=round(float(coach.get("hourly_rate",220.0))*dur/60.0*(1 if count<=10 else 1.25),2); vat=round(cost*0.15,2)
        record={"session_id":f"rbyts_{secrets.token_hex(4)}","session_code":f"SES-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"start_time":random.choice(["06:00","07:00","17:00","18:00","19:00","20:00"]),"duration_minutes":dur,"attendees":count,"focus":random.choice(["Scrum","Lineout","Defense","Attack","Fitness","Kicking","7s Conditioning","Match Prep"]),"drills_count":random.randint(4,14),"intensity":random.choice(["Low","Moderate","High","Very High"]),"contact_session":random.choice([True,True,False]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"club":club,"coach":coach,"team":team,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","completed","completed","cancelled"]),"notes":random.choice(["","Contact session","Fitness focus","Scrum machine used","Match prep"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rugby Membership")
    def generate_rugby_membership(self,club=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a rugby membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``training_sessions_monthly``, ``coaching_included``, ``guest_passes``, ``match_ticket_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rugby Membership |
        """
        club=club or self.generate_rugby_club(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); monthly=round(self.TIERS[tier]/12.0,2); sub=round(monthly*dur,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"rbymm_{secrets.token_hex(4)}","membership_number":f"RBYM-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"monthly_fee":monthly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_amount":vat,"total":round(sub-disc+vat,2),"training_sessions_monthly":{"Social":4,"Recreational":8,"Competitive":20,"Junior":8,"Elite":30}.get(tier,4),"coaching_included":tier in ("Competitive","Junior","Elite"),"guest_passes":{"Social":1,"Recreational":2,"Competitive":4,"Junior":1,"Elite":6}.get(tier,1),"match_ticket_discount_percent":{"Social":0,"Recreational":10,"Competitive":20,"Junior":15,"Elite":30}.get(tier,5),"club":club,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Training access","Match ticket discount","Renewal reminder set","Youth academy"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rugby Pitch Booking")
    def generate_rugby_pitch_booking(self,club=None,team=None,booking_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a pitch booking with date, duration, hourly rate, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``team_id``, ``team_name``, ``date``, ``start_time``, ``duration_minutes``, ``pitch``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``floodlights_required``, ``changing_rooms``, ``match_ready``, ``club``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rugby Pitch Booking |
        """
        club=club or self.generate_rugby_club(); team=team or self.generate_rugby_team(club=club); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,90,120]); hourly=float(club.get("pitch_hourly_rate",200.0)); sub=round(hourly*dur/60.0,2); dp=10 if dur>=120 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"rbyb_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"start_time":random.choice(["15:00","16:00","17:00","18:00","19:00","20:00"]),"duration_minutes":dur,"pitch":random.choice(["Main Pitch","Pitch 2","North Field","South Field"]),"hourly_rate":hourly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"floodlights_required":random.choice([True,True,False]),"changing_rooms":True,"match_ready":random.choice([True,False]),"club":club,"team":team,"currency":"SAR","status":status or random.choice(["booked","confirmed","in_use","completed","completed","cancelled"]),"notes":random.choice(["","Evening training","Match prep","Floodlights requested","Pitch marked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rugby Club Invoice")
    def generate_rugby_club_invoice(self,club=None,pitch_booking=None,tournament_entry=None,training_session=None,membership=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled rugby invoice from pitch bookings, entries, training and memberships.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``pitch_booking`` (default ``None``): Optional pitch booking value; the default or a generated value is used when omitted.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``training_session`` (default ``None``): Optional training session value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rugby Club Invoice |
        """
        club=club or self.generate_rugby_club(); items=[]
        if pitch_booking: items.append({"description":f"Pitch booking ({pitch_booking.get('duration_minutes',0)} min)","quantity":1,"unit_price":float(pitch_booking.get("subtotal",0.0))})
        if tournament_entry: items.append({"description":f"Tournament entry: {tournament_entry.get('tournament_name','')}","quantity":1,"unit_price":float(tournament_entry.get("entry_fee",0.0))})
        if training_session: items.append({"description":f"Training session: {training_session.get('focus','Coaching')}","quantity":1,"unit_price":float(training_session.get("cost",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} rugby membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if not items: items.append({"description":"Rugby pitch session","quantity":1,"unit_price":float(club.get("pitch_hourly_rate",200.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"rbyi_{secrets.token_hex(4)}","invoice_number":f"INV-RBY-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Cash","Apple Pay"]),"club":club,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Member discount applied","Pitch booking included","Tournament entry included"])}
        return self._merge_overrides(record,overrides)
