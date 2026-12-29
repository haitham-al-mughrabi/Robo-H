import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class RehabilitationClinicDataGenerator:
    """Robot Framework library for rehabilitation-clinic test data: clinics, therapists, patients, consultations, assessments, treatment plans, therapy sessions, prescriptions, appointments and invoices.

    Generators are dynamic, derive functional assessment grades, treatment plan totals, session fees, prescription totals, appointment fees and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Rehabilitation Clinic | city=Riyadh |
    | ${assessment}= | Generate Rehabilitation Assessment | pain_score=6 |
    | ${plan}= | Generate Rehabilitation Treatment Plan | weeks=8 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    THERAPIES=["Physical Therapy","Occupational Therapy","Speech Therapy","Sports Rehab","Post-Surgery Rehab","Pain Management","Pediatric Rehab","Neuro Rehab","Pulmonary Rehab","Cardiac Rehab","Vestibular Rehab","Hand Therapy"]
    CONDITIONS=["Back Pain","Knee Injury","Shoulder Injury","Stroke","Fracture","Sports Injury","Post-Surgery","Neck Pain","Balance Disorder","Arthritis","Speech Disorder","Developmental Delay"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Rehab Center","Al Noor Rehabilitation","MoveWell Clinic","Crescent Rehab","Prime Therapy Center","Oasis Rehab","Falcon Rehab","Restore Clinic"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(RehabilitationClinicDataGenerator.NAMES)} {random.choice(RehabilitationClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Rehabilitation Therapies")
    def get_rehabilitation_therapies(self):
        """Returns supported rehabilitation therapy types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Rehabilitation Therapies |
        """
        return list(self.THERAPIES)
    @keyword("Get Rehabilitation Conditions")
    def get_rehabilitation_conditions(self):
        """Returns supported rehabilitation conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Rehabilitation Conditions |
        """
        return list(self.CONDITIONS)
    @keyword("Generate Rehabilitation Clinic")
    def generate_rehabilitation_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates a rehabilitation clinic with therapists, gym, treatment rooms, services and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``therapists_count``, ``treatment_rooms``, ``gym_equipment_count``, ``therapies_available``, ``conditions_treated``, ``hydrotherapy``, ``sports_rehab``, ``neuro_rehab``, ``pediatric_rehab``, ``speech_therapy``, ``occupational_therapy``, ``home_visits``, ``telehealth``, ``insurance_accepted``, ``consultation_fee``, ``session_fee_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rehabilitation Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"rhc_{secrets.token_hex(4)}","clinic_code":f"REH-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@rehab.example.sa","website":f"https://www.rehab_{secrets.token_hex(2)}.example.sa","therapists_count":random.randint(1,20),"treatment_rooms":random.randint(2,14),"gym_equipment_count":random.randint(5,60),"therapies_available":random.sample(self.THERAPIES,k=random.randint(5,10)),"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(5,10)),"hydrotherapy":random.choice([True,True,False]),"sports_rehab":random.choice([True,True,True]),"neuro_rehab":random.choice([True,True,False]),"pediatric_rehab":random.choice([True,True,False]),"speech_therapy":random.choice([True,True,False]),"occupational_therapy":random.choice([True,True,False]),"home_visits":random.choice([True,False]),"telehealth":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"consultation_fee":round(random.uniform(200,700),2),"session_fee_from":round(random.uniform(180,600),2),"opening_hours":random.choice(["08:00-21:00","07:00-22:00","09:00-18:00","Sun-Thu 08:00-20:00"]),"staff_count":random.randint(10,140),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","Sports rehab","Neuro rehab","Hydrotherapy","Pediatric therapy"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rehabilitation Therapist")
    def generate_rehabilitation_therapist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a rehabilitation therapist with specialty, certifications, experience, languages and rate.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``therapist_id``, ``therapist_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``patients_treated``, ``languages``, ``session_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rehabilitation Therapist |
        """
        clinic=clinic or self.generate_rehabilitation_clinic(); name=name or self._person()
        record={"therapist_id":f"rht_{secrets.token_hex(4)}","therapist_code":f"THR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@therapist.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Physical Therapy","Occupational Therapy","Speech Therapy","Sports Rehab","Neuro Rehab","Pediatric Rehab","Pain Management","Cardiac Rehab"]),"license_number":f"THR-{random.randint(10000,99999)}","certifications":random.sample(["Physical Therapy License","Occupational Therapy License","Speech Therapy License","First Aid","Manual Therapy","Neuro Rehab Certification","Sports Rehab"],k=random.randint(1,4)),"experience_years":random.randint(1,28),"patients_treated":random.randint(50,4000),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"session_fee":round(random.uniform(180,550),2),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","in_session","on_leave","training","inactive"]),"notes":random.choice(["","Sports rehab expert","Bilingual","Neuro specialist","Pediatric therapist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rehabilitation Patient")
    def generate_rehabilitation_patient(self,clinic=None,name=None,condition=None,severity_score=None,status=None,overrides=None):
        """Generates a rehabilitation patient with condition, severity level, pain score and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``severity_score`` (default ``None``): Optional severity score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``severity_score``, ``severity_level``, ``pain_score``, ``mobility_level``, ``affected_side``, ``surgery_history``, ``surgery_date``, ``sports_injury``, ``goals``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rehabilitation Patient |
        """
        clinic=clinic or self.generate_rehabilitation_clinic(); name=name or self._person(); cond=condition or random.choice(self.CONDITIONS); sev=float(severity_score) if severity_score is not None else round(random.uniform(1,10),1); level="Mild" if sev<=3 else ("Moderate" if sev<=6 else ("Severe" if sev<=8 else "Critical"))
        record={"patient_id":f"rhp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(1,90),"gender":random.choice(["Male","Female"]),"primary_condition":cond,"conditions":random.sample(self.CONDITIONS,k=random.randint(1,3)),"severity_score":sev,"severity_level":level,"pain_score":random.randint(0,10),"mobility_level":random.choice(["Independent","Assisted","Walker","Wheelchair","Bed-bound"]),"affected_side":random.choice(["Left","Right","Both","None"]),"surgery_history":random.choice([True,True,False]),"surgery_date":(self._now().date()-timedelta(days=random.randint(10,300))).isoformat() if random.choice([True,False]) else "","sports_injury":random.choice([True,False]),"goals":random.sample(["Reduce pain","Improve mobility","Return to sport","Strengthen muscles","Improve balance","Daily independence"],k=random.randint(1,3)),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","in_assessment","in_treatment","follow_up","recovered","discharged"]),"notes":random.choice(["","Pain management","Post-op rehab","Return to sport","Home exercises assigned"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rehabilitation Consultation")
    def generate_rehabilitation_consultation(self,clinic=None,patient=None,therapist=None,condition=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``therapist_id``, ``therapist_name``, ``date``, ``duration_minutes``, ``condition``, ``diagnosis``, ``recommended_therapies``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``therapist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rehabilitation Consultation |
        """
        clinic=clinic or self.generate_rehabilitation_clinic(); patient=patient or self.generate_rehabilitation_patient(clinic=clinic); doc=therapist or self.generate_rehabilitation_therapist(clinic=clinic); cond=condition or patient.get("primary_condition") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([20,30,45,60]); fee=float(clinic.get("consultation_fee",400.0)); vat=round(fee*0.15,2); weeks=random.choice([2,4,6,8,12])
        record={"consultation_id":f"rhc2_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"therapist_id":doc.get("therapist_id"),"therapist_name":doc.get("name"),"date":day.isoformat(),"duration_minutes":dur,"condition":cond,"diagnosis":random.choice(["Confirmed "+cond,"Suspected "+cond,"Severe "+cond,"Improving "+cond]),"recommended_therapies":random.sample(clinic.get("therapies_available",self.THERAPIES),k=min(len(clinic.get("therapies_available",self.THERAPIES)), random.randint(1,4))),"plan":random.choice(["Physical Therapy","Occupational Therapy","Speech Therapy","Sports Rehab","Home Program","Manual Therapy","Exercise Plan","Referral"]),"follow_up_weeks":weeks,"next_follow_up_date":(day+timedelta(weeks=weeks)).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"therapist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Assessment scheduled","Home exercises explained","Therapy plan discussed","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rehabilitation Assessment")
    def generate_rehabilitation_assessment(self,clinic=None,patient=None,therapist=None,assessment_date=None,pain_score=None,mobility_score=None,status=None,overrides=None):
        """Generates a functional assessment with pain, mobility, function scores, grade, fee, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``assessment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``pain_score`` (default ``None``): Optional pain score value; the default or a generated value is used when omitted.
        - ``mobility_score`` (default ``None``): Optional mobility score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``therapist_id``, ``therapist_name``, ``date``, ``assessment_type``, ``pain_score``, ``mobility_score``, ``strength_score``, ``balance_score``, ``function_score``, ``grade``, ``recommended_sessions``, ``home_program``, ``assistive_device_recommended``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``therapist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rehabilitation Assessment |
        """
        clinic=clinic or self.generate_rehabilitation_clinic(); patient=patient or self.generate_rehabilitation_patient(clinic=clinic); doc=therapist or self.generate_rehabilitation_therapist(clinic=clinic); day=date.fromisoformat(str(assessment_date)) if assessment_date else self._date_from_days(0); pain=int(pain_score) if pain_score is not None else random.randint(0,10); mob=int(mobility_score) if mobility_score is not None else random.randint(20,95); function=max(0,min(100,int((100-pain*8+mob)/2))); grade="A" if function>=85 else ("B" if function>=70 else ("C" if function>=50 else "D")); fee=round(random.uniform(180,600),2); vat=round(fee*0.15,2)
        record={"assessment_id":f"rha_{secrets.token_hex(4)}","assessment_code":f"ASMT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"therapist_id":doc.get("therapist_id"),"therapist_name":doc.get("name"),"date":day.isoformat(),"assessment_type":random.choice(["Initial Assessment","Functional Capacity","Mobility","Pain","Strength","Balance","Gait","Speech","Range of Motion"]),"pain_score":pain,"mobility_score":mob,"strength_score":random.randint(20,100),"balance_score":random.randint(20,100),"function_score":function,"grade":grade,"recommended_sessions":random.randint(4,24),"home_program":random.choice([True,True,True]),"assistive_device_recommended":random.choice([True,False]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"therapist":doc,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","reviewed"]),"notes":random.choice(["","Mobility assessed","Pain scale recorded","Home program started","Reassess in 4 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rehabilitation Treatment Plan")
    def generate_rehabilitation_treatment_plan(self,clinic=None,patient=None,therapist=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a treatment plan with sessions, goals, therapies, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``therapist_id``, ``therapist_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``sessions_included``, ``sessions_completed``, ``sessions_remaining``, ``goals``, ``therapies``, ``home_exercises``, ``per_session_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``therapist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rehabilitation Treatment Plan |
        """
        clinic=clinic or self.generate_rehabilitation_clinic(); patient=patient or self.generate_rehabilitation_patient(clinic=clinic); doc=therapist or self.generate_rehabilitation_therapist(clinic=clinic); cons=consultation or self.generate_rehabilitation_consultation(clinic=clinic,patient=patient,therapist=doc); plan_name=plan_name or random.choice(["Back Pain Plan","Post-Surgery Rehab","Sports Rehab Plan","Stroke Rehab","Knee Rehab Plan","Shoulder Rehab Plan","Balance Plan","Speech Therapy Plan"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([2,4,6,8,12,24]); sessions=max(1,dur*2); per=round(float(doc.get("session_fee",clinic.get("session_fee_from",300.0))),2); sub=round(per*sessions,2); dp=10 if dur>=8 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"rhpl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"therapist_id":doc.get("therapist_id"),"therapist_name":doc.get("name"),"consultation_id":cons.get("consultation_id"),"condition":cons.get("condition"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"sessions_included":sessions,"sessions_completed":random.randint(0,sessions),"sessions_remaining":0,"goals":random.sample(["Reduce pain","Restore mobility","Strengthen muscles","Improve balance","Return to work","Return to sport","Daily independence"],k=random.randint(2,4)),"therapies":random.sample(clinic.get("therapies_available",self.THERAPIES),k=min(3,len(clinic.get("therapies_available",self.THERAPIES)))),"home_exercises":random.choice([True,True,True]),"per_session_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([1,2,4]))).isoformat(),"clinic":clinic,"patient":patient,"therapist":doc,"consultation":cons,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Sessions scheduled","Home exercises assigned","Plan active","Review in 2 weeks"])}
        record["sessions_remaining"]=max(0,sessions-int(record["sessions_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rehabilitation Therapy Session")
    def generate_rehabilitation_therapy_session(self,clinic=None,plan=None,therapist=None,patient=None,session_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a therapy session with therapist, patient, duration, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``clinic_id``, ``plan_id``, ``plan_name``, ``therapist_id``, ``therapist_name``, ``patient_id``, ``patient_name``, ``date``, ``start_time``, ``duration_minutes``, ``therapy_type``, ``goals_worked``, ``pain_before``, ``pain_after``, ``home_exercises_assigned``, ``progress_notes``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``plan``, ``therapist``, ``patient``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rehabilitation Therapy Session |
        """
        clinic=clinic or self.generate_rehabilitation_clinic(); plan=plan or self.generate_rehabilitation_treatment_plan(clinic=clinic); therapist=therapist or plan.get("therapist") or self.generate_rehabilitation_therapist(clinic=clinic); patient=patient or plan.get("patient") or self.generate_rehabilitation_patient(clinic=clinic); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([30,45,60]); cost=round(float(plan.get("per_session_fee",therapist.get("session_fee",300.0)) or 300.0),2); vat=round(cost*0.15,2)
        record={"session_id":f"rhts_{secrets.token_hex(4)}","session_code":f"SES-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"plan_id":plan.get("plan_id"),"plan_name":plan.get("plan_name"),"therapist_id":therapist.get("therapist_id"),"therapist_name":therapist.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:30","13:00","14:30","16:00"]),"duration_minutes":dur,"therapy_type":random.choice(clinic.get("therapies_available",self.THERAPIES)),"goals_worked":random.sample(["Pain","Mobility","Strength","Balance","Gait","Speech","Endurance"],k=random.randint(1,3)),"pain_before":random.randint(0,10),"pain_after":random.randint(0,8),"home_exercises_assigned":random.choice([True,True,False]),"progress_notes":random.choice(["Good progress","Pain improving","Mobility improving","Needs more work","Strength improving"]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"plan":plan,"therapist":therapist,"patient":patient,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","completed","completed","completed","cancelled"]),"notes":random.choice(["","Session completed","Pain reduced","Mobility improved","Home exercises updated"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rehabilitation Prescription")
    def generate_rehabilitation_prescription(self,clinic=None,patient=None,therapist=None,item_name=None,start_date=None,quantity=None,status=None,overrides=None):
        """Generates a rehabilitation prescription for assistive devices or supplies with cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``item_name`` (default ``None``): Optional item name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``therapist_id``, ``therapist_name``, ``item_name``, ``start_date``, ``quantity``, ``unit_price``, ``cost``, ``usage``, ``duration_days``, ``fit_checked``, ``home_use``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``therapist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rehabilitation Prescription |
        """
        clinic=clinic or self.generate_rehabilitation_clinic(); patient=patient or self.generate_rehabilitation_patient(clinic=clinic); doc=therapist or self.generate_rehabilitation_therapist(clinic=clinic); item=item_name or random.choice(["Knee Brace","Ankle Support","Walking Cane","Crutches","Resistance Band","TENS Unit","Shoulder Sling","Wrist Splint","Balance Pad","Therapy Ball"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); qty=int(quantity) if quantity is not None else random.randint(1,3); unit=round(random.uniform(60,650),2); cost=round(unit*qty,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"rhrx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"therapist_id":doc.get("therapist_id"),"therapist_name":doc.get("name"),"item_name":item,"start_date":day.isoformat(),"quantity":qty,"unit_price":unit,"cost":cost,"usage":random.choice(["Daily","As needed","During exercise","Night use","Walking only"]),"duration_days":random.choice([14,30,60,90]),"fit_checked":random.choice([True,True,False]),"home_use":True,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"therapist":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Fit checked","Usage explained","Home exercises given","Review in 2 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rehabilitation Appointment")
    def generate_rehabilitation_appointment(self,clinic=None,patient=None,therapist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``therapist`` (default ``None``): Optional therapist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``therapist_id``, ``therapist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``wear_comfortable_clothes``, ``bring_home_program``, ``clinic``, ``patient``, ``therapist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rehabilitation Appointment |
        """
        clinic=clinic or self.generate_rehabilitation_clinic(); patient=patient or self.generate_rehabilitation_patient(clinic=clinic); doc=therapist or self.generate_rehabilitation_therapist(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Assessment","Therapy Session","Follow-up","Home Visit","Telehealth","Reassessment"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([20,30,45,60]); fee=float(clinic.get("consultation_fee",400.0)) if apt in ("Consultation","Assessment") else float(doc.get("session_fee",300.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"rha_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"therapist_id":doc.get("therapist_id"),"therapist_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","Gym","Therapy Room","Home Visit","Telehealth"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"wear_comfortable_clothes":apt in ("Therapy Session","Assessment"),"bring_home_program":random.choice([True,True,False]),"clinic":clinic,"patient":patient,"therapist":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Wear comfortable clothes","Bring home program","Home visit confirmed","Telehealth link sent"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Rehabilitation Clinic Invoice")
    def generate_rehabilitation_clinic_invoice(self,clinic=None,consultation=None,assessment=None,treatment_plan=None,therapy_session=None,prescription=None,appointment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled rehabilitation invoice from consultations, assessments, plans, sessions, prescriptions and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``assessment`` (default ``None``): Optional assessment value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``therapy_session`` (default ``None``): Optional therapy session value; the default or a generated value is used when omitted.
        - ``prescription`` (default ``None``): Optional prescription value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Rehabilitation Clinic Invoice |
        """
        clinic=clinic or self.generate_rehabilitation_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('condition','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if assessment: items.append({"description":f"Assessment: {assessment.get('assessment_type','')}","quantity":1,"unit_price":float(assessment.get("fee",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if therapy_session: items.append({"description":f"Therapy session: {therapy_session.get('therapy_type','')}","quantity":1,"unit_price":float(therapy_session.get("cost",0.0))})
        if prescription: items.append({"description":f"Equipment: {prescription.get('item_name','')}","quantity":1,"unit_price":float(prescription.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if not items: items.append({"description":"Rehabilitation consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",400.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"rhi_{secrets.token_hex(4)}","invoice_number":f"INV-REH-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Plan included","Therapy session included"])}
        return self._merge_overrides(record,overrides)
