import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class DiscGolfClubDataGenerator:
    """Robot Framework library for disc-golf test data: clubs, players, coaches, courses, rounds, tournaments, entries, training sessions, memberships, equipment rentals and invoices.

    Generators are dynamic, derive score-to-par and average-per-hole values, win percentages, tournament totals, session costs, membership discounts, rental totals, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Disc Golf Club | city=Riyadh |
    | ${round}= | Generate Disc Golf Round | holes=18 | par=54 | strokes=58 |
    | ${booking}= | Generate Disc Golf Equipment Rental | discs_count=5 | days=2 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    DISC_TYPES=["Distance Driver","Fairway Driver","Midrange","Putter","Approach","Utility","Glow","Blowfly"]
    FORMATS=["Singles","Doubles","League","Tournament","Glow Round","Match Play","Stroke Play","Best Disc"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Sports City","Al Sahafah"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLUBS=["Riyadh Disc Golf Club","Desert Flyers","Gulf Disc Golf","Al Noor Disc Golf","Falcon Disc Club","Capital Chains","Red Sea Disc Golf","Crescent Disc Golf"]
    TIERS={"Social":300.0,"Recreational":900.0,"Competitive":2100.0,"Family":1500.0,"Elite":3800.0}
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(DiscGolfClubDataGenerator.NAMES)} {random.choice(DiscGolfClubDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Disc Golf Disc Types")
    def get_disc_golf_disc_types(self):
        """Returns supported disc golf disc types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Disc Golf Disc Types |
        """
        return list(self.DISC_TYPES)
    @keyword("Get Disc Golf Formats")
    def get_disc_golf_formats(self):
        """Returns supported disc golf round formats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Disc Golf Formats |
        """
        return list(self.FORMATS)
    @keyword("Generate Disc Golf Club")
    def generate_disc_golf_club(self,name=None,city=None,status=None,overrides=None):
        """Generates a disc golf club with courses, players, coaches, amenities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``courses_count``, ``players_count``, ``coaches_count``, ``members_count``, ``disc_types``, ``formats``, ``levels``, ``membership_tiers``, ``pro_shop``, ``disc_rental``, ``practice_baskets``, ``driving_net``, ``night_glow_rounds``, ``tournaments_per_year``, ``coaching_price_per_hour``, ``rental_price_per_disc_per_day``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Disc Golf Club |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLUBS)} {city}"
        record={"club_id":f"dgc_{secrets.token_hex(4)}","club_code":f"DGC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"president_name":self._person(),"head_coach":self._person(),"club_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Sports City Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@discgolf.example.sa","website":f"https://www.discgolf_{secrets.token_hex(2)}.example.sa","courses_count":random.randint(1,6),"players_count":random.randint(30,600),"coaches_count":random.randint(1,12),"members_count":random.randint(40,1000),"disc_types":random.sample(self.DISC_TYPES,k=random.randint(5,8)),"formats":random.sample(self.FORMATS,k=random.randint(4,7)),"levels":["Youth","Recreational","Competitive","Elite","Masters"],"membership_tiers":list(self.TIERS.keys()),"pro_shop":random.choice([True,True,False]),"disc_rental":random.choice([True,True,False]),"practice_baskets":random.randint(2,30),"driving_net":random.choice([True,True,False]),"night_glow_rounds":random.choice([True,True,False]),"tournaments_per_year":random.randint(2,15),"coaching_price_per_hour":round(random.uniform(120,420),2),"rental_price_per_disc_per_day":round(random.uniform(8,28),2),"opening_hours":random.choice(["06:00-22:00","07:00-22:00","Sunrise to sunset","24 hours"]),"staff_count":random.randint(5,60),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1200),"currency":"SAR","status":status or random.choice(["open","open","busy","event_day","training","maintenance","closed"]),"notes":random.choice(["","Pro shop","Disc rental","Glow rounds","Tournaments"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Disc Golf Player")
    def generate_disc_golf_player(self,club=None,name=None,level=None,dominant_hand=None,status=None,overrides=None):
        """Generates a disc golf player with level, rating, win percentage, equipment and contacts.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``dominant_hand`` (default ``None``): Optional dominant hand value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``player_id``, ``player_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``level``, ``dominant_hand``, ``pdga_rating``, ``rounds_played``, ``rounds_won``, ``win_percent``, ``best_round_score``, ``birdies_count``, ``aces_count``, ``favorite_disc_type``, ``membership_tier``, ``joined_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Disc Golf Player |
        """
        club=club or self.generate_disc_golf_club(); name=name or self._person(); level=level or random.choice(club.get("levels",["Competitive"])); rounds=random.randint(10,300); wins=random.randint(0,rounds)
        record={"player_id":f"dgp_{secrets.token_hex(4)}","player_code":f"PLR-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@player.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","level":level,"dominant_hand":dominant_hand or random.choice(["Right","Left"]),"pdga_rating":random.randint(800,1030),"rounds_played":rounds,"rounds_won":wins,"win_percent":round(wins/rounds*100.0,1) if rounds else 0.0,"best_round_score":random.randint(45,70),"birdies_count":random.randint(0,500),"aces_count":random.randint(0,30),"favorite_disc_type":random.choice(self.DISC_TYPES),"membership_tier":random.choice(list(self.TIERS.keys())),"joined_date":(self._now().date()-timedelta(days=random.randint(20,1800))).isoformat(),"club":club,"currency":"SAR","status":status or random.choice(["active","active","on_course","injured","training","inactive"]),"notes":random.choice(["","Strong driver","Great putter","Club champion","Glow specialist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Disc Golf Coach")
    def generate_disc_golf_coach(self,club=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a disc golf coach with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``players_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Disc Golf Coach |
        """
        club=club or self.generate_disc_golf_club(); name=name or self._person()
        record={"coach_id":f"dgg_{secrets.token_hex(4)}","coach_code":f"COACH-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@coach.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Driving","Putting","Approach Shots","Forehand","Backhand","Course Strategy","Youth Coaching","Glow Rounds"]),"certifications":random.sample(["Disc Golf Coach Level 1","Disc Golf Coach Level 2","First Aid","Strength & Conditioning","Youth Coaching","Tournament Official"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"players_coached":random.randint(5,250),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"hourly_rate":float(club.get("coaching_price_per_hour",220.0)),"rating":round(random.uniform(4.1,5.0),1),"club":club,"currency":"SAR","status":status or random.choice(["active","coaching","on_course","on_leave","training","inactive"]),"notes":random.choice(["","Putting expert","Driving specialist","Bilingual","Youth academy"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Disc Golf Course")
    def generate_disc_golf_course(self,club=None,name=None,holes=None,par=None,length_m=None,difficulty=None,status=None,overrides=None):
        """Generates a disc golf course with holes, par, length, difficulty and status.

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
        Dictionary with keys: ``course_id``, ``course_code``, ``club_id``, ``club_name``, ``name``, ``holes``, ``par``, ``length_m``, ``average_hole_length_m``, ``difficulty``, ``elevation_change_m``, ``basket_count``, ``tee_pads``, ``lights``, ``water_hazards``, ``obstacles``, ``glow_friendly``, ``walking_distance_km``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Disc Golf Course |
        """
        club=club or self.generate_disc_golf_club(); holes=int(holes) if holes is not None else random.choice([9,18,27]); par=int(par) if par is not None else holes*random.choice([3,3,4]); length=float(length_m) if length_m is not None else round(holes*random.uniform(60,140),1); diff=difficulty or random.choice(["Beginner","Intermediate","Advanced","Expert"])
        record={"course_id":f"dgcr_{secrets.token_hex(4)}","course_code":f"CRS-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name or f"{random.choice(['Oasis','Desert','Falcon','Valley','Sunset','Palm'])} Disc Golf Course","holes":holes,"par":par,"length_m":length,"average_hole_length_m":round(length/holes,1) if holes else 0.0,"difficulty":diff,"elevation_change_m":random.randint(0,90),"basket_count":holes,"tee_pads":holes,"lights":random.choice([True,True,False]),"water_hazards":random.randint(0,6),"obstacles":random.sample(["Trees","Rocks","Water","Sand","Slopes","Narrow Fairways"],k=random.randint(1,4)),"glow_friendly":random.choice([True,True,False]),"walking_distance_km":round(random.uniform(0.8,3.5),1),"club":club,"currency":"SAR","status":status or random.choice(["open","open","open","maintenance","event","closed"]),"notes":random.choice(["","Championship layout","Great for beginners","Water hazards","Glow course"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Disc Golf Round")
    def generate_disc_golf_round(self,club=None,player=None,course=None,round_date=None,holes=None,par=None,strokes=None,status=None,overrides=None):
        """Generates a disc golf round with holes, par, strokes, score to par, birdies and status.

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
        Dictionary with keys: ``round_id``, ``round_code``, ``club_id``, ``player_id``, ``player_name``, ``course_id``, ``course_name``, ``date``, ``start_time``, ``holes``, ``par``, ``strokes``, ``score_to_par``, ``average_per_hole``, ``birdies``, ``bogies``, ``aces``, ``under_par``, ``even_par``, ``over_par``, ``weather``, ``club``, ``player``, ``course``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Disc Golf Round |
        """
        club=club or self.generate_disc_golf_club(); player=player or self.generate_disc_golf_player(club=club); course=course or self.generate_disc_golf_course(club=club); day=date.fromisoformat(str(round_date)) if round_date else self._date_from_days(0); holes=int(holes) if holes is not None else int(course.get("holes",18) or 18); par=int(par) if par is not None else int(course.get("par",holes*3) or holes*3); strokes=int(strokes) if strokes is not None else par+random.randint(-5,8); diff=strokes-par; birdies=max(0,min(holes,random.randint(0,holes//2)))
        record={"round_id":f"dgr_{secrets.token_hex(4)}","round_code":f"RND-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"player_id":player.get("player_id"),"player_name":player.get("name"),"course_id":course.get("course_id"),"course_name":course.get("name"),"date":day.isoformat(),"start_time":random.choice(["06:30","08:00","09:30","15:00","16:30","18:00"]),"holes":holes,"par":par,"strokes":strokes,"score_to_par":diff,"average_per_hole":round(strokes/holes,2) if holes else 0.0,"birdies":birdies,"bogies":random.randint(0,holes),"aces":random.randint(0,1),"under_par":diff<0,"even_par":diff==0,"over_par":diff>0,"weather":random.choice(["Clear","Sunny","Windy","Cloudy","Hot","Cool"]),"club":club,"player":player,"course":course,"currency":"SAR","status":status or random.choice(["in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Personal best","Windy round","Glow round","Great putting day"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Disc Golf Tournament")
    def generate_disc_golf_tournament(self,club=None,name=None,format=None,start_date=None,days=None,players=None,entry_fee=None,status=None,overrides=None):
        """Generates a disc golf tournament with dates, players, entry fees, prize pool and status.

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
        | ${result}= | Generate Disc Golf Tournament |
        """
        club=club or self.generate_disc_golf_club(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(days) if days is not None else random.choice([1,2,3]); count=int(players) if players is not None else random.choice([24,36,48,72,96]); entry=float(entry_fee) if entry_fee is not None else round(random.uniform(80,300),2)
        record={"tournament_id":f"dgtr_{secrets.token_hex(4)}","tournament_code":f"TRN-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name or f"{random.choice(['Open','Club','National','Youth','Glow','Corporate'])} Disc Golf Tournament","format":format or random.choice(club.get("formats",self.FORMATS)),"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur-1)).isoformat(),"days":dur,"players_count":count,"entry_fee":entry,"total_entry_fees":round(entry*count,2),"prize_pool":round(entry*count*random.uniform(0.4,0.7),2),"courses_used":random.randint(1,max(1,int(club.get("courses_count",2) or 2))),"officials_count":random.randint(2,12),"club":club,"currency":"SAR","status":status or random.choice(["planned","entries_open","in_progress","completed","cancelled"]),"notes":random.choice(["","Ranking event","Finals on main course","Sponsor supported","Glow tournament"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Disc Golf Tournament Entry")
    def generate_disc_golf_tournament_entry(self,club=None,tournament=None,player=None,entry_date=None,status=None,overrides=None):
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
        | ${result}= | Generate Disc Golf Tournament Entry |
        """
        club=club or self.generate_disc_golf_club(); tournament=tournament or self.generate_disc_golf_tournament(club=club); player=player or self.generate_disc_golf_player(club=club); day=date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0)
        record={"entry_id":f"dge_{secrets.token_hex(4)}","entry_code":f"ENT-{random.randint(100000,999999)}","club_id":club.get("club_id"),"tournament_id":tournament.get("tournament_id"),"tournament_name":tournament.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"seed":random.randint(1,max(2,int(tournament.get("players_count",72) or 72))),"entry_fee":float(tournament.get("entry_fee",150.0)),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Bank Transfer","Cash","Online"]),"club":club,"tournament":tournament,"player":player,"currency":"SAR","status":status or random.choice(["registered","confirmed","confirmed","withdrawn","no_show"]),"notes":random.choice(["","Paid entry","Seeded player","Needs course slot","Glow division"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Disc Golf Training Session")
    def generate_disc_golf_training_session(self,club=None,coach=None,player=None,session_date=None,duration_minutes=None,attendees=None,status=None,overrides=None):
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
        | ${result}= | Generate Disc Golf Training Session |
        """
        club=club or self.generate_disc_golf_club(); coach=coach or self.generate_disc_golf_coach(club=club); player=player or self.generate_disc_golf_player(club=club); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,75,90,120]); count=int(attendees) if attendees is not None else random.randint(2,8); cost=round(float(coach.get("hourly_rate",220.0))*dur/60.0*(1 if count<=6 else 1.2),2); vat=round(cost*0.15,2)
        record={"session_id":f"dgts_{secrets.token_hex(4)}","session_code":f"SES-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"start_time":random.choice(["06:00","07:00","16:00","17:00","18:00","19:00"]),"duration_minutes":dur,"attendees":count,"focus":random.choice(["Driving","Putting","Approach","Forehand","Backhand","Course Strategy","Glow Practice","Fitness"]),"drills_count":random.randint(4,15),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"club":club,"coach":coach,"player":player,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","completed","completed","cancelled"]),"notes":random.choice(["","Putting drills","Driving practice","Approach work","Glow practice"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Disc Golf Membership")
    def generate_disc_golf_membership(self,club=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a disc golf membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``training_sessions_monthly``, ``coaching_included``, ``guest_passes``, ``rental_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Disc Golf Membership |
        """
        club=club or self.generate_disc_golf_club(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); monthly=round(self.TIERS[tier]/12.0,2); sub=round(monthly*dur,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"dgmm_{secrets.token_hex(4)}","membership_number":f"DGM-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"monthly_fee":monthly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"training_sessions_monthly":{"Social":4,"Recreational":8,"Competitive":20,"Family":10,"Elite":30}.get(tier,4),"coaching_included":tier in ("Competitive","Family","Elite"),"guest_passes":{"Social":1,"Recreational":2,"Competitive":4,"Family":4,"Elite":6}.get(tier,1),"rental_discount_percent":{"Social":10,"Recreational":15,"Competitive":20,"Family":20,"Elite":30}.get(tier,10),"club":club,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Rental discount","Training access","Guest passes","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Disc Golf Equipment Rental")
    def generate_disc_golf_equipment_rental(self,club=None,player=None,rental_date=None,discs_count=None,days=None,price_per_disc_per_day=None,discount_percent=None,status=None,overrides=None):
        """Generates a disc golf equipment rental with discs, days, rate, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``player`` (default ``None``): Optional player value; the default or a generated value is used when omitted.
        - ``rental_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``discs_count`` (default ``None``): Optional number of discs items; randomized when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``price_per_disc_per_day`` (default ``None``): Optional price per disc per day value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``club_id``, ``club_name``, ``player_id``, ``player_name``, ``date``, ``due_date``, ``discs_count``, ``days``, ``price_per_disc_per_day``, ``disc_types``, ``bag_included``, ``towel_included``, ``deposit_waived``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``club``, ``player``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Disc Golf Equipment Rental |
        """
        club=club or self.generate_disc_golf_club(); player=player or self.generate_disc_golf_player(club=club); day=date.fromisoformat(str(rental_date)) if rental_date else self._date_from_days(0); count=int(discs_count) if discs_count is not None else random.randint(1,12); dur=int(days) if days is not None else random.choice([1,2,3,7]); rate=float(price_per_disc_per_day) if price_per_disc_per_day is not None else float(club.get("rental_price_per_disc_per_day",15.0)); sub=round(count*dur*rate,2); dp=float(discount_percent) if discount_percent is not None else (10 if dur>=2 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"rental_id":f"dgrent_{secrets.token_hex(4)}","rental_code":f"RENT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"player_id":player.get("player_id"),"player_name":player.get("name"),"date":day.isoformat(),"due_date":(day+timedelta(days=dur)).isoformat(),"discs_count":count,"days":dur,"price_per_disc_per_day":rate,"disc_types":random.sample(club.get("disc_types",self.DISC_TYPES),k=min(len(club.get("disc_types",self.DISC_TYPES)),random.randint(1,4))),"bag_included":random.choice([True,True,False]),"towel_included":random.choice([True,False]),"deposit_waived":random.choice([True,False]),"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"club":club,"player":player,"currency":"SAR","status":status or random.choice(["reserved","checked_out","checked_out","returned","overdue","cancelled"]),"notes":random.choice(["","Bag included","Tournament rental","Glow discs","Return by due date"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Disc Golf Club Invoice")
    def generate_disc_golf_club_invoice(self,club=None,equipment_rental=None,tournament_entry=None,training_session=None,membership=None,round_record=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled disc golf invoice from rentals, entries, training, memberships and rounds.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``equipment_rental`` (default ``None``): Optional equipment rental value; the default or a generated value is used when omitted.
        - ``tournament_entry`` (default ``None``): Optional tournament entry value; the default or a generated value is used when omitted.
        - ``training_session`` (default ``None``): Optional training session value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``round_record`` (default ``None``): Optional round record value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Disc Golf Club Invoice |
        """
        club=club or self.generate_disc_golf_club(); items=[]
        if equipment_rental: items.append({"description":f"Equipment rental ({equipment_rental.get('discs_count',0)} discs, {equipment_rental.get('days',1)} days)","quantity":1,"unit_price":float(equipment_rental.get("subtotal",0.0))})
        if tournament_entry: items.append({"description":f"Tournament entry: {tournament_entry.get('tournament_name','')}","quantity":1,"unit_price":float(tournament_entry.get("entry_fee",0.0))})
        if training_session: items.append({"description":f"Training session: {training_session.get('focus','Coaching')}","quantity":1,"unit_price":float(training_session.get("cost",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} disc golf membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if round_record: items.append({"description":f"Round on {round_record.get('course_name','course')}","quantity":1,"unit_price":25.0})
        if not items: items.append({"description":"Disc golf course day pass","quantity":1,"unit_price":40.0})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"dgi_{secrets.token_hex(4)}","invoice_number":f"INV-DGC-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Cash","Apple Pay"]),"club":club,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Member discount applied","Rental included","Tournament entry included"])}
        return self._merge_overrides(record,overrides)
