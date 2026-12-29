import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class KarateClubDataGenerator:
    """Robot Framework library for karate-club test data: clubs, karatekas, sensei, teams, bouts, tournaments, entries, training sessions, memberships, dojo bookings and invoices.

    Generators are dynamic, derive bout results, tournament totals, training and dojo booking fees, membership discounts and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Karate Club | city=Riyadh |
    | ${bout}= | Generate Karate Bout | points_home=3 | points_away=1 |
    | ${booking}= | Generate Karate Dojo Booking | duration_minutes=90 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    BELTS=["White","Yellow","Orange","Green","Blue","Purple","Brown","Red","Black"]
    FORMATS=["Kata","Kumite","Team Kata","Team Kumite","Kyokushin","Shotokan","Goju-Ryu","WKF Rules"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Sports City","Al Sahafah"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLUBS=["Riyadh Karate Club","Desert Dragons","Gulf Warriors","Al Noor Dojo","Falcon Karate","Capital Budo","Red Sea Dojo","Crescent Karate"]
    TIERS={"Social":300.0,"Recreational":900.0,"Competitive":2100.0,"Junior":700.0,"Elite":4000.0}
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(KarateClubDataGenerator.NAMES)} {random.choice(KarateClubDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Karate Belts")
    def get_karate_belts(self):
        """Returns supported karate belt ranks.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Karate Belts |
        """
        return list(self.BELTS)
    @keyword("Get Karate Competition Formats")
    def get_karate_competition_formats(self):
        """Returns supported karate competition formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Karate Competition Formats |
        """
        return list(self.FORMATS)
    @keyword("Generate Karate Club")
    def generate_karate_club(self,name=None,city=None,status=None,overrides=None):
        """Generates a karate club with dojos, teams, karatekas, sensei, facilities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``chief_sensei``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``dojos_count``, ``teams_count``, ``members_count``, ``sensei_count``, ``formats``, ``levels``, ``belts``, ``membership_tiers``, ``tatami_area_sqm``, ``competition_ring``, ``gym``, ``changing_rooms``, ``lockers``, ``parking_spaces``, ``coaching_price_per_hour``, ``dojo_hourly_rate``, ``tournaments_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karate Club |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLUBS)} {city}"
        record={"club_id":f"krc_{secrets.token_hex(4)}","club_code":f"KRC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"president_name":self._person(),"chief_sensei":self._person(),"club_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Sports City Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@karate.example.sa","website":f"https://www.karate_{secrets.token_hex(2)}.example.sa","dojos_count":random.randint(1,8),"teams_count":random.randint(1,12),"members_count":random.randint(30,700),"sensei_count":random.randint(1,15),"formats":random.sample(self.FORMATS,k=random.randint(3,6)),"levels":["Kids","Junior","Senior","Competitive","Elite","Masters"],"belts":list(self.BELTS),"membership_tiers":list(self.TIERS.keys()),"tatami_area_sqm":round(random.uniform(60,600),1),"competition_ring":random.choice([True,True,False]),"gym":random.choice([True,True,False]),"changing_rooms":True,"lockers":random.randint(20,200),"parking_spaces":random.randint(10,120),"coaching_price_per_hour":round(random.uniform(120,420),2),"dojo_hourly_rate":round(random.uniform(90,320),2),"tournaments_per_year":random.randint(2,10),"opening_hours":random.choice(["06:00-22:00","07:00-23:00","08:00-21:00","Sun-Thu 09:00-21:00"]),"staff_count":random.randint(5,70),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1000),"currency":"SAR","status":status or random.choice(["open","open","busy","class","tournament","maintenance","closed"]),"notes":random.choice(["","Kids classes","Kata team","Competition squad","Traditional dojo"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Karateka")
    def generate_karateka(self,club=None,name=None,belt=None,level=None,status=None,overrides=None):
        """Generates a karateka with belt rank, level, strengths, competition stats and contacts.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``belt`` (default ``None``): Optional belt value; the default or a generated value is used when omitted.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``karateka_id``, ``karateka_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``belt``, ``dan_rank``, ``kyu_rank``, ``level``, ``age``, ``height_cm``, ``weight_kg``, ``style``, ``preferred_discipline``, ``competitions_won``, ``medals``, ``training_sessions_per_week``, ``joined_date``, ``membership_tier``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karateka |
        """
        club=club or self.generate_karate_club(); name=name or self._person(); belt=belt if belt in self.BELTS else random.choice(self.BELTS); level=level or random.choice(club.get("levels",["Senior"]))
        record={"karateka_id":f"krk_{secrets.token_hex(4)}","karateka_code":f"KK-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@karateka.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","belt":belt,"dan_rank":random.randint(1,5) if belt=="Black" else 0,"kyu_rank":0 if belt=="Black" else max(1,9-self.BELTS.index(belt)),"level":level,"age":random.randint(6,60),"height_cm":random.randint(120,200),"weight_kg":random.randint(25,115),"style":random.choice(club.get("formats",self.FORMATS)),"preferred_discipline":random.choice(["Kata","Kumite","Kata","Kumite","Both"]),"competitions_won":random.randint(0,60),"medals":random.randint(0,80),"training_sessions_per_week":random.randint(1,6),"joined_date":(self._now().date()-timedelta(days=random.randint(20,1800))).isoformat(),"membership_tier":random.choice(list(self.TIERS.keys())),"club":club,"currency":"SAR","status":status or random.choice(["active","active","competing","injured","training","inactive"]),"notes":random.choice(["","Kata specialist","Kumite fighter","Fast learner","Team captain"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Karate Sensei")
    def generate_karate_sensei(self,club=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a karate sensei with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``sensei_id``, ``sensei_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``belt``, ``dan_rank``, ``certifications``, ``experience_years``, ``students_taught``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karate Sensei |
        """
        club=club or self.generate_karate_club(); name=name or self._person()
        record={"sensei_id":f"krs_{secrets.token_hex(4)}","sensei_code":f"SENSEI-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@sensei.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Kata","Kumite","Kids Classes","Shotokan","Kyokushin","Weapons","Fitness","Competition Coaching"]),"belt":"Black","dan_rank":random.randint(1,8),"certifications":random.sample(["Karate Coach Level 1","Karate Coach Level 2","First Aid","Referee Certification","Strength & Conditioning","Child Coaching"],k=random.randint(1,4)),"experience_years":random.randint(1,35),"students_taught":random.randint(20,2000),"languages":random.sample(["Arabic","English","French","Japanese","Spanish"],k=random.randint(1,3)),"hourly_rate":float(club.get("coaching_price_per_hour",220.0)),"rating":round(random.uniform(4.1,5.0),1),"club":club,"currency":"SAR","status":status or random.choice(["active","teaching","on_leave","training","inactive"]),"notes":random.choice(["","6th dan","Kids specialist","Kata champion","Bilingual"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Karate Team")
    def generate_karate_team(self,club=None,sensei=None,name=None,format=None,members_count=None,status=None,overrides=None):
        """Generates a karate team with format, coach, roster size, wins and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``sensei`` (default ``None``): Optional sensei value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``format`` (default ``None``): Optional screening format override.
        - ``members_count`` (default ``None``): Optional number of members items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``team_id``, ``team_code``, ``club_id``, ``club_name``, ``name``, ``format``, ``level``, ``sensei_id``, ``sensei_name``, ``members_count``, ``captain_name``, ``founded_year``, ``competitions_won``, ``medals``, ``training_sessions_per_week``, ``club``, ``sensei``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karate Team |
        """
        club=club or self.generate_karate_club(); sensei=sensei or self.generate_karate_sensei(club=club); name=name or f"{club.get('name','Club')} {random.choice(['Kata Team','Kumite Team','Youth Team','Senior Team','Development Team'])}"; fmt=format or random.choice(club.get("formats",self.FORMATS)); count=int(members_count) if members_count is not None else random.randint(3,12)
        record={"team_id":f"krt_{secrets.token_hex(4)}","team_code":f"TEAM-{random.randint(100,999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"format":fmt,"level":random.choice(club.get("levels",["Senior"])),"sensei_id":sensei.get("sensei_id"),"sensei_name":sensei.get("name"),"members_count":count,"captain_name":self._person(),"founded_year":random.randint(1990,self._now().year),"competitions_won":random.randint(0,30),"medals":random.randint(0,100),"training_sessions_per_week":random.randint(2,6),"club":club,"sensei":sensei,"currency":"SAR","status":status or random.choice(["active","active","in_season","training","off_season","inactive"]),"notes":random.choice(["","National champions","Youth development","Kata specialists","New team"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Karate Bout")
    def generate_karate_bout(self,club=None,home_competitor=None,away_competitor=None,bout_date=None,points_home=None,points_away=None,status=None,overrides=None):
        """Generates a karate bout with competitors, points, winner, margin and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``home_competitor`` (default ``None``): Optional home competitor value; the default or a generated value is used when omitted.
        - ``away_competitor`` (default ``None``): Optional away competitor value; the default or a generated value is used when omitted.
        - ``bout_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``points_home`` (default ``None``): Optional points home value; the default or a generated value is used when omitted.
        - ``points_away`` (default ``None``): Optional points away value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``bout_id``, ``bout_code``, ``club_id``, ``home_karateka_id``, ``home_name``, ``away_karateka_id``, ``away_name``, ``date``, ``start_time``, ``format``, ``points_home``, ``points_away``, ``winner``, ``result``, ``margin``, ``rounds``, ``duration_minutes``, ``referee_name``, ``penalties_home``, ``penalties_away``, ``club``, ``home_competitor``, ``away_competitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karate Bout |
        """
        club=club or self.generate_karate_club(); hc=home_competitor or self.generate_karateka(club=club); ac=away_competitor or self.generate_karateka(club=club); day=date.fromisoformat(str(bout_date)) if bout_date else self._date_from_days(0); ph=int(points_home) if points_home is not None else random.randint(0,8); pa=int(points_away) if points_away is not None else random.randint(0,8)
        if ph==pa: ph+=1
        record={"bout_id":f"krb_{secrets.token_hex(4)}","bout_code":f"BOUT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"home_karateka_id":hc.get("karateka_id"),"home_name":hc.get("name"),"away_karateka_id":ac.get("karateka_id"),"away_name":ac.get("name"),"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:00","13:00","14:00","15:00"]),"format":random.choice(["Kumite","Kata"]),"points_home":ph,"points_away":pa,"winner":hc.get("name") if ph>pa else ac.get("name"),"result":"Home Win" if ph>pa else "Away Win","margin":abs(ph-pa),"rounds":random.choice([1,2,3]),"duration_minutes":random.choice([2,3,4,5]),"referee_name":self._person(),"penalties_home":random.randint(0,3),"penalties_away":random.randint(0,3),"club":club,"home_competitor":hc,"away_competitor":ac,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Clean victory","Close bout","Kumite match","Kata final"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Karate Tournament")
    def generate_karate_tournament(self,club=None,name=None,format=None,start_date=None,days=None,competitors=None,status=None,overrides=None):
        """Generates a karate tournament with dates, competitors, entry fees, prize pool and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``format`` (default ``None``): Optional screening format override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``competitors`` (default ``None``): Optional competitors value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``format``, ``start_date``, ``end_date``, ``days``, ``competitors_count``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``tatami_count``, ``referees_count``, ``tatami_used``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karate Tournament |
        """
        club=club or self.generate_karate_club(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(days) if days is not None else random.choice([1,1,2]); count=int(competitors) if competitors is not None else random.choice([32,64,128,200]); entry=round(random.uniform(80,350),2)
        record={"tournament_id":f"krtn_{secrets.token_hex(4)}","tournament_code":f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name or f"{random.choice(['Open','Club','National','Youth','Ramadan','Regional'])} Karate Tournament","format":format or random.choice(club.get("formats",self.FORMATS)),"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur-1)).isoformat(),"days":dur,"competitors_count":count,"entry_fee":entry,"total_entry_fees":round(entry*count,2),"prize_pool":round(entry*count*random.uniform(0.3,0.6),2),"tatami_count":random.randint(1,max(1,int(club.get("dojos_count",2) or 2))*2),"referees_count":random.randint(2,20),"tatami_used":True,"club":club,"currency":"SAR","status":status or random.choice(["planned","registration_open","in_progress","completed","cancelled"]),"notes":random.choice(["","Ranking event","Kata and Kumite","Trophies awarded","Youth tournament"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Karate Tournament Entry")
    def generate_karate_tournament_entry(self,club=None,tournament=None,competitor=None,entry_date=None,status=None,overrides=None):
        """Generates a tournament entry with category, fee, payment state and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``competitor`` (default ``None``): Optional competitor value; the default or a generated value is used when omitted.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``club_id``, ``tournament_id``, ``tournament_name``, ``competitor_id``, ``competitor_name``, ``date``, ``category``, ``age_group``, ``weight_class``, ``entry_fee``, ``paid``, ``payment_method``, ``club``, ``tournament``, ``competitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karate Tournament Entry |
        """
        club=club or self.generate_karate_club(); tournament=tournament or self.generate_karate_tournament(club=club); competitor=competitor or self.generate_karateka(club=club); day=date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record={"entry_id":f"kre_{secrets.token_hex(4)}","entry_code":f"ENT-{random.randint(100000,999999)}","club_id":club.get("club_id"),"tournament_id":tournament.get("tournament_id"),"tournament_name":tournament.get("name"),"competitor_id":competitor.get("karateka_id"),"competitor_name":competitor.get("name"),"date":day.isoformat(),"category":random.choice(["Kata","Kumite","Team Kata","Team Kumite"]),"age_group":random.choice(["U12","U14","U16","Senior","Masters"]),"weight_class":random.choice(["Light","Middle","Heavy","Open"]),"entry_fee":float(tournament.get("entry_fee",150.0)),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Bank Transfer","Cash","Online"]),"club":club,"tournament":tournament,"competitor":competitor,"currency":"SAR","status":status or random.choice(["registered","confirmed","confirmed","withdrawn","no_show"]),"notes":random.choice(["","Paid entry","Category confirmed","Weigh-in done","Pass checked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Karate Training Session")
    def generate_karate_training_session(self,club=None,sensei=None,team=None,session_date=None,duration_minutes=None,attendees=None,status=None,overrides=None):
        """Generates a training session with sensei, team, duration, attendees, cost, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``sensei`` (default ``None``): Optional sensei value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``sensei_id``, ``sensei_name``, ``team_id``, ``team_name``, ``date``, ``start_time``, ``duration_minutes``, ``attendees``, ``focus``, ``drills_count``, ``intensity``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``club``, ``sensei``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karate Training Session |
        """
        club=club or self.generate_karate_club(); sensei=sensei or self.generate_karate_sensei(club=club); team=team or self.generate_karate_team(club=club); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,75,90,120]); count=int(attendees) if attendees is not None else random.randint(6,20); cost=round(float(sensei.get("hourly_rate",220.0))*dur/60.0*(1 if count<=12 else 1.2),2); vat=round(cost*0.15,2)
        record={"session_id":f"krts_{secrets.token_hex(4)}","session_code":f"SES-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"sensei_id":sensei.get("sensei_id"),"sensei_name":sensei.get("name"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"start_time":random.choice(["06:00","07:00","16:00","17:00","18:00","19:00"]),"duration_minutes":dur,"attendees":count,"focus":random.choice(["Kata","Kumite","Basics","Weapons","Fitness","Stretching","Sparring","Self Defense"]),"drills_count":random.randint(4,16),"intensity":random.choice(["Low","Moderate","High","Very High"]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"club":club,"sensei":sensei,"team":team,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","completed","completed","cancelled"]),"notes":random.choice(["","Kata practice","Kumite drills","Fitness focus","Belt test prep"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Karate Membership")
    def generate_karate_membership(self,club=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a karate membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``training_sessions_monthly``, ``coaching_included``, ``guest_passes``, ``belt_test_included``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karate Membership |
        """
        club=club or self.generate_karate_club(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); monthly=round(self.TIERS[tier]/12.0,2); sub=round(monthly*dur,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"krmm_{secrets.token_hex(4)}","membership_number":f"KRM-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"monthly_fee":monthly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"training_sessions_monthly":{"Social":4,"Recreational":8,"Competitive":20,"Junior":8,"Elite":30}.get(tier,4),"coaching_included":tier in ("Competitive","Junior","Elite"),"guest_passes":{"Social":1,"Recreational":2,"Competitive":3,"Junior":1,"Elite":5}.get(tier,1),"belt_test_included":tier in ("Competitive","Junior","Elite"),"club":club,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Belt test included","Training access","Renewal reminder set","Youth academy"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Karate Dojo Booking")
    def generate_karate_dojo_booking(self,club=None,team=None,booking_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a dojo booking with date, duration, hourly rate, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``team_id``, ``team_name``, ``date``, ``start_time``, ``duration_minutes``, ``dojo``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``equipment_rented``, ``changing_rooms``, ``dojo_ready``, ``club``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karate Dojo Booking |
        """
        club=club or self.generate_karate_club(); team=team or self.generate_karate_team(club=club); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,90,120]); hourly=float(club.get("dojo_hourly_rate",180.0)); sub=round(hourly*dur/60.0,2); dp=10 if dur>=120 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"krb2_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"start_time":random.choice(["15:00","16:00","17:00","18:00","19:00","20:00"]),"duration_minutes":dur,"dojo":random.choice(["Dojo 1","Dojo 2","Main Tatami","Competition Ring"]),"hourly_rate":hourly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"equipment_rented":random.choice([True,False]),"changing_rooms":True,"dojo_ready":random.choice([True,False]),"club":club,"team":team,"currency":"SAR","status":status or random.choice(["booked","confirmed","in_use","completed","completed","cancelled"]),"notes":random.choice(["","Team training","Bout prep","Tatami reserved","Equipment provided"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Karate Club Invoice")
    def generate_karate_club_invoice(self,club=None,dojo_booking=None,tournament_entry=None,training_session=None,membership=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled karate invoice from dojo bookings, entries, training and memberships.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``dojo_booking`` (default ``None``): Optional dojo booking value; the default or a generated value is used when omitted.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``training_session`` (default ``None``): Optional training session value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Karate Club Invoice |
        """
        club=club or self.generate_karate_club(); items=[]
        if dojo_booking: items.append({"description":f"Dojo booking ({dojo_booking.get('duration_minutes',0)} min)","quantity":1,"unit_price":float(dojo_booking.get("subtotal",0.0))})
        if tournament_entry: items.append({"description":f"Tournament entry: {tournament_entry.get('tournament_name','')}","quantity":1,"unit_price":float(tournament_entry.get("entry_fee",0.0))})
        if training_session: items.append({"description":f"Training session: {training_session.get('focus','Coaching')}","quantity":1,"unit_price":float(training_session.get("cost",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} karate membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if not items: items.append({"description":"Karate dojo session","quantity":1,"unit_price":float(club.get("dojo_hourly_rate",180.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"kri_{secrets.token_hex(4)}","invoice_number":f"INV-KRC-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Cash","Apple Pay"]),"club":club,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Member discount applied","Dojo booking included","Tournament entry included"])}
        return self._merge_overrides(record,overrides)
