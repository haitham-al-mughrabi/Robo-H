import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class SkiMountainDataGenerator:
    """Robot Framework library for ski-resort test data: resorts, instructors, guests, ski passes, lessons, equipment rentals, lodge bookings, trails, rescue reports and invoices.

    Generators are dynamic, derive pass, lesson, rental and lodge totals from days and guests, rescue costs from severity and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${resort}= | Generate Ski Resort | city=AlUla |
    | ${pass}= | Generate Ski Pass | pass_type=Weekend | days=2 |
    | ${booking}= | Generate Ski Lodge Booking | nights=3 | guests=4 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    ACTIVITIES=["Skiing","Snowboarding","Cross-Country","Snowshoeing","Sledding","Tubing","Snowmobile","Ski Touring","Ice Skating","Night Skiing"]
    PASS_TYPES=["Day Pass","Half Day","Weekend","Weekly","Season","Beginner","Family","Night"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim","Abha"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    RESORTS=["Snow Peak Resort","Al Noor Ski Resort","Crescent Slopes","Falcon Snow Park","Desert Snow","Mountain View Resort","Cedar Peaks","White Valley"]
    PASS_PRICES={"Day Pass":220.0,"Half Day":140.0,"Weekend":380.0,"Weekly":950.0,"Season":2800.0,"Beginner":180.0,"Family":650.0,"Night":160.0}
    RENTAL_PRICES={"Full Set":180.0,"Skis":90.0,"Snowboard":110.0,"Boots":65.0,"Helmet":35.0,"Poles":30.0,"Goggles":40.0}
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(SkiMountainDataGenerator.NAMES)} {random.choice(SkiMountainDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Ski Resort Activities")
    def get_ski_resort_activities(self):
        """Returns supported ski resort activities.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ski Resort Activities |
        """
        return list(self.ACTIVITIES)
    @keyword("Get Ski Pass Types")
    def get_ski_pass_types(self):
        """Returns supported ski pass types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ski Pass Types |
        """
        return list(self.PASS_TYPES)
    @keyword("Generate Ski Mountain Resort")
    def generate_ski_mountain_resort(self,name=None,city=None,status=None,overrides=None):
        """Generates a ski resort with trails, lifts, lodge, school, rental shop, activities and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``resort_id``, ``resort_code``, ``name``, ``owner_name``, ``resort_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``trails_count``, ``lifts_count``, ``lodge_rooms``, ``instructors_count``, ``rental_shop``, ``ski_school``, ``snowmaking``, ``night_skiing``, ``snowboard_park``, ``tubing_area``, ``restaurant``, ``heating``, ``equipment_brands``, ``activities``, ``pass_types``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Mountain Resort |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.RESORTS)} {city}"
        record={"resort_id":f"skr_{secrets.token_hex(4)}","resort_code":f"SKI-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"resort_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['Mountain Road','North Road','Resort Road','Valley Road'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@skiresort.example.sa","website":f"https://www.skiresort_{secrets.token_hex(2)}.example.sa","trails_count":random.randint(3,40),"lifts_count":random.randint(1,12),"lodge_rooms":random.randint(10,250),"instructors_count":random.randint(5,80),"rental_shop":random.choice([True,True,True]),"ski_school":random.choice([True,True,False]),"snowmaking":random.choice([True,True,False]),"night_skiing":random.choice([True,True,False]),"snowboard_park":random.choice([True,True,False]),"tubing_area":random.choice([True,True,False]),"restaurant":random.choice([True,True,False]),"heating":True,"equipment_brands":random.sample(["Rossignol","Atomic","Salomon","Burton","Head","Fischer","Nordica"],k=random.randint(2,5)),"activities":random.sample(self.ACTIVITIES,k=random.randint(5,9)),"pass_types":list(self.PASS_PRICES.keys()),"opening_hours":random.choice(["08:00-22:00","08:00-23:00","09:00-21:00","Seasonal 07:00-23:00"]),"staff_count":random.randint(10,180),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1800),"currency":"SAR","status":status or random.choice(["open","open","open","busy","maintenance","closed"]),"notes":random.choice(["","Ski school","Night skiing","Snowboard park","Family friendly"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ski Instructor")
    def generate_ski_instructor(self,resort=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a ski instructor with specialty, certifications, languages, experience and hourly rate.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``instructor_id``, ``instructor_code``, ``resort_id``, ``resort_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``hourly_rate``, ``students_taught``, ``rating``, ``resort``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Instructor |
        """
        resort=resort or self.generate_ski_mountain_resort(); name=name or self._person()
        record={"instructor_id":f"skins_{secrets.token_hex(4)}","instructor_code":f"INS-{random.randint(10000,99999)}","resort_id":resort.get("resort_id"),"resort_name":resort.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@instructor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Beginner Skiing","Intermediate Skiing","Advanced Skiing","Snowboarding","Kids Lessons","Race Training","Cross-Country","Ski Touring","Adaptive Skiing","Freestyle"]),"certifications":random.sample(["Ski Instructor Level 1","Ski Instructor Level 2","Ski Instructor Level 3","First Aid","Avalanche Safety","Snowboard Certification"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","French","German","Russian"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(180,650),2),"students_taught":random.randint(20,2500),"rating":round(random.uniform(4.1,5.0),1),"resort":resort,"currency":"SAR","status":status or random.choice(["active","teaching","on_slope","on_leave","training","inactive"]),"notes":random.choice(["","Kids specialist","Bilingual","Avalanche certified","Freestyle coach"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ski Guest")
    def generate_ski_guest(self,resort=None,name=None,skill_level=None,status=None,overrides=None):
        """Generates a ski guest with skill level, contact, preferences, history and status.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``skill_level`` (default ``None``): Optional skill level value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``guest_id``, ``guest_code``, ``resort_id``, ``resort_name``, ``name``, ``email``, ``phone``, ``skill_level``, ``age``, ``height_cm``, ``weight_kg``, ``shoe_size``, ``preferred_sport``, ``has_own_gear``, ``helmet_rental``, ``lessons_booked``, ``lodge_guest``, ``emergency_contact``, ``emergency_phone``, ``visits_count``, ``lifetime_spend``, ``loyalty_points``, ``resort``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Guest |
        """
        resort=resort or self.generate_ski_mountain_resort(); name=name or self._person()
        record={"guest_id":f"skg_{secrets.token_hex(4)}","guest_code":f"GST-{random.randint(100000,999999)}","resort_id":resort.get("resort_id"),"resort_name":resort.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@guest.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","skill_level":skill_level or random.choice(["First Timer","Beginner","Intermediate","Advanced","Expert"]),"age":random.randint(6,75),"height_cm":random.randint(110,200),"weight_kg":random.randint(25,120),"shoe_size":random.randint(34,48),"preferred_sport":random.choice(["Skiing","Snowboarding","Both"]),"has_own_gear":random.choice([True,False]),"helmet_rental":random.choice([True,True,False]),"lessons_booked":random.choice([True,False]),"lodge_guest":random.choice([True,False]),"emergency_contact":self._person(),"emergency_phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","visits_count":random.randint(1,30),"lifetime_spend":round(random.uniform(100,25000),2),"loyalty_points":random.randint(0,1200),"resort":resort,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","First visit","Family trip","Advanced skier","Lodge guest"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ski Pass")
    def generate_ski_pass(self,resort=None,guest=None,pass_type=None,start_date=None,days=None,passes=None,discount_percent=None,status=None,overrides=None):
        """Generates a ski pass with type, dates, passes, discount, VAT and total.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``pass_type`` (default ``None``): Optional pass type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``passes`` (default ``None``): Optional passes value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``pass_id``, ``pass_number``, ``resort_id``, ``resort_name``, ``guest_id``, ``guest_name``, ``pass_type``, ``start_date``, ``end_date``, ``days``, ``passes``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``lift_access``, ``equipment_included``, ``insurance_included``, ``rfid_card``, ``payment_method``, ``resort``, ``guest``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Pass |
        """
        resort=resort or self.generate_ski_mountain_resort(); guest=guest or self.generate_ski_guest(resort=resort); ptype=pass_type if pass_type in self.PASS_PRICES else random.choice(list(self.PASS_PRICES.keys())); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(days) if days is not None else random.choice([1,2,3,7]); count=int(passes) if passes is not None else random.randint(1,5); base=float(self.PASS_PRICES[ptype]); sub=round(base*dur*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=3 or dur>=3 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"pass_id":f"skp_{secrets.token_hex(4)}","pass_number":f"PASS-{random.randint(100000,999999)}","resort_id":resort.get("resort_id"),"resort_name":resort.get("name"),"guest_id":guest.get("guest_id"),"guest_name":guest.get("name"),"pass_type":ptype,"start_date":day.isoformat(),"end_date":(day+timedelta(days=max(1,dur)-1)).isoformat(),"days":dur,"passes":count,"unit_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"lift_access":random.choice(["All Lifts","Beginners Only","Night Lifts","All Lifts"]),"equipment_included":random.choice([True,False]),"insurance_included":random.choice([True,False]),"rfid_card":True,"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"resort":resort,"guest":guest,"currency":"SAR","status":status or random.choice(["active","active","active","used","expired","cancelled"]),"notes":random.choice(["","All lifts access","Family pass","Night skiing","Insurance included"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ski Mountain Lesson")
    def generate_ski_mountain_lesson(self,resort=None,instructor=None,guest=None,lesson_date=None,hours=None,participants=None,status=None,overrides=None):
        """Generates a ski lesson with instructor, duration, participants, cost, VAT and total.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``lesson_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``lesson_id``, ``lesson_code``, ``resort_id``, ``resort_name``, ``instructor_id``, ``instructor_name``, ``guest_id``, ``guest_name``, ``date``, ``start_time``, ``duration_hours``, ``participants``, ``skill_level``, ``sport``, ``private``, ``meeting_point``, ``instructor_hourly_rate``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``equipment_included``, ``lift_pass_required``, ``resort``, ``instructor``, ``guest``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Mountain Lesson |
        """
        resort=resort or self.generate_ski_mountain_resort(); instructor=instructor or self.generate_ski_instructor(resort=resort); guest=guest or self.generate_ski_guest(resort=resort); day=date.fromisoformat(str(lesson_date)) if lesson_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,1.5,2,3,4]); count=int(participants) if participants is not None else random.randint(1,6); cost=round(float(instructor.get("hourly_rate",300.0))*dur*(1 if count<=2 else 1.2),2); vat=round(cost*0.15,2)
        record={"lesson_id":f"skl_{secrets.token_hex(4)}","lesson_code":f"LESSON-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","resort_id":resort.get("resort_id"),"resort_name":resort.get("name"),"instructor_id":instructor.get("instructor_id"),"instructor_name":instructor.get("name"),"guest_id":guest.get("guest_id"),"guest_name":guest.get("name"),"date":day.isoformat(),"start_time":random.choice(["08:30","09:30","10:30","11:30","13:30","14:30","16:00"]),"duration_hours":dur,"participants":count,"skill_level":guest.get("skill_level"),"sport":guest.get("preferred_sport"),"private":count==1,"meeting_point":random.choice(["Ski School Desk","Beginner Slope","Main Lift","Rental Shop"]),"instructor_hourly_rate":float(instructor.get("hourly_rate",300.0)),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"equipment_included":random.choice([True,False]),"lift_pass_required":True,"resort":resort,"instructor":instructor,"guest":guest,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","completed","completed","completed","cancelled"]),"notes":random.choice(["","Private lesson","Kids group","First timer","Improving technique"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ski Rental")
    def generate_ski_rental(self,resort=None,guest=None,rental_date=None,days=None,equipment=None,discount_percent=None,status=None,overrides=None):
        """Generates a ski equipment rental with equipment, days, discount, VAT and total.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``rental_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``equipment`` (default ``None``): Optional pool equipment dictionary used to link repair fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``resort_id``, ``resort_name``, ``guest_id``, ``guest_name``, ``date``, ``return_date``, ``days``, ``equipment``, ``daily_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``size``, ``condition_on_return``, ``deposit_held``, ``helmet_included``, ``resort``, ``guest``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Rental |
        """
        resort=resort or self.generate_ski_mountain_resort(); guest=guest or self.generate_ski_guest(resort=resort); equip=equipment if equipment in self.RENTAL_PRICES else random.choice(list(self.RENTAL_PRICES.keys())); day=date.fromisoformat(str(rental_date)) if rental_date else self._date_from_days(0); dur=int(days) if days is not None else random.choice([1,2,3,5]); rate=float(self.RENTAL_PRICES[equip]); sub=round(rate*dur,2); dp=float(discount_percent) if discount_percent is not None else (10 if dur>=3 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"rental_id":f"skrnt_{secrets.token_hex(4)}","rental_code":f"RENT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","resort_id":resort.get("resort_id"),"resort_name":resort.get("name"),"guest_id":guest.get("guest_id"),"guest_name":guest.get("name"),"date":day.isoformat(),"return_date":(day+timedelta(days=dur)).isoformat(),"days":dur,"equipment":equip,"daily_rate":rate,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"size":random.choice(["S","M","L","XL","38","40","42","44"]),"condition_on_return":random.choice(["Good","Good","Minor Scratches","Damaged"]),"deposit_held":round(100.0,2),"helmet_included":equip=="Full Set","resort":resort,"guest":guest,"currency":"SAR","status":status or random.choice(["reserved","picked_up","returned","returned","late","damaged","cancelled"]),"notes":random.choice(["","Full set rented","Bindings adjusted","Returned on time","Deposit released"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ski Lodge Booking")
    def generate_ski_lodge_booking(self,resort=None,guest=None,room_type=None,check_in=None,nights=None,guests=None,discount_percent=None,status=None,overrides=None):
        """Generates a ski lodge booking with room type, nights, guests, discount, VAT and total.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``room_type`` (default ``None``): Optional room type override; a realistic value is chosen when omitted.
        - ``check_in`` (default ``None``): Optional check in value; the default or a generated value is used when omitted.
        - ``nights`` (default ``None``): Optional nights value; the default or a generated value is used when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``resort_id``, ``resort_name``, ``guest_id``, ``guest_name``, ``room_type``, ``check_in``, ``check_out``, ``nights``, ``guests``, ``nightly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``breakfast_included``, ``ski_storage``, ``fireplace``, ``parking_included``, ``lift_tickets_addon``, ``resort``, ``guest``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Lodge Booking |
        """
        resort=resort or self.generate_ski_mountain_resort(); guest=guest or self.generate_ski_guest(resort=resort); rt=room_type or random.choice(["Standard Room","Double Room","Family Suite","Chalet","Dorm Bed","VIP Suite"]); day=date.fromisoformat(str(check_in)) if check_in else self._date_from_days(0); dur=int(nights) if nights is not None else random.choice([1,2,3,5,7]); count=int(guests) if guests is not None else random.randint(1,6); nightly={"Standard Room":420.0,"Double Room":580.0,"Family Suite":980.0,"Chalet":1800.0,"Dorm Bed":160.0,"VIP Suite":2600.0}.get(rt,550.0); sub=round(nightly*dur*(count if rt=="Dorm Bed" else 1),2); dp=float(discount_percent) if discount_percent is not None else (10 if dur>=3 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"sklb_{secrets.token_hex(4)}","booking_code":f"LODGE-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","resort_id":resort.get("resort_id"),"resort_name":resort.get("name"),"guest_id":guest.get("guest_id"),"guest_name":guest.get("name"),"room_type":rt,"check_in":day.isoformat(),"check_out":(day+timedelta(days=dur)).isoformat(),"nights":dur,"guests":count,"nightly_rate":nightly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"breakfast_included":random.choice([True,True,False]),"ski_storage":True,"fireplace":rt in ("Chalet","VIP Suite"),"parking_included":random.choice([True,True,False]),"lift_tickets_addon":random.choice([True,False]),"resort":resort,"guest":guest,"currency":"SAR","status":status or random.choice(["pending","confirmed","confirmed","checked_in","completed","cancelled"]),"notes":random.choice(["","Breakfast included","Ski storage assigned","Late check-out requested","Family booking"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ski Trail")
    def generate_ski_trail(self,resort=None,name=None,difficulty=None,length_km=None,status=None,overrides=None):
        """Generates a ski trail with difficulty, length, vertical drop, capacity and status.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``difficulty`` (default ``None``): Optional difficulty value; the default or a generated value is used when omitted.
        - ``length_km`` (default ``None``): Optional length km value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``trail_id``, ``trail_code``, ``resort_id``, ``resort_name``, ``name``, ``difficulty``, ``length_km``, ``vertical_drop_m``, ``average_slope_percent``, ``lighting``, ``snowmaking``, ``groomed``, ``terrain_park``, ``max_slope_percent``, ``elevation_top_m``, ``elevation_bottom_m``, ``lift_served``, ``open_hours``, ``resort``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Trail |
        """
        resort=resort or self.generate_ski_mountain_resort(); diff=difficulty or random.choice(["Green","Blue","Red","Black","Double Black"]); name=name or f"{random.choice(['Sunrise','Eagle','Crystal','Falcon','North','Valley','Summit','Pine'])} Trail"; length=float(length_km) if length_km is not None else round(random.uniform(0.4,6.5),1); vertical=int(length*random.uniform(80,220))
        record={"trail_id":f"skt_{secrets.token_hex(4)}","trail_code":f"TRAIL-{random.randint(10,99)}","resort_id":resort.get("resort_id"),"resort_name":resort.get("name"),"name":name,"difficulty":diff,"length_km":length,"vertical_drop_m":vertical,"average_slope_percent":round(vertical/(length*1000.0)*100.0,1) if length else 0.0,"lighting":random.choice([True,True,False]),"snowmaking":random.choice([True,True,False]),"groomed":random.choice([True,True,False]),"terrain_park":diff in ("Black","Double Black") and random.choice([True,False]),"max_slope_percent":round(random.uniform(10,45),1),"elevation_top_m":random.randint(1200,2800),"elevation_bottom_m":0,"lift_served":random.choice([True,True,True,False]),"open_hours":random.choice(["08:00-17:00","09:00-16:30","08:00-21:00","24h with lights"]),"resort":resort,"currency":"SAR","status":status or random.choice(["open","open","open","grooming","closed","danger"]),"notes":random.choice(["","Groomed daily","Beginner friendly","Expert only","Park features"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ski Rescue Report")
    def generate_ski_rescue_report(self,resort=None,guest=None,rescue_date=None,incident_type=None,severity=None,status=None,overrides=None):
        """Generates a ski rescue report with incident severity, rescue cost, VAT and total.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``rescue_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``incident_type`` (default ``None``): Optional incident type override; a realistic value is chosen when omitted.
        - ``severity`` (default ``None``): Optional severity value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rescue_id``, ``rescue_code``, ``resort_id``, ``resort_name``, ``guest_id``, ``guest_name``, ``date``, ``time``, ``trail_name``, ``incident_type``, ``severity``, ``patrol_response_minutes``, ``ambulance_required``, ``hospital_transfer``, ``injury_description``, ``rescue_cost``, ``vat_percent``, ``vat_amount``, ``total``, ``rescue_team_lead``, ``incident_report_filed``, ``resort``, ``guest``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Rescue Report |
        """
        resort=resort or self.generate_ski_mountain_resort(); guest=guest or self.generate_ski_guest(resort=resort); day=date.fromisoformat(str(rescue_date)) if rescue_date else self._date_from_days(0); itype=incident_type or random.choice(["Fall","Collision","Ski Injury","Snowboard Injury","Lost Skier","Medical Emergency","Equipment Failure"]); sev=severity or random.choice(["Low","Medium","High","Critical"]); base={"Low":250.0,"Medium":600.0,"High":1400.0,"Critical":3000.0}.get(sev,500.0); cost=round(base*random.uniform(0.9,1.3),2); vat=round(cost*0.15,2)
        record={"rescue_id":f"skres_{secrets.token_hex(4)}","rescue_code":f"RESCUE-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","resort_id":resort.get("resort_id"),"resort_name":resort.get("name"),"guest_id":guest.get("guest_id"),"guest_name":guest.get("name"),"date":day.isoformat(),"time":random.choice(["09:30","11:00","13:15","15:00","16:45","18:20"]),"trail_name":random.choice(["Sunrise Trail","Eagle Trail","Crystal Trail","Valley Trail"]),"incident_type":itype,"severity":sev,"patrol_response_minutes":random.randint(2,25),"ambulance_required":sev in ("High","Critical"),"hospital_transfer":sev=="Critical","injury_description":random.choice(["Minor bruise","Suspected fracture","Cut","Dislocation","Hypothermia","None"]),"rescue_cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"rescue_team_lead":self._person(),"incident_report_filed":random.choice([True,True,False]),"resort":resort,"guest":guest,"currency":"SAR","status":status or random.choice(["open","in_progress","resolved","resolved","closed"]),"notes":random.choice(["","Patrol responded","Ambulance called","Guest released","Follow-up required"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ski Resort Invoice")
    def generate_ski_resort_invoice(self,resort=None,ski_pass=None,ski_lesson=None,ski_rental=None,lodge_booking=None,rescue_report=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled ski resort invoice from passes, lessons, rentals, lodge bookings and rescue reports.

        Arguments:
        - ``resort`` (default ``None``): Optional resort value; the default or a generated value is used when omitted.
        - ``ski_pass`` (default ``None``): Optional ski pass value; the default or a generated value is used when omitted.
        - ``ski_lesson`` (default ``None``): Optional ski lesson value; the default or a generated value is used when omitted.
        - ``ski_rental`` (default ``None``): Optional ski rental value; the default or a generated value is used when omitted.
        - ``lodge_booking`` (default ``None``): Optional lodge booking value; the default or a generated value is used when omitted.
        - ``rescue_report`` (default ``None``): Optional rescue report value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``resort_id``, ``resort_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``resort``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ski Resort Invoice |
        """
        resort=resort or self.generate_ski_mountain_resort(); items=[]
        if ski_pass: items.append({"description":f"Ski pass: {ski_pass.get('pass_type','')} ({ski_pass.get('days',1)} day(s))","quantity":1,"unit_price":float(ski_pass.get("subtotal",0.0))})
        if ski_lesson: items.append({"description":f"Ski lesson: {ski_lesson.get('skill_level','')}","quantity":1,"unit_price":float(ski_lesson.get("cost",0.0))})
        if ski_rental: items.append({"description":f"Rental: {ski_rental.get('equipment','')} ({ski_rental.get('days',1)} day(s))","quantity":1,"unit_price":float(ski_rental.get("subtotal",0.0))})
        if lodge_booking: items.append({"description":f"Lodge: {lodge_booking.get('room_type','')} ({lodge_booking.get('nights',1)} night(s))","quantity":1,"unit_price":float(lodge_booking.get("subtotal",0.0))})
        if rescue_report: items.append({"description":f"Rescue service: {rescue_report.get('incident_type','')}","quantity":1,"unit_price":float(rescue_report.get("rescue_cost",0.0))})
        if not items: items.append({"description":"Ski resort day pass","quantity":1,"unit_price":float(self.PASS_PRICES["Day Pass"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"ski_{secrets.token_hex(4)}","invoice_number":f"INV-SKI-{random.randint(100000,999999)}","resort_id":resort.get("resort_id"),"resort_name":resort.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"resort":resort,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Pass included","Lodge included","Lesson included"])}
        return self._merge_overrides(record,overrides)
