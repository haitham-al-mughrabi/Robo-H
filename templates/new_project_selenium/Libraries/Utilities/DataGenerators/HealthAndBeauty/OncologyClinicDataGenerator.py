import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class OncologyClinicDataGenerator:
    """Robot Framework library for oncology-clinic test data: clinics, oncologists, patients, consultations, diagnostic tests, treatment plans, chemotherapy sessions, laboratory results, appointments and invoices.

    Generators are dynamic, derive cancer stage, treatment totals, lab flags and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Oncology Clinic | city=Riyadh |
    | ${patient}= | Generate Oncology Patient | cancer_type=Breast |
    | ${session}= | Generate Chemotherapy Session |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CANCER_TYPES=["Breast","Lung","Colon","Prostate","Leukemia","Lymphoma","Thyroid","Liver","Stomach","Pancreatic","Ovarian","Skin"]
    TREATMENTS=["Chemotherapy","Radiation","Immunotherapy","Targeted Therapy","Hormone Therapy","Surgery","Palliative Care","Clinical Trial","Stem Cell Transplant"]
    STAGES=["Stage I","Stage II","Stage III","Stage IV","Remission"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Hope Oncology Center","Al Noor Cancer Care","United Oncology","Crescent Cancer Clinic","Compassion Oncology","Life Cancer Center","Royal Oncology","Sunrise Cancer Care"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(OncologyClinicDataGenerator.NAMES)} {random.choice(OncologyClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Oncology Cancer Types")
    def get_oncology_cancer_types(self):
        """Returns supported cancer types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Oncology Cancer Types |
        """
        return list(self.CANCER_TYPES)
    @keyword("Get Oncology Treatments")
    def get_oncology_treatments(self):
        """Returns supported oncology treatments.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Oncology Treatments |
        """
        return list(self.TREATMENTS)
    @keyword("Generate Oncology Clinic")
    def generate_oncology_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates an oncology clinic with specialists, infusion chairs, labs, services and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``oncologists_count``, ``infusion_chairs``, ``consultation_rooms``, ``lab_on_site``, ``radiology_on_site``, ``pharmacy_on_site``, ``radiation_unit``, ``day_care_unit``, ``clinical_trials``, ``cancer_types``, ``treatments``, ``palliative_service``, ``genetic_counseling``, ``psychosocial_support``, ``nutrition_service``, ``home_care``, ``telehealth``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``chemo_session_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Oncology Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"onc_{secrets.token_hex(4)}","clinic_code":f"ONC-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@oncology.example.sa","website":f"https://www.oncology_{secrets.token_hex(2)}.example.sa","oncologists_count":random.randint(1,18),"infusion_chairs":random.randint(4,50),"consultation_rooms":random.randint(2,16),"lab_on_site":random.choice([True,True,False]),"radiology_on_site":random.choice([True,True,False]),"pharmacy_on_site":random.choice([True,True,False]),"radiation_unit":random.choice([True,False]),"day_care_unit":random.choice([True,True,False]),"clinical_trials":random.choice([True,False]),"cancer_types":random.sample(self.CANCER_TYPES,k=random.randint(6,11)),"treatments":random.sample(self.TREATMENTS,k=random.randint(6,9)),"palliative_service":random.choice([True,True,False]),"genetic_counseling":random.choice([True,True,False]),"psychosocial_support":random.choice([True,True,False]),"nutrition_service":random.choice([True,True,False]),"home_care":random.choice([True,False]),"telehealth":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"accepted_insurers":random.sample(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Saudi Enaya"],k=random.randint(1,4)),"consultation_fee":round(random.uniform(250,800),2),"follow_up_fee":round(random.uniform(120,350),2),"chemo_session_from":round(random.uniform(2500,9000),2),"opening_hours":random.choice(["08:00-20:00","09:00-21:00","08:30-18:00","San-Thu 08:00-18:00"]),"staff_count":random.randint(10,120),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1200),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","Infusion center","Clinical trials","Genetic counseling","Psychosocial support"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Oncologist")
    def generate_oncologist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an oncologist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``oncologist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``patients_treated``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Oncologist |
        """
        clinic=clinic or self.generate_oncology_clinic(); name=name or self._person()
        record={"oncologist_id":f"oncd_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Medical Oncology","Radiation Oncology","Surgical Oncology","Hematology","Pediatric Oncology","Palliative Care","Immunotherapy","Genetic Oncology"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Medical Oncology Fellowship","ESMO Certification","Radiation Oncology Fellowship","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"patients_treated":random.randint(50,4000),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",350.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","on_leave","training","inactive"]),"notes":random.choice(["","Immunotherapy specialist","Bilingual","Breast cancer expert","Palliative care"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Oncology Patient")
    def generate_oncology_patient(self,clinic=None,name=None,cancer_type=None,stage=None,status=None,overrides=None):
        """Generates a patient profile with cancer type, stage, performance status, history and contact details.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``cancer_type`` (default ``None``): Optional cancer type override; a realistic value is chosen when omitted.
        - ``stage`` (default ``None``): Optional stage value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``cancer_type``, ``cancer_stage``, ``diagnosis_date``, ``performance_status``, ``biomarkers``, ``treatment_history``, ``current_treatment``, ``allergies``, ``smoker``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Oncology Patient |
        """
        clinic=clinic or self.generate_oncology_clinic(); name=name or self._person(); cancer_type=cancer_type or random.choice(self.CANCER_TYPES); st=stage or random.choice(self.STAGES)
        record={"patient_id":f"oncp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(20,88),"gender":random.choice(["Male","Female"]),"cancer_type":cancer_type,"cancer_stage":st,"diagnosis_date":self._date_from_days(-random.randint(0,365)).isoformat(),"performance_status":random.choice(["ECOG 0","ECOG 1","ECOG 2","ECOG 3","Karnofsky 80","Karnofsky 60"]),"biomarkers":random.sample(["ER+","PR+","HER2+","EGFR+","PD-L1 high","BRCA1","BCR-ABL","KRAS"],k=random.randint(0,3)),"treatment_history":random.sample(self.TREATMENTS,k=random.randint(0,3)),"current_treatment":random.choice(self.TREATMENTS+["None"]),"allergies":random.sample(["Penicillin","Platinum","Taxane","Latex","Contrast dye","None"],k=random.randint(1,2)),"smoker":random.choice([True,False]),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","in_treatment","follow_up","remission","palliative"]),"notes":random.choice(["","Clinical trial candidate","Needs psychosocial support","Family meeting scheduled","Nutrition referral"])}
        record["stage_number"]= 4 if st=="Stage IV" else (3 if st=="Stage III" else (2 if st=="Stage II" else (1 if st=="Stage I" else 0)))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Oncology Consultation")
    def generate_oncology_consultation(self,clinic=None,patient=None,oncologist=None,cancer_type=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``oncologist`` (default ``None``): Optional oncologist value; the default or a generated value is used when omitted.
        - ``cancer_type`` (default ``None``): Optional cancer type override; a realistic value is chosen when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``oncologist_id``, ``oncologist_name``, ``date``, ``duration_minutes``, ``cancer_type``, ``diagnosis``, ``recommended_treatment``, ``treatment_intent``, ``clinical_trial_discussed``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``oncologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Oncology Consultation |
        """
        clinic=clinic or self.generate_oncology_clinic(); patient=patient or self.generate_oncology_patient(clinic=clinic); oncologist=oncologist or self.generate_oncologist(clinic=clinic); cancer_type=cancer_type or patient.get("cancer_type") or random.choice(self.CANCER_TYPES); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([20,30,45,60]); fee=float(oncologist.get("consultation_fee",clinic.get("consultation_fee",350.0))); vat=round(fee*0.15,2)
        record={"consultation_id":f"oncc_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"oncologist_id":oncologist.get("oncologist_id"),"oncologist_name":oncologist.get("name"),"date":day.isoformat(),"duration_minutes":dur,"cancer_type":cancer_type,"diagnosis":random.choice(["Confirmed "+cancer_type,"Suspected "+cancer_type,"Recurrent "+cancer_type]),"recommended_treatment":random.choice(clinic.get("treatments",self.TREATMENTS)),"treatment_intent":random.choice(["Curative","Adjuvant","Neoadjuvant","Palliative","Surveillance"]),"clinical_trial_discussed":random.choice([True,False]),"follow_up_weeks":random.choice([2,4,6,8,12]),"next_follow_up_date":(day+timedelta(weeks=random.choice([2,4,6,8,12]))).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"oncologist":oncologist,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Tests ordered","Treatment plan discussed","Family meeting","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Oncology Diagnostic Test")
    def generate_oncology_diagnostic_test(self,clinic=None,patient=None,oncologist=None,test_name=None,test_date=None,status=None,overrides=None):
        """Generates a diagnostic test with result value, flag, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``oncologist`` (default ``None``): Optional oncologist value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``oncologist_id``, ``oncologist_name``, ``test_name``, ``date``, ``value``, ``unit``, ``reference_range``, ``flag``, ``abnormal``, ``result_summary``, ``report_ready``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``oncologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Oncology Diagnostic Test |
        """
        clinic=clinic or self.generate_oncology_clinic(); patient=patient or self.generate_oncology_patient(clinic=clinic); oncologist=oncologist or self.generate_oncologist(clinic=clinic); test_name=test_name or random.choice(["CT Scan","MRI","PET Scan","Biopsy","Blood Count","Tumor Markers","Genetic Test","Ultrasound"]); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); base=round(random.uniform(300,4500),2) if test_name in ("CT Scan","MRI","PET Scan","Biopsy","Genetic Test") else round(random.uniform(80,450),2); cost=round(base,2); vat=round(cost*0.15,2); value=round(random.uniform(0.5,250.0),2)
        record={"test_id":f"onct_{secrets.token_hex(4)}","test_code":f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"oncologist_id":oncologist.get("oncologist_id"),"oncologist_name":oncologist.get("name"),"test_name":test_name,"date":day.isoformat(),"value":value,"unit":random.choice(["ng/mL","IU/L","cells/uL","mm","%"]),"reference_range":random.choice(["0-5","0-35","4-10","0.5-5.0"]),"flag":random.choice(["Normal","Normal","High","Low","Critical"]),"abnormal":random.choice([False,False,True]),"result_summary":random.choice(["No evidence of disease","Stable disease","Partial response","Progressive disease","Needs correlation"]),"report_ready":random.choice([True,True,False]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"oncologist":oncologist,"currency":"SAR","status":status or random.choice(["ordered","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Report sent","Tumor board review","Compare with prior scan","Urgent review"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Oncology Treatment Plan")
    def generate_oncology_treatment_plan(self,clinic=None,patient=None,oncologist=None,consultation=None,plan_name=None,start_date=None,cycles=None,status=None,overrides=None):
        """Generates a treatment plan with cycles, goals, cost, discount, VAT, total and remaining cycles.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``oncologist`` (default ``None``): Optional oncologist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``cycles`` (default ``None``): Optional cycles value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``oncologist_id``, ``oncologist_name``, ``consultation_id``, ``cancer_type``, ``plan_name``, ``start_date``, ``end_date``, ``cycles_included``, ``cycles_completed``, ``cycles_remaining``, ``cycle_interval_weeks``, ``goals``, ``supportive_care``, ``per_cycle_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``oncologist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Oncology Treatment Plan |
        """
        clinic=clinic or self.generate_oncology_clinic(); patient=patient or self.generate_oncology_patient(clinic=clinic); oncologist=oncologist or self.generate_oncologist(clinic=clinic); consultation=consultation or self.generate_oncology_consultation(clinic=clinic,patient=patient,oncologist=oncologist); plan_name=plan_name or random.choice(["ACT Protocol","FOLFOX","Carboplatin-Paclitaxel","Immunotherapy Plan","Radiation Plan","Hormone Therapy","Targeted Therapy","Palliative Plan"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); cyc=int(cycles) if cycles is not None else random.choice([2,4,6,8,12]); per=round(random.uniform(2200,9000),2); sub=round(per*cyc,2); dp=10 if cyc>=6 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"oncpl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"oncologist_id":oncologist.get("oncologist_id"),"oncologist_name":oncologist.get("name"),"consultation_id":consultation.get("consultation_id"),"cancer_type":consultation.get("cancer_type"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=cyc*2)).isoformat(),"cycles_included":cyc,"cycles_completed":random.randint(0,cyc),"cycles_remaining":0,"cycle_interval_weeks":random.choice([2,3,4]),"goals":random.sample(["Tumor shrinkage","Disease control","Symptom relief","Remission","Quality of life","Prevent recurrence"],k=random.randint(2,4)),"supportive_care":random.sample(["Anti-nausea","Pain management","Nutrition","Psychosocial support","Physiotherapy"],k=random.randint(1,3)),"per_cycle_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([2,4,6]))).isoformat(),"clinic":clinic,"patient":patient,"oncologist":oncologist,"consultation":consultation,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Port placed","Baseline imaging done","Supportive care plan","Tumor board approved"])}
        record["cycles_remaining"]=max(0,cyc-int(record["cycles_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Chemotherapy Session")
    def generate_chemotherapy_session(self,clinic=None,patient=None,oncologist=None,plan=None,session_date=None,duration_hours=None,cycle_number=None,status=None,overrides=None):
        """Generates a chemotherapy session with drugs, cycle, chair, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``oncologist`` (default ``None``): Optional oncologist value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_hours`` (default ``None``): Optional duration in hours.
        - ``cycle_number`` (default ``None``): Optional cycle number value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``oncologist_id``, ``oncologist_name``, ``plan_id``, ``date``, ``start_time``, ``duration_hours``, ``cycle_number``, ``chair_number``, ``drugs``, ``antiemetic_given``, ``premedication_given``, ``bloods_checked``, ``adverse_reaction``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``oncologist``, ``plan``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Chemotherapy Session |
        """
        clinic=clinic or self.generate_oncology_clinic(); patient=patient or self.generate_oncology_patient(clinic=clinic); oncologist=oncologist or self.generate_oncologist(clinic=clinic); plan=plan or self.generate_oncology_treatment_plan(clinic=clinic,patient=patient,oncologist=oncologist); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); hrs=float(duration_hours) if duration_hours is not None else random.choice([2,3,4,6,8]); cyc=int(cycle_number) if cycle_number is not None else random.randint(1,max(1,int(plan.get("cycles_included",6) or 6))); cost=round(float(plan.get("per_cycle_fee",3500.0)),2); vat=round(cost*0.15,2)
        record={"session_id":f"oncch_{secrets.token_hex(4)}","session_code":f"CHEMO-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"oncologist_id":oncologist.get("oncologist_id"),"oncologist_name":oncologist.get("name"),"plan_id":plan.get("plan_id"),"date":day.isoformat(),"start_time":random.choice(["07:30","08:30","09:30","10:30","12:00"]),"duration_hours":hrs,"cycle_number":cyc,"chair_number":random.choice(["Chair 1","Chair 2","Chair 3","Chair 4","Bed 1","Day Care 1"]),"drugs":random.sample(["Carboplatin","Paclitaxel","Doxorubicin","Cyclophosphamide","5-FU","Oxaliplatin","Rituximab","Trastuzumab","Pembrolizumab"],k=random.randint(2,4)),"antiemetic_given":random.choice([True,True,True]),"premedication_given":random.choice([True,True,True]),"bloods_checked":random.choice([True,True,True,False]),"adverse_reaction":random.choice(["None","None","None","Mild nausea","Fatigue","Infusion reaction"]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"oncologist":oncologist,"plan":plan,"currency":"SAR","status":status or random.choice(["scheduled","scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Tolerance good","Anti-nausea given","Next cycle scheduled","Monitor bloods"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Oncology Laboratory Result")
    def generate_oncology_laboratory_result(self,clinic=None,patient=None,oncologist=None,test_name=None,result_date=None,status=None,overrides=None):
        """Generates a lab result with value, flag, criticality, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``oncologist`` (default ``None``): Optional oncologist value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``result_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``lab_id``, ``lab_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``oncologist_id``, ``oncologist_name``, ``test_name``, ``date``, ``value``, ``unit``, ``reference_range``, ``flag``, ``critical``, ``notified_doctor``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``oncologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Oncology Laboratory Result |
        """
        clinic=clinic or self.generate_oncology_clinic(); patient=patient or self.generate_oncology_patient(clinic=clinic); oncologist=oncologist or self.generate_oncologist(clinic=clinic); test_name=test_name or random.choice(["CBC","WBC","Hemoglobin","Platelets","Creatinine","Liver Function","Tumor Marker","CRP","Electrolytes"]); day=date.fromisoformat(str(result_date)) if result_date else self._date_from_days(0); val=round(random.uniform(0.5,200.0),2); flag=random.choice(["Normal","Normal","High","Low","Critical"]); cost=round(random.uniform(60,500),2); vat=round(cost*0.15,2)
        record={"lab_id":f"onclab_{secrets.token_hex(4)}","lab_code":f"LAB-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"oncologist_id":oncologist.get("oncologist_id"),"oncologist_name":oncologist.get("name"),"test_name":test_name,"date":day.isoformat(),"value":val,"unit":random.choice(["g/dL","K/uL","mg/dL","U/L","ng/mL","mmol/L"]),"reference_range":random.choice(["4.0-11.0","12-16","150-400","0.6-1.2","0-35","135-145"]),"flag":flag,"critical":flag=="Critical","notified_doctor":random.choice([True,True,False]) if flag=="Critical" else False,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"oncologist":oncologist,"currency":"SAR","status":status or random.choice(["ordered","completed","completed","completed","reviewed"]),"notes":random.choice(["","Within expected range","Repeat before next cycle","Doctor notified","Reviewed"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Oncology Appointment")
    def generate_oncology_appointment(self,clinic=None,patient=None,oncologist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``oncologist`` (default ``None``): Optional oncologist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``oncologist_id``, ``oncologist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``transport_needed``, ``clinic``, ``patient``, ``oncologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Oncology Appointment |
        """
        clinic=clinic or self.generate_oncology_clinic(); patient=patient or self.generate_oncology_patient(clinic=clinic); oncologist=oncologist or self.generate_oncologist(clinic=clinic); apt_type=appointment_type or random.choice(["Consultation","Follow-up","Chemotherapy","Blood Test","Imaging","Radiation Planning","Palliative Review","Telehealth"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60]); fee=float(clinic.get("consultation_fee",350.0)) if apt_type in ("Consultation","Telehealth") else float(clinic.get("follow_up_fee",200.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"onca_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"oncologist_id":oncologist.get("oncologist_id"),"oncologist_name":oncologist.get("name"),"appointment_type":apt_type,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","Infusion Unit","Imaging","Lab","Telehealth"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"transport_needed":random.choice([True,False]),"clinic":clinic,"patient":patient,"oncologist":oncologist,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Bring reports","Transport arranged","Telehealth link sent","Follow-up review"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Oncology Clinic Invoice")
    def generate_oncology_clinic_invoice(self,clinic=None,consultation=None,diagnostic_test=None,treatment_plan=None,chemo_session=None,laboratory_result=None,appointment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled oncology invoice from consultations, tests, plans, sessions, labs and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``diagnostic_test`` (default ``None``): Optional diagnostic test value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``chemo_session`` (default ``None``): Optional chemo session value; the default or a generated value is used when omitted.
        - ``laboratory_result`` (default ``None``): Optional laboratory result value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Oncology Clinic Invoice |
        """
        clinic=clinic or self.generate_oncology_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('cancer_type','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if diagnostic_test: items.append({"description":f"Diagnostic test: {diagnostic_test.get('test_name','')}","quantity":1,"unit_price":float(diagnostic_test.get("cost",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if chemo_session: items.append({"description":f"Chemotherapy cycle {chemo_session.get('cycle_number','')}","quantity":1,"unit_price":float(chemo_session.get("cost",0.0))})
        if laboratory_result: items.append({"description":f"Lab: {laboratory_result.get('test_name','')}","quantity":1,"unit_price":float(laboratory_result.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if not items: items.append({"description":"Oncology consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",350.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"onci_{secrets.token_hex(4)}","invoice_number":f"INV-ONC-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Treatment plan included","Chemo session included"])}
        return self._merge_overrides(record,overrides)
