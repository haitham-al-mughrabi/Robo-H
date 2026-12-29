import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class DanceStudioDataGenerator:
    """Robot Framework library for dance-studio test data: studios, instructors, dancers, classes, enrollments, memberships, performances, ticket orders, studio rentals and invoices.

    Generators are dynamic, derive class totals, performance profits, membership discounts, rental totals and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${studio}= | Generate Dance Studio | city=Riyadh |
    | ${dance_class}= | Generate Dance Studio Class | style=Salsa |
    | ${performance}= | Generate Dance Performance |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    STYLES=["Ballet","Contemporary","Hip Hop","Salsa","Ballroom","Jazz","Tap","Belly Dance","Latin","Zumba","Breakdance","Kids Dance"]
    LEVELS=["Beginner","Intermediate","Advanced","All Levels","Kids","Teens","Adults","Professional"]
    TIERS={"Drop-in":250.0,"Monthly":700.0,"Quarterly":1900.0,"Annual":6500.0,"Unlimited":9800.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    STUDIOS=["Rhythm Studio","Al Noor Dance","Step Up Studio","Pulse Dance Academy","Desert Dance","Arabesque Studio","Move Studio","Spotlight Dance"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(DanceStudioDataGenerator.NAMES)} {random.choice(DanceStudioDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Dance Studio Dance Styles")
    def get_dance_studio_dance_styles(self):
        """Returns supported dance styles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dance Studio Dance Styles |
        """
        return list(self.STYLES)
    @keyword("Get Dance Studio Class Levels")
    def get_dance_studio_class_levels(self):
        """Returns supported dance class levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Dance Studio Class Levels |
        """
        return list(self.LEVELS)
    @keyword("Generate Dance Studio")
    def generate_dance_studio(self,name=None,city=None,status=None,overrides=None):
        """Generates a dance studio with rooms, instructors, dancers, styles, memberships and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``studio_id``, ``studio_code``, ``name``, ``owner_name``, ``artistic_director``, ``studio_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``rooms_count``, ``floor_area_sqm``, ``mirrors``, ``sprung_floor``, ``ballet_barres``, ``sound_system``, ``stage``, ``changing_rooms``, ``cafe``, ``dance_styles``, ``levels``, ``instructors_count``, ``dancers_count``, ``members_count``, ``classes_per_week``, ``membership_tiers``, ``drop_in_price``, ``class_price``, ``studio_hourly_rate``, ``performances_per_year``, ``kids_program``, ``wedding_choreography``, ``private_lessons``, ``online_classes``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dance Studio |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.STUDIOS)} {city}"
        record={"studio_id":f"dnc_{secrets.token_hex(4)}","studio_code":f"DNC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"artistic_director":self._person(),"studio_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"hello_{secrets.token_hex(3)}@dancestudio.example.sa","website":f"https://www.dance_{secrets.token_hex(2)}.example.sa","rooms_count":random.randint(1,12),"floor_area_sqm":random.randint(80,2000),"mirrors":True,"sprung_floor":random.choice([True,True,False]),"ballet_barres":random.choice([True,True,False]),"sound_system":True,"stage":random.choice([True,True,False]),"changing_rooms":True,"cafe":random.choice([True,False]),"dance_styles":random.sample(self.STYLES,k=random.randint(5,9)),"levels":random.sample(self.LEVELS,k=random.randint(4,7)),"instructors_count":random.randint(1,20),"dancers_count":random.randint(50,900),"members_count":random.randint(50,1200),"classes_per_week":random.randint(10,120),"membership_tiers":list(self.TIERS.keys()),"drop_in_price":round(random.uniform(60,180),2),"class_price":round(random.uniform(80,250),2),"studio_hourly_rate":round(random.uniform(150,550),2),"performances_per_year":random.randint(1,12),"kids_program":random.choice([True,True,False]),"wedding_choreography":random.choice([True,True,False]),"private_lessons":random.choice([True,True,False]),"online_classes":random.choice([True,True,False]),"opening_hours":random.choice(["09:00-22:00","10:00-23:00","08:00-21:00","Sun-Thu 10:00-20:00"]),"staff_count":random.randint(4,60),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1300),"currency":"SAR","status":status or random.choice(["open","open","busy","rehearsal","maintenance","closed"]),"notes":random.choice(["","Stage on site","Kids program","Wedding choreography","Performance troupe"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Studio Dance Instructor")
    def generate_studio_dance_instructor(self,studio=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a dance instructor with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``instructor_id``, ``instructor_code``, ``studio_id``, ``studio_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``classes_per_week``, ``students_per_class``, ``languages``, ``hourly_rate``, ``performance_choreography``, ``rating``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Studio Dance Instructor |
        """
        studio=studio or self.generate_dance_studio(); name=name or self._person()
        record={"instructor_id":f"dni_{secrets.token_hex(4)}","instructor_code":f"INS-{random.randint(10000,99999)}","studio_id":studio.get("studio_id"),"studio_name":studio.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@instructor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(studio.get("dance_styles",self.STYLES)),"certifications":random.sample(["Dance Teaching Diploma","First Aid","Ballet RAD","Salsa Instructor","Zumba License","Kids Dance Certification","Stage Choreography"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"classes_per_week":random.randint(2,20),"students_per_class":random.randint(5,30),"languages":random.sample(["Arabic","English","Spanish","French","Russian"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(100,450),2),"performance_choreography":random.choice([True,True,False]),"rating":round(random.uniform(4.1,5.0),1),"studio":studio,"currency":"SAR","status":status or random.choice(["active","teaching","on_leave","training","inactive"]),"notes":random.choice(["","Salsa specialist","Kids classes","Performance choreographer","Bilingual"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dancer")
    def generate_dancer(self,studio=None,name=None,style=None,level=None,status=None,overrides=None):
        """Generates a dancer with style, level, membership, experience and contact details.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``dancer_id``, ``dancer_code``, ``studio_id``, ``studio_name``, ``name``, ``email``, ``phone``, ``style``, ``level``, ``age``, ``age_group``, ``membership_tier``, ``classes_attended``, ``performances_count``, ``shoe_size``, ``preferred_role``, ``joined_date``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dancer |
        """
        studio=studio or self.generate_dance_studio(); name=name or self._person(); style=style or random.choice(studio.get("dance_styles",self.STYLES)); level=level or random.choice(studio.get("levels",self.LEVELS))
        record={"dancer_id":f"dnd_{secrets.token_hex(4)}","dancer_code":f"DNC-P-{random.randint(10000,99999)}","studio_id":studio.get("studio_id"),"studio_name":studio.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@dancer.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","style":style,"level":level,"age":random.randint(5,70),"age_group":random.choice(["Kids","Teens","Adults","Seniors"]),"membership_tier":random.choice(list(self.TIERS.keys())),"classes_attended":random.randint(0,300),"performances_count":random.randint(0,40),"shoe_size":random.randint(32,46),"preferred_role":random.choice(["Lead","Group","Solo","Chorus","Partner"]),"joined_date":(self._now().date()-timedelta(days=random.randint(20,1800))).isoformat(),"studio":studio,"currency":"SAR","status":status or random.choice(["active","active","enrolled","performing","paused","inactive"]),"notes":random.choice(["","Performance troupe","Kids program","Wedding choreography","Advanced level"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dance Studio Class")
    def generate_dance_studio_class(self,studio=None,instructor=None,name=None,style=None,level=None,start_date=None,duration_minutes=None,capacity=None,enrolled=None,status=None,overrides=None):
        """Generates a dance class with schedule, capacity, enrolled count, fees, VAT and total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``name`` (default ``None``): Optional display name override.
        - ``style`` (default ``None``): Optional style override for the artist or design.
        - ``level`` (default ``None``): Optional level value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``enrolled`` (default ``None``): Optional enrolled value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``class_id``, ``class_code``, ``studio_id``, ``studio_name``, ``instructor_id``, ``instructor_name``, ``name``, ``style``, ``level``, ``date``, ``start_time``, ``duration_minutes``, ``capacity``, ``enrolled``, ``seats_remaining``, ``price_per_person``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``studio``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dance Studio Class |
        """
        studio=studio or self.generate_dance_studio(); instructor=instructor or self.generate_studio_dance_instructor(studio=studio); style=style or random.choice(studio.get("dance_styles",self.STYLES)); level=level or random.choice(studio.get("levels",self.LEVELS)); name=name or f"{style} {level} Class"; day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); dur=int(duration_minutes) if duration_minutes is not None else random.choice([45,60,75,90]); cap=int(capacity) if capacity is not None else random.choice([8,10,12,16,20,24]); count=int(enrolled) if enrolled is not None else random.randint(0,cap); price=round(float(studio.get("class_price",150.0))*dur/60.0,2); sub=round(price*count,2); dp=10 if count>=cap and cap>0 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"class_id":f"dncl_{secrets.token_hex(4)}","class_code":f"CLASS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","studio_id":studio.get("studio_id"),"studio_name":studio.get("name"),"instructor_id":instructor.get("instructor_id"),"instructor_name":instructor.get("name"),"name":name,"style":style,"level":level,"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:00","15:00","17:00","18:00","19:00"]),"duration_minutes":dur,"capacity":cap,"enrolled":count,"seats_remaining":0,"price_per_person":price,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"studio":studio,"instructor":instructor,"currency":"SAR","status":status or random.choice(["planned","open","open","full","in_progress","completed","completed","cancelled"]),"notes":random.choice(["","Beginner friendly","Bring dance shoes","Live music class","Recital preparation"])}
        record["seats_remaining"]=max(0,cap-count)
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dance Class Enrollment")
    def generate_dance_class_enrollment(self,studio=None,dance_class=None,dancer=None,enrollment_date=None,status=None,overrides=None):
        """Generates a class enrollment with fee, payment state, attendance and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``dance_class`` (default ``None``): Optional dance class value; the default or a generated value is used when omitted.
        - ``dancer`` (default ``None``): Optional dancer value; the default or a generated value is used when omitted.
        - ``enrollment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``enrollment_id``, ``enrollment_code``, ``studio_id``, ``class_id``, ``class_name``, ``dancer_id``, ``dancer_name``, ``date``, ``fee``, ``paid``, ``payment_method``, ``attendance_status``, ``costume_required``, ``studio``, ``dance_class``, ``dancer``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dance Class Enrollment |
        """
        studio=studio or self.generate_dance_studio(); dance_class=dance_class or self.generate_dance_studio_class(studio=studio); dancer=dancer or self.generate_dancer(studio=studio); day=date.fromisoformat(str(enrollment_date)) if enrollment_date else self._date_from_days(0)
        record={"enrollment_id":f"dne_{secrets.token_hex(4)}","enrollment_code":f"ENR-{random.randint(100000,999999)}","studio_id":studio.get("studio_id"),"class_id":dance_class.get("class_id"),"class_name":dance_class.get("name"),"dancer_id":dancer.get("dancer_id"),"dancer_name":dancer.get("name"),"date":day.isoformat(),"fee":float(dance_class.get("price_per_person",150.0)),"paid":random.choice([True,True,False]),"payment_method":random.choice(["Card","Apple Pay","Cash","Bank Transfer"]),"attendance_status":random.choice(["Not started","Attended","Attended","Missed","Rescheduled"]),"costume_required":random.choice([True,False]),"studio":studio,"dance_class":dance_class,"dancer":dancer,"currency":"SAR","status":status or random.choice(["registered","confirmed","attended","cancelled","no_show"]),"notes":random.choice(["","Paid enrollment","Trial class","Costume ordered","Performance participant"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dance Membership")
    def generate_dance_membership(self,studio=None,member_name=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a dance membership with tier, fees, benefits, discount, VAT and total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``member_name`` (default ``None``): Optional member name override; a realistic value is chosen when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``studio_id``, ``studio_name``, ``member_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``monthly_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_amount``, ``total``, ``classes_included_monthly``, ``priority_booking``, ``guest_passes``, ``performance_discount_percent``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dance Membership |
        """
        studio=studio or self.generate_dance_studio(); member_name=member_name or self._person(); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); monthly=round(self.TIERS[tier]/12.0,2); sub=round(monthly*dur,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"dnmm_{secrets.token_hex(4)}","membership_number":f"DNM-{random.randint(100000,999999)}","studio_id":studio.get("studio_id"),"studio_name":studio.get("name"),"member_name":member_name,"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"monthly_fee":monthly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_amount":vat,"total":round(sub-disc+vat,2),"classes_included_monthly":{"Drop-in":4,"Monthly":8,"Quarterly":12,"Annual":16,"Unlimited":99}.get(tier,8),"priority_booking":tier in ("Annual","Unlimited"),"guest_passes":{"Drop-in":0,"Monthly":1,"Quarterly":2,"Annual":4,"Unlimited":6}.get(tier,1),"performance_discount_percent":{"Drop-in":0,"Monthly":10,"Quarterly":15,"Annual":25,"Unlimited":30}.get(tier,5),"studio":studio,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Unlimited classes","Performance discount","Renewal reminder set","Kids program"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dance Performance")
    def generate_dance_performance(self,studio=None,name=None,performance_date=None,venue=None,tickets_sold=None,ticket_price=None,status=None,overrides=None):
        """Generates a performance with venue, ticket sales, ticket revenue, production cost, profit and status.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``performance_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``venue`` (default ``None``): Optional venue value; the default or a generated value is used when omitted.
        - ``tickets_sold`` (default ``None``): Optional tickets sold value; the default or a generated value is used when omitted.
        - ``ticket_price`` (default ``None``): Optional ticket price override; calculated when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``performance_id``, ``performance_code``, ``studio_id``, ``studio_name``, ``name``, ``date``, ``start_time``, ``venue``, ``tickets_sold``, ``ticket_price``, ``ticket_revenue``, ``production_cost``, ``profit``, ``performers_count``, ``acts_count``, ``duration_minutes``, ``rehearsals_count``, ``costume_budget``, ``sponsor_name``, ``streamed``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dance Performance |
        """
        studio=studio or self.generate_dance_studio(); day=date.fromisoformat(str(performance_date)) if performance_date else self._date_from_days(None); sold=int(tickets_sold) if tickets_sold is not None else random.randint(50,1500); price=float(ticket_price) if ticket_price is not None else round(random.uniform(50,350),2); revenue=round(sold*price,2); cost=round(random.uniform(5000,120000),2)
        record={"performance_id":f"dnpf_{secrets.token_hex(4)}","performance_code":f"PERF-{day.strftime('%Y%m%d')}-{random.randint(10,99)}","studio_id":studio.get("studio_id"),"studio_name":studio.get("name"),"name":name or f"{random.choice(['Winter','Spring','Ramadan','Annual','Graduation','Arabic'])} Dance Showcase","date":day.isoformat(),"start_time":random.choice(["17:00","18:00","19:00","20:00"]),"venue":venue or random.choice(["Studio Stage","City Theater","School Auditorium","Cultural Center","Hotel Ballroom"]),"tickets_sold":sold,"ticket_price":price,"ticket_revenue":revenue,"production_cost":cost,"profit":round(revenue-cost,2),"performers_count":random.randint(8,80),"acts_count":random.randint(4,25),"duration_minutes":random.randint(45,150),"rehearsals_count":random.randint(4,30),"costume_budget":round(random.uniform(1000,25000),2),"sponsor_name":random.choice([None,"Al Noor Bank","City Mall","Gulf Arts"]),"streamed":random.choice([True,False]),"studio":studio,"currency":"SAR","status":status or random.choice(["planned","rehearsing","tickets_open","sold_out","completed","completed","cancelled"]),"notes":random.choice(["","Live orchestra","Sold out","Costume theme: gold","Troupe performance"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dance Ticket Order")
    def generate_dance_ticket_order(self,studio=None,performance=None,customer_name=None,tickets=None,visit_date=None,status=None,overrides=None):
        """Generates a ticket order with ticket count, discount, VAT and total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``performance`` (default ``None``): Optional performance value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``tickets`` (default ``None``): Optional tickets value; the default or a generated value is used when omitted.
        - ``visit_date`` (default ``None``): Optional visit date override (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ticket_order_id``, ``order_number``, ``studio_id``, ``performance_id``, ``performance_name``, ``customer_name``, ``customer_email``, ``visit_date``, ``tickets``, ``ticket_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``seating_section``, ``payment_method``, ``paid``, ``qr_sent``, ``studio``, ``performance``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dance Ticket Order |
        """
        studio=studio or self.generate_dance_studio(); performance=performance or self.generate_dance_performance(studio=studio); customer_name=customer_name or self._person(); day=date.fromisoformat(str(visit_date)) if visit_date else self._date_from_days(0); qty=int(tickets) if tickets is not None else random.randint(1,8); unit=float(performance.get("ticket_price",100.0)); sub=round(unit*qty,2); dp=10 if qty>=5 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"ticket_order_id":f"dnt_{secrets.token_hex(4)}","order_number":f"TKT-{day.strftime('%Y%m%d')}-{random.randint(1000,9999)}","studio_id":studio.get("studio_id"),"performance_id":performance.get("performance_id"),"performance_name":performance.get("name"),"customer_name":customer_name,"customer_email":f"{customer_name.lower().replace(' ','.')}_{random.randint(10,99)}@visitor.example.sa","visit_date":day.isoformat(),"tickets":qty,"ticket_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"seating_section":random.choice(["Front","Middle","Balcony","VIP","General"]),"payment_method":random.choice(["Card","Apple Pay","Online","Cash"]),"paid":random.choice([True,True,False]),"qr_sent":random.choice([True,True,False]),"studio":studio,"performance":performance,"currency":"SAR","status":status or random.choice(["booked","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","VIP seats","Family booking","Opening night","Group discount applied"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dance Studio Rental")
    def generate_dance_studio_rental(self,studio=None,customer_name=None,rental_date=None,hours=None,status=None,overrides=None):
        """Generates a studio rental with schedule, duration, hourly rate, discount, VAT and total.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``customer_name`` (default ``None``): Optional customer name override.
        - ``rental_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``studio_id``, ``customer_name``, ``customer_email``, ``date``, ``start_time``, ``duration_hours``, ``room``, ``purpose``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``deposit``, ``sound_system_included``, ``mirrors_included``, ``studio``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dance Studio Rental |
        """
        studio=studio or self.generate_dance_studio(); customer_name=customer_name or self._person(); day=date.fromisoformat(str(rental_date)) if rental_date else self._date_from_days(0); hrs=float(hours) if hours is not None else random.choice([1,2,3,4,6,8]); hourly=float(studio.get("studio_hourly_rate",300.0)); sub=round(hourly*hrs,2); dp=10 if hrs>=6 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"rental_id":f"dnr_{secrets.token_hex(4)}","rental_code":f"RENT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","studio_id":studio.get("studio_id"),"customer_name":customer_name,"customer_email":f"{customer_name.lower().replace(' ','.')}_{random.randint(10,99)}@customer.example.sa","date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:00","13:00","15:00","17:00"]),"duration_hours":hrs,"room":random.choice(["Studio 1","Studio 2","Main Hall","Stage Room","Rehearsal Room"]),"purpose":random.choice(["Private Practice","Rehearsal","Wedding Choreography","Video Shoot","Audition","Group Class"]),"hourly_rate":hourly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"deposit":round(sub*0.25,2),"sound_system_included":random.choice([True,True,False]),"mirrors_included":True,"studio":studio,"currency":"SAR","status":status or random.choice(["booked","confirmed","in_use","completed","completed","cancelled"]),"notes":random.choice(["","Bring own music","Stage lights requested","Rehearsal for recital","Early morning booking"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dance Studio Invoice")
    def generate_dance_studio_invoice(self,studio=None,enrollment=None,membership=None,ticket_order=None,studio_rental=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled dance studio invoice from enrollments, memberships, tickets and rentals.

        Arguments:
        - ``studio`` (default ``None``): Optional studio value; the default or a generated value is used when omitted.
        - ``enrollment`` (default ``None``): Optional enrollment value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``ticket_order`` (default ``None``): Optional ticket order value; the default or a generated value is used when omitted.
        - ``studio_rental`` (default ``None``): Optional studio rental value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``studio_id``, ``studio_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``studio``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dance Studio Invoice |
        """
        studio=studio or self.generate_dance_studio(); items=[]
        if enrollment: items.append({"description":f"Class enrollment: {enrollment.get('class_name','')}","quantity":1,"unit_price":float(enrollment.get("fee",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if ticket_order: items.append({"description":f"Show tickets: {ticket_order.get('performance_name','')} x {ticket_order.get('tickets',0)}","quantity":1,"unit_price":float(ticket_order.get("subtotal",0.0))})
        if studio_rental: items.append({"description":f"Studio rental ({studio_rental.get('duration_hours',0)} hours)","quantity":1,"unit_price":float(studio_rental.get("subtotal",0.0))})
        if not items: items.append({"description":"Dance class","quantity":1,"unit_price":float(studio.get("class_price",150.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"dni2_{secrets.token_hex(4)}","invoice_number":f"INV-DNC-{random.randint(100000,999999)}","studio_id":studio.get("studio_id"),"studio_name":studio.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Cash"]),"studio":studio,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Member discount applied","Enrollment included","Ticket order included"])}
        return self._merge_overrides(record,overrides)
