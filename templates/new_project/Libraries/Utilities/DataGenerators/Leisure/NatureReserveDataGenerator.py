import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class NatureReserveDataGenerator:
    """Robot Framework library for nature-reserve test data: reserves, rangers, visitors, tours, memberships, camping permits, guided hikes, school programs, wildlife sightings and invoices.

    Generators are dynamic, derive tour and program totals from participants and prices, membership discounts, camping and hiking fees, and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${reserve}= | Generate Nature Reserve | city=AlUla |
    | ${tour}= | Generate Nature Reserve Tour | participants=4 |
    | ${permit}= | Generate Nature Reserve Camping Permit | nights=2 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    HABITATS=["Desert","Wetland","Mountain","Coastal","Forest","Grassland","Oasis","Coral Reef","Valley","Canyon"]
    PROGRAMS=["Guided Hike","Bird Watching","Wildlife Safari","Camping","Stargazing","Nature Photography","Conservation Talk","School Field Trip","Kayaking","Rock Climbing"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim","Abha"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    RESERVES=["Al Noor Nature Reserve","Desert Oasis Reserve","Falcon Valley Reserve","Crescent Wildlife Reserve","Green Mountain Reserve","Red Sea Reserve","Wadi Al Gharbi Reserve","Sunrise Nature Reserve"]
    TIERS={"Individual":260.0,"Family":650.0,"Explorer":1300.0,"Patron":2400.0,"Student":420.0}
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(NatureReserveDataGenerator.NAMES)} {random.choice(NatureReserveDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Nature Reserve Habitats")
    def get_nature_reserve_habitats(self):
        """Returns supported nature reserve habitats.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Nature Reserve Habitats |
        """
        return list(self.HABITATS)
    @keyword("Get Nature Reserve Programs")
    def get_nature_reserve_programs(self):
        """Returns supported nature reserve programs.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Nature Reserve Programs |
        """
        return list(self.PROGRAMS)
    @keyword("Generate Nature Reserve")
    def generate_nature_reserve(self,name=None,city=None,status=None,overrides=None):
        """Generates a nature reserve with area, habitats, wildlife, rangers, facilities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``reserve_id``, ``reserve_code``, ``name``, ``director_name``, ``reserve_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``area_km2``, ``habitats``, ``programs``, ``rangers_count``, ``visitor_center``, ``camping_area``, ``guided_trails``, ``bird_hide``, ``wildlife_safari``, ``stargazing``, ``cafe``, ``parking_spaces``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nature Reserve |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.RESERVES)} {city}"
        record={"reserve_id":f"nrv_{secrets.token_hex(4)}","reserve_code":f"NRV-{city[:3].upper()}-{random.randint(10,99)}","name":name,"director_name":self._person(),"reserve_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['Reserve Road','North Road','Valley Road','Coastal Road'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"visit_{secrets.token_hex(3)}@nature.example.sa","website":f"https://www.nature_{secrets.token_hex(2)}.example.sa","area_km2":round(random.uniform(8,2500),1),"habitats":random.sample(self.HABITATS,k=random.randint(4,8)),"programs":random.sample(self.PROGRAMS,k=random.randint(5,9)),"rangers_count":random.randint(4,90),"visitor_center":random.choice([True,True,False]),"camping_area":random.choice([True,True,True]),"guided_trails":random.choice([True,True,True]),"bird_hide":random.choice([True,True,False]),"wildlife_safari":random.choice([True,True,False]),"stargazing":random.choice([True,True,False]),"cafe":random.choice([True,True,False]),"parking_spaces":random.randint(20,500),"opening_hours":random.choice(["06:00-18:00","07:00-19:00","08:00-17:00","Sunrise to sunset"]),"staff_count":random.randint(10,180),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,3000),"currency":"SAR","status":status or random.choice(["open","open","busy","event","maintenance","closed"]),"notes":random.choice(["","Camping area","Bird watching","Wildlife safari","Stargazing"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nature Reserve Ranger")
    def generate_nature_reserve_ranger(self,reserve=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a nature reserve ranger with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``reserve`` (default ``None``): Optional reserve value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ranger_id``, ``ranger_code``, ``reserve_id``, ``reserve_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``hourly_rate``, ``rating``, ``reserve``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nature Reserve Ranger |
        """
        reserve=reserve or self.generate_nature_reserve(); name=name or self._person()
        record={"ranger_id":f"nrg_{secrets.token_hex(4)}","ranger_code":f"RGR-{random.randint(10000,99999)}","reserve_id":reserve.get("reserve_id"),"reserve_name":reserve.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@ranger.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Guided Hiking","Wildlife Monitoring","Bird Watching","Camping Safety","Conservation","First Aid","Stargazing","Photography"]),"certifications":random.sample(["First Aid","Wilderness First Responder","Conservation Certification","Wildlife Handling","Camping Safety","Emergency Response"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(90,280),2),"rating":round(random.uniform(4.1,5.0),1),"reserve":reserve,"currency":"SAR","status":status or random.choice(["active","active","on_patrol","on_leave","training","inactive"]),"notes":random.choice(["","Wildlife expert","Bilingual","Camping safety","Bird watching"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nature Reserve Visitor")
    def generate_nature_reserve_visitor(self,reserve=None,name=None,visitor_type=None,status=None,overrides=None):
        """Generates a nature reserve visitor with type, preferences, visit history and status.

        Arguments:
        - ``reserve`` (default ``None``): Optional reserve value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``visitor_type`` (default ``None``): Optional visitor type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``visitor_id``, ``visitor_code``, ``reserve_id``, ``reserve_name``, ``name``, ``email``, ``phone``, ``visitor_type``, ``city``, ``favorite_habitat``, ``kids_count``, ``membership_active``, ``camping_preference``, ``bird_watcher``, ``visits_count``, ``lifetime_spend``, ``loyalty_points``, ``reserve``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nature Reserve Visitor |
        """
        reserve=reserve or self.generate_nature_reserve(); name=name or self._person()
        record={"visitor_id":f"nrv2_{secrets.token_hex(4)}","visitor_code":f"VIS-{random.randint(100000,999999)}","reserve_id":reserve.get("reserve_id"),"reserve_name":reserve.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@visitor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","visitor_type":visitor_type or random.choice(["Individual","Family","School Group","Tourist","Hiker","Photographer","Researcher","VIP"]),"city":random.choice(self.CITIES),"favorite_habitat":random.choice(reserve.get("habitats",self.HABITATS)),"kids_count":random.randint(0,5),"membership_active":random.choice([True,False]),"camping_preference":random.choice([True,True,False]),"bird_watcher":random.choice([True,False]),"visits_count":random.randint(1,40),"lifetime_spend":round(random.uniform(30,12000),2),"loyalty_points":random.randint(0,1500),"reserve":reserve,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Family regular","Photographer","Bird watcher","Camping regular"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nature Reserve Tour")
    def generate_nature_reserve_tour(self,reserve=None,visitor=None,ranger=None,program=None,tour_date=None,participants=None,price_per_person=None,discount_percent=None,status=None,overrides=None):
        """Generates a nature reserve tour with participants, price, discount, VAT and total.

        Arguments:
        - ``reserve`` (default ``None``): Optional reserve value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``ranger`` (default ``None``): Optional ranger value; the default or a generated value is used when omitted.
        - ``program`` (default ``None``): Optional program value; the default or a generated value is used when omitted.
        - ``tour_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``price_per_person`` (default ``None``): Optional price per person value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``tour_id``, ``tour_code``, ``reserve_id``, ``reserve_name``, ``visitor_id``, ``visitor_name``, ``ranger_id``, ``ranger_name``, ``program``, ``date``, ``start_time``, ``duration_minutes``, ``participants``, ``price_per_person``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``guide_included``, ``safety_briefing``, ``binoculars_included``, ``night_tour``, ``reserve``, ``visitor``, ``ranger``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nature Reserve Tour |
        """
        reserve=reserve or self.generate_nature_reserve(); visitor=visitor or self.generate_nature_reserve_visitor(reserve=reserve); ranger=ranger or self.generate_nature_reserve_ranger(reserve=reserve); program=program or random.choice(reserve.get("programs",self.PROGRAMS)); day=date.fromisoformat(str(tour_date)) if tour_date else self._date_from_days(0); count=int(participants) if participants is not None else random.randint(1,30); pp=float(price_per_person) if price_per_person is not None else round(random.uniform(40,220),2); sub=round(count*pp,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=10 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"tour_id":f"nrt_{secrets.token_hex(4)}","tour_code":f"TOUR-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","reserve_id":reserve.get("reserve_id"),"reserve_name":reserve.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"ranger_id":ranger.get("ranger_id"),"ranger_name":ranger.get("name"),"program":program,"date":day.isoformat(),"start_time":random.choice(["06:00","07:00","08:00","15:00","16:00","17:00"]),"duration_minutes":random.choice([60,90,120,180,240]),"participants":count,"price_per_person":pp,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"guide_included":True,"safety_briefing":True,"binoculars_included":program in ("Bird Watching","Wildlife Safari"),"night_tour":random.choice([True,False]),"reserve":reserve,"visitor":visitor,"ranger":ranger,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","in_progress","completed","cancelled"]),"notes":random.choice(["","Guided tour","Bird watching","Wildlife safari","Night tour"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nature Reserve Membership")
    def generate_nature_reserve_membership(self,reserve=None,visitor=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a nature reserve membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``reserve`` (default ``None``): Optional reserve value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``reserve_id``, ``reserve_name``, ``visitor_id``, ``visitor_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``free_entries_per_month``, ``tour_discount_percent``, ``guest_passes``, ``camping_discount``, ``reserve``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nature Reserve Membership |
        """
        reserve=reserve or self.generate_nature_reserve(); visitor=visitor or self.generate_nature_reserve_visitor(reserve=reserve); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"nrmm_{secrets.token_hex(4)}","membership_number":f"MEM-{random.randint(100000,999999)}","reserve_id":reserve.get("reserve_id"),"reserve_name":reserve.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"free_entries_per_month":{"Individual":2,"Family":4,"Explorer":8,"Patron":12,"Student":2}.get(tier,2),"tour_discount_percent":{"Individual":10,"Family":15,"Explorer":25,"Patron":30,"Student":15}.get(tier,10),"guest_passes":{"Individual":1,"Family":4,"Explorer":8,"Patron":12,"Student":1}.get(tier,1),"camping_discount":tier in ("Explorer","Patron") or random.choice([True,False]),"reserve":reserve,"visitor":visitor,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Unlimited visits","Tour discount","Guest passes","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nature Reserve Camping Permit")
    def generate_nature_reserve_camping_permit(self,reserve=None,visitor=None,ranger=None,start_date=None,nights=None,tents=None,price_per_night=None,discount_percent=None,status=None,overrides=None):
        """Generates a camping permit with nights, tents, discount, VAT and total.

        Arguments:
        - ``reserve`` (default ``None``): Optional reserve value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``ranger`` (default ``None``): Optional ranger value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``nights`` (default ``None``): Optional nights value; the default or a generated value is used when omitted.
        - ``tents`` (default ``None``): Optional tents value; the default or a generated value is used when omitted.
        - ``price_per_night`` (default ``None``): Optional price per night value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``reserve_id``, ``reserve_name``, ``visitor_id``, ``visitor_name``, ``ranger_id``, ``ranger_name``, ``start_date``, ``end_date``, ``nights``, ``tents``, ``price_per_night``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``campfire_allowed``, ``firewood_included``, ``water_station``, ``safety_briefing``, ``reserve``, ``visitor``, ``ranger``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nature Reserve Camping Permit |
        """
        reserve=reserve or self.generate_nature_reserve(); visitor=visitor or self.generate_nature_reserve_visitor(reserve=reserve); ranger=ranger or self.generate_nature_reserve_ranger(reserve=reserve); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); nt=int(nights) if nights is not None else random.choice([1,2,3,5]); tc=int(tents) if tents is not None else random.randint(1,5); rate=float(price_per_night) if price_per_night is not None else round(random.uniform(80,350),2); sub=round(nt*tc*rate,2); dp=float(discount_percent) if discount_percent is not None else (10 if nt>=3 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"permit_id":f"nrcp_{secrets.token_hex(4)}","permit_number":f"CAMP-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","reserve_id":reserve.get("reserve_id"),"reserve_name":reserve.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"ranger_id":ranger.get("ranger_id"),"ranger_name":ranger.get("name"),"start_date":day.isoformat(),"end_date":(day+timedelta(days=nt)).isoformat(),"nights":nt,"tents":tc,"price_per_night":rate,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"campfire_allowed":random.choice([True,False]),"firewood_included":random.choice([True,True,False]),"water_station":True,"safety_briefing":True,"reserve":reserve,"visitor":visitor,"ranger":ranger,"currency":"SAR","status":status or random.choice(["requested","approved","approved","checked_in","completed","cancelled"]),"notes":random.choice(["","Campfire approved","Firewood included","Site assigned","Safety briefing completed"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nature Reserve Guided Hike")
    def generate_nature_reserve_guided_hike(self,reserve=None,visitor=None,ranger=None,trail=None,start_date=None,duration_hours=None,participants=None,difficulty=None,discount_percent=None,status=None,overrides=None):
        """Generates a guided hike with trail, duration, participants, discount, VAT and total.

        Arguments:
        - ``reserve`` (default ``None``): Optional reserve value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``ranger`` (default ``None``): Optional ranger value; the default or a generated value is used when omitted.
        - ``trail`` (default ``None``): Optional trail value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``difficulty`` (default ``None``): Optional difficulty value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``hike_id``, ``hike_code``, ``reserve_id``, ``reserve_name``, ``visitor_id``, ``visitor_name``, ``ranger_id``, ``ranger_name``, ``trail``, ``date``, ``start_time``, ``duration_hours``, ``participants``, ``difficulty``, ``distance_km``, ``altitude_gain_m``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``guide_included``, ``water_included``, ``first_aid_kit``, ``permit_required``, ``reserve``, ``visitor``, ``ranger``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nature Reserve Guided Hike |
        """
        reserve=reserve or self.generate_nature_reserve(); visitor=visitor or self.generate_nature_reserve_visitor(reserve=reserve); ranger=ranger or self.generate_nature_reserve_ranger(reserve=reserve); trail=trail or random.choice(["Oasis Trail","Falcon Ridge Trail","Valley Loop","Sunset Trail","Mountain Trail","Coastal Walk","Canyon Trail"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); hrs=float(duration_hours) if duration_hours is not None else random.choice([1.5,2.0,3.0,4.0]); count=int(participants) if participants is not None else random.randint(1,12); diff=difficulty or random.choice(["Easy","Moderate","Challenging","Expert"]); base_rate={"Easy":90.0,"Moderate":130.0,"Challenging":180.0,"Expert":240.0}.get(diff,120.0); unit=round(base_rate*hrs*0.6,2); sub=round(count*unit,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"hike_id":f"nrh_{secrets.token_hex(4)}","hike_code":f"HIKE-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","reserve_id":reserve.get("reserve_id"),"reserve_name":reserve.get("name"),"visitor_id":visitor.get("visitor_id"),"visitor_name":visitor.get("name"),"ranger_id":ranger.get("ranger_id"),"ranger_name":ranger.get("name"),"trail":trail,"date":day.isoformat(),"start_time":random.choice(["06:00","07:00","08:00","15:00","16:00"]),"duration_hours":hrs,"participants":count,"difficulty":difficulty or diff,"distance_km":round(random.uniform(2,18),1),"altitude_gain_m":random.randint(20,900),"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"guide_included":True,"water_included":random.choice([True,True,False]),"first_aid_kit":True,"permit_required":diff in ("Challenging","Expert"),"reserve":reserve,"visitor":visitor,"ranger":ranger,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","in_progress","completed","cancelled"]),"notes":random.choice(["","Guided hike","Water included","Sunrise hike","Permit required"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nature Reserve School Program")
    def generate_nature_reserve_school_program(self,reserve=None,visitor=None,ranger=None,school_name=None,program=None,visit_date=None,students=None,price_per_student=None,discount_percent=None,status=None,overrides=None):
        """Generates a school program visit with students, teachers, discount, VAT and total.

        Arguments:
        - ``reserve`` (default ``None``): Optional reserve value; the default or a generated value is used when omitted.
        - ``visitor`` (default ``None``): Optional visitor value; the default or a generated value is used when omitted.
        - ``ranger`` (default ``None``): Optional ranger value; the default or a generated value is used when omitted.
        - ``school_name`` (default ``None``): Optional school name override; a realistic value is chosen when omitted.
        - ``program`` (default ``None``): Optional program value; the default or a generated value is used when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``students`` (default ``None``): Optional students value; the default or a generated value is used when omitted.
        - ``price_per_student`` (default ``None``): Optional price per student value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``school_program_id``, ``program_code``, ``reserve_id``, ``reserve_name``, ``school_name``, ``ranger_id``, ``ranger_name``, ``date``, ``start_time``, ``program``, ``students``, ``teachers``, ``free_teacher_tickets``, ``price_per_student``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``worksheets_included``, ``lunch_space_reserved``, ``safety_briefing``, ``reserve``, ``ranger``, ``visitor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nature Reserve School Program |
        """
        reserve=reserve or self.generate_nature_reserve(); visitor=visitor or self.generate_nature_reserve_visitor(reserve=reserve); ranger=ranger or self.generate_nature_reserve_ranger(reserve=reserve); school=school_name or random.choice(["Al Noor School","Saudi International School","Crescent Academy","Falcon School","Oasis School","Green Valley School"]); program=program or random.choice(["Guided Hike","Bird Watching","Wildlife Safari","Nature Photography","Conservation Talk","Camping Basics"]); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); count=int(students) if students is not None else random.randint(15,100); teachers=max(1,count//10); pp=float(price_per_student) if price_per_student is not None else round(random.uniform(25,90),2); sub=round(count*pp,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=30 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"school_program_id":f"nrsp_{secrets.token_hex(4)}","program_code":f"EDU-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","reserve_id":reserve.get("reserve_id"),"reserve_name":reserve.get("name"),"school_name":school,"ranger_id":ranger.get("ranger_id"),"ranger_name":ranger.get("name"),"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","09:30","10:00","11:00"]),"program":program,"students":count,"teachers":teachers,"free_teacher_tickets":teachers,"price_per_student":pp,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"worksheets_included":random.choice([True,True,False]),"lunch_space_reserved":random.choice([True,True,False]),"safety_briefing":True,"reserve":reserve,"ranger":ranger,"visitor":visitor,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","completed","completed","cancelled"]),"notes":random.choice(["","School group","Worksheets included","Lunch space reserved","Ranger assigned"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nature Reserve Wildlife Sighting")
    def generate_nature_reserve_wildlife_sighting(self,reserve=None,ranger=None,species=None,sighting_date=None,location=None,status=None,overrides=None):
        """Generates a wildlife sighting with species, count, habitat, location, conservation status and status.

        Arguments:
        - ``reserve`` (default ``None``): Optional reserve value; the default or a generated value is used when omitted.
        - ``ranger`` (default ``None``): Optional ranger value; the default or a generated value is used when omitted.
        - ``species`` (default ``None``): Optional fish species override.
        - ``sighting_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``sighting_id``, ``sighting_code``, ``reserve_id``, ``reserve_name``, ``ranger_id``, ``ranger_name``, ``species``, ``date``, ``time``, ``location``, ``habitat``, ``count``, ``adults``, ``juveniles``, ``conservation_status``, ``health_status``, ``photo_taken``, ``gps_lat``, ``gps_lng``, ``notes_text``, ``reserve``, ``ranger``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nature Reserve Wildlife Sighting |
        """
        reserve=reserve or self.generate_nature_reserve(); ranger=ranger or self.generate_nature_reserve_ranger(reserve=reserve); species=species or random.choice(["Arabian Oryx","Sand Gazelle","Desert Fox","Falcon","Hoopoe","Dhub Lizard","Camel","Wild Cat","Flamingo","Sea Turtle"]); day=date.fromisoformat(str(sighting_date)) if sighting_date else self._date_from_days(0); loc=location or random.choice(["Waterhole","Oasis Trail","North Ridge","Valley Floor","Mountain Trail","Coastal Area"]); count=random.randint(1,40)
        record={"sighting_id":f"nrws_{secrets.token_hex(4)}","sighting_code":f"SIGHT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","reserve_id":reserve.get("reserve_id"),"reserve_name":reserve.get("name"),"ranger_id":ranger.get("ranger_id"),"ranger_name":ranger.get("name"),"species":species,"date":day.isoformat(),"time":random.choice(["06:15","07:30","09:00","16:00","17:45","18:30"]),"location":loc,"habitat":random.choice(reserve.get("habitats",self.HABITATS)),"count":count,"adults":max(1,count-random.randint(0,max(0,count//3))),"juveniles":0,"conservation_status":random.choice(["Least Concern","Near Threatened","Vulnerable","Endangered","Critically Endangered"]),"health_status":random.choice(["Healthy","Injured","Observed","Monitoring"]),"photo_taken":random.choice([True,True,False]),"gps_lat":round(random.uniform(16.0,31.0),6),"gps_lng":round(random.uniform(35.0,55.0),6),"notes_text":random.choice(["","First sighting","Family group","Near water source","Repeat sighting"]),"reserve":reserve,"ranger":ranger,"currency":"SAR","status":status or random.choice(["logged","logged","verified","flagged","archived"]),"notes":random.choice(["","First sighting","Family group","Near water source","Repeat sighting"])}
        record["juveniles"]=max(0,int(record["count"])-int(record["adults"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nature Reserve Invoice")
    def generate_nature_reserve_invoice(self,reserve=None,tour=None,membership=None,camping_permit=None,guided_hike=None,school_program=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled nature reserve invoice from tours, memberships, camping permits, hikes and school programs.

        Arguments:
        - ``reserve`` (default ``None``): Optional reserve value; the default or a generated value is used when omitted.
        - ``tour`` (default ``None``): Optional tour value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``camping_permit`` (default ``None``): Optional camping permit value; the default or a generated value is used when omitted.
        - ``guided_hike`` (default ``None``): Optional guided hike value; the default or a generated value is used when omitted.
        - ``school_program`` (default ``None``): Optional school program value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``reserve_id``, ``reserve_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``reserve``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nature Reserve Invoice |
        """
        reserve=reserve or self.generate_nature_reserve(); items=[]
        if tour: items.append({"description":f"Tour: {tour.get('program','')}","quantity":1,"unit_price":float(tour.get("subtotal",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if camping_permit: items.append({"description":f"Camping permit ({camping_permit.get('nights',0)} nights, {camping_permit.get('tents',0)} tents)","quantity":1,"unit_price":float(camping_permit.get("subtotal",0.0))})
        if guided_hike: items.append({"description":f"Guided hike: {guided_hike.get('trail','')}","quantity":1,"unit_price":float(guided_hike.get("subtotal",0.0))})
        if school_program: items.append({"description":f"School program: {school_program.get('school_name','')}","quantity":1,"unit_price":float(school_program.get("subtotal",0.0))})
        if not items: items.append({"description":"Nature reserve admission","quantity":1,"unit_price":100.0})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"nri_{secrets.token_hex(4)}","invoice_number":f"INV-NRV-{random.randint(100000,999999)}","reserve_id":reserve.get("reserve_id"),"reserve_name":reserve.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"reserve":reserve,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Tour included","Camping included","School program included"])}
        return self._merge_overrides(record,overrides)
