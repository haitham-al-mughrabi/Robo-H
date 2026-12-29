import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class AllergyClinicDataGenerator:
    """Robot Framework library for allergy-clinic test data: clinics, allergists, patients, consultations, allergy tests, immunotherapy plans, prescriptions, appointments, assessments and invoices.

    Generators are dynamic, derive severity levels, test flags, immunotherapy totals, prescription totals, assessment grades and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Allergy Clinic | city=Riyadh |
    | ${patient}= | Generate Allergy Patient | condition=Peanut Allergy | severity_score=8 |
    | ${plan}= | Generate Immunotherapy Plan | weeks=16 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CONDITIONS=["Peanut Allergy","Dust Mite Allergy","Pollen Allergy","Milk Allergy","Egg Allergy","Shellfish Allergy","Bee Sting Allergy","Latex Allergy","Drug Allergy","Pet Dander Allergy","Mold Allergy","Food Allergy","Sesame Allergy","Wheat Allergy"]
    TESTS=["Skin Prick Test","Blood IgE Test","Patch Test","Food Challenge","Drug Challenge","Pulmonary Function","Peanut IgE","Milk IgE","Eosinophil Count","Tryptase","Specific IgE Panel","Basophil Test"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Allergy Care Clinic","Al Noor Allergy","Immunity Center","Crescent Allergy","Healthy Air Clinic","Food Allergy Center","Pollen Clinic","ClearLife Allergy"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(AllergyClinicDataGenerator.NAMES)} {random.choice(AllergyClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Allergy Conditions")
    def get_allergy_conditions(self):
        """Returns supported allergy conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Allergy Conditions |
        """
        return list(self.CONDITIONS)
    @keyword("Get Allergy Tests")
    def get_allergy_tests(self):
        """Returns supported allergy tests.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Allergy Tests |
        """
        return list(self.TESTS)
    @keyword("Generate Allergy Clinic")
    def generate_allergy_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates an allergy clinic with specialists, rooms, tests, services, insurers and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``allergists_count``, ``consultation_rooms``, ``testing_rooms``, ``conditions_treated``, ``tests_available``, ``skin_testing``, ``blood_testing``, ``food_challenge``, ``drug_allergy_clinic``, ``immunotherapy``, ``pediatric_allergy``, ``asthma_clinic``, ``telehealth``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``test_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Allergy Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"algc_{secrets.token_hex(4)}","clinic_code":f"ALG-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@allergy.example.sa","website":f"https://www.allergy_{secrets.token_hex(2)}.example.sa","allergists_count":random.randint(1,12),"consultation_rooms":random.randint(2,12),"testing_rooms":random.randint(1,8),"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(6,11)),"tests_available":random.sample(self.TESTS,k=random.randint(6,11)),"skin_testing":random.choice([True,True,False]),"blood_testing":random.choice([True,True,True]),"food_challenge":random.choice([True,True,False]),"drug_allergy_clinic":random.choice([True,True,False]),"immunotherapy":random.choice([True,True,False]),"pediatric_allergy":random.choice([True,True,False]),"asthma_clinic":random.choice([True,True,False]),"telehealth":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"accepted_insurers":random.sample(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Saudi Enaya"],k=random.randint(1,4)),"consultation_fee":round(random.uniform(250,800),2),"follow_up_fee":round(random.uniform(120,350),2),"test_from":round(random.uniform(100,400),2),"opening_hours":random.choice(["09:00-21:00","10:00-22:00","09:00-18:00","Sun-Thu 09:00-19:00"]),"staff_count":random.randint(8,110),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","Skin testing","Immunotherapy","Food challenges","Insurance accepted"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Allergist")
    def generate_allergist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an allergist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``allergist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``patients_treated``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Allergist |
        """
        clinic=clinic or self.generate_allergy_clinic(); name=name or self._person()
        record={"allergist_id":f"algd_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Food Allergy","Respiratory Allergy","Drug Allergy","Pediatric Allergy","Immunotherapy","Skin Allergy","Asthma","Venom Allergy"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Allergy Fellowship","Immunology Certification","Skin Testing","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"patients_treated":random.randint(50,4500),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",400.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","on_leave","training","inactive"]),"notes":random.choice(["","Food allergy specialist","Immunotherapy expert","Bilingual","Pediatric clinic"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Allergy Patient")
    def generate_allergy_patient(self,clinic=None,name=None,condition=None,severity_score=None,status=None,overrides=None):
        """Generates a patient with condition, severity-derived level, IgE level, reactions and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``severity_score`` (default ``None``): Optional severity score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``severity_score``, ``severity_level``, ``ige_level_ku_l``, ``symptoms``, ``reaction_time_minutes``, ``epinephrine_auto_injector``, ``previous_reactions``, ``family_history``, ``asthma``, ``allergies``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Allergy Patient |
        """
        clinic=clinic or self.generate_allergy_clinic(); name=name or self._person(); cond=condition or random.choice(self.CONDITIONS); sev=float(severity_score) if severity_score is not None else round(random.uniform(1,10),1); level="Mild" if sev<=3 else ("Moderate" if sev<=6 else ("Severe" if sev<=8 else "Anaphylaxis Risk"))
        record={"patient_id":f"algp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(2,85),"gender":random.choice(["Male","Female"]),"primary_condition":cond,"conditions":random.sample(self.CONDITIONS,k=random.randint(1,3)),"severity_score":sev,"severity_level":level,"ige_level_ku_l":round(random.uniform(5,1200),1),"symptoms":random.sample(["Hives","Swelling","Itching","Sneezing","Wheezing","Stomach pain","Difficulty breathing"],k=random.randint(1,4)),"reaction_time_minutes":random.choice([5,10,15,20,30,60]),"epinephrine_auto_injector":sev>8,"previous_reactions":random.randint(0,5),"family_history":random.choice([True,False]),"asthma":random.choice([True,False]),"allergies":random.sample(["Peanut","Dust","Pollen","Milk","Egg","Shellfish","Latex","Drug"],k=random.randint(1,4)),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","in_treatment","follow_up","controlled","discharged"]),"notes":random.choice(["","Avoid allergen","Auto-injector prescribed","Food challenge planned","Immunotherapy candidate"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Allergy Consultation")
    def generate_allergy_consultation(self,clinic=None,patient=None,allergist=None,condition=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``allergist`` (default ``None``): Optional allergist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``allergist_id``, ``allergist_name``, ``date``, ``duration_minutes``, ``condition``, ``diagnosis``, ``recommended_tests``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``allergist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Allergy Consultation |
        """
        clinic=clinic or self.generate_allergy_clinic(); patient=patient or self.generate_allergy_patient(clinic=clinic); doc=allergist or self.generate_allergist(clinic=clinic); cond=condition or patient.get("primary_condition") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45]); fee=float(doc.get("consultation_fee",clinic.get("consultation_fee",400.0))); vat=round(fee*0.15,2); weeks=random.choice([2,4,6,8,12])
        record={"consultation_id":f"algc2_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"allergist_id":doc.get("allergist_id"),"allergist_name":doc.get("name"),"date":day.isoformat(),"duration_minutes":dur,"condition":cond,"diagnosis":random.choice(["Confirmed "+cond,"Suspected "+cond,"Uncontrolled "+cond,"Severe "+cond]),"recommended_tests":random.sample(clinic.get("tests_available",self.TESTS),k=min(len(clinic.get("tests_available",self.TESTS)), random.randint(1,4))),"plan":random.choice(["Avoidance","Antihistamines","Immunotherapy","Epinephrine Plan","Food Challenge","Further Testing","Referral"]),"follow_up_weeks":weeks,"next_follow_up_date":(day+timedelta(weeks=weeks)).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"allergist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Avoidance discussed","Action plan given","Testing ordered","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Allergy Test")
    def generate_allergy_test(self,clinic=None,patient=None,allergist=None,test_name=None,test_date=None,status=None,overrides=None):
        """Generates an allergy test with value, flag, criticality, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``allergist`` (default ``None``): Optional allergist value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``allergist_id``, ``allergist_name``, ``test_name``, ``date``, ``value``, ``unit``, ``reference_range``, ``flag``, ``critical``, ``notified_doctor``, ``allergen``, ``positive``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``allergist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Allergy Test |
        """
        clinic=clinic or self.generate_allergy_clinic(); patient=patient or self.generate_allergy_patient(clinic=clinic); doc=allergist or self.generate_allergist(clinic=clinic); test=test_name or random.choice(clinic.get("tests_available",self.TESTS)); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); val=round(random.uniform(0.1,250.0),2); flag=random.choice(["Normal","Normal","Positive","High","Critical"]); cost=round(float(clinic.get("test_from",180.0))*random.uniform(0.8,1.8),2); vat=round(cost*0.15,2)
        record={"test_id":f"algt_{secrets.token_hex(4)}","test_code":f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"allergist_id":doc.get("allergist_id"),"allergist_name":doc.get("name"),"test_name":test,"date":day.isoformat(),"value":val,"unit":random.choice(["kU/L","mm","%","cells/uL","ng/mL"]),"reference_range":random.choice(["0-100","<0.35","<15","0-5","Negative"]),"flag":flag,"critical":flag=="Critical","notified_doctor":random.choice([True,True,False]) if flag=="Critical" else False,"allergen":random.choice(["Peanut","Dust Mite","Pollen","Milk","Egg","Shellfish"]),"positive":flag in ("Positive","High","Critical"),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"allergist":doc,"currency":"SAR","status":status or random.choice(["ordered","completed","completed","completed","reviewed"]),"notes":random.choice(["","Positive result","Avoidance advised","Doctor notified","Repeat next year"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Immunotherapy Plan")
    def generate_immunotherapy_plan(self,clinic=None,patient=None,allergist=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates an immunotherapy plan with build-up sessions, maintenance, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``allergist`` (default ``None``): Optional allergist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``allergist_id``, ``allergist_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``sessions_included``, ``sessions_completed``, ``sessions_remaining``, ``route``, ``build_up_phase``, ``maintenance_months``, ``allergen_extract``, ``per_session_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``emergency_kit_required``, ``observation_minutes``, ``review_date``, ``clinic``, ``patient``, ``allergist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Immunotherapy Plan |
        """
        clinic=clinic or self.generate_allergy_clinic(); patient=patient or self.generate_allergy_patient(clinic=clinic); doc=allergist or self.generate_allergist(clinic=clinic); cons=consultation or self.generate_allergy_consultation(clinic=clinic,patient=patient,allergist=doc); plan_name=plan_name or random.choice(["Dust Mite Immunotherapy","Pollen Immunotherapy","Peanut Oral Immunotherapy","Venom Immunotherapy","Milk Desensitization","Allergy Shot Program","Sublingual Drops"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([8,12,16,24,36]); sessions=max(1,(dur+1)//2); per=round(random.uniform(150,500),2); sub=round(per*sessions,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"algpl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"allergist_id":doc.get("allergist_id"),"allergist_name":doc.get("name"),"consultation_id":cons.get("consultation_id"),"condition":cons.get("condition"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"sessions_included":sessions,"sessions_completed":random.randint(0,sessions),"sessions_remaining":0,"route":random.choice(["Subcutaneous Injection","Sublingual Drops","Oral","Subcutaneous Injection"]),"build_up_phase":dur<=12,"maintenance_months":max(0,(dur-12)//4),"allergen_extract":random.choice(["Dust Mite","Grass Pollen","Tree Pollen","Peanut","Bee Venom","Mixed Pollen"]),"per_session_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"emergency_kit_required":True,"observation_minutes":random.choice([20,30,45]),"review_date":(day+timedelta(weeks=random.choice([2,4,8]))).isoformat(),"clinic":clinic,"patient":patient,"allergist":doc,"consultation":cons,"currency":"SAR","status":status or random.choice(["planned","active","active","maintenance","completed","cancelled"]),"notes":random.choice(["","Carry auto-injector","Observe after injection","Dose escalation","Maintenance phase"])}
        record["sessions_remaining"]=max(0,sessions-int(record["sessions_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Allergy Prescription")
    def generate_allergy_prescription(self,clinic=None,patient=None,allergist=None,medication=None,start_date=None,quantity=None,status=None,overrides=None):
        """Generates an allergy prescription with medication, dosage, quantity, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``allergist`` (default ``None``): Optional allergist value; the default or a generated value is used when omitted.
        - ``medication`` (default ``None``): Optional medication value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``allergist_id``, ``allergist_name``, ``medication``, ``start_date``, ``dosage``, ``duration_weeks``, ``quantity``, ``unit_price``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``take_with_food``, ``device_training_required``, ``refill_allowed``, ``side_effects_explained``, ``review_weeks``, ``clinic``, ``patient``, ``allergist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Allergy Prescription |
        """
        clinic=clinic or self.generate_allergy_clinic(); patient=patient or self.generate_allergy_patient(clinic=clinic); doc=allergist or self.generate_allergist(clinic=clinic); med=medication or random.choice(["Cetirizine 10mg","Loratadine 10mg","Fexofenadine 180mg","Epinephrine Auto-Injector","Montelukast 10mg","Fluticasone Nasal Spray","Prednisolone 20mg","Salbutamol Inhaler"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); qty=int(quantity) if quantity is not None else random.randint(1,6); unit=round(random.uniform(30,420),2); cost=round(unit*qty,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"algrx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"allergist_id":doc.get("allergist_id"),"allergist_name":doc.get("name"),"medication":med,"start_date":day.isoformat(),"dosage":random.choice(["Once daily","Twice daily","As needed","Every 12 hours","At bedtime"]),"duration_weeks":random.choice([1,2,4,8,12,24]),"quantity":qty,"unit_price":unit,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"take_with_food":random.choice([True,False]),"device_training_required":med=="Epinephrine Auto-Injector","refill_allowed":random.choice([True,True,False]),"side_effects_explained":random.choice([True,True,False]),"review_weeks":random.choice([2,4,6,12]),"clinic":clinic,"patient":patient,"allergist":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Anaphylaxis plan given","Auto-injector training","Dosage explained","Review in 4 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Allergy Appointment")
    def generate_allergy_appointment(self,clinic=None,patient=None,allergist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``allergist`` (default ``None``): Optional allergist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``allergist_id``, ``allergist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``antihistamine_stop_days``, ``clinic``, ``patient``, ``allergist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Allergy Appointment |
        """
        clinic=clinic or self.generate_allergy_clinic(); patient=patient or self.generate_allergy_patient(clinic=clinic); doc=allergist or self.generate_allergist(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Follow-up","Skin Test","Immunotherapy","Food Challenge","Action Plan Review","Telehealth"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60]); fee=float(clinic.get("consultation_fee",400.0)) if apt in ("Consultation","Telehealth","Food Challenge") else float(clinic.get("follow_up_fee",200.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"alga_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"allergist_id":doc.get("allergist_id"),"allergist_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","Testing Room","Observation Room","Telehealth"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"antihistamine_stop_days":random.choice([0,3,5,7]) if apt=="Skin Test" else 0,"clinic":clinic,"patient":patient,"allergist":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Stop antihistamines before test","Bring action plan","Observation required","Telehealth link sent"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Allergy Assessment")
    def generate_allergy_assessment(self,clinic=None,patient=None,allergist=None,assessment_date=None,status=None,overrides=None):
        """Generates an allergy assessment with issues, score, grade, pass status, fee, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``allergist`` (default ``None``): Optional allergist value; the default or a generated value is used when omitted.
        - ``assessment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``allergist_id``, ``allergist_name``, ``date``, ``assessment_type``, ``control_level``, ``issues_found``, ``findings``, ``score``, ``grade``, ``passed``, ``recommended_actions``, ``next_review_months``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``allergist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Allergy Assessment |
        """
        clinic=clinic or self.generate_allergy_clinic(); patient=patient or self.generate_allergy_patient(clinic=clinic); doc=allergist or self.generate_allergist(clinic=clinic); day=date.fromisoformat(str(assessment_date)) if assessment_date else self._date_from_days(0); issues=random.randint(0,5); score=max(0,100-issues*random.randint(8,16)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D")); fee=round(random.uniform(150,450),2); vat=round(fee*0.15,2)
        record={"assessment_id":f"algsa_{secrets.token_hex(4)}","assessment_code":f"ASSESS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"allergist_id":doc.get("allergist_id"),"allergist_name":doc.get("name"),"date":day.isoformat(),"assessment_type":random.choice(["Action Plan Review","Control Assessment","Symptom Score","Medication Review","School Form Review","Annual Review"]),"control_level":random.choice(["Well Controlled","Partly Controlled","Uncontrolled"]),"issues_found":issues,"findings":random.sample(["Frequent symptoms","Avoidance gaps","Action plan expired","Medication misuse","School form missing","Auto-injector expired"],k=min(issues,6)),"score":score,"grade":grade,"passed":score>=80,"recommended_actions":random.sample(["Update action plan","Refill auto-injector","Avoidance education","School form signed","Medication review"],k=random.randint(1,3)),"next_review_months":random.choice([3,6,12]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"allergist":doc,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","passed","follow_up"]),"notes":random.choice(["","Action plan updated","School form signed","Refill advised","Well controlled"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Allergy Clinic Invoice")
    def generate_allergy_clinic_invoice(self,clinic=None,consultation=None,test=None,immunotherapy_plan=None,prescription=None,appointment=None,assessment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled allergy invoice from consultations, tests, immunotherapy, prescriptions, appointments and assessments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``test`` (default ``None``): Optional test value; the default or a generated value is used when omitted.
        - ``immunotherapy_plan`` (default ``None``): Optional immunotherapy plan value; the default or a generated value is used when omitted.
        - ``prescription`` (default ``None``): Optional prescription value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``assessment`` (default ``None``): Optional assessment value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Allergy Clinic Invoice |
        """
        clinic=clinic or self.generate_allergy_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('condition','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if test: items.append({"description":f"Test: {test.get('test_name','')}","quantity":1,"unit_price":float(test.get("cost",0.0))})
        if immunotherapy_plan: items.append({"description":f"Immunotherapy: {immunotherapy_plan.get('plan_name','')}","quantity":1,"unit_price":float(immunotherapy_plan.get("subtotal",0.0))})
        if prescription: items.append({"description":f"Prescription: {prescription.get('medication','')}","quantity":1,"unit_price":float(prescription.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if assessment: items.append({"description":f"Assessment: {assessment.get('assessment_type','')}","quantity":1,"unit_price":float(assessment.get("fee",0.0))})
        if not items: items.append({"description":"Allergy consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",400.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"algi_{secrets.token_hex(4)}","invoice_number":f"INV-ALG-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Immunotherapy included","Testing included"])}
        return self._merge_overrides(record,overrides)
