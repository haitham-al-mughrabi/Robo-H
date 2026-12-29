import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class NephrologyClinicDataGenerator:
    """Robot Framework library for nephrology-clinic test data: clinics, nephrologists, kidney patients, consultations, dialysis sessions, lab results, treatment plans, appointments, diet plans and invoices.

    Generators are dynamic, derive CKD stage from eGFR, dialysis costs, lab flags, plan totals and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Nephrology Clinic | city=Riyadh |
    | ${patient}= | Generate Kidney Patient | egfr=35 |
    | ${dialysis}= | Generate Dialysis Session |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CONDITIONS=["Chronic Kidney Disease","Acute Kidney Injury","Hypertension Nephropathy","Diabetic Nephropathy","Polycystic Kidney Disease","Proteinuria","Kidney Stones","Glomerulonephritis","Electrolyte Imbalance","End-Stage Renal Disease"]
    DIALYSIS_TYPES=["Hemodialysis","Peritoneal Dialysis","Home Hemodialysis","Nocturnal Dialysis","Continuous Renal Replacement Therapy"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Kidney Care Center","Al Noor Nephrology","Renal Health Clinic","Dialysis Plus","Nephro Care","Crescent Kidney Clinic","Hope Dialysis","Life Renal Center"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(NephrologyClinicDataGenerator.NAMES)} {random.choice(NephrologyClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Nephrology Conditions")
    def get_nephrology_conditions(self):
        """Returns supported kidney conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Nephrology Conditions |
        """
        return list(self.CONDITIONS)
    @keyword("Get Nephrology Dialysis Types")
    def get_nephrology_dialysis_types(self):
        """Returns supported dialysis types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Nephrology Dialysis Types |
        """
        return list(self.DIALYSIS_TYPES)
    @keyword("Generate Nephrology Clinic")
    def generate_nephrology_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates a nephrology clinic with dialysis chairs, nephrologists, labs, services and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``nephrologists_count``, ``dialysis_chairs``, ``dialysis_units``, ``consultation_rooms``, ``lab_on_site``, ``pharmacy_on_site``, ``transplant_unit``, ``home_dialysis_training``, ``peritoneal_dialysis``, ``hemodialysis``, ``conditions_treated``, ``dialysis_types``, ``dietician``, ``social_worker``, ``vascular_access_clinic``, ``telehealth``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``dialysis_session_fee``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nephrology Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"nepc_{secrets.token_hex(4)}","clinic_code":f"NEP-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@nephrology.example.sa","website":f"https://www.nephrology_{secrets.token_hex(2)}.example.sa","nephrologists_count":random.randint(1,15),"dialysis_chairs":random.randint(4,40),"dialysis_units":random.randint(1,4),"consultation_rooms":random.randint(2,12),"lab_on_site":random.choice([True,True,False]),"pharmacy_on_site":random.choice([True,True,False]),"transplant_unit":random.choice([True,False]),"home_dialysis_training":random.choice([True,True,False]),"peritoneal_dialysis":random.choice([True,True,False]),"hemodialysis":True,"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(6,10)),"dialysis_types":random.sample(self.DIALYSIS_TYPES,k=random.randint(1,3)),"dietician":random.choice([True,True,False]),"social_worker":random.choice([True,False]),"vascular_access_clinic":random.choice([True,False]),"telehealth":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"accepted_insurers":random.sample(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Saudi Enaya"],k=random.randint(1,4)),"consultation_fee":round(random.uniform(250,750),2),"dialysis_session_fee":round(random.uniform(400,1300),2),"opening_hours":random.choice(["07:00-22:00","08:00-20:00","06:30-23:00","24 hours"]),"staff_count":random.randint(12,150),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1300),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","Dialysis center","Home dialysis training","Transplant unit","Dietician available"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nephrologist")
    def generate_nephrologist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a nephrologist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``nephrologist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``patients_treated``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nephrologist |
        """
        clinic=clinic or self.generate_nephrology_clinic(); name=name or self._person()
        record={"nephrologist_id":f"nepd_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["General Nephrology","Dialysis","Transplant Nephrology","Hypertension","Diabetic Kidney Disease","Glomerular Disease","Pediatric Nephrology","Interventional Nephrology"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Nephrology Fellowship","Transplant Fellowship","Dialysis Certification","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"patients_treated":random.randint(50,4500),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",350.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","on_leave","training","inactive"]),"notes":random.choice(["","Dialysis specialist","Transplant expert","Bilingual","Interventional nephrology"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Kidney Patient")
    def generate_kidney_patient(self,clinic=None,name=None,condition=None,egfr=None,status=None,overrides=None):
        """Generates a kidney patient with condition, eGFR-derived CKD stage, creatinine, comorbidities and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``egfr`` (default ``None``): Optional egfr value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``egfr``, ``ckd_stage``, ``creatinine_mg_dl``, ``blood_urea_mg_dl``, ``potassium_mmol_l``, ``hemoglobin_g_dl``, ``blood_pressure``, ``diabetic``, ``hypertensive``, ``on_dialysis``, ``dialysis_type``, ``transplant_waitlisted``, ``allergies``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Kidney Patient |
        """
        clinic=clinic or self.generate_nephrology_clinic(); name=name or self._person(); condition=condition or random.choice(self.CONDITIONS); gfr=float(egfr) if egfr is not None else round(random.uniform(12,95),1)
        if gfr>=90: ckd="Stage 1"
        elif gfr>=60: ckd="Stage 2"
        elif gfr>=45: ckd="Stage 3a"
        elif gfr>=30: ckd="Stage 3b"
        elif gfr>=15: ckd="Stage 4"
        else: ckd="Stage 5"
        record={"patient_id":f"nepp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(18,88),"gender":random.choice(["Male","Female"]),"primary_condition":condition,"conditions":random.sample(self.CONDITIONS,k=random.randint(1,3)),"egfr":gfr,"ckd_stage":ckd,"creatinine_mg_dl":round(random.uniform(0.6,9.5),2),"blood_urea_mg_dl":round(random.uniform(10,180),1),"potassium_mmol_l":round(random.uniform(3.2,6.5),2),"hemoglobin_g_dl":round(random.uniform(7.5,15.5),1),"blood_pressure":f"{random.randint(100,180)}/{random.randint(60,110)}","diabetic":random.choice([True,False]),"hypertensive":random.choice([True,False]),"on_dialysis":ckd in ("Stage 5",) or random.choice([False,False,True]),"dialysis_type":random.choice(self.DIALYSIS_TYPES) if random.choice([False,True]) else "None","transplant_waitlisted":random.choice([False,False,True]),"allergies":random.sample(["Penicillin","NSAIDs","Contrast dye","Latex","None"],k=random.randint(1,2)),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","in_treatment","follow_up","dialysis","transplant_list","discharged"]),"notes":random.choice(["","Needs vascular access","Dietician referral","Transplant evaluation","Dialysis started"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nephrology Consultation")
    def generate_nephrology_consultation(self,clinic=None,patient=None,nephrologist=None,condition=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``nephrologist`` (default ``None``): Optional nephrologist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``nephrologist_id``, ``nephrologist_name``, ``date``, ``duration_minutes``, ``condition``, ``diagnosis``, ``recommended_tests``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``nephrologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nephrology Consultation |
        """
        clinic=clinic or self.generate_nephrology_clinic(); patient=patient or self.generate_kidney_patient(clinic=clinic); neph=nephrologist or self.generate_nephrologist(clinic=clinic); condition=condition or patient.get("primary_condition") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([20,30,45,60]); fee=float(neph.get("consultation_fee",clinic.get("consultation_fee",350.0))); vat=round(fee*0.15,2)
        record={"consultation_id":f"nepc2_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"nephrologist_id":neph.get("nephrologist_id"),"nephrologist_name":neph.get("name"),"date":day.isoformat(),"duration_minutes":dur,"condition":condition,"diagnosis":random.choice(["Confirmed "+condition,"Suspected "+condition,"Stable "+condition]),"recommended_tests":random.sample(["Creatinine","eGFR","Electrolytes","Urine Protein","Ultrasound","Kidney Biopsy","CBC"],k=random.randint(1,4)),"plan":random.choice(["Medication Review","Dialysis Planning","Diet Counseling","Transplant Workup","Monitoring","Referral"]),"follow_up_weeks":random.choice([2,4,6,8,12]),"next_follow_up_date":(day+timedelta(weeks=random.choice([2,4,6,8,12]))).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"nephrologist":neph,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Labs ordered","Diet discussed","Dialysis discussed","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Dialysis Session")
    def generate_dialysis_session(self,clinic=None,patient=None,nephrologist=None,session_date=None,dialysis_type=None,duration_hours=None,status=None,overrides=None):
        """Generates a dialysis session with type, chair, duration, ultrafiltration, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``nephrologist`` (default ``None``): Optional nephrologist value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``dialysis_type`` (default ``None``): Optional dialysis type override; a realistic value is chosen when omitted.
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``nephrologist_id``, ``nephrologist_name``, ``date``, ``start_time``, ``dialysis_type``, ``duration_hours``, ``chair_number``, ``dialyzer``, ``blood_flow_ml_min``, ``dialysate_flow_ml_min``, ``ultrafiltration_liters``, ``heparin_used``, ``pre_weight_kg``, ``post_weight_kg``, ``complications``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``nephrologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Dialysis Session |
        """
        clinic=clinic or self.generate_nephrology_clinic(); patient=patient or self.generate_kidney_patient(clinic=clinic); neph=nephrologist or self.generate_nephrologist(clinic=clinic); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dtype=dialysis_type or random.choice(clinic.get("dialysis_types",self.DIALYSIS_TYPES)); dur=float(duration_hours) if duration_hours is not None else random.choice([3,3.5,4,4.5,5,8]); cost=round(float(clinic.get("dialysis_session_fee",600.0))*(dur/4.0),2); vat=round(cost*0.15,2)
        record={"session_id":f"nepds_{secrets.token_hex(4)}","session_code":f"DIAL-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"nephrologist_id":neph.get("nephrologist_id"),"nephrologist_name":neph.get("name"),"date":day.isoformat(),"start_time":random.choice(["07:00","08:00","09:00","11:00","13:00","15:00","17:00"]),"dialysis_type":dtype,"duration_hours":dur,"chair_number":random.choice(["Chair 1","Chair 2","Chair 3","Chair 4","Bed 1","Home"]),"dialyzer":random.choice(["High Flux","Low Flux","Medium Cut-Off","Pediatric"]),"blood_flow_ml_min":random.choice([250,300,350,400,450]),"dialysate_flow_ml_min":random.choice([500,600,700,800]),"ultrafiltration_liters":round(random.uniform(0.5,5.0),1),"heparin_used":random.choice([True,True,False]),"pre_weight_kg":round(random.uniform(45,120),1),"post_weight_kg":round(random.uniform(43,118),1),"complications":random.choice(["None","None","None","Hypotension","Cramps","Bleeding"]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"nephrologist":neph,"currency":"SAR","status":status or random.choice(["scheduled","scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Tolerated well","Post-weight recorded","Next session scheduled","Monitor BP"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Kidney Lab Result")
    def generate_kidney_lab_result(self,clinic=None,patient=None,nephrologist=None,test_name=None,result_date=None,status=None,overrides=None):
        """Generates a kidney lab result with value, flag, criticality, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``nephrologist`` (default ``None``): Optional nephrologist value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``result_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``lab_id``, ``lab_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``nephrologist_id``, ``nephrologist_name``, ``test_name``, ``date``, ``value``, ``unit``, ``reference_range``, ``flag``, ``critical``, ``notified_doctor``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``nephrologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Kidney Lab Result |
        """
        clinic=clinic or self.generate_nephrology_clinic(); patient=patient or self.generate_kidney_patient(clinic=clinic); neph=nephrologist or self.generate_nephrologist(clinic=clinic); test=test_name or random.choice(["Creatinine","eGFR","Potassium","Sodium","Hemoglobin","Albumin","Urine Protein","Calcium","Phosphate","PTH"]); day=date.fromisoformat(str(result_date)) if result_date else self._date_from_days(0); val=round(random.uniform(0.5,250.0),2); flag=random.choice(["Normal","Normal","High","Low","Critical"]); cost=round(random.uniform(50,450),2); vat=round(cost*0.15,2)
        record={"lab_id":f"neplab_{secrets.token_hex(4)}","lab_code":f"LAB-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"nephrologist_id":neph.get("nephrologist_id"),"nephrologist_name":neph.get("name"),"test_name":test,"date":day.isoformat(),"value":val,"unit":random.choice(["mg/dL","mL/min","mmol/L","g/dL","g/L","pg/mL"]),"reference_range":random.choice(["0.6-1.2","90-120","3.5-5.0","12-16","3.5-5.0","15-65"]),"flag":flag,"critical":flag=="Critical","notified_doctor":random.choice([True,True,False]) if flag=="Critical" else False,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"nephrologist":neph,"currency":"SAR","status":status or random.choice(["ordered","completed","completed","completed","reviewed"]),"notes":random.choice(["","Repeat in 2 weeks","Doctor notified","Reviewed in consult","Compare to baseline"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nephrology Treatment Plan")
    def generate_nephrology_treatment_plan(self,clinic=None,patient=None,nephrologist=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a kidney treatment plan with visits, monitoring, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``nephrologist`` (default ``None``): Optional nephrologist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``nephrologist_id``, ``nephrologist_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``goals``, ``monitoring``, ``medications``, ``per_visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``nephrologist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nephrology Treatment Plan |
        """
        clinic=clinic or self.generate_nephrology_clinic(); patient=patient or self.generate_kidney_patient(clinic=clinic); neph=nephrologist or self.generate_nephrologist(clinic=clinic); cons=consultation or self.generate_nephrology_consultation(clinic=clinic,patient=patient,nephrologist=neph); plan_name=plan_name or random.choice(["CKD Conservative Management","Dialysis Transition","Post-Transplant Care","Hypertension Control","Diabetic Kidney Care","Anemia Management","Mineral Bone Disease"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([4,6,8,12,24]); visits=max(1,(dur+3)//4); per=round(random.uniform(180,500),2); sub=round(per*visits,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"neppl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"nephrologist_id":neph.get("nephrologist_id"),"nephrologist_name":neph.get("name"),"consultation_id":cons.get("consultation_id"),"condition":cons.get("condition"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"visits_included":visits,"visits_completed":random.randint(0,visits),"visits_remaining":0,"goals":random.sample(["Slow CKD progression","Control blood pressure","Maintain electrolytes","Preserve residual kidney function","Prepare for dialysis","Post-transplant adherence"],k=random.randint(2,4)),"monitoring":random.sample(["Monthly creatinine","Potassium checks","Blood pressure log","Fluid balance","Hemoglobin checks","Diet review"],k=random.randint(2,4)),"medications":random.sample(["ACE inhibitor","ARB","Diuretic","Erythropoietin","Iron supplement","Phosphate binder","Vitamin D","Sodium bicarbonate"],k=random.randint(1,3)),"per_visit_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([2,4,6]))).isoformat(),"clinic":clinic,"patient":patient,"nephrologist":neph,"consultation":cons,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Dietician referral","Home BP log","Dialysis planned","Review in 4 weeks"])}
        record["visits_remaining"]=max(0,visits-int(record["visits_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nephrology Appointment")
    def generate_nephrology_appointment(self,clinic=None,patient=None,nephrologist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``nephrologist`` (default ``None``): Optional nephrologist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``nephrologist_id``, ``nephrologist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``transport_needed``, ``clinic``, ``patient``, ``nephrologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nephrology Appointment |
        """
        clinic=clinic or self.generate_nephrology_clinic(); patient=patient or self.generate_kidney_patient(clinic=clinic); neph=nephrologist or self.generate_nephrologist(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Follow-up","Dialysis","Lab Review","Vascular Access Check","Transplant Review","Dietitian","Telehealth"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60]); fee=float(clinic.get("consultation_fee",350.0)) if apt in ("Consultation","Telehealth") else round(float(clinic.get("consultation_fee",350.0))*0.55,2); vat=round(fee*0.15,2)
        record={"appointment_id":f"nepa_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"nephrologist_id":neph.get("nephrologist_id"),"nephrologist_name":neph.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","Dialysis Unit","Lab","Vascular Access Room","Telehealth"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"transport_needed":random.choice([True,False]),"clinic":clinic,"patient":patient,"nephrologist":neph,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Bring labs","Transport arranged","Telehealth link sent","Fasting not required"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Kidney Diet Plan")
    def generate_kidney_diet_plan(self,clinic=None,patient=None,dietitian=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a kidney diet plan with nutrient targets, restrictions, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``dietitian`` (default ``None``): Optional dietitian value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``diet_plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``dietitian_name``, ``date``, ``duration_weeks``, ``sessions_included``, ``sessions_completed``, ``weight_kg``, ``bmi``, ``calories_kcal``, ``protein_g``, ``sodium_mg``, ``potassium_mg``, ``phosphorus_mg``, ``fluid_limit_liters``, ``restrictions``, ``foods_to_avoid``, ``meal_plan_provided``, ``per_session_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Kidney Diet Plan |
        """
        clinic=clinic or self.generate_nephrology_clinic(); patient=patient or self.generate_kidney_patient(clinic=clinic); dietitian=dietitian or self._person(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([4,6,8,12]); sessions=random.choice([1,2,3,4]); per=round(random.uniform(120,320),2); sub=round(per*sessions,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"diet_plan_id":f"nepdp_{secrets.token_hex(4)}","plan_code":f"DIET-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"dietitian_name":dietitian,"date":day.isoformat(),"duration_weeks":dur,"sessions_included":sessions,"sessions_completed":random.randint(0,sessions),"weight_kg":round(random.uniform(45,130),1),"bmi":round(random.uniform(18,42),1),"calories_kcal":random.choice([1400,1600,1800,2000,2200,2500]),"protein_g":random.randint(35,85),"sodium_mg":random.choice([1000,1200,1500,2000]),"potassium_mg":random.choice([1500,2000,2500,3000]),"phosphorus_mg":random.choice([700,800,1000,1200]),"fluid_limit_liters":round(random.uniform(0.8,2.5),1),"restrictions":random.sample(["Low sodium","Low potassium","Low phosphorus","Fluid restriction","High protein","Low protein","Low sugar"],k=random.randint(2,4)),"foods_to_avoid":random.sample(["Bananas","Oranges","Potatoes","Tomatoes","Dairy","Processed meat","Leafy greens","Beans"],k=random.randint(2,4)),"meal_plan_provided":random.choice([True,True,False]),"per_session_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"clinic":clinic,"patient":patient,"currency":"SAR","status":status or random.choice(["active","active","completed","cancelled"]),"notes":random.choice(["","Meal plan shared","Fluid limit explained","Lab monitoring advised","Family educated"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Nephrology Clinic Invoice")
    def generate_nephrology_clinic_invoice(self,clinic=None,consultation=None,dialysis_session=None,lab_result=None,treatment_plan=None,appointment=None,diet_plan=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled nephrology invoice from consultations, dialysis, labs, plans, appointments and diet plans.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``dialysis_session`` (default ``None``): Optional dialysis session value; the default or a generated value is used when omitted.
        - ``lab_result`` (default ``None``): Optional lab result value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``diet_plan`` (default ``None``): Optional diet plan value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Nephrology Clinic Invoice |
        """
        clinic=clinic or self.generate_nephrology_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('condition','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if dialysis_session: items.append({"description":f"Dialysis: {dialysis_session.get('dialysis_type','')} ({dialysis_session.get('duration_hours',0)} h)","quantity":1,"unit_price":float(dialysis_session.get("cost",0.0))})
        if lab_result: items.append({"description":f"Lab: {lab_result.get('test_name','')}","quantity":1,"unit_price":float(lab_result.get("cost",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if diet_plan: items.append({"description":f"Diet plan ({diet_plan.get('sessions_included',0)} sessions)","quantity":1,"unit_price":float(diet_plan.get("subtotal",0.0))})
        if not items: items.append({"description":"Nephrology consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",350.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"nepi_{secrets.token_hex(4)}","invoice_number":f"INV-NEP-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Dialysis included","Treatment plan included"])}
        return self._merge_overrides(record,overrides)
