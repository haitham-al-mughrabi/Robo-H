import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class PulmonologyClinicDataGenerator:
    """Robot Framework library for pulmonology-clinic test data: clinics, pulmonologists, patients, consultations, tests, treatment plans, procedures, prescriptions, appointments and invoices.

    Generators are dynamic, derive severity levels from oxygen saturation, test flags, treatment plan totals, procedure and prescription totals, appointment fees and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Pulmonology Clinic | city=Riyadh |
    | ${patient}= | Generate Pulmonology Patient | condition=Asthma | severity_score=6 |
    | ${plan}= | Generate Pulmonology Treatment Plan | weeks=12 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CONDITIONS=["Asthma","COPD","Pneumonia","Bronchitis","Sleep Apnea","Pulmonary Fibrosis","Tuberculosis","Cystic Fibrosis","Lung Cancer","Pleural Effusion","Allergic Rhinitis","Chronic Cough","Pulmonary Embolism","Sarcoidosis"]
    TESTS=["Spirometry","Chest X-Ray","CT Chest","Sleep Study","Pulse Oximetry","Arterial Blood Gas","Sputum Culture","Allergy Panel","Bronchoscopy","Methacholine Challenge","DLCO","6-Minute Walk","Peak Flow","Mantoux Test"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Pulmo Care Clinic","Al Noor Pulmonology","Lung Health Center","Crescent Pulmonology","BreathEasy Clinic","Sleep & Lung Center","Respiratory Care","Airway Clinic"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(PulmonologyClinicDataGenerator.NAMES)} {random.choice(PulmonologyClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Pulmonology Conditions")
    def get_pulmonology_conditions(self):
        """Returns supported pulmonology conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pulmonology Conditions |
        """
        return list(self.CONDITIONS)
    @keyword("Get Pulmonology Tests")
    def get_pulmonology_tests(self):
        """Returns supported pulmonology tests.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pulmonology Tests |
        """
        return list(self.TESTS)
    @keyword("Generate Pulmonology Clinic")
    def generate_pulmonology_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates a pulmonology clinic with specialists, labs, pulmonary function lab, sleep lab and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``pulmonologists_count``, ``consultation_rooms``, ``pft_lab``, ``sleep_lab_beds``, ``bronchoscopy_suite``, ``oxygen_therapy``, ``smoking_cessation``, ``pulmonary_rehab``, ``pediatric_pulmonology``, ``conditions_treated``, ``tests_available``, ``telehealth``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``test_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pulmonology Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"pulc_{secrets.token_hex(4)}","clinic_code":f"PUL-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@pulmonology.example.sa","website":f"https://www.pulmo_{secrets.token_hex(2)}.example.sa","pulmonologists_count":random.randint(1,15),"consultation_rooms":random.randint(2,14),"pft_lab":random.choice([True,True,False]),"sleep_lab_beds":random.randint(0,8),"bronchoscopy_suite":random.choice([True,True,False]),"oxygen_therapy":random.choice([True,True,False]),"smoking_cessation":random.choice([True,True,False]),"pulmonary_rehab":random.choice([True,True,False]),"pediatric_pulmonology":random.choice([True,True,False]),"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(6,11)),"tests_available":random.sample(self.TESTS,k=random.randint(6,11)),"telehealth":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"accepted_insurers":random.sample(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Saudi Enaya"],k=random.randint(1,4)),"consultation_fee":round(random.uniform(250,800),2),"follow_up_fee":round(random.uniform(120,350),2),"test_from":round(random.uniform(150,600),2),"opening_hours":random.choice(["09:00-21:00","10:00-22:00","09:00-18:00","Sun-Thu 09:00-19:00"]),"staff_count":random.randint(8,140),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1500),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","PFT lab","Sleep study","Smoking cessation","Pulmonary rehab"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pulmonologist")
    def generate_pulmonologist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a pulmonologist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``pulmonologist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``patients_treated``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pulmonologist |
        """
        clinic=clinic or self.generate_pulmonology_clinic(); name=name or self._person()
        record={"pulmonologist_id":f"puld_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Asthma","COPD","Sleep Medicine","Interventional Pulmonology","Lung Cancer","Pulmonary Fibrosis","Pediatric Pulmonology","Critical Care","Tuberculosis"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Pulmonology Fellowship","Sleep Medicine Certification","Bronchoscopy Certification","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"patients_treated":random.randint(50,4500),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",400.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","on_leave","training","inactive"]),"notes":random.choice(["","Asthma specialist","Sleep expert","Bilingual","Bronchoscopy expert"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pulmonology Patient")
    def generate_pulmonology_patient(self,clinic=None,name=None,condition=None,severity_score=None,status=None,overrides=None):
        """Generates a patient with condition, severity level, lung function, oxygen saturation and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``severity_score`` (default ``None``): Optional severity score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``severity_score``, ``severity_level``, ``fev1_percent``, ``fvc_percent``, ``oxygen_saturation_percent``, ``respiratory_rate``, ``smoker``, ``smoking_pack_years``, ``oxygen_therapy``, ``inhaler_use``, ``sleep_apnea``, ``allergies``, ``family_history``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pulmonology Patient |
        """
        clinic=clinic or self.generate_pulmonology_clinic(); name=name or self._person(); cond=condition or random.choice(self.CONDITIONS); sev=float(severity_score) if severity_score is not None else round(random.uniform(1,10),1); level="Mild" if sev<=3 else ("Moderate" if sev<=6 else ("Severe" if sev<=8 else "Very Severe"))
        record={"patient_id":f"pulp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(2,90),"gender":random.choice(["Male","Female"]),"primary_condition":cond,"conditions":random.sample(self.CONDITIONS,k=random.randint(1,3)),"severity_score":sev,"severity_level":level,"fev1_percent":random.randint(25,110),"fvc_percent":random.randint(35,115),"oxygen_saturation_percent":random.randint(82,100),"respiratory_rate":random.randint(12,32),"smoker":random.choice([True,True,False]),"smoking_pack_years":random.randint(0,60),"oxygen_therapy":sev>8,"inhaler_use":random.choice([True,True,False]),"sleep_apnea":cond=="Sleep Apnea" or random.choice([False,False,True]),"allergies":random.sample(["Dust","Pollen","Penicillin","Latex","None"],k=random.randint(1,2)),"family_history":random.choice([True,False]),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","in_treatment","follow_up","stable","flare","discharged"]),"notes":random.choice(["","Inhaler technique reviewed","PFT scheduled","Oxygen assessment","Smoking cessation referral"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pulmonology Consultation")
    def generate_pulmonology_consultation(self,clinic=None,patient=None,pulmonologist=None,condition=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``pulmonologist`` (default ``None``): Optional pulmonologist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``pulmonologist_id``, ``pulmonologist_name``, ``date``, ``duration_minutes``, ``condition``, ``diagnosis``, ``recommended_tests``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``pulmonologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pulmonology Consultation |
        """
        clinic=clinic or self.generate_pulmonology_clinic(); patient=patient or self.generate_pulmonology_patient(clinic=clinic); doc=pulmonologist or self.generate_pulmonologist(clinic=clinic); cond=condition or patient.get("primary_condition") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45]); fee=float(doc.get("consultation_fee",clinic.get("consultation_fee",400.0))); vat=round(fee*0.15,2); weeks=random.choice([2,4,6,8,12])
        record={"consultation_id":f"pulc2_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"pulmonologist_id":doc.get("pulmonologist_id"),"pulmonologist_name":doc.get("name"),"date":day.isoformat(),"duration_minutes":dur,"condition":cond,"diagnosis":random.choice(["Confirmed "+cond,"Suspected "+cond,"Acute "+cond,"Chronic "+cond]),"recommended_tests":random.sample(clinic.get("tests_available",self.TESTS),k=min(len(clinic.get("tests_available",self.TESTS)), random.randint(1,4))),"plan":random.choice(["Inhalers","Oral Medication","Oxygen Therapy","Pulmonary Rehab","Bronchoscopy","Sleep Study","Smoking Cessation","Observation"]),"follow_up_weeks":weeks,"next_follow_up_date":(day+timedelta(weeks=weeks)).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"pulmonologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Inhaler technique taught","PFT ordered","Oxygen sat checked","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pulmonology Test")
    def generate_pulmonology_test(self,clinic=None,patient=None,pulmonologist=None,test_name=None,test_date=None,status=None,overrides=None):
        """Generates a pulmonology test with value, flag, criticality, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``pulmonologist`` (default ``None``): Optional pulmonologist value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``pulmonologist_id``, ``pulmonologist_name``, ``test_name``, ``date``, ``value``, ``unit``, ``reference_range``, ``flag``, ``critical``, ``notified_doctor``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``pulmonologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pulmonology Test |
        """
        clinic=clinic or self.generate_pulmonology_clinic(); patient=patient or self.generate_pulmonology_patient(clinic=clinic); doc=pulmonologist or self.generate_pulmonologist(clinic=clinic); test=test_name or random.choice(clinic.get("tests_available",self.TESTS)); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); val=round(random.uniform(20,120),2); flag=random.choice(["Normal","Normal","High","Low","Positive","Critical"]); cost=round(float(clinic.get("test_from",250.0))*random.uniform(0.8,1.8),2); vat=round(cost*0.15,2)
        record={"test_id":f"pult_{secrets.token_hex(4)}","test_code":f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"pulmonologist_id":doc.get("pulmonologist_id"),"pulmonologist_name":doc.get("name"),"test_name":test,"date":day.isoformat(),"value":val,"unit":random.choice(["mmHg","PaO2","PaCO2","% predicted","Liters","m","CFU/mL"]),"reference_range":random.choice(["80-100","35-45","80-120","<10","Negative","400-700"]),"flag":flag,"critical":flag=="Critical","notified_doctor":random.choice([True,True,False]) if flag=="Critical" else False,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"pulmonologist":doc,"currency":"SAR","status":status or random.choice(["ordered","completed","completed","completed","reviewed"]),"notes":random.choice(["","Spirometry done","Oxygen level reviewed","Doctor notified","Repeat next year"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pulmonology Treatment Plan")
    def generate_pulmonology_treatment_plan(self,clinic=None,patient=None,pulmonologist=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``pulmonologist`` (default ``None``): Optional pulmonologist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``pulmonologist_id``, ``pulmonologist_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``goals``, ``monitoring``, ``medications``, ``per_visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``pulmonologist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pulmonology Treatment Plan |
        """
        clinic=clinic or self.generate_pulmonology_clinic(); patient=patient or self.generate_pulmonology_patient(clinic=clinic); doc=pulmonologist or self.generate_pulmonologist(clinic=clinic); cons=consultation or self.generate_pulmonology_consultation(clinic=clinic,patient=patient,pulmonologist=doc); plan_name=plan_name or random.choice(["Asthma Control Plan","COPD Management","Smoking Cessation Plan","Pulmonary Rehab","Sleep Apnea Plan","Post-Pneumonia Recovery","Oxygen Therapy Plan","Tuberculosis Program"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([4,6,8,12,16,24]); visits=max(1,(dur+3)//4); per=round(random.uniform(180,600),2); sub=round(per*visits,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"pulpl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"pulmonologist_id":doc.get("pulmonologist_id"),"pulmonologist_name":doc.get("name"),"consultation_id":cons.get("consultation_id"),"condition":cons.get("condition"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"visits_included":visits,"visits_completed":random.randint(0,visits),"visits_remaining":0,"goals":random.sample(["Improve FEV1","Reduce exacerbations","Stop smoking","Improve oxygen saturation","Better sleep","Complete rehab"],k=random.randint(2,4)),"monitoring":random.sample(["Spirometry every 3 months","Peak flow daily","Oxygen saturation","Sleep diary","Smoking log","6-minute walk"],k=random.randint(2,4)),"medications":random.sample(["Salbutamol Inhaler","Fluticasone Inhaler","Tiotropium","Montelukast","Prednisolone","Nicotine Patch"],k=random.randint(1,3)),"per_visit_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([2,4,6]))).isoformat(),"clinic":clinic,"patient":patient,"pulmonologist":doc,"consultation":cons,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Inhaler technique checked","Smoking cessation referral","PFT scheduled","Review in 4 weeks"])}
        record["visits_remaining"]=max(0,visits-int(record["visits_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pulmonology Procedure")
    def generate_pulmonology_procedure(self,clinic=None,patient=None,pulmonologist=None,procedure_type=None,procedure_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a pulmonology procedure with type, sedation, duration, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``pulmonologist`` (default ``None``): Optional pulmonologist value; the default or a generated value is used when omitted.
        - ``procedure_type`` (default ``None``): Optional procedure type override; a realistic value is chosen when omitted.
        - ``procedure_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``pulmonologist_id``, ``pulmonologist_name``, ``procedure_type``, ``date``, ``start_time``, ``duration_minutes``, ``sedation``, ``site``, ``samples_taken``, ``oxygen_support``, ``complications``, ``recovery_minutes``, ``post_procedure_ok``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``pulmonologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pulmonology Procedure |
        """
        clinic=clinic or self.generate_pulmonology_clinic(); patient=patient or self.generate_pulmonology_patient(clinic=clinic); doc=pulmonologist or self.generate_pulmonologist(clinic=clinic); ptype=procedure_type or random.choice(["Bronchoscopy","Thoracentesis","Chest Tube Insertion","Endobronchial Biopsy","Bronchoalveolar Lavage","Sleep Study","Cardiopulmonary Exercise Test","Pleural Tap"]); day=date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([20,30,45,60,90]); cost=round(random.uniform(600,3200),2); vat=round(cost*0.15,2)
        record={"procedure_id":f"pulpr_{secrets.token_hex(4)}","procedure_code":f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"pulmonologist_id":doc.get("pulmonologist_id"),"pulmonologist_name":doc.get("name"),"procedure_type":ptype,"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:30","13:00","14:30","16:00"]),"duration_minutes":dur,"sedation":random.choice(["Local","Moderate","General","None"]),"site":random.choice(["Left lung","Right lung","Pleural space","Airway","Sleep lab"]),"samples_taken":random.choice([True,False]),"oxygen_support":random.choice([True,True,False]),"complications":random.choice(["None","None","None","Minor bleeding"]),"recovery_minutes":random.choice([30,60,90,120]),"post_procedure_ok":random.choice([True,True,False]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"pulmonologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Well tolerated","Recovery stable","Follow-up advised","Samples sent to lab"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pulmonology Prescription")
    def generate_pulmonology_prescription(self,clinic=None,patient=None,pulmonologist=None,medication=None,start_date=None,quantity=None,status=None,overrides=None):
        """Generates a pulmonology prescription with medication, dosage, quantity, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``pulmonologist`` (default ``None``): Optional pulmonologist value; the default or a generated value is used when omitted.
        - ``medication`` (default ``None``): Optional medication value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``pulmonologist_id``, ``pulmonologist_name``, ``medication``, ``start_date``, ``dosage``, ``duration_weeks``, ``quantity``, ``unit_price``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``inhaler_technique_checked``, ``take_with_food``, ``side_effects_explained``, ``review_weeks``, ``clinic``, ``patient``, ``pulmonologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pulmonology Prescription |
        """
        clinic=clinic or self.generate_pulmonology_clinic(); patient=patient or self.generate_pulmonology_patient(clinic=clinic); doc=pulmonologist or self.generate_pulmonologist(clinic=clinic); med=medication or random.choice(["Salbutamol Inhaler","Fluticasone Inhaler","Tiotropium Inhaler","Montelukast 10mg","Prednisolone 20mg","Azithromycin 500mg","Nicotine Patch","Oxygen Concentrator"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); qty=int(quantity) if quantity is not None else random.randint(1,4); unit=round(random.uniform(35,680),2); cost=round(unit*qty,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"pulrx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"pulmonologist_id":doc.get("pulmonologist_id"),"pulmonologist_name":doc.get("name"),"medication":med,"start_date":day.isoformat(),"dosage":random.choice(["2 puffs twice daily","Once daily","Twice daily","Three times daily","At bedtime"]),"duration_weeks":random.choice([1,2,4,8,12]),"quantity":qty,"unit_price":unit,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"inhaler_technique_checked":med.endswith("Inhaler"),"take_with_food":random.choice([True,False]),"side_effects_explained":random.choice([True,True,False]),"review_weeks":random.choice([2,4,6,12]),"clinic":clinic,"patient":patient,"pulmonologist":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Inhaler technique checked","Dosage explained","Review in 4 weeks","Smoking cessation support"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pulmonology Appointment")
    def generate_pulmonology_appointment(self,clinic=None,patient=None,pulmonologist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``pulmonologist`` (default ``None``): Optional pulmonologist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``pulmonologist_id``, ``pulmonologist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``fasting_required``, ``clinic``, ``patient``, ``pulmonologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pulmonology Appointment |
        """
        clinic=clinic or self.generate_pulmonology_clinic(); patient=patient or self.generate_pulmonology_patient(clinic=clinic); doc=pulmonologist or self.generate_pulmonologist(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Follow-up","Spirometry","Sleep Study","Bronchoscopy","Pulmonary Rehab","Telehealth"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60,90]); fee=float(clinic.get("consultation_fee",400.0)) if apt in ("Consultation","Telehealth") else float(clinic.get("follow_up_fee",200.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"pula_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"pulmonologist_id":doc.get("pulmonologist_id"),"pulmonologist_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","PFT Lab","Sleep Lab","Bronchoscopy Suite","Telehealth"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"fasting_required":apt=="Sleep Study","clinic":clinic,"patient":patient,"pulmonologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Bring inhalers","PFT prep advised","Sleep study prep sent","Telehealth link sent"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pulmonology Clinic Invoice")
    def generate_pulmonology_clinic_invoice(self,clinic=None,consultation=None,test=None,treatment_plan=None,procedure=None,prescription=None,appointment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled pulmonology invoice from consultations, tests, plans, procedures, prescriptions and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``test`` (default ``None``): Optional test value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``procedure`` (default ``None``): Optional procedure value; the default or a generated value is used when omitted.
        - ``prescription`` (default ``None``): Optional prescription value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pulmonology Clinic Invoice |
        """
        clinic=clinic or self.generate_pulmonology_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('condition','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if test: items.append({"description":f"Test: {test.get('test_name','')}","quantity":1,"unit_price":float(test.get("cost",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if procedure: items.append({"description":f"Procedure: {procedure.get('procedure_type','')}","quantity":1,"unit_price":float(procedure.get("cost",0.0))})
        if prescription: items.append({"description":f"Prescription: {prescription.get('medication','')}","quantity":1,"unit_price":float(prescription.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if not items: items.append({"description":"Pulmonology consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",400.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"puli_{secrets.token_hex(4)}","invoice_number":f"INV-PUL-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Procedure included","Treatment plan included"])}
        return self._merge_overrides(record,overrides)
