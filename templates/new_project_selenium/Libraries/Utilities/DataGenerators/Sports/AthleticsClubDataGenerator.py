import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class AthleticsClubDataGenerator:
    """Robot Framework library for track-and-field test data: clubs, athletes, coaches, teams, meets, event entries, results, training sessions, memberships, track bookings and invoices.

    Generators are dynamic, derive meet ticket revenue, result points, session and booking totals, membership discounts, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Athletics Club | city=Riyadh |
    | ${result}= | Generate Athletics Result | event_name=100m | place=1 |
    | ${booking}= | Generate Athletics Track Booking | duration_minutes=120 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    EVENTS=["100m","200m","400m","800m","1500m","Long Jump","High Jump","Shot Put","Javelin","Discus","Relay","Marathon"]
    DISCIPLINES=["Sprints","Middle Distance","Long Distance","Jumps","Throws","Relays","Combined Events","Road Running"]
    TIERS={"Social":250.0,"Recreational":750.0,"Competitive":1900.0,"Youth":1300.0,"Elite":3500.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Sports City","Al Sahafah"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLUBS=["Riyadh Athletics Club","Desert Track Club","Gulf Athletics","Al Noor Athletics","Falcon Track","Capital Athletics","Red Sea Track","Crescent Athletics"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(AthleticsClubDataGenerator.NAMES)} {random.choice(AthleticsClubDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Athletics Events")
    def get_athletics_events(self):
        """Returns supported athletics events.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Athletics Events |
        """
        return list(self.EVENTS)
    @keyword("Get Athletics Disciplines")
    def get_athletics_disciplines(self):
        """Returns supported athletics disciplines.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Athletics Disciplines |
        """
        return list(self.DISCIPLINES)
    @keyword("Generate Athletics Club")
    def generate_athletics_club(self,name=None,city=None,status=None,overrides=None):
        """Generates an athletics club with tracks, teams, athletes, coaches, facilities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``president_name``, ``head_coach``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``tracks_count``, ``teams_count``, ``athletes_count``, ``coaches_count``, ``members_count``, ``events``, ``disciplines``, ``levels``, ``membership_tiers``, ``indoor_track``, ``outdoor_track``, ``gym``, ``physio_room``, ``lockers``, ``parking_spaces``, ``coaching_price_per_hour``, ``track_hourly_rate``, ``meets_per_year``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Athletics Club |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLUBS)} {city}"
        record={"club_id":f"atc_{secrets.token_hex(4)}","club_code":f"ATC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"president_name":self._person(),"head_coach":self._person(),"club_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Sports City Road','Tahlia Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@athletics.example.sa","website":f"https://www.track_{secrets.token_hex(2)}.example.sa","tracks_count":random.randint(1,4),"teams_count":random.randint(1,16),"athletes_count":random.randint(30,700),"coaches_count":random.randint(1,18),"members_count":random.randint(40,1200),"events":random.sample(self.EVENTS,k=random.randint(6,11)),"disciplines":random.sample(self.DISCIPLINES,k=random.randint(4,7)),"levels":["Youth","Junior","Senior","Competitive","Elite","Masters"],"membership_tiers":list(self.TIERS.keys()),"indoor_track":random.choice([True,True,False]),"outdoor_track":random.choice([True,True,True]),"gym":random.choice([True,True,False]),"physio_room":random.choice([True,False]),"lockers":random.choice([True,True,False]),"parking_spaces":random.randint(20,300),"coaching_price_per_hour":round(random.uniform(120,420),2),"track_hourly_rate":round(random.uniform(120,400),2),"meets_per_year":random.randint(2,12),"opening_hours":random.choice(["06:00-22:00","06:00-23:00","07:00-22:00","24 hours"]),"staff_count":random.randint(6,80),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1500),"currency":"SAR","status":status or random.choice(["open","open","busy","meet_day","training","maintenance","closed"]),"notes":random.choice(["","Indoor track","Gym access","Youth academy","Meets hosted"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Athlete")
    def generate_athlete(self,club=None,name=None,event_name=None,level=None,status=None,overrides=None):
        """Generates an athlete with event, level, win percentage, personal bests and contacts.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``event_name`` (default ``None``): JavaScript event name to dispatch (for example ``click``).
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``athlete_id``, ``athlete_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``event_name``, ``level``, ``age``, ``gender``, ``competitions_count``, ``wins_count``, ``win_percent``, ``personal_best``, ``training_sessions_per_week``, ``membership_tier``, ``joined_date``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Athlete |
        """
        club=club or self.generate_athletics_club(); name=name or self._person(); event=event_name or random.choice(club.get("events",self.EVENTS)); level=level or random.choice(club.get("levels",["Senior"])); comps=random.randint(10,250); wins=random.randint(0,comps)
        record={"athlete_id":f"ata_{secrets.token_hex(4)}","athlete_code":f"ATH-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@athlete.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","event_name":event,"level":level,"age":random.randint(14,45),"gender":random.choice(["Male","Female"]),"competitions_count":comps,"wins_count":wins,"win_percent":round(wins/comps*100.0,1) if comps else 0.0,"personal_best":round(random.uniform(9.8,300.0),2) if event.endswith("m") else round(random.uniform(1.5,25.0),2),"training_sessions_per_week":random.randint(3,10),"membership_tier":random.choice(list(self.TIERS.keys())),"joined_date":(self._now().date()-timedelta(days=random.randint(20,1800))).isoformat(),"club":club,"currency":"SAR","status":status or random.choice(["active","active","competing","injured","training","inactive"]),"notes":random.choice(["","Club champion","Sprint specialist","Youth prospect","National qualifier"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Athletics Coach")
    def generate_athletics_coach(self,club=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an athletics coach with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``coach_id``, ``coach_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``athletes_coached``, ``languages``, ``hourly_rate``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Athletics Coach |
        """
        club=club or self.generate_athletics_club(); name=name or self._person()
        record={"coach_id":f"atg_{secrets.token_hex(4)}","coach_code":f"COACH-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@coach.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Sprints","Middle Distance","Long Distance","Jumps","Throws","Relays","Youth Coaching","Strength & Conditioning"]),"certifications":random.sample(["Athletics Coach Level 1","Athletics Coach Level 2","First Aid","Strength & Conditioning","Youth Coaching","Technical Official"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"athletes_coached":random.randint(5,300),"languages":random.sample(["Arabic","English","French","Urdu"],k=random.randint(1,3)),"hourly_rate":float(club.get("coaching_price_per_hour",220.0)),"rating":round(random.uniform(4.1,5.0),1),"club":club,"currency":"SAR","status":status or random.choice(["active","coaching","on_track","on_leave","training","inactive"]),"notes":random.choice(["","Sprint expert","Bilingual","Youth academy","Throws specialist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Athletics Team")
    def generate_athletics_team(self,club=None,coach=None,name=None,division=None,athletes_count=None,status=None,overrides=None):
        """Generates an athletics team with division, roster size, coach, discipline and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``coach`` (default ``None``): Optional coach value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``division`` (default ``None``): Optional division value; the default or a generated value is used when omitted.
        - ``athletes_count`` (default ``None``): Optional number of athletes items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``team_id``, ``team_code``, ``club_id``, ``club_name``, ``name``, ``division``, ``discipline``, ``level``, ``coach_id``, ``coach_name``, ``athletes_count``, ``captain_name``, ``home_track``, ``founded_year``, ``meets_won``, ``training_sessions_per_week``, ``club``, ``coach``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Athletics Team |
        """
        club=club or self.generate_athletics_club(); coach=coach or self.generate_athletics_coach(club=club); name=name or f"{club.get('name','Club')} {random.choice(['Team A','Team B','Youth Team','Senior Team','Relay Team'])}"; count=int(athletes_count) if athletes_count is not None else random.choice([8,12,16,20,25])
        record={"team_id":f"att_{secrets.token_hex(4)}","team_code":f"TEAM-{random.randint(100,999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"division":division or random.choice(["Premier","Division 1","Division 2","Youth League","University League"]),"discipline":random.choice(club.get("disciplines",self.DISCIPLINES)),"level":random.choice(club.get("levels",["Senior"])),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"athletes_count":count,"captain_name":self._person(),"home_track":random.choice(["Track 1","Main Track","Indoor Track","Away Track"]),"founded_year":random.randint(1990,self._now().year),"meets_won":random.randint(0,30),"training_sessions_per_week":random.randint(3,8),"club":club,"coach":coach,"currency":"SAR","status":status or random.choice(["active","active","in_season","training","off_season","inactive"]),"notes":random.choice(["","League leaders","Youth development","Strong sprinters","New team"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Athletics Meet")
    def generate_athletics_meet(self,club=None,name=None,meet_date=None,events_count=None,participants=None,spectators=None,ticket_price=None,status=None,overrides=None):
        """Generates an athletics meet with date, events, participants, spectators, ticket revenue and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``meet_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``events_count`` (default ``None``): Optional number of events items; randomized when omitted.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``spectators`` (default ``None``): Optional spectators value; the default or a generated value is used when omitted.
        - ``ticket_price`` (default ``None``): Optional ticket price override; calculated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``meet_id``, ``meet_code``, ``club_id``, ``club_name``, ``name``, ``date``, ``events_count``, ``participants_count``, ``spectators_count``, ``ticket_price``, ``total_ticket_revenue``, ``entry_fee``, ``tracks_used``, ``officials_count``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Athletics Meet |
        """
        club=club or self.generate_athletics_club(); day=date.fromisoformat(str(meet_date)) if meet_date else self._date_from_days(None); events=int(events_count) if events_count is not None else random.randint(4,16); participants=int(participants) if participants is not None else random.randint(50,600); spect=int(spectators) if spectators is not None else random.randint(50,3000); price=float(ticket_price) if ticket_price is not None else round(random.uniform(15,80),2)
        record={"meet_id":f"atm_{secrets.token_hex(4)}","meet_code":f"MEET-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name or f"{random.choice(['Open','Club','National','Youth','Ramadan','Corporate'])} Athletics Meet","date":day.isoformat(),"events_count":events,"participants_count":participants,"spectators_count":spect,"ticket_price":price,"total_ticket_revenue":round(spect*price,2),"entry_fee":round(random.uniform(20,90),2),"tracks_used":random.randint(1,max(1,int(club.get("tracks_count",1) or 1))),"officials_count":random.randint(5,30),"club":club,"currency":"SAR","status":status or random.choice(["planned","registration_open","in_progress","completed","completed","cancelled"]),"notes":random.choice(["","Ranking meet","Finals on main track","Sponsor supported","Youth meet"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Athletics Event Entry")
    def generate_athletics_event_entry(self,club=None,meet=None,athlete=None,event_name=None,entry_date=None,status=None,overrides=None):
        """Generates an event entry with seed, lane, heat, entry fee and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``meet`` (default ``None``): Optional meet value; the default or a generated value is used when omitted.
        - ``athlete`` (default ``None``): Optional athlete value; the default or a generated value is used when omitted.
        - ``event_name`` (default ``None``): JavaScript event name to dispatch (for example ``click``).
        - ``entry_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``entry_id``, ``entry_code``, ``club_id``, ``meet_id``, ``meet_name``, ``athlete_id``, ``athlete_name``, ``event_name``, ``date``, ``seed``, ``heat``, ``lane``, ``entry_fee``, ``paid``, ``payment_method``, ``club``, ``meet``, ``athlete``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Athletics Event Entry |
        """
        club=club or self.generate_athletics_club(); meet=meet or self.generate_athletics_meet(club=club); athlete=athlete or self.generate_athlete(club=club); event=event_name or random.choice(self.EVENTS); day=date.fromisoformat(str(entry_date)) if entry_date else self._date_from_days(0); fee=float(meet.get("entry_fee",random.uniform(20,90)))
        record={"entry_id":f"ate_{secrets.token_hex(4)}","entry_code":f"ENT-{random.randint(100000,999999)}","club_id":club.get("club_id"),"meet_id":meet.get("meet_id"),"meet_name":meet.get("name"),"athlete_id":athlete.get("athlete_id"),"athlete_name":athlete.get("name"),"event_name":event,"date":day.isoformat(),"seed":random.randint(1,max(2,int(meet.get("participants_count",100) or 100))),"heat":random.randint(1,12),"lane":random.randint(1,8),"entry_fee":fee,"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Bank Transfer","Cash","Online"]),"club":club,"meet":meet,"athlete":athlete,"currency":"SAR","status":status or random.choice(["registered","confirmed","confirmed","withdrawn","no_show"]),"notes":random.choice(["","Paid entry","Seeded athlete","Lane assigned","Needs bib"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Athletics Result")
    def generate_athletics_result(self,club=None,meet=None,event_entry=None,athlete=None,event_name=None,result_date=None,result_value=None,place=None,status=None,overrides=None):
        """Generates a meet result with mark, unit, place, points, personal-best flag and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``meet`` (default ``None``): Optional meet value; the default or a generated value is used when omitted.
        - ``event_entry`` (default ``None``): Optional event entry value; the default or a generated value is used when omitted.
        - ``athlete`` (default ``None``): Optional athlete value; the default or a generated value is used when omitted.
        - ``event_name`` (default ``None``): JavaScript event name to dispatch (for example ``click``).
        - ``result_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``result_value`` (default ``None``): Optional result value override; generated when omitted.
        - ``place`` (default ``None``): Optional place value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``result_id``, ``result_code``, ``club_id``, ``meet_id``, ``meet_name``, ``entry_id``, ``athlete_id``, ``athlete_name``, ``event_name``, ``date``, ``result_value``, ``unit``, ``place``, ``points``, ``personal_best``, ``wind_mps``, ``club``, ``meet``, ``event_entry``, ``athlete``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Athletics Result |
        """
        club=club or self.generate_athletics_club(); event_entry=event_entry or self.generate_athletics_event_entry(club=club); meet=meet or event_entry.get("meet") or self.generate_athletics_meet(club=club); athlete=athlete or event_entry.get("athlete") or self.generate_athlete(club=club); event=event_name or event_entry.get("event_name") or random.choice(self.EVENTS); day=date.fromisoformat(str(result_date)) if result_date else self._date_from_days(0); unit="seconds" if event.endswith("m") else "m"; val=float(result_value) if result_value is not None else round(random.uniform(9.8,300.0),2) if unit=="seconds" else round(random.uniform(1.5,25.0),2); plc=int(place) if place is not None else random.randint(1,8); points=max(0,11-plc) if plc<=10 else 0
        record={"result_id":f"atr_{secrets.token_hex(4)}","result_code":f"RES-{random.randint(100000,999999)}","club_id":club.get("club_id"),"meet_id":meet.get("meet_id"),"meet_name":meet.get("name"),"entry_id":event_entry.get("entry_id"),"athlete_id":athlete.get("athlete_id"),"athlete_name":athlete.get("name"),"event_name":event,"date":day.isoformat(),"result_value":val,"unit":unit,"place":plc,"points":points,"personal_best":random.choice([True,True,False]),"wind_mps":round(random.uniform(-2.0,3.0),1) if unit=="seconds" else 0.0,"club":club,"meet":meet,"event_entry":event_entry,"athlete":athlete,"currency":"SAR","status":status or random.choice(["recorded","recorded","confirmed","disqualified"]),"notes":random.choice(["","Personal best","Season best","Photo finish","Recorded"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Athletics Training Session")
    def generate_athletics_training_session(self,club=None,coach=None,team=None,session_date=None,duration_minutes=None,attendees=None,status=None,overrides=None):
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
        | ${result}= | Generate Athletics Training Session |
        """
        club=club or self.generate_athletics_club(); coach=coach or self.generate_athletics_coach(club=club); team=team or self.generate_athletics_team(club=club); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,75,90,120]); count=int(attendees) if attendees is not None else random.randint(6,18); cost=round(float(coach.get("hourly_rate",220.0))*dur/60.0*(1 if count<=10 else 1.2),2); vat=round(cost*0.15,2)
        record={"session_id":f"atts_{secrets.token_hex(4)}","session_code":f"SES-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"coach_id":coach.get("coach_id"),"coach_name":coach.get("name"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"start_time":random.choice(["06:00","07:00","16:00","17:00","18:00","19:00"]),"duration_minutes":dur,"attendees":count,"focus":random.choice(["Sprints","Starts","Relays","Jumps","Throws","Endurance","Strength","Fitness"]),"drills_count":random.randint(4,16),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"club":club,"coach":coach,"team":team,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","completed","completed","cancelled"]),"notes":random.choice(["","Sprint drills","Starts practice","Relay work","Strength session"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Athletics Membership")
    def generate_athletics_membership(self,club=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates an athletics membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``training_sessions_monthly``, ``coaching_included``, ``guest_passes``, ``track_discount_percent``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Athletics Membership |
        """
        club=club or self.generate_athletics_club(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"atmm_{secrets.token_hex(4)}","membership_number":f"ATM-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"training_sessions_monthly":{"Social":4,"Recreational":8,"Competitive":20,"Youth":12,"Elite":30}.get(tier,4),"coaching_included":tier in ("Competitive","Youth","Elite"),"guest_passes":{"Social":1,"Recreational":2,"Competitive":4,"Youth":2,"Elite":6}.get(tier,1),"track_discount_percent":{"Social":10,"Recreational":15,"Competitive":20,"Youth":15,"Elite":30}.get(tier,10),"club":club,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Track discount","Training access","Guest passes","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Athletics Track Booking")
    def generate_athletics_track_booking(self,club=None,team=None,booking_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a track booking with date, duration, hourly rate, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``team`` (default ``None``): Optional team value; the default or a generated value is used when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``club_name``, ``team_id``, ``team_name``, ``date``, ``start_time``, ``duration_minutes``, ``track``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``equipment_included``, ``timing_system``, ``club``, ``team``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Athletics Track Booking |
        """
        club=club or self.generate_athletics_club(); team=team or self.generate_athletics_team(club=club); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,90,120]); hourly=float(club.get("track_hourly_rate",250.0)); sub=round(hourly*dur/60.0,2); dp=10 if dur>=120 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"atb_{secrets.token_hex(4)}","booking_code":f"BKG-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"team_id":team.get("team_id"),"team_name":team.get("name"),"date":day.isoformat(),"start_time":random.choice(["06:00","07:00","16:00","17:00","18:00","19:00"]),"duration_minutes":dur,"track":random.choice(["Track 1","Main Track","Indoor Track"]),"hourly_rate":hourly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"equipment_included":random.choice([True,True,False]),"timing_system":random.choice([True,False]),"club":club,"team":team,"currency":"SAR","status":status or random.choice(["booked","confirmed","in_use","completed","completed","cancelled"]),"notes":random.choice(["","Main track","Timing system","Equipment included","Evening training"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Athletics Club Invoice")
    def generate_athletics_club_invoice(self,club=None,event_entry=None,training_session=None,membership=None,track_booking=None,result=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled athletics invoice from entries, training, memberships and track bookings.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``event_entry`` (default ``None``): Optional event entry value; the default or a generated value is used when omitted.
        - ``training_session`` (default ``None``): Optional training session value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``track_booking`` (default ``None``): Optional track booking value; the default or a generated value is used when omitted.
        - ``result`` (default ``None``): Optional result value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Athletics Club Invoice |
        """
        club=club or self.generate_athletics_club(); items=[]
        if event_entry: items.append({"description":f"Meet entry: {event_entry.get('event_name','')} ({event_entry.get('meet_name','')})","quantity":1,"unit_price":float(event_entry.get("entry_fee",0.0))})
        if training_session: items.append({"description":f"Training session: {training_session.get('focus','Coaching')}","quantity":1,"unit_price":float(training_session.get("cost",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} athletics membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if track_booking: items.append({"description":f"Track booking ({track_booking.get('duration_minutes',0)} min)","quantity":1,"unit_price":float(track_booking.get("subtotal",0.0))})
        if not items: items.append({"description":"Athletics club session","quantity":1,"unit_price":float(club.get("track_hourly_rate",250.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"ati_{secrets.token_hex(4)}","invoice_number":f"INV-ATC-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Bank Transfer","Cash","Apple Pay"]),"club":club,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Member discount applied","Meet entry included","Track booking included"])}
        return self._merge_overrides(record,overrides)
