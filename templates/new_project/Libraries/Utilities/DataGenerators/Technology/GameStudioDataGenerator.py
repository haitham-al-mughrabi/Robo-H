import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class GameStudioDataGenerator:
    """Robot Framework library for game-studio test data: studios, developers, game titles, assets, milestones, playtest sessions, releases, publisher contracts, support tickets and invoices.

    Generators are dynamic, derive playtest scores, milestone payments, release readiness, contract totals, SLA outcomes and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${studio}= | Generate Game Studio | city=Riyadh |
    | ${title}= | Generate Game Title | genre=RPG |
    | ${milestone}= | Generate Game Milestone | percentage=25 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    GENRES=["Action","Adventure","RPG","Strategy","Puzzle","Simulation","Sports","Racing","Horror","Shooter","Platformer","Casual","Educational","MMO"]
    PLATFORMS=["PC","PlayStation 5","Xbox Series","Nintendo Switch","iOS","Android","Web","VR","Cloud"]
    ROLES=["Game Designer","Programmer","Artist","Animator","Sound Designer","QA Tester","Producer","Level Designer","Technical Artist","Writer"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    STUDIOS=["Pixel Forge","Al Noor Games","Desert Games","Moonlight Studio","BitCraft","Neon Door","Falcon Games","Crescent Interactive"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(GameStudioDataGenerator.NAMES)} {random.choice(GameStudioDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Game Studio Genres")
    def get_game_studio_genres(self):
        """Returns supported game genres.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Game Studio Genres |
        """
        return list(self.GENRES)
    @keyword("Get Game Studio Platforms")
    def get_game_studio_platforms(self):
        """Returns supported game platforms.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Game Studio Platforms |
        """
        return list(self.PLATFORMS)
    @keyword("Generate Game Studio")
    def generate_game_studio(self,name=None,city=None,status=None,overrides=None):
        """Generates a game studio with team, projects, genres, platforms, engines, funding and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``studio_id``, ``studio_code``, ``name``, ``founder_name``, ``creative_director``, ``technical_director``, ``producer``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``employees``, ``projects_count``, ``games_released``, ``genres``, ``platforms``, ``engines``, ``team_size``, ``remote_team``, ``indie``, ``publisher_backed``, ``funding_raised``, ``mocap_studio``, ``sound_studio``, ``qa_team``, ``live_ops``, ``esports_support``, ``localization``, ``awards_won``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Game Studio |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.STUDIOS)} {city}"
        record={"studio_id":f"gs_{secrets.token_hex(4)}","studio_code":f"GS-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"creative_director":self._person(),"technical_director":self._person(),"producer":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"studio_{secrets.token_hex(3)}@gamestudio.example.sa","website":f"https://www.gamestudio_{secrets.token_hex(2)}.example.sa","employees":random.randint(5,180),"projects_count":random.randint(1,12),"games_released":random.randint(0,25),"genres":random.sample(self.GENRES,k=random.randint(2,5)),"platforms":random.sample(self.PLATFORMS,k=random.randint(2,5)),"engines":random.sample(["Unity","Unreal Engine","Godot","CryEngine","GameMaker","Custom Engine"],k=random.randint(1,3)),"team_size":random.randint(4,120),"remote_team":random.choice([True,True,False]),"indie":random.choice([True,True,False]),"publisher_backed":random.choice([True,True,False]),"funding_raised":round(random.uniform(0,25000000),2),"mocap_studio":random.choice([True,False]),"sound_studio":random.choice([True,True,False]),"qa_team":random.choice([True,True,False]),"live_ops":random.choice([True,True,False]),"esports_support":random.choice([True,False]),"localization":random.choice([True,True,False]),"awards_won":random.randint(0,20),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1000),"currency":"SAR","status":status or random.choice(["active","active","active","crunch","launching","inactive"]),"notes":random.choice(["","Indie studio","Publisher backed","Unreal Engine","Multiplayer games"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Game Developer")
    def generate_game_developer(self,studio=None,name=None,role=None,seniority=None,status=None,overrides=None):
        """Generates a game developer with role, seniority, skills, tools, experience and salary.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``seniority`` (default ``None``): Optional seniority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``developer_id``, ``developer_code``, ``studio_id``, ``studio_name``, ``name``, ``email``, ``phone``, ``role``, ``seniority``, ``skills``, ``tools``, ``experience_years``, ``languages``, ``remote``, ``monthly_salary``, ``projects_shipped``, ``rating``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Game Developer |
        """
        studio=studio or self.generate_game_studio(); name=name or self._person(); role=role or random.choice(self.ROLES)
        record={"developer_id":f"gsd_{secrets.token_hex(4)}","developer_code":f"DEV-{random.randint(10000,99999)}","studio_id":studio.get("studio_id"),"studio_name":studio.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@developer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","role":role,"seniority":seniority or random.choice(["Junior","Mid-Level","Senior","Lead","Principal"]),"skills":random.sample(["C#","C++","Unity","Unreal","3D Modeling","Animation","Level Design","Game Design","UI/UX","Sound Design","Shader Programming","AI Programming","QA","Agile","Live Ops"],k=random.randint(4,8)),"tools":random.sample(["Unity","Unreal Engine","Blender","Maya","Photoshop","Substance","Perforce","Git","Jira","FMOD"],k=random.randint(2,5)),"experience_years":random.randint(1,20),"languages":random.sample(["Arabic","English","French","Chinese","Japanese"],k=random.randint(1,3)),"remote":random.choice([True,True,False]),"monthly_salary":round(random.uniform(6000,45000),2),"projects_shipped":random.randint(0,25),"rating":round(random.uniform(4.0,5.0),1),"studio":studio,"currency":"SAR","status":status or random.choice(["active","active","on_project","crunch","available","inactive"]),"notes":random.choice(["","Gameplay programmer","Technical artist","Bilingual","Unreal expert"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Game Title")
    def generate_game_title(self,studio=None,title=None,genre=None,platforms=None,engine=None,budget=None,status=None,overrides=None):
        """Generates a game title with genre, platforms, engine, budget, development stage and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``genre`` (default ``None``): Optional movie genre override.
        - ``platforms`` (default ``None``): Optional platforms value; the default or a generated value is used when omitted.
        - ``engine`` (default ``None``): Optional engine value; the default or a generated value is used when omitted.
        - ``budget`` (default ``None``): Optional budget value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``title_id``, ``title_code``, ``studio_id``, ``studio_name``, ``title``, ``genre``, ``platforms``, ``engine``, ``budget``, ``production_cost_to_date``, ``team_size``, ``release_model``, ``age_rating``, ``single_player``, ``multiplayer``, ``coop``, ``vr_supported``, ``crossplay``, ``localization_languages``, ``achievements``, ``microtransactions``, ``expected_release_date``, ``progress_percent``, ``features_count``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Game Title |
        """
        studio=studio or self.generate_game_studio(); genre=genre or random.choice(studio.get("genres",self.GENRES)); title=title or f"{random.choice(['Shadow','Crystal','Desert','Starlight','Iron','Mystic','Neon','Legend of'])} {random.choice(['Kingdom','Quest','Racer','Legends','Chronicles','Saga','Arena','Odyssey'])}"; b=float(budget) if budget is not None else round(random.uniform(50000,15000000),2)
        record={"title_id":f"gst_{secrets.token_hex(4)}","title_code":f"GAME-{random.randint(1000,9999)}","studio_id":studio.get("studio_id"),"studio_name":studio.get("name"),"title":title,"genre":genre,"platforms":platforms or random.sample(studio.get("platforms",self.PLATFORMS),k=min(len(studio.get("platforms",self.PLATFORMS)), random.randint(1,4))),"engine":engine or random.choice(studio.get("engines",["Unity","Unreal Engine","Godot"])),"budget":b,"production_cost_to_date":round(b*random.uniform(0.1,1.05),2),"team_size":random.randint(3,80),"release_model":random.choice(["Premium","Free-to-Play","Subscription","Early Access","Mobile F2P"]),"age_rating":random.choice(["E","E10+","T","M","PEGI 3","PEGI 12","PEGI 16","PEGI 18"]),"single_player":random.choice([True,True,False]),"multiplayer":random.choice([True,True,False]),"coop":random.choice([True,False]),"vr_supported":random.choice([True,False]),"crossplay":random.choice([True,False]),"localization_languages":random.sample(["Arabic","English","French","German","Spanish","Japanese","Chinese","Turkish"],k=random.randint(1,4)),"achievements":random.choice([True,True,False]),"microtransactions":random.choice([True,False]),"expected_release_date":self._date_from_days(random.randint(30,600)).isoformat(),"progress_percent":random.randint(5,100),"features_count":random.randint(5,40),"studio":studio,"currency":"SAR","status":status or random.choice(["concept","pre_production","production","alpha","beta","polish","released","cancelled"]),"notes":random.choice(["","Early access planned","Multiplayer focus","Console launch","Arabic localization"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Game Asset")
    def generate_game_asset(self,title=None,studio=None,name=None,asset_type=None,status=None,overrides=None):
        """Generates a game asset with type, format, size, version, quality and status.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``asset_type`` (default ``None``): Optional asset type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``asset_id``, ``asset_code``, ``title_id``, ``title_name``, ``studio_id``, ``name``, ``asset_type``, ``format``, ``file_size_mb``, ``polygon_count``, ``texture_resolution``, ``version``, ``created_by``, ``created_date``, ``software``, ``optimized``, ``approved``, ``license``, ``review_score``, ``version_count``, ``storage_location``, ``studio``, ``title``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Game Asset |
        """
        studio=studio or self.generate_game_studio(); title=title or self.generate_game_title(studio=studio); atype=asset_type or random.choice(["Character Model","Environment","Prop","Texture","Animation","Sound Effect","Music","UI Element","Level","VFX"]); name=name or f"{random.choice(['Hero','Castle','Desert','Sword','Forest','Robot','Spaceship','Village'])} {atype}"
        record={"asset_id":f"gsa_{secrets.token_hex(4)}","asset_code":f"AST-{random.randint(10000,99999)}","title_id":title.get("title_id"),"title_name":title.get("title"),"studio_id":studio.get("studio_id"),"name":name,"asset_type":atype,"format":random.choice(["FBX","GLB","PNG","WAV","MP4","Unity Prefab","UE Asset"]),"file_size_mb":round(random.uniform(0.1,500),1),"polygon_count":random.randint(100,200000) if "Model" in atype or atype in ("Environment","Prop","Character Model") else 0,"texture_resolution":random.choice(["512","1024","2048","4096","8K"]) if atype in ("Texture","Character Model","Environment","Prop") else "N/A","version":f"v{random.randint(1,5)}.{random.randint(0,9)}","created_by":self._person(),"created_date":self._date_from_days(-random.randint(0,300)).isoformat(),"software":random.choice(["Blender","Maya","3ds Max","Photoshop","Substance","FMOD","Ableton","After Effects"]),"optimized":random.choice([True,True,False]),"approved":random.choice([True,True,False]),"license":random.choice(["Studio Owned","CC0","Royalty Free","Contractor","Third Party"]),"review_score":round(random.uniform(6,10),1),"version_count":random.randint(1,12),"storage_location":"Perforce Depot" if random.choice([True,True,False]) else "Cloud Storage","studio":studio,"title":title,"currency":"SAR","status":status or random.choice(["draft","in_review","approved","approved","in_use","archived"]),"notes":random.choice(["","Approved for production","Needs optimization","High detail","Placeholder"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Game Milestone")
    def generate_game_milestone(self,title=None,studio=None,name=None,percentage=None,due_date=None,status=None,overrides=None):
        """Generates a project milestone with revenue percentage, payment, deliverables, due date and status.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``percentage`` (default ``None``): Optional percentage value; the default or a generated value is used when omitted.
        - ``due_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``milestone_id``, ``milestone_code``, ``title_id``, ``title_name``, ``studio_id``, ``name``, ``percentage``, ``due_date``, ``payment_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``deliverables``, ``payment_status``, ``acceptance_criteria_met``, ``reviewer_name``, ``review_date``, ``dependency_milestone``, ``risk_level``, ``studio``, ``title``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Game Milestone |
        """
        studio=studio or self.generate_game_studio(); title=title or self.generate_game_title(studio=studio); pct=int(percentage) if percentage is not None else random.choice([10,15,20,25,30,40,50]); day=date.fromisoformat(str(due_date)) if due_date else self._date_from_days(random.randint(7,240)); budget=float(title.get("budget",1000000) or 1000000); payment=round(budget*pct/100.0,2); vat=round(payment*0.15,2)
        record={"milestone_id":f"gsm_{secrets.token_hex(4)}","milestone_code":f"MS-{random.randint(1000,9999)}","title_id":title.get("title_id"),"title_name":title.get("title"),"studio_id":studio.get("studio_id"),"name":name or f"{random.choice(['Vertical Slice','Alpha','Beta','Content Complete','Gold Master','Launch','Post-Launch'])}","percentage":pct,"due_date":day.isoformat(),"payment_amount":payment,"vat_percent":15.0,"vat_amount":vat,"total":round(payment+vat,2),"deliverables":random.sample(["Playable build","Design document","Art pack","Technical demo","Marketing trailer","Localization","QA report"],k=random.randint(2,5)),"payment_status":random.choice(["pending","invoiced","paid","paid"]),"acceptance_criteria_met":random.choice([True,True,False]),"reviewer_name":self._person(),"review_date":(day-timedelta(days=random.randint(0,5))).isoformat(),"dependency_milestone":random.choice([None,"Prototype","Alpha","Beta","Content Lock"]),"risk_level":random.choice(["Low","Medium","High"]),"studio":studio,"title":title,"currency":"SAR","status":status or random.choice(["planned","in_progress","submitted","approved","approved","rejected","completed"]),"notes":random.choice(["","Client accepted","Needs revision","On schedule","Delayed by dependency"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Playtest Session")
    def generate_playtest_session(self,title=None,studio=None,session_date=None,testers_count=None,priority=None,status=None,overrides=None):
        """Generates a playtest session with testers, focus areas, bugs, ratings and readiness.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``testers_count`` (default ``None``): Optional number of testers items; randomized when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``title_id``, ``title_name``, ``studio_id``, ``date``, ``start_time``, ``duration_minutes``, ``testers_count``, ``build_version``, ``platform``, ``focus_areas``, ``bugs_found``, ``critical_bugs``, ``suggestions_count``, ``average_rating``, ``nps_score``, ``completion_rate_percent``, ``fun_factor``, ``would_buy_percent``, ``readiness_percent``, ``team_lead``, ``studio``, ``title``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Playtest Session |
        """
        studio=studio or self.generate_game_studio(); title=title or self.generate_game_title(studio=studio); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); count=int(testers_count) if testers_count is not None else random.randint(3,40); bugs=random.randint(0,30); rating=round(random.uniform(4.0,9.5),1)
        record={"session_id":f"gspt_{secrets.token_hex(4)}","session_code":f"PT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","title_id":title.get("title_id"),"title_name":title.get("title"),"studio_id":studio.get("studio_id"),"date":day.isoformat(),"start_time":random.choice(["10:00","11:00","13:00","15:00","17:00"]),"duration_minutes":random.choice([60,90,120,180,240]),"testers_count":count,"build_version":f"0.{random.randint(1,9)}.{random.randint(0,9)}","platform":random.choice(title.get("platforms",self.PLATFORMS)),"focus_areas":random.sample(["Tutorial","Combat","Level Design","UI","Performance","Difficulty","Story","Onboarding","Controls","Multiplayer"],k=random.randint(2,5)),"bugs_found":bugs,"critical_bugs":random.randint(0,min(3,bugs)),"suggestions_count":random.randint(2,40),"average_rating":rating,"nps_score":random.randint(-20,80),"completion_rate_percent":round(random.uniform(20,100),1),"fun_factor":random.choice(["Low","Medium","High","Very High"]),"would_buy_percent":round(random.uniform(20,95),1),"readiness_percent":max(0,min(100,int(100-bugs*2))),"team_lead":self._person(),"studio":studio,"title":title,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","reviewed"]),"notes":random.choice(["","Strong feedback","Combat needs work","UI confusion","High fun factor"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Game Release")
    def generate_game_release(self,title=None,studio=None,version=None,release_date=None,platform=None,status=None,overrides=None):
        """Generates a game release with version, platform, launch readiness, revenue and status.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``version`` (default ``None``): Optional version value; the default or a generated value is used when omitted.
        - ``release_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``release_id``, ``release_code``, ``title_id``, ``title_name``, ``studio_id``, ``version``, ``release_date``, ``platform``, ``release_type``, ``copies_sold``, ``unit_price``, ``gross_revenue``, ``net_revenue``, ``launch_discount_percent``, ``day_one_patch``, ``server_capacity_ok``, ``marketing_budget``, ``review_score``, ``wishlist_count``, ``store_pages``, ``studio``, ``title``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Game Release |
        """
        studio=studio or self.generate_game_studio(); title=title or self.generate_game_title(studio=studio); day=date.fromisoformat(str(release_date)) if release_date else self._date_from_days(0); plat=platform or random.choice(title.get("platforms",self.PLATFORMS)); version=version or f"1.{random.randint(0,9)}.{random.randint(0,9)}"; copies=random.randint(500,100000); price=round(random.uniform(0,350),2)
        record={"release_id":f"gsrel_{secrets.token_hex(4)}","release_code":f"REL-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","title_id":title.get("title_id"),"title_name":title.get("title"),"studio_id":studio.get("studio_id"),"version":version,"release_date":day.isoformat(),"platform":plat,"release_type":random.choice(["Global Launch","Early Access","Console Launch","Mobile Launch","DLC","Patch","Remaster"]),"copies_sold":copies,"unit_price":price,"gross_revenue":round(copies*price,2),"net_revenue":round(copies*price*0.7,2),"launch_discount_percent":random.choice([0,10,15,20]),"day_one_patch":random.choice([True,True,False]),"server_capacity_ok":random.choice([True,True,True,False]),"marketing_budget":round(random.uniform(1000,500000),2),"review_score":round(random.uniform(6.0,9.5),1),"wishlist_count":random.randint(100,50000),"store_pages":random.sample(["Steam","Epic","PlayStation Store","Xbox Store","App Store","Google Play"],k=random.randint(1,3)),"studio":studio,"title":title,"currency":"SAR","status":status or random.choice(["planned","submitted","approved","live","live","delayed","rolled_back"]),"notes":random.choice(["","Smooth launch","Day-one patch ready","Great reviews","Server issues resolved"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Publisher Contract")
    def generate_publisher_contract(self,studio=None,title=None,publisher_name=None,advance_amount=None,revenue_share_percent=None,start_date=None,status=None,overrides=None):
        """Generates a publisher contract with advance, revenue share, recoupment, milestones, VAT and total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``publisher_name`` (default ``None``): Optional publisher name override; a realistic value is chosen when omitted.
        - ``advance_amount`` (default ``None``): Optional advance amount override; calculated when omitted.
        - ``revenue_share_percent`` (default ``None``): Optional revenue share percent value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``contract_id``, ``contract_number``, ``studio_id``, ``studio_name``, ``title_id``, ``title_name``, ``publisher_name``, ``start_date``, ``end_date``, ``advance_amount``, ``revenue_share_percent``, ``studio_share_percent``, ``recoupment_status``, ``territories``, ``platforms``, ``milestones_count``, ``marketing_commitment``, ``sequel_option``, ``creative_control_shared``, ``vat_percent``, ``vat_amount``, ``total``, ``signed_by_studio``, ``signed_by_publisher``, ``studio``, ``title``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Publisher Contract |
        """
        studio=studio or self.generate_game_studio(); title=title or self.generate_game_title(studio=studio); pub=publisher_name or random.choice(["Al Noor Interactive","Gulf Games Publishing","MENA Games","Global Play","Crescent Media","Falcon Publishing"]); adv=float(advance_amount) if advance_amount is not None else round(random.uniform(50000,3000000),2); share=float(revenue_share_percent) if revenue_share_percent is not None else random.choice([30,40,50,60,70]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); vat=round(adv*0.15,2)
        record={"contract_id":f"gspc_{secrets.token_hex(4)}","contract_number":f"PUB-{random.randint(100000,999999)}","studio_id":studio.get("studio_id"),"studio_name":studio.get("name"),"title_id":title.get("title_id"),"title_name":title.get("title"),"publisher_name":pub,"start_date":day.isoformat(),"end_date":(day+timedelta(days=random.choice([365,730,1095]))).isoformat(),"advance_amount":adv,"revenue_share_percent":share,"studio_share_percent":round(100-share,2),"recoupment_status":random.choice(["Not Started","Partially Recouped","Fully Recouped"]),"territories":random.sample(["MENA","Global","North America","Europe","Asia"],k=random.randint(1,4)),"platforms":random.sample(title.get("platforms",self.PLATFORMS),k=min(len(title.get("platforms",self.PLATFORMS)),random.randint(1,4))),"milestones_count":random.randint(3,8),"marketing_commitment":round(random.uniform(10000,500000),2),"sequel_option":random.choice([True,False]),"creative_control_shared":random.choice([True,False]),"vat_percent":15.0,"vat_amount":vat,"total":round(adv+vat,2),"signed_by_studio":self._person(),"signed_by_publisher":self._person(),"studio":studio,"title":title,"currency":"SAR","status":status or random.choice(["draft","negotiating","signed","active","completed","terminated"]),"notes":random.choice(["","Advance recoupable","Global rights","Sequel option included","Milestone payments"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Game Support Ticket")
    def generate_game_support_ticket(self,title=None,studio=None,ticket_date=None,priority=None,category=None,first_response_minutes=None,resolution_hours=None,status=None,overrides=None):
        """Generates a game support ticket with priority, timings, SLA outcome and status.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``ticket_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``priority`` (default ``None``): Optional priority value; the default or a generated value is used when omitted.
        - ``category`` (default ``None``): Category value override.
        - ``first_response_minutes`` (default ``None``): Optional duration/value for first response minutes; generated when omitted.
        - ``resolution_hours`` (default ``None``): Optional duration/value for resolution hours; generated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_id``, ``ticket_number``, ``title_id``, ``title_name``, ``studio_id``, ``date``, ``subject``, ``category``, ``priority``, ``channel``, ``platform``, ``game_version``, ``first_response_minutes``, ``resolution_hours``, ``sla_first_response_minutes``, ``sla_resolution_hours``, ``sla_met``, ``resolved_on_first_contact``, ``patch_required``, ``assignee_name``, ``satisfaction_rating``, ``escalated``, ``studio``, ``title``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Game Support Ticket |
        """
        studio=studio or self.generate_game_studio(); title=title or self.generate_game_title(studio=studio); day=date.fromisoformat(str(ticket_date)) if ticket_date else self._date_from_days(0); prio=priority or random.choice(["Low","Medium","High","Critical"]); cat=category or random.choice(["Crash","Performance","Account","Purchase","Save Data","Achievements","Multiplayer","Localization","Bug Report"]); fr=int(first_response_minutes) if first_response_minutes is not None else random.randint(2,240); res=float(resolution_hours) if resolution_hours is not None else round(random.uniform(1,72),1); sla_h={"Critical":4,"High":8,"Medium":24,"Low":48}.get(prio,24); sla_f={"Critical":15,"High":30,"Medium":120,"Low":480}.get(prio,120); met=fr<=sla_f and res<=sla_h
        record={"ticket_id":f"gstk_{secrets.token_hex(4)}","ticket_number":f"TKT-{random.randint(100000,999999)}","title_id":title.get("title_id"),"title_name":title.get("title"),"studio_id":studio.get("studio_id"),"date":day.isoformat(),"subject":random.choice(["Game crashes on launch","Purchase not delivered","Save file corrupted","Controller not detected","Frame drops in city","Cannot join multiplayer","Missing achievement","Subtitle missing"]),"category":cat,"priority":prio,"channel":random.choice(["In-game","Website","Email","Discord","Store"]),"platform":random.choice(title.get("platforms",self.PLATFORMS)),"game_version":f"1.{random.randint(0,9)}.{random.randint(0,9)}","first_response_minutes":fr,"resolution_hours":res,"sla_first_response_minutes":sla_f,"sla_resolution_hours":sla_h,"sla_met":met,"resolved_on_first_contact":random.choice([True,True,False]),"patch_required":random.choice([True,False]),"assignee_name":self._person(),"satisfaction_rating":random.choice([2,3,4,4,5]),"escalated":random.choice([False,False,True]),"studio":studio,"title":title,"currency":"SAR","status":status or random.choice(["open","in_progress","waiting_player","resolved","resolved","closed"]),"notes":random.choice(["","Hotfix planned","Player compensated","Needs reproduction","Patch queued"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Game Studio Invoice")
    def generate_game_studio_invoice(self,studio=None,title=None,milestone=None,publisher_contract=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled game studio invoice from milestones and publisher contracts.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title override.
        - ``milestone`` (default ``None``): Optional milestone value; the default or a generated value is used when omitted.
        - ``publisher_contract`` (default ``None``): Optional publisher contract value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``studio_id``, ``studio_name``, ``title_id``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``studio``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Game Studio Invoice |
        """
        studio=studio or self.generate_game_studio(); items=[]
        if milestone: items.append({"description":f"Milestone: {milestone.get('name','')} ({milestone.get('percentage',0)}%)","quantity":1,"unit_price":float(milestone.get("payment_amount",0.0))})
        if publisher_contract: items.append({"description":f"Publishing advance: {publisher_contract.get('publisher_name','')}","quantity":1,"unit_price":float(publisher_contract.get("advance_amount",0.0))})
        if not items: items.append({"description":"Game development services","quantity":1,"unit_price":10000.0})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"gsi_{secrets.token_hex(4)}","invoice_number":f"INV-GS-{random.randint(100000,999999)}","studio_id":studio.get("studio_id"),"studio_name":studio.get("name"),"title_id":title.get("title_id") if title else None,"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Bank Transfer","Card","Cheque"]),"studio":studio,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Milestone payment","Publishing advance","Development services"])}
        return self._merge_overrides(record,overrides)
