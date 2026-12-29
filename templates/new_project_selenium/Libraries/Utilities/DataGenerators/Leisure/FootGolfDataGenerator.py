import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class FootGolfDataGenerator:
    """Robot Framework library for footgolf test data: clubs, players, coaches, courses, rounds, tournaments, entries, training sessions, memberships and invoices.

    Generators are dynamic, derive score-to-par and average-per-hole values, win percentages, tournament totals, session costs, membership discounts, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate FootGolf Club | city=Riyadh |
    | ${round}= | Generate FootGolf Round | holes=18 | par=72 | strokes=76 |
    | ${course}= | Generate FootGolf Course | holes=9 | par=36 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    FORMATS=["Singles","Doubles","League","Tournament","Team","Youth","Corporate","Charity"]
    BALL_TYPES=["Size 5","Size 4","Match Ball","Training Ball","Glow Ball","Beach Ball","Indoor Ball","Tournament Ball"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Sports City","Al Sahafah"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLUBS=["Riyadh FootGolf Club","Desert Kickers","Gulf FootGolf","Al Noor FootGolf","Falcon FootGolf","Capital FootGolf","Red Sea FootGolf","Crescent FootGolf"]
    TIERS={"Social":250.0,"Recreational":700.0,"Competitive":1700.0,"Family":1400.0,"Elite":3200.0}
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(FootGolfDataGenerator.NAMES)} {random.choice(FootGolfDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get FootGolf Formats")
    def get_footgolf_formats(self):
        """Returns supported footgolf match formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get FootGolf Formats |
        """
        return list(self.FORMATS)
    @keyword("Get FootGolf Ball Types")
    def get_footgolf_ball_types(self):
        """Returns supported footgolf ball types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get FootGolf Ball Types |
        """
        return list(self.BALL_TYPES)
    @keyword("Generate FootGolf Club")
    def generate_footgolf_club(self,name=None,city=None,status=None,overrides=None):
        """Generates a footgolf club with courses, players, coaches, facilities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``courses_count``, ``players_count``, ``coaches_count``, ``members_count``, ``formats``, ``levels``, ``membership_tiers``, ``pro_shop``, ``ball_rental``, ``night_lights``, ``cafe``, ``parking_spaces``, ``tournaments_per_year``, ``coaching_price_per_hour``, ``green_fee``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FootGolf Club |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLUBS)} {city}"
        record={"club_id":f"fgc_{secrets.token_hex(4)}","club_code":f"FGC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"president_name":self._person(),"head_coach":self._person(),"club_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Sports City Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@footgolf.example.sa","website":f"https://www.footgolf_{secrets.token_hex(2)}.example.sa","courses_count":random.randint(1,6),"players_count":random.randint(30,600),"coaches_count":random.randint(1,12),"members_count":random.randint(40,1000),"formats":random.sample(self.FORMATS,k=random.randint(4,7)),"levels":["Youth","Recreational","Competitive","University","Elite","Masters"],"membership_tiers":list(self.TIERS.keys()),"pro_shop":random.choice([True,True,False]),"ball_rental":random.choice([True,True,False]),"night_lights":random.choice([True,True,False]),"cafe":random.choice([True,True,False]),"parking_spaces":random.randint(20,300),"tournaments_per_year":random.randint(2,12),"coaching_price_per_hour":round(random.uniform(120,400),2),"green_fee":round(random.uniform(80,260),2),"opening_hours":random.choice(["06:00-22:00","07:00-22:00","Sunrise to sunset","08:00-20:00"]),"staff_count":random.randint(5,70),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1400),"currency":"SAR","status":status or random.choice(["open","open","busy","event_day","training","maintenance","closed"]),"notes":random.choice(["","18-hole course","Pro shop","Ball rental","Tournaments"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FootGolf Player")
    def generate_footgolf_player(self,club=None,name=None,level=None,dominant_foot=None,status=None,overrides=None):
        """Generates a footgolf player with level, win percentage, scoring stats and contacts.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``dominant_foot`` (default ``None``): Optional dominant foot value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``level``, ``dominant_foot``, ``age``, ``rounds_played``, ``rounds_won``, ``win_percent``, ``best_round_score``, ``birdies_count``, ``aces_count``, ``favorite_ball``, ``membership_tier``, ``joined_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FootGolf Player |
        """
        club=club or self.generate_footgolf_club(); name=name or self._person(); level=level or random.choice(club.get("levels",["Competitive"])); rounds=random.randint(10,300); wins=random.randint(0,rounds)
        record={"player_id":f"fgp_{secrets.token_hex(4)}","player_code":f"PLR-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@player.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","level":level,"dominant_foot":dominant_foot or random.choice(["Right","Left"]),"age":random.randint(14,65),"rounds_played":rounds,"rounds_won":wins,"win_percent":round(wins/rounds*100.0,1) if rounds else 0.0,"best_round_score":random.randint(50,90),"birdies_count":random.randint(0,400),"aces_count":random.randint(0,20),"favorite_ball":random.choice(self.BALL_TYPES),"membership_tier":random.choice(list(self.TIERS.keys())),"joined_date":(self._now().date()-timedelta(days=random.randint(20,1800))).isoformat(),"club":club,"currency":"SAR","status":status or random.choice(["active","active","on_course","injured","training","inactive"]),"notes":random.choice(["","Long kicker","Great putter","Club champion","Youth prospect"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FootGolf Coach")
    def generate_footgolf_coach(self,club=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a footgolf coach with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``players_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FootGolf Coach |
        """
        club=club or self.generate_footgolf_club(); name=name or self._person()
        record={"coach_id":f"fgg_{secrets.token_hex(4)}","coach_code":f"COACH-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@coach.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Kicking","Putting","Course Strategy","Youth Coaching","Fitness","Match Analysis","Team Coaching","Ball Control"]),"certifications":random.sample(["FootGolf Coach Level 1","FootGolf Coach Level 2","First Aid","Strength & Conditioning","Youth Coaching","Tournament Official"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"players_coached":random.randint(5,250),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"hourly_rate":float(club.get("coaching_price_per_hour",220.0)),"rating":round(random.uniform(4.1,5.0),1),"club":club,"currency":"SAR","status":status or random.choice(["active","coaching","on_course","on_leave","training","inactive"]),"notes":random.choice(["","Kicking expert","Bilingual","Youth academy","Course strategist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FootGolf Course")
    def generate_footgolf_course(self,club=None,name=None,holes=None,par=None,length_m=None,difficulty=None,status=None,overrides=None):
        """Generates a footgolf course with holes, par, length, difficulty and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``holes`` (default ``None``): Optional holes value; the default or a generated value is used when omitted.
        - ``par`` (default ``None``): Optional par value; the default or a generated value is used when omitted.
        - ``length_m`` (default ``None``): Optional length m value; the default or a generated value is used when omitted.
        - ``difficulty`` (default ``None``): Optional difficulty value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``course_id``, ``course_code``, ``club_id``, ``club_name``, ``name``, ``holes``, ``par``, ``length_m``, ``average_hole_length_m``, ``difficulty``, ``elevation_change_m``, ``green_count``, ``tee_pads``, ``lights``, ``water_hazards``, ``obstacles``, ``walking_distance_km``, ``par_3_holes``, ``par_4_holes``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FootGolf Course |
        """
        club=club or self.generate_footgolf_club(); holes=int(holes) if holes is not None else random.choice([9,18,27]); par=int(par) if par is not None else holes*random.choice([3,4]); length=float(length_m) if length_m is not None else round(holes*random.uniform(60,150),1); diff=difficulty or random.choice(["Beginner","Intermediate","Advanced","Expert"])
        record={"course_id":f"fgcr_{secrets.token_hex(4)}","course_code":f"CRS-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name or f"{random.choice(['Oasis','Desert','Falcon','Valley','Sunset','Palm'])} FootGolf Course","holes":holes,"par":par,"length_m":length,"average_hole_length_m":round(length/holes,1) if holes else 0.0,"difficulty":diff,"elevation_change_m":random.randint(0,70),"green_count":holes,"tee_pads":holes,"lights":random.choice([True,True,False]),"water_hazards":random.randint(0,8),"obstacles":random.sample(["Trees","Rocks","Water","Sand","Slopes","Bunkers"],k=random.randint(1,4)),"walking_distance_km":round(random.uniform(0.8,4.0),1),"par_3_holes":max(1,holes//3),"par_4_holes":holes-max(1,holes//3),"club":club,"currency":"SAR","status":status or random.choice(["open","open","open","maintenance","event","closed"]),"notes":random.choice(["","Championship layout","Great for beginners","Water hazards","Night course"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FootGolf Round")
    def generate_footgolf_round(self,club=None,player=None,course=None,round_date=None,holes=None,par=None,strokes=None,status=None,overrides=None):
        """Generates a footgolf round with holes, par, strokes, score to par, birdies and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``round_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``holes`` (default ``None``): Optional holes value; the default or a generated value is used when omitted.
        - ``par`` (default ``None``): Optional par value; the default or a generated value is used when omitted.
        - ``strokes`` (default ``None``): Optional strokes value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``round_id``, ``round_code``, ``club_id``, ``player_id``, ``player_name``, ``course_id``, ``course_name``, ``date``, ``start_time``, ``holes``, ``par``, ``strokes``, ``score_to_par``, ``average_per_hole``, ``birdies``, ``bogies``, ``eagles``, ``under_par``, ``even_par``, ``over_par``, ``weather``, ``club``, ``player``, ``course``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FootGolf Round |
        """
        club=club or self.generate_footgolf_club(); player=player or self.generate_footgolf_player(club=club); course=course or self.generate_footgolf_course(club=club); day=date.fromisoformat(str(round_date)) if round_date else self._date_from_days(0); holes=int(holes) if holes is not None else int(course.get("holes",18) or 18); par=int(par) if par is not None else int(course.get("par",holes*4) or holes*4); strokes=int(strokes) if strokes is not None else par+random.randint(-4,10); diff=strokes-par; birdies=max(0,min(holes,random.randint(0,holes//2)))
        record={"round_id":f"fgr_{secrets.token_hex(4)}","round_code":f"RND-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"player_id":player.get("player_id"),"player_name":player.get("name"),"course_id":course.get("course_id"),"course_name":course.get("name"),"date":day.isoformat(),"start_time":random.choice(["06:30","08:00","09:30","15:00","16:30","18:00"]),"holes":holes,"par":par,"strokes":strokes,"score_to_par":diff,"average_per_hole":round(strokes/holes,2) if holes else 0.0,"birdies":birdies,"bogies":random.randint(0,holes),"eagles":random.randint(0,2),"under_par":diff<0,"even_par":diff==0,"over_par":diff>0,"weather":random.choice(["Clear","Sunny","Windy","Cloudy","Hot","Cool"]),"club":club,"player":player,"course":course,"currency":"SAR","status":status or random.choice(["in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Personal best","Windy round","Great putting day","New course record"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FootGolf Tournament")
    def generate_footgolf_tournament(self,club=None,name=None,format=None,start_date=None,days=None,players=None,entry_fee=None,status=None,overrides=None):
        """Generates a footgolf tournament with dates, players, entry fees, prize pool and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``format`` (default ``None``): Optional screening format override.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``players`` (default ``None``): Optional players value; the default or a generated value is used when omitted.
        - ``entry_fee`` (default ``None``): Optional entry fee value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tournament_id``, ``tournament_code``, ``club_id``, ``club_name``, ``name``, ``format``, ``start_date``, ``end_date``, ``days``, ``players_count``, ``entry_fee``, ``total_entry_fees``, ``prize_pool``, ``courses_used``, ``officials_count``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FootGolf Tournament |
        """
        club=club or self.generate_footgolf_club(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(days) if days is not None else random.choice([1,2,3]); count=int(players) if players is not None else random.choice([24,36,48,72,96]); entry=float(entry_fee) if entry_fee is not None else round(random.uniform(80,300),2)
        record={"tournament_id":f"fgtr_{secrets.token_hex(4)}","tournament_code":f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name or f"{random.choice(['Open','Club','National','Youth','Glow','Corporate'])} FootGolf Tournament","format":format or random.choice(club.get("formats",self.FORMATS)),"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur-1)).isoformat(),"days":dur,"players_count":count,"entry_fee":entry,"total_entry_fees":round(entry*count,2),"prize_pool":round(entry*count*random.uniform(0.4,0.7),2),"courses_used":random.randint(1,max(1,int(club.get("courses_count",2) or 2))),"officials_count":random.randint(2,12),"club":club,"currency":"SAR","status":status or random.choice(["planned","entries_open","in_progress","completed","completed","cancelled"]),"notes":random.choice(["","Ranking event","Finals on main course","Sponsor supported","Youth tournament"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FootGolf Tournament Entry")
    def generate_footgolf_tournament_entry(self,club=None,tournament=None,player=None,entry_date=None,status=None,overrides=None):
        """Generates a tournament entry with seed, fee, payment state and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``tournament`` (default ``None``): Optional tournament value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``club_id``, ``tournament_id``, ``tournament_name``, ``player_id``, ``player_name``, ``date``, ``seed``, ``entry_fee``, ``paid``, ``payment_method``, ``club``, ``tournament``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FootGolf Tournament Entry |
        """
        club=club or self.generate_footgolf_club(); tournament=tournament or self.generate_footgolf_tournament(club=club); player=player or self.generate_footgolf_player(club=club); day=date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record={"entry_id":f"fge_{secrets.token_hex(4)}","entry_code":f"ENT-{random.randint(100000,999999)}","club_id":club.get("club_id"),"tournament_id":tournament.get("tournament_id"),"tournament_name":tournament.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"seed":random.randint(1,max(2,int(tournament.get("players_count",72) or 72))),"entry_fee":float(tournament.get("entry_fee",150.0)),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Bank Transfer","Cash","Online"]),"club":club,"tournament":tournament,"player":player,"currency":"SAR","status":status or random.choice(["registered","confirmed","confirmed","withdrawn","no_show"]),"notes":random.choice(["","Paid entry","Seeded player","Needs course slot","Glow division"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FootGolf Training Session")
    def generate_footgolf_training_session(self,club=None,coach=None,player=None,session_date=None,duration_minutes=None,attendees=None,status=None,overrides=None):
        """Generates a training session with coach, player, duration, attendees, cost, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``attendees`` (default ``None``): Optional attendees value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``club_id``, ``coach_id``, ``coach_name``, ``player_id``, ``player_name``, ``date``, ``start_time``, ``duration_minutes``, ``attendees``, ``focus``, ``drills_count``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``club``, ``coach``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FootGolf Training Session |
        """
        club=club or self.generate_footgolf_club(); coach=coach or self.generate_footgolf_coach(club=club); player=player or self.generate_footgolf_player(club=club); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,75,90,120]); count=int(attendees) if attendees is not None else random.randint(2,8); cost=round(float(coach.get("hourly_rate",220.0))*dur/60.0*(1 if count<=6 else 1.2),2); vat=round(cost*0.15,2)
        record={"session_id":f"fgts_{secrets.token_hex(4)}","session_code":f"SES-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"start_time":random.choice(["06:00","07:00","16:00","17:00","18:00","19:00"]),"duration_minutes":dur,"attendees":count,"focus":random.choice(["Kicking","Putting","Approach","Course Strategy","Team Play","Fitness","Match Practice","Ball Control"]),"drills_count":random.randint(4,15),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"club":club,"coach":coach,"player":player,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","completed","completed","cancelled"]),"notes":random.choice(["","Kicking drills","Putting practice","Course strategy","Match practice"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FootGolf Membership")
    def generate_footgolf_membership(self,club=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a footgolf membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``rounds_per_month``, ``coaching_included``, ``guest_passes``, ``green_fee_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FootGolf Membership |
        """
        club=club or self.generate_footgolf_club(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"fgmm_{secrets.token_hex(4)}","membership_number":f"FGM-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"rounds_per_month":{"Social":2,"Recreational":4,"Competitive":12,"Family":8,"Elite":20}.get(tier,2),"coaching_included":tier in ("Competitive","Family","Elite"),"guest_passes":{"Social":1,"Recreational":2,"Competitive":4,"Family":4,"Elite":6}.get(tier,1),"green_fee_discount_percent":{"Social":10,"Recreational":15,"Competitive":25,"Family":20,"Elite":35}.get(tier,10),"club":club,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Green fee discount","Coaching access","Guest passes","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate FootGolf Club Invoice")
    def generate_footgolf_club_invoice(self,club=None,round_record=None,tournament_entry=None,training_session=None,membership=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled footgolf invoice from rounds, entries, training and memberships.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``round_record`` (default ``None``): Optional round record value; the default or a generated value is used when omitted.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``training_session`` (default ``None``): Optional training session value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate FootGolf Club Invoice |
        """
        club=club or self.generate_footgolf_club(); items=[]
        if round_record: items.append({"description":f"Round on {round_record.get('course_name','course')}","quantity":1,"unit_price":float(club.get("green_fee",150.0))})
        if tournament_entry: items.append({"description":f"Tournament entry: {tournament_entry.get('tournament_name','')}","quantity":1,"unit_price":float(tournament_entry.get("entry_fee",0.0))})
        if training_session: items.append({"description":f"Training session: {training_session.get('focus','Coaching')}","quantity":1,"unit_price":float(training_session.get("cost",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} footgolf membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if not items: items.append({"description":"Footgolf green fee","quantity":1,"unit_price":float(club.get("green_fee",150.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"fgi_{secrets.token_hex(4)}","invoice_number":f"INV-FGC-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Cash","Apple Pay"]),"club":club,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Member discount applied","Round included","Tournament entry included"])}
        return self._merge_overrides(record,overrides)
