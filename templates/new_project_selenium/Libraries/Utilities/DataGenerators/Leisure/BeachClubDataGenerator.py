import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class BeachClubDataGenerator:
    """Robot Framework library for beach-club test data: clubs, lifeguards, guests, passes, cabana bookings, activity bookings, memberships, equipment rentals, food orders and invoices.

    Generators are dynamic, derive pass, cabana, activity, rental and food totals from days, hours and participants, membership discounts and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${club}= | Generate Beach Club | city=Jeddah |
    | ${cabana}= | Generate Cabana Booking | hours=4 | guests=5 |
    | ${pass}= | Generate Beach Pass | pass_type=Family |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    ACTIVITIES=["Beach Lounge","Swimming","Snorkeling","Kayaking","Paddleboarding","Beach Volleyball","Jet Ski","Cabanas","Beach Yoga","Kids Club","Sunset Cruise","Beach BBQ"]
    PASS_TYPES=["Day Pass","Half Day","Weekend","Season","Family","VIP","Group"]
    PASS_PRICES={"Day Pass":120.0,"Half Day":75.0,"Weekend":220.0,"Season":1800.0,"Family":400.0,"VIP":350.0,"Group":95.0}
    TIERS={"Individual":800.0,"Family":1800.0,"VIP":3500.0,"Student":500.0,"Senior":500.0,"Corporate":6000.0}
    EQUIPMENT_PRICES={"Kayak":80.0,"Paddleboard":70.0,"Snorkel Set":40.0,"Beach Umbrella":25.0,"Jet Ski":350.0,"Volleyball":30.0}
    ACTIVITY_PRICES={"Snorkeling":120.0,"Kayaking":100.0,"Paddleboarding":90.0,"Beach Volleyball":50.0,"Jet Ski":400.0,"Beach Yoga":70.0,"Kids Club":60.0,"Sunset Cruise":250.0,"Beach BBQ":180.0}
    CABANA_RATES={"Standard":120.0,"Family":220.0,"VIP":450.0,"Beachfront":600.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Corniche","Al Shati"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLUBS=["Blue Wave Beach Club","Al Noor Beach Club","Sunset Bay","Coral Club","Crescent Beach","Red Sea Club","Lagoon Club","Pearl Beach"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(BeachClubDataGenerator.NAMES)} {random.choice(BeachClubDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Beach Activities")
    def get_beach_activities(self):
        """Returns supported beach club activities.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Beach Activities |
        """
        return list(self.ACTIVITIES)
    @keyword("Get Beach Pass Types")
    def get_beach_pass_types(self):
        """Returns supported beach pass types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Beach Pass Types |
        """
        return list(self.PASS_TYPES)
    @keyword("Generate Beach Club")
    def generate_beach_club(self,name=None,city=None,status=None,overrides=None):
        """Generates a beach club with beach access, cabanas, loungers, activities, restaurant and pricing.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``club_id``, ``club_code``, ``name``, ``owner_name``, ``club_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``beach_length_m``, ``cabanas_count``, ``sun_loungers``, ``lifeguards_count``, ``pass_types``, ``activities``, ``restaurant``, ``cafe``, ``kids_area``, ``water_sports``, ``showers``, ``changing_rooms``, ``parking_spaces``, ``family_day``, ``lifeguard_on_duty``, ``private_beach``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Beach Club |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLUBS)} {city}"
        record={"club_id":f"bch_{secrets.token_hex(4)}","club_code":f"BCH-{city[:3].upper()}-{random.randint(10,99)}","name":name,"owner_name":self._person(),"club_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['Corniche Road','Beach Road','North Corniche','Al Shati Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"info_{secrets.token_hex(3)}@beachclub.example.sa","website":f"https://www.beachclub_{secrets.token_hex(2)}.example.sa","beach_length_m":random.randint(50,800),"cabanas_count":random.randint(2,40),"sun_loungers":random.randint(20,500),"lifeguards_count":random.randint(2,25),"pass_types":list(self.PASS_TYPES),"activities":random.sample(self.ACTIVITIES,k=random.randint(5,10)),"restaurant":random.choice([True,True,False]),"cafe":random.choice([True,True,False]),"kids_area":random.choice([True,True,False]),"water_sports":random.choice([True,True,False]),"showers":True,"changing_rooms":True,"parking_spaces":random.randint(20,400),"family_day":random.choice([True,True,False]),"lifeguard_on_duty":True,"private_beach":random.choice([True,False]),"opening_hours":random.choice(["08:00-22:00","09:00-23:00","08:00-00:00","Sun-Thu 09:00-21:00"]),"staff_count":random.randint(10,180),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,2200),"currency":"SAR","status":status or random.choice(["open","open","busy","event","maintenance","closed"]),"notes":random.choice(["","Family friendly","Water sports","Beachfront cabanas","Sunset view"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Beach Lifeguard")
    def generate_beach_lifeguard(self,club=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a beach lifeguard with specialty, certifications, experience, languages and hourly rate.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``lifeguard_id``, ``lifeguard_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``languages``, ``shift``, ``hourly_rate``, ``rescues_count``, ``rating``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Beach Lifeguard |
        """
        club=club or self.generate_beach_club(); name=name or self._person()
        record={"lifeguard_id":f"bchlg_{secrets.token_hex(4)}","lifeguard_code":f"LG-{random.randint(10000,99999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@lifeguard.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Open Water","Pool Rescue","First Aid","CPR","Jet Ski Rescue","Kids Safety","Beach Patrol","Water Sports"]),"certifications":random.sample(["Lifeguard Certification","CPR","First Aid","AED","Open Water Rescue","Jet Ski Rescue"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"shift":random.choice(["Morning","Afternoon","Evening","Rotating"]),"hourly_rate":round(random.uniform(70,220),2),"rescues_count":random.randint(0,60),"rating":round(random.uniform(4.1,5.0),1),"club":club,"currency":"SAR","status":status or random.choice(["active","on_duty","on_break","training","on_leave","inactive"]),"notes":random.choice(["","CPR certified","Strong swimmer","Kids safety","Jet ski rescue"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Beach Guest")
    def generate_beach_guest(self,club=None,name=None,guest_type=None,status=None,overrides=None):
        """Generates a beach guest with type, contact, preferences, visit history and status.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``guest_type`` (default ``None``): Optional guest type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``guest_id``, ``guest_code``, ``club_id``, ``club_name``, ``name``, ``email``, ``phone``, ``guest_type``, ``city``, ``favorite_activity``, ``preferred_pass``, ``cabana_preference``, ``swim_level``, ``kids_count``, ``membership_active``, ``visits_count``, ``lifetime_spend``, ``loyalty_points``, ``club``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Beach Guest |
        """
        club=club or self.generate_beach_club(); name=name or self._person()
        record={"guest_id":f"bchg_{secrets.token_hex(4)}","guest_code":f"GST-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@guest.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","guest_type":guest_type or random.choice(["Individual","Family","VIP","Student","Senior","Tourist","Corporate","Group"]),"city":random.choice(self.CITIES),"favorite_activity":random.choice(club.get("activities",self.ACTIVITIES)),"preferred_pass":random.choice(list(self.PASS_PRICES.keys())),"cabana_preference":random.choice(list(self.CABANA_RATES.keys())),"swim_level":random.choice(["Beginner","Intermediate","Advanced"]),"kids_count":random.randint(0,5),"membership_active":random.choice([True,False]),"visits_count":random.randint(1,50),"lifetime_spend":round(random.uniform(80,18000),2),"loyalty_points":random.randint(0,1500),"club":club,"currency":"SAR","status":status or random.choice(["active","active","new","vip","inactive"]),"notes":random.choice(["","Family regular","VIP cabana","Water sports fan","Tourist visit"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Beach Pass")
    def generate_beach_pass(self,club=None,guest=None,pass_type=None,start_date=None,days=None,passes=None,discount_percent=None,status=None,overrides=None):
        """Generates a beach pass with type, dates, pass count, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``pass_type`` (default ``None``): Optional pass type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``days`` (default ``None``): Optional days value; the default or a generated value is used when omitted.
        - ``passes`` (default ``None``): Optional passes value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``pass_id``, ``pass_number``, ``club_id``, ``club_name``, ``guest_id``, ``guest_name``, ``pass_type``, ``start_date``, ``end_date``, ``days``, ``passes``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``sun_lounger_included``, ``umbrella_included``, ``towel_included``, ``wristband``, ``payment_method``, ``club``, ``guest``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Beach Pass |
        """
        club=club or self.generate_beach_club(); guest=guest or self.generate_beach_guest(club=club); ptype=pass_type if pass_type in self.PASS_PRICES else random.choice(list(self.PASS_PRICES.keys())); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(days) if days is not None else random.choice([1,2,3,7]); count=int(passes) if passes is not None else random.randint(1,6); base=float(self.PASS_PRICES[ptype]); sub=round(base*dur*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=3 or dur>=3 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"pass_id":f"bchp_{secrets.token_hex(4)}","pass_number":f"PASS-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"guest_id":guest.get("guest_id"),"guest_name":guest.get("name"),"pass_type":ptype,"start_date":day.isoformat(),"end_date":(day+timedelta(days=max(1,dur)-1)).isoformat(),"days":dur,"passes":count,"unit_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"sun_lounger_included":ptype in ("VIP","Family") or random.choice([True,False]),"umbrella_included":random.choice([True,True,False]),"towel_included":random.choice([True,False]),"wristband":True,"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"club":club,"guest":guest,"currency":"SAR","status":status or random.choice(["active","active","active","used","expired","cancelled"]),"notes":random.choice(["","Family pass","Sun lounger included","Online booking","Group visit"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cabana Booking")
    def generate_cabana_booking(self,club=None,guest=None,cabana_type=None,booking_date=None,hours=None,guests=None,discount_percent=None,status=None,overrides=None):
        """Generates a cabana booking with type, hours, guests, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``cabana_type`` (default ``None``): Optional cabana type override; a realistic value is chosen when omitted.
        - ``booking_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``guests`` (default ``None``): Optional guests value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``booking_id``, ``booking_code``, ``club_id``, ``club_name``, ``guest_id``, ``guest_name``, ``cabana_type``, ``date``, ``start_time``, ``hours``, ``guests``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``towels_included``, ``fruit_platter``, ``butler_service``, ``shade``, ``club``, ``guest``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cabana Booking |
        """
        club=club or self.generate_beach_club(); guest=guest or self.generate_beach_guest(club=club); ctype=cabana_type if cabana_type in self.CABANA_RATES else random.choice(list(self.CABANA_RATES.keys())); day=date.fromisoformat(str(booking_date)) if booking_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([2,3,4,6,8]); count=int(guests) if guests is not None else random.randint(2,12); hourly=float(self.CABANA_RATES[ctype]); sub=round(hourly*dur,2); dp=float(discount_percent) if discount_percent is not None else (10 if dur>=4 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"booking_id":f"bchb_{secrets.token_hex(4)}","booking_code":f"CAB-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"guest_id":guest.get("guest_id"),"guest_name":guest.get("name"),"cabana_type":ctype,"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:00","13:00","15:00","17:00"]),"hours":dur,"guests":count,"hourly_rate":hourly,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"towels_included":True,"fruit_platter":random.choice([True,False]),"butler_service":ctype in ("VIP","Beachfront"),"shade":True,"club":club,"guest":guest,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","in_use","completed","cancelled"]),"notes":random.choice(["","Beachfront cabana","Fruit platter requested","VIP service","Family booking"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Beach Activity Booking")
    def generate_beach_activity_booking(self,club=None,guest=None,activity=None,activity_date=None,participants=None,unit_price=None,discount_percent=None,status=None,overrides=None):
        """Generates an activity booking with participants, unit price, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``activity`` (default ``None``): Optional activity value; the default or a generated value is used when omitted.
        - ``activity_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``participants`` (default ``None``): Optional participants value; the default or a generated value is used when omitted.
        - ``unit_price`` (default ``None``): Optional unit price override; calculated when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``activity_booking_id``, ``booking_code``, ``club_id``, ``club_name``, ``guest_id``, ``guest_name``, ``activity``, ``date``, ``start_time``, ``duration_minutes``, ``participants``, ``unit_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``instructor_name``, ``equipment_included``, ``safety_briefing``, ``club``, ``guest``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Beach Activity Booking |
        """
        club=club or self.generate_beach_club(); guest=guest or self.generate_beach_guest(club=club); act=activity or random.choice([a for a in club.get("activities",self.ACTIVITIES) if a in self.ACTIVITY_PRICES] or list(self.ACTIVITY_PRICES.keys())); day=date.fromisoformat(str(activity_date)) if activity_date else self._date_from_days(0); count=int(participants) if participants is not None else random.randint(1,8); unit=float(unit_price) if unit_price is not None else float(self.ACTIVITY_PRICES[act]); sub=round(unit*count,2); dp=float(discount_percent) if discount_percent is not None else (10 if count>=4 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"activity_booking_id":f"bcha_{secrets.token_hex(4)}","booking_code":f"ACT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"guest_id":guest.get("guest_id"),"guest_name":guest.get("name"),"activity":act,"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:00","13:00","15:00","17:00"]),"duration_minutes":random.choice([30,45,60,90,120]),"participants":count,"unit_price":unit,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"instructor_name":self._person(),"equipment_included":random.choice([True,True,False]),"safety_briefing":True,"club":club,"guest":guest,"currency":"SAR","status":status or random.choice(["booked","confirmed","confirmed","in_progress","completed","cancelled"]),"notes":random.choice(["","Water sports","Group booking","Beginner friendly","Sunset session"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Beach Membership")
    def generate_beach_membership(self,club=None,guest=None,tier=None,months=None,start_date=None,status=None,overrides=None):
        """Generates a beach membership with tier, benefits, fees, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``tier`` (default ``None``): Optional tier value; the default or a generated value is used when omitted.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``membership_id``, ``membership_number``, ``club_id``, ``club_name``, ``guest_id``, ``guest_name``, ``tier``, ``start_date``, ``end_date``, ``months``, ``annual_price``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``free_entries_per_month``, ``cabana_discount_percent``, ``activity_discount_percent``, ``reserved_lounger``, ``club``, ``guest``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Beach Membership |
        """
        club=club or self.generate_beach_club(); guest=guest or self.generate_beach_guest(club=club); tier=tier if tier in self.TIERS else random.choice(list(self.TIERS.keys())); dur=int(months) if months is not None else random.choice([3,6,12]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.TIERS[tier]); sub=round(base*dur/12.0,2); dp=15 if dur>=12 else (5 if dur>=6 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"membership_id":f"bchm_{secrets.token_hex(4)}","membership_number":f"MEM-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"guest_id":guest.get("guest_id"),"guest_name":guest.get("name"),"tier":tier,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30)).isoformat(),"months":dur,"annual_price":base,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"free_entries_per_month":{"Individual":2,"Family":4,"VIP":8,"Student":2,"Senior":2,"Corporate":20}.get(tier,2),"cabana_discount_percent":{"Individual":10,"Family":15,"VIP":25,"Student":15,"Senior":15,"Corporate":20}.get(tier,10),"activity_discount_percent":{"Individual":10,"Family":10,"VIP":20,"Student":20,"Senior":20,"Corporate":15}.get(tier,10),"reserved_lounger":tier in ("VIP","Family","Corporate"),"club":club,"guest":guest,"currency":"SAR","status":status or random.choice(["active","active","pending","expiring","expired","cancelled"]),"notes":random.choice(["","Beach access","Cabana discount","Reserved lounger","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Beach Equipment Rental")
    def generate_beach_equipment_rental(self,club=None,guest=None,equipment=None,rental_date=None,hours=None,quantity=None,discount_percent=None,status=None,overrides=None):
        """Generates an equipment rental with hourly rate, hours, quantity, discount, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``equipment`` (default ``None``): Optional pool equipment dictionary used to link repair fields.
        - ``rental_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``hours`` (default ``None``): Optional hours value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``rental_id``, ``rental_code``, ``club_id``, ``club_name``, ``guest_id``, ``guest_name``, ``equipment``, ``date``, ``start_time``, ``hours``, ``quantity``, ``hourly_rate``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``deposit_held``, ``returned``, ``damaged``, ``life_jacket_included``, ``club``, ``guest``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Beach Equipment Rental |
        """
        club=club or self.generate_beach_club(); guest=guest or self.generate_beach_guest(club=club); equip=equipment if equipment in self.EQUIPMENT_PRICES else random.choice(list(self.EQUIPMENT_PRICES.keys())); day=date.fromisoformat(str(rental_date)) if rental_date else self._date_from_days(0); dur=float(hours) if hours is not None else random.choice([1,2,3,4]); qty=int(quantity) if quantity is not None else random.randint(1,3); rate=float(self.EQUIPMENT_PRICES[equip]); sub=round(rate*dur*qty,2); dp=float(discount_percent) if discount_percent is not None else (10 if dur>=4 or qty>=2 else 0); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"rental_id":f"bcher_{secrets.token_hex(4)}","rental_code":f"RENT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"guest_id":guest.get("guest_id"),"guest_name":guest.get("name"),"equipment":equip,"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:00","13:00","15:00"]),"hours":dur,"quantity":qty,"hourly_rate":rate,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"deposit_held":round(rate*qty,2),"returned":random.choice([True,True,False]),"damaged":random.choice([False,False,True]),"life_jacket_included":equip in ("Kayak","Paddleboard","Jet Ski"),"club":club,"guest":guest,"currency":"SAR","status":status or random.choice(["rented","rented","returned","returned","overdue","damaged"]),"notes":random.choice(["","Life jacket included","Returned on time","Deposit released","Water sports rental"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Beach Food Order")
    def generate_beach_food_order(self,club=None,guest=None,items_count=None,item_price=None,order_date=None,status=None,overrides=None):
        """Generates a beach food order with items, service fee, VAT and total.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``guest`` (default ``None``): Optional guest value; the default or a generated value is used when omitted.
        - ``items_count`` (default ``None``): Optional number of generated line items.
        - ``item_price`` (default ``None``): Optional item price override; calculated when omitted.
        - ``order_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``food_order_id``, ``order_number``, ``club_id``, ``guest_id``, ``guest_name``, ``date``, ``cabana_number``, ``items_count``, ``item_price``, ``subtotal``, ``service_fee``, ``vat_percent``, ``vat_amount``, ``total``, ``items``, ``served_to_cabana``, ``payment_method``, ``club``, ``guest``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Beach Food Order |
        """
        club=club or self.generate_beach_club(); guest=guest or self.generate_beach_guest(club=club); count=int(items_count) if items_count is not None else random.randint(1,6); unit=float(item_price) if item_price is not None else round(random.uniform(18,55),2); day=date.fromisoformat(str(order_date)) if order_date else self._date_from_days(0); sub=round(count*unit,2); service=round(sub*0.05,2); vat=round((sub+service)*0.15,2)
        record={"food_order_id":f"bchf_{secrets.token_hex(4)}","order_number":f"FOOD-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","club_id":club.get("club_id"),"guest_id":guest.get("guest_id"),"guest_name":guest.get("name"),"date":day.isoformat(),"cabana_number":random.randint(1,40),"items_count":count,"item_price":unit,"subtotal":sub,"service_fee":service,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+service+vat,2),"items":random.sample(["Grilled Fish","Burger","Salad","Fries","Fresh Juice","Coconut Water","Ice Cream","Sandwich"],k=random.randint(1,4)),"served_to_cabana":random.choice([True,True,False]),"payment_method":random.choice(["Card","Cash","Apple Pay","Room Charge"]),"club":club,"guest":guest,"currency":"SAR","status":status or random.choice(["ordered","preparing","served","served","cancelled"]),"notes":random.choice(["","Cabana service","Beach BBQ","Fresh juice","Late snack"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Beach Club Invoice")
    def generate_beach_club_invoice(self,club=None,beach_pass=None,cabana_booking=None,activity_booking=None,membership=None,equipment_rental=None,food_order=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled beach club invoice from passes, cabanas, activities, memberships, rentals and food orders.

        Arguments:
        - ``club`` (default ``None``): Optional club value; the default or a generated value is used when omitted.
        - ``beach_pass`` (default ``None``): Optional beach pass value; the default or a generated value is used when omitted.
        - ``cabana_booking`` (default ``None``): Optional cabana booking value; the default or a generated value is used when omitted.
        - ``activity_booking`` (default ``None``): Optional activity booking value; the default or a generated value is used when omitted.
        - ``membership`` (default ``None``): Optional membership value; the default or a generated value is used when omitted.
        - ``equipment_rental`` (default ``None``): Optional equipment rental value; the default or a generated value is used when omitted.
        - ``food_order`` (default ``None``): Optional food order value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``club_id``, ``club_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``club``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Beach Club Invoice |
        """
        club=club or self.generate_beach_club(); items=[]
        if beach_pass: items.append({"description":f"Beach pass: {beach_pass.get('pass_type','')} ({beach_pass.get('days',1)} day(s))","quantity":1,"unit_price":float(beach_pass.get("subtotal",0.0))})
        if cabana_booking: items.append({"description":f"Cabana: {cabana_booking.get('cabana_type','')} ({cabana_booking.get('hours',1)} h)","quantity":1,"unit_price":float(cabana_booking.get("subtotal",0.0))})
        if activity_booking: items.append({"description":f"Activity: {activity_booking.get('activity','')}","quantity":1,"unit_price":float(activity_booking.get("subtotal",0.0))})
        if membership: items.append({"description":f"{membership.get('tier','')} membership ({membership.get('months',1)} months)","quantity":1,"unit_price":float(membership.get("subtotal",0.0))})
        if equipment_rental: items.append({"description":f"Rental: {equipment_rental.get('equipment','')} ({equipment_rental.get('hours',1)} h)","quantity":1,"unit_price":float(equipment_rental.get("subtotal",0.0))})
        if food_order: items.append({"description":f"Food order ({food_order.get('items_count',0)} items)","quantity":1,"unit_price":float(food_order.get("subtotal",0.0))+float(food_order.get("service_fee",0.0))})
        if not items: items.append({"description":"Beach club day pass","quantity":1,"unit_price":float(self.PASS_PRICES["Day Pass"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"bchi_{secrets.token_hex(4)}","invoice_number":f"INV-BCH-{random.randint(100000,999999)}","club_id":club.get("club_id"),"club_name":club.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=7)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Cash","Online"]),"club":club,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Pass included","Cabana included","Activity included"])}
        return self._merge_overrides(record,overrides)
