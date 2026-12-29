import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class HematologyClinicDataGenerator:
    """Robot Framework library for hematology-clinic test data: clinics, hematologists, patients, consultations, tests, treatment plans, procedures, prescriptions, appointments and invoices.

    Generators are dynamic, derive severity levels from blood counts, test flags, treatment plan totals, procedure and prescription totals, appointment fees and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Hematology Clinic | city=Riyadh |
    | ${patient}= | Generate Hematology Patient | condition=Anemia | severity_score=6 |
    | ${plan}= | Generate Hematology Treatment Plan | weeks=12 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CONDITIONS=["Iron Deficiency Anemia","Thalassemia","Sickle Cell Disease","Leukemia","Lymphoma","Multiple Myeloma","Hemophilia","Thrombocytopenia","Polycythemia","Aplastic Anemia","Vitamin B12 Deficiency","Clotting Disorder","Neutropenia","Myelodysplastic Syndrome"]
    TESTS=["CBC","Peripheral Smear","Iron Studies","Ferritin","Hemoglobin Electrophoresis","Bone Marrow Biopsy","Coagulation Panel","Vitamin B12","Folate","LDH","Flow Cytometry","Lymph Node Biopsy","Reticulocyte Count","Direct Coombs Test"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Hematology Care Clinic","Al Noor Hematology","Blood Health Center","Crescent Hematology","Bone Marrow Clinic","Blood & Immunity Center","Hematology Plus","ClearBlood Clinic"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(HematologyClinicDataGenerator.NAMES)} {random.choice(HematologyClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Hematology Conditions")
    def get_hematology_conditions(self):
        """Returns supported hematology conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Hematology Conditions |
        """
        return list(self.CONDITIONS)
    @keyword("Get Hematology Tests")
    def get_hematology_tests(self):
        """Returns supported hematology tests.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Hematology Tests |
        """
        return list(self.TESTS)
    @keyword("Generate Hematology Clinic")
    def generate_hematology_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates a hematology clinic with specialists, labs, infusion chairs, services and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``hematologists_count``, ``consultation_rooms``, ``infusion_chairs``, ``bone_marrow_suite``, ``conditions_treated``, ``tests_available``, ``blood_transfusion``, ``apheresis``, ``coagulation_lab``, ``flow_cytometry``, ``telehealth``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``test_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hematology Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"hemc_{secrets.token_hex(4)}","clinic_code":f"HEM-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@hematology.example.sa","website":f"https://www.hematology_{secrets.token_hex(2)}.example.sa","hematologists_count":random.randint(1,15),"consultation_rooms":random.randint(2,14),"infusion_chairs":random.randint(0,20),"bone_marrow_suite":random.choice([True,True,False]),"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(6,11)),"tests_available":random.sample(self.TESTS,k=random.randint(6,11)),"blood_transfusion":random.choice([True,True,False]),"apheresis":random.choice([True,False]),"coagulation_lab":random.choice([True,True,False]),"flow_cytometry":random.choice([True,True,False]),"telehealth":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"accepted_insurers":random.sample(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Saudi Enaya"],k=random.randint(1,4)),"consultation_fee":round(random.uniform(250,800),2),"follow_up_fee":round(random.uniform(120,350),2),"test_from":round(random.uniform(100,500),2),"opening_hours":random.choice(["09:00-21:00","10:00-22:00","09:00-18:00","Sun-Thu 09:00-19:00"]),"staff_count":random.randint(8,140),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1500),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","Infusion suite","Coagulation lab","Bone marrow biopsy","Insurance accepted"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hematologist")
    def generate_hematologist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a hematologist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``hematologist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``patients_treated``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hematologist |
        """
        clinic=clinic or self.generate_hematology_clinic(); name=name or self._person()
        record={"hematologist_id":f"hemd_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Anemia","Leukemia","Lymphoma","Myeloma","Bleeding Disorders","Pediatric Hematology","Bone Marrow Transplant","Coagulation"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Hematology Fellowship","Bone Marrow Certification","Coagulation Certification","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"patients_treated":random.randint(50,4500),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",400.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","in_lab","on_leave","training","inactive"]),"notes":random.choice(["","Leukemia specialist","Bone marrow expert","Bilingual","Infusion clinic"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hematology Patient")
    def generate_hematology_patient(self,clinic=None,name=None,condition=None,severity_score=None,status=None,overrides=None):
        """Generates a patient with condition, severity level, blood counts, symptoms and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``severity_score`` (default ``None``): Optional severity score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``severity_score``, ``severity_level``, ``hemoglobin_g_dl``, ``wbc_k_ul``, ``platelets_k_ul``, ``ferritin_ng_ml``, ``vitamin_b12_pg_ml``, ``inr``, ``blood_type``, ``symptoms``, ``transfusion_history``, ``family_history``, ``allergies``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hematology Patient |
        """
        clinic=clinic or self.generate_hematology_clinic(); name=name or self._person(); cond=condition or random.choice(self.CONDITIONS); sev=float(severity_score) if severity_score is not None else round(random.uniform(1,10),1); level="Mild" if sev<=3 else ("Moderate" if sev<=6 else ("Severe" if sev<=8 else "Very Severe"))
        record={"patient_id":f"hemp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(2,90),"gender":random.choice(["Male","Female"]),"primary_condition":cond,"conditions":random.sample(self.CONDITIONS,k=random.randint(1,3)),"severity_score":sev,"severity_level":level,"hemoglobin_g_dl":round(random.uniform(5.5,17.0),1),"wbc_k_ul":round(random.uniform(1.0,45.0),1),"platelets_k_ul":random.randint(20,650),"ferritin_ng_ml":round(random.uniform(5,400),1),"vitamin_b12_pg_ml":random.randint(100,900),"inr":round(random.uniform(0.8,3.5),2),"blood_type":random.choice(["A+","A-","B+","B-","O+","O-","AB+","AB-"]),"symptoms":random.sample(["Fatigue","Pallor","Bruising","Fever","Shortness of breath","Dizziness","Bleeding"],k=random.randint(1,4)),"transfusion_history":random.choice([True,False]),"family_history":random.choice([True,False]),"allergies":random.sample(["Penicillin","Sulfa","Latex","Blood products","None"],k=random.randint(1,2)),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","in_treatment","follow_up","stable","critical","discharged"]),"notes":random.choice(["","Transfusion planned","Bone marrow biopsy advised","Iron therapy started","Hematology review"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hematology Consultation")
    def generate_hematology_consultation(self,clinic=None,patient=None,hematologist=None,condition=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``hematologist`` (default ``None``): Optional hematologist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``hematologist_id``, ``hematologist_name``, ``date``, ``duration_minutes``, ``condition``, ``diagnosis``, ``recommended_tests``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``hematologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hematology Consultation |
        """
        clinic=clinic or self.generate_hematology_clinic(); patient=patient or self.generate_hematology_patient(clinic=clinic); doc=hematologist or self.generate_hematologist(clinic=clinic); cond=condition or patient.get("primary_condition") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45]); fee=float(doc.get("consultation_fee",clinic.get("consultation_fee",400.0))); vat=round(fee*0.15,2); weeks=random.choice([2,4,6,8,12])
        record={"consultation_id":f"hemc2_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"hematologist_id":doc.get("hematologist_id"),"hematologist_name":doc.get("name"),"date":day.isoformat(),"duration_minutes":dur,"condition":cond,"diagnosis":random.choice(["Confirmed "+cond,"Suspected "+cond,"Severe "+cond,"Stable "+cond]),"recommended_tests":random.sample(clinic.get("tests_available",self.TESTS),k=min(len(clinic.get("tests_available",self.TESTS)), random.randint(1,4))),"plan":random.choice(["Iron Therapy","Vitamin Replacement","Observation","Bone Marrow Biopsy","Transfusion","Medication","Chemotherapy Referral","Coagulation Management"]),"follow_up_weeks":weeks,"next_follow_up_date":(day+timedelta(weeks=weeks)).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"hematologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","CBC ordered","Bone marrow discussed","Transfusion planned","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hematology Test")
    def generate_hematology_test(self,clinic=None,patient=None,hematologist=None,test_name=None,test_date=None,status=None,overrides=None):
        """Generates a hematology test with value, flag, criticality, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``hematologist`` (default ``None``): Optional hematologist value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``hematologist_id``, ``hematologist_name``, ``test_name``, ``date``, ``value``, ``unit``, ``reference_range``, ``flag``, ``critical``, ``notified_doctor``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``hematologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hematology Test |
        """
        clinic=clinic or self.generate_hematology_clinic(); patient=patient or self.generate_hematology_patient(clinic=clinic); doc=hematologist or self.generate_hematologist(clinic=clinic); test=test_name or random.choice(clinic.get("tests_available",self.TESTS)); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); val=round(random.uniform(0.5,250.0),2); flag=random.choice(["Normal","Normal","High","Low","Positive","Critical"]); cost=round(float(clinic.get("test_from",180.0))*random.uniform(0.8,1.8),2); vat=round(cost*0.15,2)
        record={"test_id":f"hemt_{secrets.token_hex(4)}","test_code":f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"hematologist_id":doc.get("hematologist_id"),"hematologist_name":doc.get("name"),"test_name":test,"date":day.isoformat(),"value":val,"unit":random.choice(["g/dL","K/uL","ng/mL","pg/mL","seconds","%","UU"]),"reference_range":random.choice(["12-16","4-11","150-450","30-300","0.8-1.2","<1.0"]),"flag":flag,"critical":flag=="Critical","notified_doctor":random.choice([True,True,False]) if flag=="Critical" else False,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"hematologist":doc,"currency":"SAR","status":status or random.choice(["ordered","completed","completed","completed","reviewed"]),"notes":random.choice(["","Sample collected","Doctor notified","Repeat in 2 weeks","Compare with baseline"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hematology Treatment Plan")
    def generate_hematology_treatment_plan(self,clinic=None,patient=None,hematologist=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``hematologist`` (default ``None``): Optional hematologist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``hematologist_id``, ``hematologist_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``goals``, ``monitoring``, ``medications``, ``per_visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``hematologist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hematology Treatment Plan |
        """
        clinic=clinic or self.generate_hematology_clinic(); patient=patient or self.generate_hematology_patient(clinic=clinic); doc=hematologist or self.generate_hematologist(clinic=clinic); cons=consultation or self.generate_hematology_consultation(clinic=clinic,patient=patient,hematologist=doc); plan_name=plan_name or random.choice(["Iron Deficiency Plan","Sickle Cell Plan","Thalassemia Plan","Leukemia Follow-Up","Lymphoma Plan","Coagulation Plan","Transfusion Schedule","Bone Marrow Recovery"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([4,6,8,12,16,24]); visits=max(1,(dur+3)//4); per=round(random.uniform(180,650),2); sub=round(per*visits,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"hempl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"hematologist_id":doc.get("hematologist_id"),"hematologist_name":doc.get("name"),"consultation_id":cons.get("consultation_id"),"condition":cons.get("condition"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"visits_included":visits,"visits_completed":random.randint(0,visits),"visits_remaining":0,"goals":random.sample(["Raise hemoglobin","Normalize WBC","Improve platelets","Prevent bleeding","Reduce transfusions","Achieve remission"],k=random.randint(2,4)),"monitoring":random.sample(["CBC weekly","Ferritin every 3 months","Coagulation panel","Blood smear","Vitamin B12","Liver function"],k=random.randint(2,4)),"medications":random.sample(["Ferrous Sulfate","Folic Acid","Vitamin B12","Hydroxyurea","Eltrombopag","Warfarin"],k=random.randint(1,3)),"per_visit_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([2,4,6]))).isoformat(),"clinic":clinic,"patient":patient,"hematologist":doc,"consultation":cons,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Iron therapy started","CBC monitoring","Vitamin replacement","Review in 4 weeks"])}
        record["visits_remaining"]=max(0,visits-int(record["visits_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hematology Procedure")
    def generate_hematology_procedure(self,clinic=None,patient=None,hematologist=None,procedure_type=None,procedure_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a hematology procedure with type, sedation, duration, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``hematologist`` (default ``None``): Optional hematologist value; the default or a generated value is used when omitted.
        - ``procedure_type`` (default ``None``): Optional procedure type override; a realistic value is chosen when omitted.
        - ``procedure_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``hematologist_id``, ``hematologist_name``, ``procedure_type``, ``date``, ``start_time``, ``duration_minutes``, ``sedation``, ``site``, ``units_transfused``, ``samples_taken``, ``recovery_minutes``, ``post_procedure_ok``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``hematologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hematology Procedure |
        """
        clinic=clinic or self.generate_hematology_clinic(); patient=patient or self.generate_hematology_patient(clinic=clinic); doc=hematologist or self.generate_hematologist(clinic=clinic); ptype=procedure_type or random.choice(["Bone Marrow Biopsy","Blood Transfusion","Platelet Transfusion","Apheresis","Central Line Placement","Intrathecal Chemotherapy","Coagulation Study","Lymph Node Biopsy"]); day=date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([20,30,45,60,90,120]); cost=round(random.uniform(700,4200),2); vat=round(cost*0.15,2)
        record={"procedure_id":f"hempr_{secrets.token_hex(4)}","procedure_code":f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"hematologist_id":doc.get("hematologist_id"),"hematologist_name":doc.get("name"),"procedure_type":ptype,"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:30","13:00","14:30","16:00"]),"duration_minutes":dur,"sedation":random.choice(["Local","Moderate","None"]),"site":random.choice(["Hip bone","Arm vein","Central line","Lymph node","Spine"]),"units_transfused":random.choice([1,2,3]) if "Transfusion" in ptype else 0,"samples_taken":random.choice([True,True,False]),"recovery_minutes":random.choice([30,60,90,120]),"post_procedure_ok":random.choice([True,True,False]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"hematologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Well tolerated","Recovery stable","Sample sent to lab","Follow-up advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hematology Prescription")
    def generate_hematology_prescription(self,clinic=None,patient=None,hematologist=None,medication=None,start_date=None,quantity=None,status=None,overrides=None):
        """Generates a hematology prescription with medication, dosage, quantity, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``hematologist`` (default ``None``): Optional hematologist value; the default or a generated value is used when omitted.
        - ``medication`` (default ``None``): Optional medication value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``hematologist_id``, ``hematologist_name``, ``medication``, ``start_date``, ``dosage``, ``duration_weeks``, ``quantity``, ``unit_price``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``take_with_food``, ``injection_required``, ``blood_monitoring``, ``side_effects_explained``, ``review_weeks``, ``clinic``, ``patient``, ``hematologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hematology Prescription |
        """
        clinic=clinic or self.generate_hematology_clinic(); patient=patient or self.generate_hematology_patient(clinic=clinic); doc=hematologist or self.generate_hematologist(clinic=clinic); med=medication or random.choice(["Ferrous Sulfate 325mg","Folic Acid 5mg","Vitamin B12 Injection","Hydroxyurea 500mg","Eltrombopag 50mg","Warfarin 5mg","Iron Infusion","Prednisolone 20mg"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); qty=int(quantity) if quantity is not None else random.randint(1,6); unit=round(random.uniform(30,560),2); cost=round(unit*qty,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"hemrx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"hematologist_id":doc.get("hematologist_id"),"hematologist_name":doc.get("name"),"medication":med,"start_date":day.isoformat(),"dosage":random.choice(["Once daily","Twice daily","Once weekly","Three times daily","At bedtime"]),"duration_weeks":random.choice([2,4,8,12,24]),"quantity":qty,"unit_price":unit,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"take_with_food":random.choice([True,True,False]),"injection_required":"Injection" in med or "Infusion" in med,"blood_monitoring":med in ("Hydroxyurea 500mg","Warfarin 5mg","Eltrombopag 50mg"),"side_effects_explained":random.choice([True,True,False]),"review_weeks":random.choice([2,4,6,8,12]),"clinic":clinic,"patient":patient,"hematologist":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Take with food","Blood monitoring advised","Dosage explained","Review in 4 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hematology Appointment")
    def generate_hematology_appointment(self,clinic=None,patient=None,hematologist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``hematologist`` (default ``None``): Optional hematologist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``hematologist_id``, ``hematologist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``fasting_required``, ``clinic``, ``patient``, ``hematologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Hematology Appointment |
        """
        clinic=clinic or self.generate_hematology_clinic(); patient=patient or self.generate_hematology_patient(clinic=clinic); doc=hematologist or self.generate_hematologist(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Follow-up","Blood Test","Infusion","Transfusion","Bone Marrow Biopsy","Telehealth"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60,90]); fee=float(clinic.get("consultation_fee",400.0)) if apt in ("Consultation","Telehealth") else float(clinic.get("follow_up_fee",200.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"hema_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"hematologist_id":doc.get("hematologist_id"),"hematologist_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","Infusion Suite","Procedure Room","Lab","Telehealth"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"fasting_required":apt=="Blood Test","clinic":clinic,"patient":patient,"hematologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Fasting advised","Bring medication list","Infusion chair reserved","Telehealth link sent"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Hematology Clinic Invoice")
    def generate_hematology_clinic_invoice(self,clinic=None,consultation=None,test=None,treatment_plan=None,procedure=None,prescription=None,appointment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled hematology invoice from consultations, tests, plans, procedures, prescriptions and appointments.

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
        | ${result}= | Generate Hematology Clinic Invoice |
        """
        clinic=clinic or self.generate_hematology_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('condition','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if test: items.append({"description":f"Test: {test.get('test_name','')}","quantity":1,"unit_price":float(test.get("cost",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if procedure: items.append({"description":f"Procedure: {procedure.get('procedure_type','')}","quantity":1,"unit_price":float(procedure.get("cost",0.0))})
        if prescription: items.append({"description":f"Prescription: {prescription.get('medication','')}","quantity":1,"unit_price":float(prescription.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if not items: items.append({"description":"Hematology consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",400.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"hemi_{secrets.token_hex(4)}","invoice_number":f"INV-HEM-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Procedure included","Treatment plan included"])}
        return self._merge_overrides(record,overrides)
