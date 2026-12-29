import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class EndocrinologyClinicDataGenerator:
    """Robot Framework library for endocrinology-clinic test data: clinics, endocrinologists, patients, consultations, lab tests, treatment plans, appointments, insulin prescriptions, diet plans and invoices.

    Generators are dynamic, derive diabetes control from HbA1c, BMI, lab flags, plan totals, prescription quantities and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Endocrinology Clinic | city=Riyadh |
    | ${patient}= | Generate Endocrine Patient | condition=Diabetes | hba1c=7.8 |
    | ${lab}= | Generate Endocrine Lab Test | test_name=HbA1c |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CONDITIONS=["Type 1 Diabetes","Type 2 Diabetes","Hypothyroidism","Hyperthyroidism","Obesity","PCOS","Osteoporosis","Vitamin D Deficiency","Adrenal Disorder","Pituitary Disorder","Metabolic Syndrome","Gestational Diabetes"]
    TESTS=["HbA1c","Fasting Glucose","TSH","Free T4","Cortisol","Insulin","Vitamin D","Calcium","Testosterone","Estradiol","Lipid Panel","OGTT"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Hormone Health Clinic","Al Noor Endocrinology","Endo Care Center","Metabolic Clinic","Diabetes & Hormones","Thyroid Center","Crescent Endocrine","Balance Clinic"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(EndocrinologyClinicDataGenerator.NAMES)} {random.choice(EndocrinologyClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Endocrine Conditions")
    def get_endocrine_conditions(self):
        """Returns supported endocrine conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Endocrine Conditions |
        """
        return list(self.CONDITIONS)
    @keyword("Get Endocrine Tests")
    def get_endocrine_tests(self):
        """Returns supported endocrine lab tests.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Endocrine Tests |
        """
        return list(self.TESTS)
    @keyword("Generate Endocrinology Clinic")
    def generate_endocrinology_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates an endocrinology clinic with specialists, labs, services, equipment, insurers and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``endocrinologists_count``, ``consultation_rooms``, ``lab_on_site``, ``diabetes_education``, ``dietitian``, ``thyroid_ultrasound``, ``bone_density_scan``, ``insulin_pump_clinic``, ``obesity_clinic``, ``pediatric_endocrinology``, ``gestational_diabetes``, ``conditions_treated``, ``tests``, ``telehealth``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``lab_test_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endocrinology Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"endc_{secrets.token_hex(4)}","clinic_code":f"END-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@endocrinology.example.sa","website":f"https://www.endo_{secrets.token_hex(2)}.example.sa","endocrinologists_count":random.randint(1,15),"consultation_rooms":random.randint(2,14),"lab_on_site":random.choice([True,True,False]),"diabetes_education":random.choice([True,True,False]),"dietitian":random.choice([True,True,False]),"thyroid_ultrasound":random.choice([True,True,False]),"bone_density_scan":random.choice([True,True,False]),"insulin_pump_clinic":random.choice([True,True,False]),"obesity_clinic":random.choice([True,True,False]),"pediatric_endocrinology":random.choice([True,True,False]),"gestational_diabetes":random.choice([True,True,False]),"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(6,10)),"tests":random.sample(self.TESTS,k=random.randint(6,10)),"telehealth":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"accepted_insurers":random.sample(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Saudi Enaya"],k=random.randint(1,4)),"consultation_fee":round(random.uniform(250,750),2),"follow_up_fee":round(random.uniform(120,320),2),"lab_test_from":round(random.uniform(80,350),2),"opening_hours":random.choice(["08:00-20:00","09:00-21:00","08:30-18:00","Sun-Thu 09:00-19:00"]),"staff_count":random.randint(8,100),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1300),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","Diabetes education","Dietitian available","Insulin pump clinic","Thyroid ultrasound"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endocrinologist")
    def generate_endocrinologist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an endocrinologist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``endocrinologist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``patients_treated``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endocrinologist |
        """
        clinic=clinic or self.generate_endocrinology_clinic(); name=name or self._person()
        record={"endocrinologist_id":f"endd_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Diabetes","Thyroid","Obesity & Metabolism","Pituitary","Adrenal","Bone Health","Pediatric Endocrinology","Reproductive Endocrinology","Lipid Disorders"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Endocrinology Fellowship","Diabetes Certification","Thyroid Ultrasound","Bone Densitometry","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"patients_treated":random.randint(50,4500),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",350.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","on_leave","training","inactive"]),"notes":random.choice(["","Diabetes specialist","Thyroid expert","Bilingual","Obesity clinic"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endocrine Patient")
    def generate_endocrine_patient(self,clinic=None,name=None,condition=None,hba1c=None,bmi=None,status=None,overrides=None):
        """Generates a patient with condition, HbA1c-derived control, BMI category, history and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``hba1c`` (default ``None``): Optional hba1c value; the default or a generated value is used when omitted.
        - ``bmi`` (default ``None``): Optional bmi value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``hba1c_percent``, ``glycemic_control``, ``bmi``, ``bmi_category``, ``weight_kg``, ``height_cm``, ``fasting_glucose_mg_dl``, ``tsh_miu_l``, ``vitamin_d_ng_ml``, ``on_insulin``, ``family_history``, ``smoker``, ``allergies``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endocrine Patient |
        """
        clinic=clinic or self.generate_endocrinology_clinic(); name=name or self._person(); cond=condition or random.choice(self.CONDITIONS); a1c=float(hba1c) if hba1c is not None else round(random.uniform(5.0,10.5),1); bmi_val=float(bmi) if bmi is not None else round(random.uniform(18.0,42.0),1)
        control="Normal" if a1c<5.7 else ("Prediabetes" if a1c<6.5 else ("Controlled Diabetes" if a1c<7.0 else ("Uncontrolled Diabetes" if a1c<9.0 else "Poorly Controlled")))
        bmi_cat="Underweight" if bmi_val<18.5 else ("Normal" if bmi_val<25 else ("Overweight" if bmi_val<30 else ("Obese Class I" if bmi_val<35 else ("Obese Class II" if bmi_val<40 else "Obese Class III"))))
        record={"patient_id":f"endp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(12,85),"gender":random.choice(["Male","Female"]),"primary_condition":cond,"conditions":random.sample(self.CONDITIONS,k=random.randint(1,3)),"hba1c_percent":a1c,"glycemic_control":control,"bmi":bmi_val,"bmi_category":bmi_cat,"weight_kg":round(random.uniform(45,150),1),"height_cm":random.randint(145,195),"fasting_glucose_mg_dl":random.randint(70,280),"tsh_miu_l":round(random.uniform(0.1,8.0),2),"vitamin_d_ng_ml":round(random.uniform(8,50),1),"on_insulin":("Diabetes" in cond) and random.choice([True,False]),"family_history":random.choice([True,False]),"smoker":random.choice([True,False]),"allergies":random.sample(["Penicillin","Sulfa","Insulin","Latex","None"],k=random.randint(1,2)),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","in_treatment","follow_up","controlled","discharged"]),"notes":random.choice(["","Dietitian referral","Insulin adjustment","Thyroid follow-up","Obesity management"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endocrinology Consultation")
    def generate_endocrinology_consultation(self,clinic=None,patient=None,endocrinologist=None,condition=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``endocrinologist`` (default ``None``): Optional endocrinologist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``endocrinologist_id``, ``endocrinologist_name``, ``date``, ``duration_minutes``, ``condition``, ``diagnosis``, ``recommended_tests``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``endocrinologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endocrinology Consultation |
        """
        clinic=clinic or self.generate_endocrinology_clinic(); patient=patient or self.generate_endocrine_patient(clinic=clinic); doc=endocrinologist or self.generate_endocrinologist(clinic=clinic); cond=condition or patient.get("primary_condition") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([20,30,45,60]); fee=float(doc.get("consultation_fee",clinic.get("consultation_fee",350.0))); vat=round(fee*0.15,2)
        record={"consultation_id":f"endc2_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"endocrinologist_id":doc.get("endocrinologist_id"),"endocrinologist_name":doc.get("name"),"date":day.isoformat(),"duration_minutes":dur,"condition":cond,"diagnosis":random.choice(["Confirmed "+cond,"Suspected "+cond,"Stable "+cond,"Uncontrolled "+cond]),"recommended_tests":random.sample(clinic.get("tests",self.TESTS),k=min(len(clinic.get("tests",self.TESTS)), random.randint(1,4))),"plan":random.choice(["Medication Adjustment","Diet & Exercise","Insulin Initiation","Insulin Adjustment","Thyroid Replacement","Monitoring","Referral"]),"follow_up_weeks":random.choice([2,4,6,8,12,16]),"next_follow_up_date":(day+timedelta(weeks=random.choice([2,4,6,8,12,16]))).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"endocrinologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Labs ordered","Diet discussed","Medication adjusted","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endocrine Lab Test")
    def generate_endocrine_lab_test(self,clinic=None,patient=None,endocrinologist=None,test_name=None,test_date=None,status=None,overrides=None):
        """Generates an endocrine lab test with value, flag, criticality, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``endocrinologist`` (default ``None``): Optional endocrinologist value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``lab_id``, ``lab_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``endocrinologist_id``, ``endocrinologist_name``, ``test_name``, ``date``, ``value``, ``unit``, ``reference_range``, ``flag``, ``critical``, ``notified_doctor``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``endocrinologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endocrine Lab Test |
        """
        clinic=clinic or self.generate_endocrinology_clinic(); patient=patient or self.generate_endocrine_patient(clinic=clinic); doc=endocrinologist or self.generate_endocrinologist(clinic=clinic); test=test_name or random.choice(self.TESTS); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); val=round(random.uniform(0.1,300.0),2); flag=random.choice(["Normal","Normal","High","Low","Critical"]); cost=round(random.uniform(60,450),2); vat=round(cost*0.15,2)
        record={"lab_id":f"endlab_{secrets.token_hex(4)}","lab_code":f"LAB-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"endocrinologist_id":doc.get("endocrinologist_id"),"endocrinologist_name":doc.get("name"),"test_name":test,"date":day.isoformat(),"value":val,"unit":random.choice(["ng/mL","mg/dL","uIU/mL","pmol/L","%","nmol/L"]),"reference_range":random.choice(["4.0-5.6","70-99","0.4-4.0","30-100","<5.7","15-65"]),"flag":flag,"critical":flag=="Critical","notified_doctor":random.choice([True,True,False]) if flag=="Critical" else False,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"endocrinologist":doc,"currency":"SAR","status":status or random.choice(["ordered","completed","completed","completed","reviewed"]),"notes":random.choice(["","Repeat in 3 months","Doctor notified","Medication adjusted","Compare with baseline"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endocrinology Treatment Plan")
    def generate_endocrinology_treatment_plan(self,clinic=None,patient=None,endocrinologist=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``endocrinologist`` (default ``None``): Optional endocrinologist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``endocrinologist_id``, ``endocrinologist_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``goals``, ``monitoring``, ``medications``, ``per_visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``endocrinologist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endocrinology Treatment Plan |
        """
        clinic=clinic or self.generate_endocrinology_clinic(); patient=patient or self.generate_endocrine_patient(clinic=clinic); doc=endocrinologist or self.generate_endocrinologist(clinic=clinic); cons=consultation or self.generate_endocrinology_consultation(clinic=clinic,patient=patient,endocrinologist=doc); plan_name=plan_name or random.choice(["Diabetes Control Plan","Thyroid Management","Weight Management","PCOS Plan","Osteoporosis Plan","Insulin Initiation","Metabolic Syndrome Plan"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([4,6,8,12,24]); visits=max(1,(dur+3)//4); per=round(random.uniform(180,500),2); sub=round(per*visits,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"endpl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"endocrinologist_id":doc.get("endocrinologist_id"),"endocrinologist_name":doc.get("name"),"consultation_id":cons.get("consultation_id"),"condition":cons.get("condition"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"visits_included":visits,"visits_completed":random.randint(0,visits),"visits_remaining":0,"goals":random.sample(["HbA1c below 7%","Weight reduction","Normal TSH","Better energy","Blood pressure control","Reduce medication"],k=random.randint(2,4)),"monitoring":random.sample(["HbA1c every 3 months","Home glucose log","TSH every 6 weeks","Weight weekly","Blood pressure log","Lipid panel"],k=random.randint(2,4)),"medications":random.sample(["Metformin 500mg","Insulin glargine","Levothyroxine 50mcg","Vitamin D 1000 IU","Atorvastatin 20mg","Liraglutide"],k=random.randint(1,3)),"per_visit_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([2,4,6]))).isoformat(),"clinic":clinic,"patient":patient,"endocrinologist":doc,"consultation":cons,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Dietitian referral","Glucose meter provided","Review in 4 weeks","Dose adjusted"])}
        record["visits_remaining"]=max(0,visits-int(record["visits_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endocrinology Appointment")
    def generate_endocrinology_appointment(self,clinic=None,patient=None,endocrinologist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``endocrinologist`` (default ``None``): Optional endocrinologist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``endocrinologist_id``, ``endocrinologist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``fasting_required``, ``clinic``, ``patient``, ``endocrinologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endocrinology Appointment |
        """
        clinic=clinic or self.generate_endocrinology_clinic(); patient=patient or self.generate_endocrine_patient(clinic=clinic); doc=endocrinologist or self.generate_endocrinologist(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Follow-up","Diabetes Education","Dietitian","Insulin Pump Training","Thyroid Ultrasound","Bone Density","Telehealth"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60]); fee=float(clinic.get("consultation_fee",350.0)) if apt in ("Consultation","Telehealth") else float(clinic.get("follow_up_fee",200.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"enda_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"endocrinologist_id":doc.get("endocrinologist_id"),"endocrinologist_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","Education Room","Dietitian Room","Ultrasound","Telehealth"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"fasting_required":apt in ("Follow-up","Consultation"),"clinic":clinic,"patient":patient,"endocrinologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Bring glucose log","Fasting advised","Telehealth link sent","Bring medication list"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Insulin Prescription")
    def generate_insulin_prescription(self,clinic=None,patient=None,endocrinologist=None,insulin_type=None,start_date=None,units_per_day=None,quantity_boxes=None,status=None,overrides=None):
        """Generates an insulin prescription with type, daily units, boxes, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``endocrinologist`` (default ``None``): Optional endocrinologist value; the default or a generated value is used when omitted.
        - ``insulin_type`` (default ``None``): Optional insulin type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``units_per_day`` (default ``None``): Optional units per day value; the default or a generated value is used when omitted.
        - ``quantity_boxes`` (default ``None``): Optional quantity boxes value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``endocrinologist_id``, ``endocrinologist_name``, ``insulin_type``, ``start_date``, ``units_per_day``, ``delivery_method``, ``basal_percent``, ``rapid_percent``, ``mealtime_instruction``, ``boxes_quantity``, ``unit_price_per_box``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``needles_included``, ``glucose_meter_included``, ``hypoglycemia_education``, ``review_weeks``, ``clinic``, ``patient``, ``endocrinologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Insulin Prescription |
        """
        clinic=clinic or self.generate_endocrinology_clinic(); patient=patient or self.generate_endocrine_patient(clinic=clinic); doc=endocrinologist or self.generate_endocrinologist(clinic=clinic); itype=insulin_type or random.choice(["Basal Glargine","Basal Degludec","Rapid Aspart","Rapid Lispro","Premixed 70/30","Insulin Pump"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); units=int(units_per_day) if units_per_day is not None else random.choice([10,15,20,25,30,40,50]); boxes=int(quantity_boxes) if quantity_boxes is not None else random.randint(1,6); unit_price=round(random.uniform(90,260),2); cost=round(unit_price*boxes,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"endrx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"endocrinologist_id":doc.get("endocrinologist_id"),"endocrinologist_name":doc.get("name"),"insulin_type":itype,"start_date":day.isoformat(),"units_per_day":units,"delivery_method":random.choice(["Pen","Vial & Syringe","Pump","Pen","Pen"]),"basal_percent":random.choice([40,50,50,60]),"rapid_percent":random.choice([40,50,50,60]),"mealtime_instruction":random.choice(["Before breakfast","Before meals","Before largest meal","Once daily at bedtime"]),"boxes_quantity":boxes,"unit_price_per_box":unit_price,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"needles_included":random.choice([True,True,False]),"glucose_meter_included":random.choice([True,False]),"hypoglycemia_education":random.choice([True,True,True]),"review_weeks":random.choice([2,4,8,12]),"clinic":clinic,"patient":patient,"endocrinologist":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Pen technique taught","Dose titrated","Hypoglycemia plan given","Refill after 1 month"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endocrine Diet Plan")
    def generate_endocrine_diet_plan(self,clinic=None,patient=None,dietitian=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a diet plan with calories, macros, restrictions, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``dietitian`` (default ``None``): Optional dietitian value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``diet_plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``dietitian_name``, ``date``, ``duration_weeks``, ``sessions_included``, ``sessions_completed``, ``calories_kcal``, ``protein_g``, ``carbs_g``, ``fat_g``, ``fiber_g``, ``restrictions``, ``meal_plan_provided``, ``shopping_list_provided``, ``recipe_book``, ``per_session_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endocrine Diet Plan |
        """
        clinic=clinic or self.generate_endocrinology_clinic(); patient=patient or self.generate_endocrine_patient(clinic=clinic); dietitian=dietitian or self._person(); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([4,6,8,12]); sessions=random.choice([1,2,3,4]); per=round(random.uniform(120,320),2); sub=round(per*sessions,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"diet_plan_id":f"enddp_{secrets.token_hex(4)}","plan_code":f"DIET-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"dietitian_name":dietitian,"date":day.isoformat(),"duration_weeks":dur,"sessions_included":sessions,"sessions_completed":random.randint(0,sessions),"calories_kcal":random.choice([1200,1500,1800,2000,2200,2500]),"protein_g":random.randint(60,140),"carbs_g":random.randint(100,260),"fat_g":random.randint(35,85),"fiber_g":random.randint(20,45),"restrictions":random.sample(["Low sugar","Low carb","Low sodium","Low GI","High protein","Low fat","Dairy-free","Gluten-free"],k=random.randint(2,4)),"meal_plan_provided":random.choice([True,True,False]),"shopping_list_provided":random.choice([True,True,False]),"recipe_book":random.choice([True,False]),"per_session_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"clinic":clinic,"patient":patient,"currency":"SAR","status":status or random.choice(["active","active","completed","cancelled"]),"notes":random.choice(["","Meal plan shared","Carb counting explained","Family educated","Review in 4 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endocrinology Clinic Invoice")
    def generate_endocrinology_clinic_invoice(self,clinic=None,consultation=None,lab_test=None,treatment_plan=None,appointment=None,insulin_prescription=None,diet_plan=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled endocrinology invoice from consultations, labs, plans, appointments, prescriptions and diet plans.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``lab_test`` (default ``None``): Optional lab test value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``insulin_prescription`` (default ``None``): Optional insulin prescription value; the default or a generated value is used when omitted.
        - ``diet_plan`` (default ``None``): Optional diet plan value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endocrinology Clinic Invoice |
        """
        clinic=clinic or self.generate_endocrinology_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('condition','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if lab_test: items.append({"description":f"Lab test: {lab_test.get('test_name','')}","quantity":1,"unit_price":float(lab_test.get("cost",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if insulin_prescription: items.append({"description":f"Insulin: {insulin_prescription.get('insulin_type','')}","quantity":1,"unit_price":float(insulin_prescription.get("cost",0.0))})
        if diet_plan: items.append({"description":f"Diet plan ({diet_plan.get('sessions_included',0)} sessions)","quantity":1,"unit_price":float(diet_plan.get("subtotal",0.0))})
        if not items: items.append({"description":"Endocrinology consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",350.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"endi_{secrets.token_hex(4)}","invoice_number":f"INV-END-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Prescription included","Treatment plan included"])}
        return self._merge_overrides(record,overrides)
