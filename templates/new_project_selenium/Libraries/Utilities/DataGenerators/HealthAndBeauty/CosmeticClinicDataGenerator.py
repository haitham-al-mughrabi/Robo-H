import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class CosmeticClinicDataGenerator:
    """Robot Framework library for cosmetic-clinic test data: clinics, cosmetic doctors, patients, consultations, skin tests, treatment plans, procedures, prescriptions, appointments and invoices.

    Generators are dynamic, derive severity levels, skin test scores, treatment plan totals, procedure and prescription totals, appointment fees and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Cosmetic Clinic | city=Riyadh |
    | ${patient}= | Generate Cosmetic Patient | concern=Acne | severity_score=6 |
    | ${plan}= | Generate Cosmetic Treatment Plan | weeks=8 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CONDITIONS=["Acne","Eczema","Psoriasis","Rosacea","Pigmentation","Wrinkles","Scars","Hair Loss","Sun Damage","Vitiligo","Stretch Marks","Birthmarks"]
    PROCEDURES=["Botox","Dermal Fillers","Chemical Peel","Laser Hair Removal","Skin Rejuvenation","Microneedling","PRP","Hydrafacial","Cryotherapy","Mole Removal","Thread Lift","Mesotherapy"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Glow Clinic","Al Noor Cosmetic","Skin Plus Clinic","Crescent Aesthetics","Clear Skin Center","Oasis Beauty Clinic","Falcon Aesthetics","Prime Glow"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(CosmeticClinicDataGenerator.NAMES)} {random.choice(CosmeticClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Cosmetic Conditions")
    def get_cosmetic_conditions(self):
        """Returns supported cosmetic skin conditions and concerns.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cosmetic Conditions |
        """
        return list(self.CONDITIONS)
    @keyword("Get Cosmetic Procedures")
    def get_cosmetic_procedures(self):
        """Returns supported cosmetic procedures and treatments.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Cosmetic Procedures |
        """
        return list(self.PROCEDURES)
    @keyword("Generate Cosmetic Clinic")
    def generate_cosmetic_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates a cosmetic clinic with doctors, treatment rooms, equipment, services and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``doctors_count``, ``treatment_rooms``, ``laser_suites``, ``conditions_treated``, ``procedures_available``, ``laser_service``, ``injectables_service``, ``facial_service``, ``body_contouring``, ``skin_analysis_machine``, ``aftercare_products``, ``insurance_accepted``, ``consultation_fee``, ``follow_up_fee``, ``treatment_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cosmetic Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"csc_{secrets.token_hex(4)}","clinic_code":f"COS-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@cosmetic.example.sa","website":f"https://www.glow_{secrets.token_hex(2)}.example.sa","doctors_count":random.randint(1,15),"treatment_rooms":random.randint(2,12),"laser_suites":random.randint(0,5),"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(6,11)),"procedures_available":random.sample(self.PROCEDURES,k=random.randint(6,11)),"laser_service":random.choice([True,True,False]),"injectables_service":random.choice([True,True,False]),"facial_service":random.choice([True,True,False]),"body_contouring":random.choice([True,True,False]),"skin_analysis_machine":random.choice([True,True,False]),"aftercare_products":random.choice([True,True,False]),"insurance_accepted":random.choice([True,False]),"consultation_fee":round(random.uniform(200,800),2),"follow_up_fee":round(random.uniform(100,350),2),"treatment_from":round(random.uniform(250,900),2),"opening_hours":random.choice(["09:00-21:00","10:00-22:00","09:00-18:00","Sun-Thu 09:00-20:00"]),"staff_count":random.randint(10,140),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1800),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","Laser services","Injectables","Skin analysis","Aesthetic treatments"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cosmetic Doctor")
    def generate_cosmetic_doctor(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a cosmetic doctor with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``doctor_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``patients_treated``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cosmetic Doctor |
        """
        clinic=clinic or self.generate_cosmetic_clinic(); name=name or self._person()
        record={"doctor_id":f"csd_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Dermatology","Aesthetic Medicine","Laser","Injectables","Cosmetic Dermatology","Hair Restoration","Body Contouring","Skin Rejuvenation"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Aesthetic Fellowship","Laser Certification","Injectables Certification","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"patients_treated":random.randint(50,4500),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",400.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","in_treatment","on_leave","training","inactive"]),"notes":random.choice(["","Laser expert","Injectables specialist","Bilingual","Skin rejuvenation"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cosmetic Patient")
    def generate_cosmetic_patient(self,clinic=None,name=None,concern=None,severity_score=None,status=None,overrides=None):
        """Generates a cosmetic patient with concern, severity level, skin details and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``concern`` (default ``None``): Optional concern value; the default or a generated value is used when omitted.
        - ``severity_score`` (default ``None``): Optional severity score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_concern``, ``concerns``, ``severity_score``, ``severity_level``, ``skin_type``, ``fitzpatrick_type``, ``acne_level``, ``pigmentation_level``, ``wrinkle_level``, ``skin_score``, ``previous_treatments``, ``allergies``, ``pregnant``, ``smoker``, ``budget_sar``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cosmetic Patient |
        """
        clinic=clinic or self.generate_cosmetic_clinic(); name=name or self._person(); cond=concern or random.choice(self.CONDITIONS); sev=float(severity_score) if severity_score is not None else round(random.uniform(1,10),1); level="Mild" if sev<=3 else ("Moderate" if sev<=6 else ("Severe" if sev<=8 else "Critical"))
        record={"patient_id":f"csp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(16,75),"gender":random.choice(["Male","Female"]),"primary_concern":cond,"concerns":random.sample(self.CONDITIONS,k=random.randint(1,3)),"severity_score":sev,"severity_level":level,"skin_type":random.choice(["Dry","Oily","Combination","Sensitive","Normal"]),"fitzpatrick_type":random.choice(["I","II","III","IV","V","VI"]),"acne_level":random.choice(["None","Mild","Moderate","Severe"]),"pigmentation_level":random.choice(["None","Mild","Moderate","Severe"]),"wrinkle_level":random.choice(["None","Mild","Moderate","Severe"]),"skin_score":random.randint(20,95),"previous_treatments":random.sample(self.PROCEDURES,k=random.randint(0,3)),"allergies":random.sample(["Latex","Lidocaine","Fragrance","None"],k=random.randint(1,2)),"pregnant":random.choice([False,False,False,True]),"smoker":random.choice([False,False,True]),"budget_sar":random.choice([500,1000,2500,5000,10000]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","in_treatment","follow_up","post_treatment","recovered","inactive"]),"notes":random.choice(["","Skin analysis done","Aftercare explained","Treatment plan created","Follow-up in 2 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cosmetic Consultation")
    def generate_cosmetic_consultation(self,clinic=None,patient=None,doctor=None,concern=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a cosmetic consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``doctor`` (default ``None``): Optional doctor value; the default or a generated value is used when omitted.
        - ``concern`` (default ``None``): Optional concern value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``doctor_id``, ``doctor_name``, ``date``, ``duration_minutes``, ``concern``, ``diagnosis``, ``recommended_treatments``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``doctor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cosmetic Consultation |
        """
        clinic=clinic or self.generate_cosmetic_clinic(); patient=patient or self.generate_cosmetic_patient(clinic=clinic); doc=doctor or self.generate_cosmetic_doctor(clinic=clinic); cond=concern or patient.get("primary_concern") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45]); fee=float(doc.get("consultation_fee",clinic.get("consultation_fee",400.0))); vat=round(fee*0.15,2); weeks=random.choice([1,2,3,4,6,8,12])
        record={"consultation_id":f"csc2_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"doctor_id":doc.get("doctor_id"),"doctor_name":doc.get("name"),"date":day.isoformat(),"duration_minutes":dur,"concern":cond,"diagnosis":random.choice(["Confirmed "+cond,"Moderate "+cond,"Mild "+cond,"Severe "+cond]),"recommended_treatments":random.sample(clinic.get("procedures_available",self.PROCEDURES),k=min(len(clinic.get("procedures_available",self.PROCEDURES)), random.randint(1,4))),"plan":random.choice(["Facial","Laser","Injectables","Peel","Microneedling","Aftercare","Observation","Referral"]),"follow_up_weeks":weeks,"next_follow_up_date":(day+timedelta(weeks=weeks)).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"doctor":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Facial recommended","Laser discussed","Patch test required","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cosmetic Skin Test")
    def generate_cosmetic_skin_test(self,clinic=None,patient=None,doctor=None,test_name=None,test_date=None,status=None,overrides=None):
        """Generates a cosmetic skin test with skin score, moisture, pigmentation, flag, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``doctor`` (default ``None``): Optional doctor value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``doctor_id``, ``doctor_name``, ``test_name``, ``date``, ``skin_score``, ``moisture_percent``, ``oiliness_percent``, ``pigmentation_index``, ``sensitivity_index``, ``pores_index``, ``flag``, ``critical``, ``recommended_procedure``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``doctor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cosmetic Skin Test |
        """
        clinic=clinic or self.generate_cosmetic_clinic(); patient=patient or self.generate_cosmetic_patient(clinic=clinic); doc=doctor or self.generate_cosmetic_doctor(clinic=clinic); test=test_name or random.choice(["Skin Analysis","Moisture Test","Pigmentation Scan","Acne Assessment","Wrinkle Assessment","Allergy Patch Test","Sensitivity Test","Photo Analysis"]); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); score=random.randint(20,95); moisture=round(random.uniform(15,70),1); flag=random.choice(["Normal","Normal","Low","High","Sensitive"]); cost=round(float(clinic.get("treatment_from",300.0))*random.uniform(0.2,0.6),2); vat=round(cost*0.15,2)
        record={"test_id":f"cst_{secrets.token_hex(4)}","test_code":f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"doctor_id":doc.get("doctor_id"),"doctor_name":doc.get("name"),"test_name":test,"date":day.isoformat(),"skin_score":score,"moisture_percent":moisture,"oiliness_percent":round(random.uniform(10,75),1),"pigmentation_index":random.randint(5,80),"sensitivity_index":random.randint(5,90),"pores_index":random.randint(5,80),"flag":flag,"critical":flag=="Sensitive","recommended_procedure":random.choice(clinic.get("procedures_available",self.PROCEDURES)),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"doctor":doc,"currency":"SAR","status":status or random.choice(["ordered","completed","completed","completed","reviewed"]),"notes":random.choice(["","Skin analyzed","Sensitivity noted","Photo comparison saved","Treatment recommended"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cosmetic Treatment Plan")
    def generate_cosmetic_treatment_plan(self,clinic=None,patient=None,doctor=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a cosmetic treatment plan with sessions, goals, products, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``doctor`` (default ``None``): Optional doctor value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``doctor_id``, ``doctor_name``, ``consultation_id``, ``concern``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``sessions_included``, ``sessions_completed``, ``sessions_remaining``, ``goals``, ``procedures``, ``products``, ``per_session_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``doctor``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cosmetic Treatment Plan |
        """
        clinic=clinic or self.generate_cosmetic_clinic(); patient=patient or self.generate_cosmetic_patient(clinic=clinic); doc=doctor or self.generate_cosmetic_doctor(clinic=clinic); cons=consultation or self.generate_cosmetic_consultation(clinic=clinic,patient=patient,doctor=doc); plan_name=plan_name or random.choice(["Acne Clear Plan","Glow Plan","Anti-Aging Plan","Pigmentation Plan","Laser Plan","Hydration Plan","Hair Removal Plan","Body Contour Plan"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([2,4,6,8,12,24]); sessions=max(1,(dur+1)//2); per=round(random.uniform(200,800),2); sub=round(per*sessions,2); dp=10 if dur>=8 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"cspl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"doctor_id":doc.get("doctor_id"),"doctor_name":doc.get("name"),"consultation_id":cons.get("consultation_id"),"concern":cons.get("concern"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"sessions_included":sessions,"sessions_completed":random.randint(0,sessions),"sessions_remaining":0,"goals":random.sample(["Clear skin","Improve glow","Reduce wrinkles","Even tone","Reduce pigmentation","Hydrate skin","Smooth texture"],k=random.randint(2,4)),"procedures":random.sample(clinic.get("procedures_available",self.PROCEDURES),k=min(3,len(clinic.get("procedures_available",self.PROCEDURES)))),"products":random.sample(["Cleanser","Moisturizer","Sunscreen","Serum","Retinol Cream","Vitamin C","Hydrating Mask","Exfoliant"],k=random.randint(2,4)),"per_session_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([1,2,4]))).isoformat(),"clinic":clinic,"patient":patient,"doctor":doc,"consultation":cons,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Session plan active","Aftercare explained","Product kit added","Review in 2 weeks"])}
        record["sessions_remaining"]=max(0,sessions-int(record["sessions_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cosmetic Procedure")
    def generate_cosmetic_procedure(self,clinic=None,patient=None,doctor=None,procedure_type=None,procedure_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a cosmetic procedure with type, duration, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``doctor`` (default ``None``): Optional doctor value; the default or a generated value is used when omitted.
        - ``procedure_type`` (default ``None``): Optional procedure type override; a realistic value is chosen when omitted.
        - ``procedure_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``doctor_id``, ``doctor_name``, ``procedure_type``, ``date``, ``start_time``, ``duration_minutes``, ``area``, ``anesthesia``, ``sessions_count``, ``aftercare_given``, ``post_procedure_ok``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``doctor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cosmetic Procedure |
        """
        clinic=clinic or self.generate_cosmetic_clinic(); patient=patient or self.generate_cosmetic_patient(clinic=clinic); doc=doctor or self.generate_cosmetic_doctor(clinic=clinic); ptype=procedure_type or random.choice(self.PROCEDURES); day=date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45,60,90]); cost=round(random.uniform(300,5500),2); vat=round(cost*0.15,2)
        record={"procedure_id":f"cspr_{secrets.token_hex(4)}","procedure_code":f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"doctor_id":doc.get("doctor_id"),"doctor_name":doc.get("name"),"procedure_type":ptype,"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","11:30","13:00","14:30","16:00"]),"duration_minutes":dur,"area":random.choice(["Face","Forehead","Cheeks","Nose","Chin","Neck","Hands","Full Face"]),"anesthesia":random.choice(["None","Topical","Local","Sedation"]),"sessions_count":random.choice([1,1,2,3]),"aftercare_given":True,"post_procedure_ok":random.choice([True,True,False]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"doctor":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Procedure completed","Aftercare explained","Sunscreen advised","Follow-up next week"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cosmetic Prescription")
    def generate_cosmetic_prescription(self,clinic=None,patient=None,doctor=None,medication=None,start_date=None,quantity=None,status=None,overrides=None):
        """Generates a cosmetic prescription with product, dosage, quantity, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``doctor`` (default ``None``): Optional doctor value; the default or a generated value is used when omitted.
        - ``medication`` (default ``None``): Optional medication value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``doctor_id``, ``doctor_name``, ``product``, ``start_date``, ``usage``, ``duration_days``, ``quantity``, ``unit_price``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``sunscreen_required``, ``avoid_sun``, ``patch_test``, ``review_days``, ``clinic``, ``patient``, ``doctor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cosmetic Prescription |
        """
        clinic=clinic or self.generate_cosmetic_clinic(); patient=patient or self.generate_cosmetic_patient(clinic=clinic); doc=doctor or self.generate_cosmetic_doctor(clinic=clinic); med=medication or random.choice(["Retinol Cream","Vitamin C Serum","Moisturizer","Antibiotic Ointment","Sunscreen SPF50","Hydrating Mask","Exfoliant","Scar Gel"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); qty=int(quantity) if quantity is not None else random.randint(1,3); unit=round(random.uniform(35,380),2); cost=round(unit*qty,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"csrx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"doctor_id":doc.get("doctor_id"),"doctor_name":doc.get("name"),"product":med,"start_date":day.isoformat(),"usage":random.choice(["Once daily","Twice daily","Every other night","After treatment","As needed"]),"duration_days":random.choice([14,28,30,60,90]),"quantity":qty,"unit_price":unit,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"sunscreen_required":True,"avoid_sun":random.choice([True,True,False]),"patch_test":random.choice([True,False]),"review_days":random.choice([7,14,28,60]),"clinic":clinic,"patient":patient,"doctor":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Patch test advised","Sunscreen stressed","Aftercare kit","Review in 2 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cosmetic Appointment")
    def generate_cosmetic_appointment(self,clinic=None,patient=None,doctor=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``doctor`` (default ``None``): Optional doctor value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``doctor_id``, ``doctor_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``avoid_makeup``, ``bring_sunscreen``, ``clinic``, ``patient``, ``doctor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cosmetic Appointment |
        """
        clinic=clinic or self.generate_cosmetic_clinic(); patient=patient or self.generate_cosmetic_patient(clinic=clinic); doc=doctor or self.generate_cosmetic_doctor(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Follow-up","Skin Test","Treatment","Patch Test","Post-Treatment","Procedure"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60]); fee=float(clinic.get("consultation_fee",400.0)) if apt in ("Consultation","Skin Test") else float(clinic.get("follow_up_fee",200.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"csa_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"doctor_id":doc.get("doctor_id"),"doctor_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","Laser Room","Treatment Room","Skin Test Room"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"avoid_makeup":apt in ("Treatment","Procedure"),"bring_sunscreen":random.choice([True,True,False]),"clinic":clinic,"patient":patient,"doctor":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Avoid makeup","Bring sunscreen","Post-treatment check","Follow-up appointment"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Cosmetic Clinic Invoice")
    def generate_cosmetic_clinic_invoice(self,clinic=None,consultation=None,skin_test=None,treatment_plan=None,procedure=None,prescription=None,appointment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled cosmetic invoice from consultations, skin tests, plans, procedures, prescriptions and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``skin_test`` (default ``None``): Optional skin test value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``procedure`` (default ``None``): Optional procedure value; the default or a generated value is used when omitted.
        - ``prescription`` (default ``None``): Optional prescription value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Cosmetic Clinic Invoice |
        """
        clinic=clinic or self.generate_cosmetic_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('concern','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if skin_test: items.append({"description":f"Skin test: {skin_test.get('test_name','')}","quantity":1,"unit_price":float(skin_test.get("cost",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if procedure: items.append({"description":f"Procedure: {procedure.get('procedure_type','')}","quantity":1,"unit_price":float(procedure.get("cost",0.0))})
        if prescription: items.append({"description":f"Product: {prescription.get('product','')}","quantity":1,"unit_price":float(prescription.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if not items: items.append({"description":"Cosmetic consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",400.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"csi_{secrets.token_hex(4)}","invoice_number":f"INV-COS-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Treatment plan included","Procedure included","Aftercare products included"])}
        return self._merge_overrides(record,overrides)
