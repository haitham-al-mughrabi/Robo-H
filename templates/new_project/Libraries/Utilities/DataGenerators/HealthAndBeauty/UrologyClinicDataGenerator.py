import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class UrologyClinicDataGenerator:
    """Robot Framework library for urology-clinic test data: clinics, urologists, patients, consultations, tests, treatment plans, procedures, prescriptions, appointments and invoices.

    Generators are dynamic, derive patient risk levels, test flags, treatment plan totals, procedure and appointment fees, prescription totals and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Urology Clinic | city=Riyadh |
    | ${patient}= | Generate Urology Patient | condition=Kidney Stones | risk_score=7 |
    | ${plan}= | Generate Urology Treatment Plan | weeks=8 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CONDITIONS=["Kidney Stones","Urinary Tract Infection","Prostate Enlargement","Male Infertility","Bladder Issues","Testicular Pain","Erectile Dysfunction","Urinary Incontinence","Kidney Cyst","Urethral Stricture","Overactive Bladder","Hydronephrosis","Prostatitis","Blood in Urine"]
    TESTS=["Urine Test","PSA Test","Kidney Function","Ultrasound","CT Scan","Cystoscopy","Urodynamics","Flowmetry","Semen Analysis","Urine Culture","Stone Analysis","Biopsy"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Urology Care Clinic","Al Noor Urology","Kidney & Prostate Center","Crescent Urology","Men's Health Clinic","Urinary Health Center","Falcon Urology","ClearFlow Clinic"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(UrologyClinicDataGenerator.NAMES)} {random.choice(UrologyClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Urology Conditions")
    def get_urology_conditions(self):
        """Returns supported urology conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Urology Conditions |
        """
        return list(self.CONDITIONS)
    @keyword("Get Urology Tests")
    def get_urology_tests(self):
        """Returns supported urology tests.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Urology Tests |
        """
        return list(self.TESTS)
    @keyword("Generate Urology Clinic")
    def generate_urology_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates a urology clinic with specialists, rooms, equipment, services, insurers and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``urologists_count``, ``consultation_rooms``, ``procedure_rooms``, ``conditions_treated``, ``tests_available``, ``ultrasound_on_site``, ``ct_scan_on_site``, ``lithotripsy``, ``endoscopy``, ``prostate_clinic``, ``men_health_clinic``, ``female_urology``, ``pediatric_urology``, ``telehealth``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``procedure_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Urology Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"uroc_{secrets.token_hex(4)}","clinic_code":f"URO-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@urology.example.sa","website":f"https://www.urology_{secrets.token_hex(2)}.example.sa","urologists_count":random.randint(1,15),"consultation_rooms":random.randint(2,14),"procedure_rooms":random.randint(1,8),"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(6,11)),"tests_available":random.sample(self.TESTS,k=random.randint(6,11)),"ultrasound_on_site":random.choice([True,True,False]),"ct_scan_on_site":random.choice([True,False]),"lithotripsy":random.choice([True,True,False]),"endoscopy":random.choice([True,True,False]),"prostate_clinic":random.choice([True,True,False]),"men_health_clinic":random.choice([True,True,False]),"female_urology":random.choice([True,True,False]),"pediatric_urology":random.choice([True,True,False]),"telehealth":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"accepted_insurers":random.sample(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Saudi Enaya"],k=random.randint(1,4)),"consultation_fee":round(random.uniform(250,800),2),"follow_up_fee":round(random.uniform(120,350),2),"procedure_from":round(random.uniform(400,1200),2),"opening_hours":random.choice(["09:00-21:00","10:00-22:00","09:00-18:00","Sun-Thu 09:00-19:00"]),"staff_count":random.randint(8,120),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1500),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","Kidney stone clinic","Prostate clinic","Men's health","Insurance accepted"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Urologist")
    def generate_urologist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a urologist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``urologist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``patients_treated``, ``surgeries_performed``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Urologist |
        """
        clinic=clinic or self.generate_urology_clinic(); name=name or self._person()
        record={"urologist_id":f"urod_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Kidney Stones","Prostate","Bladder","Male Infertility","Urologic Oncology","Female Urology","Pediatric Urology","Reconstructive Urology","Men's Health"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Urology Fellowship","Endourology Certification","Robotic Surgery","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"patients_treated":random.randint(50,5000),"surgeries_performed":random.randint(20,2500),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",400.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","in_surgery","on_leave","training","inactive"]),"notes":random.choice(["","Stone specialist","Robotic surgery","Bilingual","Prostate clinic"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Urology Patient")
    def generate_urology_patient(self,clinic=None,name=None,condition=None,risk_score=None,status=None,overrides=None):
        """Generates a patient with condition, risk-derived level, kidney function, symptoms and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``risk_score`` (default ``None``): Optional risk score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``risk_score``, ``risk_level``, ``psa_ng_ml``, ``egfr_ml_min``, ``creatinine_mg_dl``, ``stone_size_mm``, ``symptoms``, ``duration_weeks``, ``catheter``, ``previous_surgery``, ``family_history``, ``allergies``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Urology Patient |
        """
        clinic=clinic or self.generate_urology_clinic(); name=name or self._person(); cond=condition or random.choice(self.CONDITIONS); risk=float(risk_score) if risk_score is not None else round(random.uniform(1,10),1); level="Low" if risk<=3 else ("Moderate" if risk<=6 else ("High" if risk<=8 else "Critical"))
        record={"patient_id":f"urop_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(12,85),"gender":random.choice(["Male","Female"]),"primary_condition":cond,"conditions":random.sample(self.CONDITIONS,k=random.randint(1,3)),"risk_score":risk,"risk_level":level,"psa_ng_ml":round(random.uniform(0.2,18.0),2) if random.choice([True,True]) else 0.0,"egfr_ml_min":random.randint(20,120),"creatinine_mg_dl":round(random.uniform(0.6,2.8),2),"stone_size_mm":round(random.uniform(1,18),1) if "Stone" in cond else 0.0,"symptoms":random.sample(["Pain","Burning","Frequent urination","Blood in urine","Fever","Weak stream","Nausea"],k=random.randint(1,4)),"duration_weeks":random.randint(1,52),"catheter":random.choice([True,False]),"previous_surgery":random.choice([True,False]),"family_history":random.choice([True,False]),"allergies":random.sample(["Penicillin","Sulfa","Latex","Anesthetic","None"],k=random.randint(1,2)),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","in_treatment","follow_up","stable","discharged"]),"notes":random.choice(["","Stone evaluation","Prostate screening","Recurrent UTI","Surgery consult"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Urology Consultation")
    def generate_urology_consultation(self,clinic=None,patient=None,urologist=None,condition=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``urologist`` (default ``None``): Optional urologist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``urologist_id``, ``urologist_name``, ``date``, ``duration_minutes``, ``condition``, ``diagnosis``, ``recommended_tests``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``urologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Urology Consultation |
        """
        clinic=clinic or self.generate_urology_clinic(); patient=patient or self.generate_urology_patient(clinic=clinic); doc=urologist or self.generate_urologist(clinic=clinic); cond=condition or patient.get("primary_condition") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45]); fee=float(doc.get("consultation_fee",clinic.get("consultation_fee",400.0))); vat=round(fee*0.15,2); weeks=random.choice([2,4,6,8,12])
        record={"consultation_id":f"uroc2_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"urologist_id":doc.get("urologist_id"),"urologist_name":doc.get("name"),"date":day.isoformat(),"duration_minutes":dur,"condition":cond,"diagnosis":random.choice(["Confirmed "+cond,"Suspected "+cond,"Recurrent "+cond,"Severe "+cond]),"recommended_tests":random.sample(clinic.get("tests_available",self.TESTS),k=min(len(clinic.get("tests_available",self.TESTS)), random.randint(1,4))),"plan":random.choice(["Medication","Observation","Procedure","Surgery Referral","Lifestyle Changes","Further Testing"]),"follow_up_weeks":weeks,"next_follow_up_date":(day+timedelta(weeks=weeks)).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"urologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Tests ordered","Procedure discussed","Follow-up booked","Urgent referral"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Urology Test")
    def generate_urology_test(self,clinic=None,patient=None,urologist=None,test_name=None,test_date=None,status=None,overrides=None):
        """Generates a urology test with value, flag, criticality, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``urologist`` (default ``None``): Optional urologist value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``urologist_id``, ``urologist_name``, ``test_name``, ``date``, ``value``, ``unit``, ``reference_range``, ``flag``, ``critical``, ``notified_doctor``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``urologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Urology Test |
        """
        clinic=clinic or self.generate_urology_clinic(); patient=patient or self.generate_urology_patient(clinic=clinic); doc=urologist or self.generate_urologist(clinic=clinic); test=test_name or random.choice(clinic.get("tests_available",self.TESTS)); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); val=round(random.uniform(0.1,300.0),2); flag=random.choice(["Normal","Normal","High","Low","Critical"]); cost=round(random.uniform(80,700),2); vat=round(cost*0.15,2)
        record={"test_id":f"urot_{secrets.token_hex(4)}","test_code":f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"urologist_id":doc.get("urologist_id"),"urologist_name":doc.get("name"),"test_name":test,"date":day.isoformat(),"value":val,"unit":random.choice(["ng/mL","mg/dL","mL/min","cm","mm","cfu/mL","%"]),"reference_range":random.choice(["0-4","0.6-1.2",">60","<30","<4.0","No growth"]),"flag":flag,"critical":flag=="Critical","notified_doctor":random.choice([True,True,False]) if flag=="Critical" else False,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"urologist":doc,"currency":"SAR","status":status or random.choice(["ordered","completed","completed","completed","reviewed"]),"notes":random.choice(["","Repeat in 3 months","Doctor notified","Treatment adjusted","Compare with baseline"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Urology Treatment Plan")
    def generate_urology_treatment_plan(self,clinic=None,patient=None,urologist=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``urologist`` (default ``None``): Optional urologist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``urologist_id``, ``urologist_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``goals``, ``monitoring``, ``medications``, ``per_visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``urologist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Urology Treatment Plan |
        """
        clinic=clinic or self.generate_urology_clinic(); patient=patient or self.generate_urology_patient(clinic=clinic); doc=urologist or self.generate_urologist(clinic=clinic); cons=consultation or self.generate_urology_consultation(clinic=clinic,patient=patient,urologist=doc); plan_name=plan_name or random.choice(["Stone Prevention Plan","UTI Management","Prostate Care","Bladder Training","Infertility Workup","Men's Health Plan","Post-Surgery Recovery"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([4,6,8,12,16]); visits=max(1,(dur+3)//4); per=round(random.uniform(180,600),2); sub=round(per*visits,2); dp=10 if dur>=8 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"uropl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"urologist_id":doc.get("urologist_id"),"urologist_name":doc.get("name"),"consultation_id":cons.get("consultation_id"),"condition":cons.get("condition"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"visits_included":visits,"visits_completed":random.randint(0,visits),"visits_remaining":0,"goals":random.sample(["Relieve symptoms","Prevent recurrence","Improve kidney function","Normal PSA","Clear infection","Post-op recovery"],k=random.randint(2,4)),"monitoring":random.sample(["Urine culture","PSA every 6 months","Kidney function","Pain log","Hydration tracking","Blood pressure log"],k=random.randint(2,4)),"medications":random.sample(["Tamsulosin 0.4mg","Antibiotic course","Potassium citrate","Sildenafil 50mg","Finasteride 5mg","Analgesic"],k=random.randint(1,3)),"per_visit_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([2,4,6]))).isoformat(),"clinic":clinic,"patient":patient,"urologist":doc,"consultation":cons,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Hydration advised","Diet discussed","Review in 4 weeks","Procedure scheduled"])}
        record["visits_remaining"]=max(0,visits-int(record["visits_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Urology Procedure")
    def generate_urology_procedure(self,clinic=None,patient=None,urologist=None,procedure_type=None,procedure_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a urology procedure with type, anesthesia, duration, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``urologist`` (default ``None``): Optional urologist value; the default or a generated value is used when omitted.
        - ``procedure_type`` (default ``None``): Optional procedure type override; a realistic value is chosen when omitted.
        - ``procedure_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``urologist_id``, ``urologist_name``, ``procedure_type``, ``date``, ``start_time``, ``duration_minutes``, ``anesthesia``, ``operating_room``, ``stone_treated``, ``stent_placed``, ``biopsy_taken``, ``complications``, ``pre_op_tests_done``, ``post_op_instructions``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``urologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Urology Procedure |
        """
        clinic=clinic or self.generate_urology_clinic(); patient=patient or self.generate_urology_patient(clinic=clinic); doc=urologist or self.generate_urologist(clinic=clinic); ptype=procedure_type or random.choice(["Cystoscopy","Lithotripsy","Prostate Biopsy","Urethral Dilation","Catheterization","Stone Ureteroscopy","Urodynamics","Circumcision","Vasectomy","Shockwave Therapy"]); day=date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([20,30,45,60,90]); cost=round(float(clinic.get("procedure_from",600.0))*random.uniform(0.9,2.2),2); vat=round(cost*0.15,2)
        record={"procedure_id":f"uropr_{secrets.token_hex(4)}","procedure_code":f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"urologist_id":doc.get("urologist_id"),"urologist_name":doc.get("name"),"procedure_type":ptype,"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:30","13:00","14:30","16:00"]),"duration_minutes":dur,"anesthesia":random.choice(["Local","Sedation","General","None"]),"operating_room":random.choice(["OR 1","OR 2","Procedure Room 1","Procedure Room 2"]),"stone_treated":random.choice([True,False]),"stent_placed":random.choice([True,False]),"biopsy_taken":ptype=="Prostate Biopsy","complications":random.choice(["None","None","None","Minor bleeding"]),"pre_op_tests_done":random.choice([True,True,False]),"post_op_instructions":random.choice([True,True,False]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"urologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Well tolerated","Discharge same day","Follow-up advised","Stent care explained"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Urology Appointment")
    def generate_urology_appointment(self,clinic=None,patient=None,urologist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``urologist`` (default ``None``): Optional urologist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``urologist_id``, ``urologist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``full_bladder_required``, ``clinic``, ``patient``, ``urologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Urology Appointment |
        """
        clinic=clinic or self.generate_urology_clinic(); patient=patient or self.generate_urology_patient(clinic=clinic); doc=urologist or self.generate_urologist(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Follow-up","Ultrasound","Urodynamics","Cystoscopy","Post-Op Check","Telehealth"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60]); fee=float(clinic.get("consultation_fee",400.0)) if apt in ("Consultation","Telehealth","Post-Op Check") else float(clinic.get("follow_up_fee",200.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"uroa_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"urologist_id":doc.get("urologist_id"),"urologist_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","Ultrasound Room","Procedure Room","Telehealth"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"full_bladder_required":apt in ("Ultrasound","Urodynamics"),"clinic":clinic,"patient":patient,"urologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Drink water before scan","Bring previous results","Telehealth link sent","Arrive 15 min early"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Urology Prescription")
    def generate_urology_prescription(self,clinic=None,patient=None,urologist=None,medication=None,start_date=None,quantity=None,status=None,overrides=None):
        """Generates a urology prescription with medication, dosage, quantity, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``urologist`` (default ``None``): Optional urologist value; the default or a generated value is used when omitted.
        - ``medication`` (default ``None``): Optional medication value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``urologist_id``, ``urologist_name``, ``medication``, ``start_date``, ``dosage``, ``duration_weeks``, ``quantity``, ``unit_price``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``take_with_food``, ``drink_water``, ``side_effects_explained``, ``review_weeks``, ``clinic``, ``patient``, ``urologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Urology Prescription |
        """
        clinic=clinic or self.generate_urology_clinic(); patient=patient or self.generate_urology_patient(clinic=clinic); doc=urologist or self.generate_urologist(clinic=clinic); med=medication or random.choice(["Tamsulosin 0.4mg","Potassium Citrate","Ciprofloxacin 500mg","Finasteride 5mg","Sildenafil 50mg","Oxybutynin 5mg","Pain Relief","Nitrofurantoin 100mg"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); qty=int(quantity) if quantity is not None else random.randint(1,6); unit=round(random.uniform(40,280),2); cost=round(unit*qty,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"urorx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"urologist_id":doc.get("urologist_id"),"urologist_name":doc.get("name"),"medication":med,"start_date":day.isoformat(),"dosage":random.choice(["Once daily","Twice daily","Every 8 hours","At bedtime","With food"]),"duration_weeks":random.choice([1,2,4,6,8,12]),"quantity":qty,"unit_price":unit,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"take_with_food":random.choice([True,True,False]),"drink_water":random.choice([True,True,False]),"side_effects_explained":random.choice([True,True,False]),"review_weeks":random.choice([2,4,6,8]),"clinic":clinic,"patient":patient,"urologist":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Hydration advised","Side effects explained","Dosage explained","Review in 4 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Urology Clinic Invoice")
    def generate_urology_clinic_invoice(self,clinic=None,consultation=None,test=None,treatment_plan=None,procedure=None,appointment=None,prescription=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled urology invoice from consultations, tests, plans, procedures, appointments and prescriptions.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``test`` (default ``None``): Optional test value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``procedure`` (default ``None``): Optional procedure value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``prescription`` (default ``None``): Optional prescription value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Urology Clinic Invoice |
        """
        clinic=clinic or self.generate_urology_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('condition','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if test: items.append({"description":f"Test: {test.get('test_name','')}","quantity":1,"unit_price":float(test.get("cost",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if procedure: items.append({"description":f"Procedure: {procedure.get('procedure_type','')}","quantity":1,"unit_price":float(procedure.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if prescription: items.append({"description":f"Prescription: {prescription.get('medication','')}","quantity":1,"unit_price":float(prescription.get("cost",0.0))})
        if not items: items.append({"description":"Urology consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",400.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"uroi_{secrets.token_hex(4)}","invoice_number":f"INV-URO-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Procedure included","Treatment plan included"])}
        return self._merge_overrides(record,overrides)
