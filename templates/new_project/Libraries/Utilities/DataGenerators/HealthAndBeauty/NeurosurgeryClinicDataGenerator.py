import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class NeurosurgeryClinicDataGenerator:
    """Robot Framework library for neurosurgery-clinic test data: clinics, neurosurgeons, patients, consultations, tests, treatment plans, procedures, prescriptions, appointments and invoices.

    Generators are dynamic, derive severity levels, test flags, treatment plan totals, procedure and prescription totals, appointment fees and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Neurosurgery Clinic | city=Riyadh |
    | ${patient}= | Generate Neurosurgery Patient | condition=Brain Tumor | severity_score=7 |
    | ${plan}= | Generate Neurosurgery Treatment Plan | weeks=12 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CONDITIONS=["Brain Tumor","Spinal Disc Herniation","Brain Aneurysm","Epilepsy","Parkinson's Disease","Hydrocephalus","Carpal Tunnel Syndrome","Spinal Stenosis","Traumatic Brain Injury","Chiari Malformation","Trigeminal Neuralgia","Brain Hemorrhage"]
    TESTS=["MRI Brain","CT Head","EEG","Spine MRI","CT Angiography","EMG","Lumbar Puncture","Neuro Exam","X-Ray Spine","PET Scan","Brain Biopsy","Doppler Ultrasound"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Neuro Care Clinic","Al Noor Neurosurgery","Brain & Spine Center","Crescent Neurosurgery","Neuroscience Center","Spine Surgery Clinic","NeuroPlus","Skull Base Center"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(NeurosurgeryClinicDataGenerator.NAMES)} {random.choice(NeurosurgeryClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Neurosurgery Conditions")
    def get_neurosurgery_conditions(self):
        """Returns supported neurosurgery conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Neurosurgery Conditions |
        """
        return list(self.CONDITIONS)
    @keyword("Get Neurosurgery Tests")
    def get_neurosurgery_tests(self):
        """Returns supported neurosurgery tests.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Neurosurgery Tests |
        """
        return list(self.TESTS)
    @keyword("Generate Neurosurgery Clinic")
    def generate_neurosurgery_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates a neurosurgery clinic with specialists, operating rooms, ICU, imaging, services and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``neurosurgeons_count``, ``consultation_rooms``, ``operating_rooms``, ``icu_beds``, ``conditions_treated``, ``tests_available``, ``mri_on_site``, ``ct_on_site``, ``eeg_service``, ``spine_surgery``, ``brain_surgery``, ``gamma_knife``, ``neuro_rehab``, ``telehealth``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``procedure_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Neurosurgery Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"neuc_{secrets.token_hex(4)}","clinic_code":f"NEU-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@neurosurgery.example.sa","website":f"https://www.neuro_{secrets.token_hex(2)}.example.sa","neurosurgeons_count":random.randint(1,15),"consultation_rooms":random.randint(2,14),"operating_rooms":random.randint(2,12),"icu_beds":random.randint(4,40),"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(6,11)),"tests_available":random.sample(self.TESTS,k=random.randint(6,11)),"mri_on_site":random.choice([True,True,False]),"ct_on_site":random.choice([True,True,False]),"eeg_service":random.choice([True,True,False]),"spine_surgery":random.choice([True,True,True]),"brain_surgery":random.choice([True,True,True]),"gamma_knife":random.choice([True,False]),"neuro_rehab":random.choice([True,True,False]),"telehealth":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"accepted_insurers":random.sample(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Saudi Enaya"],k=random.randint(1,4)),"consultation_fee":round(random.uniform(300,900),2),"follow_up_fee":round(random.uniform(150,400),2),"procedure_from":round(random.uniform(2500,8000),2),"opening_hours":random.choice(["09:00-21:00","10:00-22:00","09:00-18:00","Sun-Thu 09:00-19:00"]),"staff_count":random.randint(15,220),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"currency":"SAR","status":status or random.choice(["open","open","busy","surgery_day","maintenance","closed"]),"notes":random.choice(["","Brain and spine","Gamma knife","Spine surgery","Neuro rehab"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Neurosurgeon")
    def generate_neurosurgeon(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a neurosurgeon with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``neurosurgeon_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``surgeries_performed``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Neurosurgeon |
        """
        clinic=clinic or self.generate_neurosurgery_clinic(); name=name or self._person()
        record={"neurosurgeon_id":f"neud_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Brain Tumor","Spine Surgery","Aneurysm","Epilepsy Surgery","Pediatric Neurosurgery","Functional Neurosurgery","Chiari Malformation","Neurotrauma"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Neurosurgery Fellowship","Spine Fellowship","Pediatric Neurosurgery","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"surgeries_performed":random.randint(50,4500),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",450.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","in_surgery","on_leave","training","inactive"]),"notes":random.choice(["","Spine expert","Brain tumor specialist","Bilingual","Minimally invasive"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Neurosurgery Patient")
    def generate_neurosurgery_patient(self,clinic=None,name=None,condition=None,severity_score=None,status=None,overrides=None):
        """Generates a patient with condition, severity level, neuro observations, imaging findings and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``severity_score`` (default ``None``): Optional severity score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``severity_score``, ``severity_level``, ``gcs_score``, ``neurological_deficit``, ``pain_score``, ``lesion_size_mm``, ``symptoms``, ``on_blood_thinner``, ``previous_surgery``, ``allergies``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Neurosurgery Patient |
        """
        clinic=clinic or self.generate_neurosurgery_clinic(); name=name or self._person(); cond=condition or random.choice(self.CONDITIONS); sev=float(severity_score) if severity_score is not None else round(random.uniform(1,10),1); level="Mild" if sev<=3 else ("Moderate" if sev<=6 else ("Severe" if sev<=8 else "Critical"))
        record={"patient_id":f"neup_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(2,90),"gender":random.choice(["Male","Female"]),"primary_condition":cond,"conditions":random.sample(self.CONDITIONS,k=random.randint(1,3)),"severity_score":sev,"severity_level":level,"gcs_score":random.randint(3,15),"neurological_deficit":random.choice(["None","Mild","Moderate","Severe"]),"pain_score":random.randint(0,10),"lesion_size_mm":round(random.uniform(0,60),1),"symptoms":random.sample(["Headache","Back pain","Seizures","Numbness","Weakness","Dizziness","Vision changes"],k=random.randint(1,4)),"on_blood_thinner":random.choice([True,False]),"previous_surgery":random.choice([True,False]),"allergies":random.sample(["Penicillin","Sulfa","Latex","Anesthesia","None"],k=random.randint(1,2)),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","in_treatment","follow_up","pre_op","post_op","discharged"]),"notes":random.choice(["","MRI reviewed","Surgery planned","Neuro rehab","Post-op follow-up"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Neurosurgery Consultation")
    def generate_neurosurgery_consultation(self,clinic=None,patient=None,neurosurgeon=None,condition=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``neurosurgeon`` (default ``None``): Optional neurosurgeon value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``neurosurgeon_id``, ``neurosurgeon_name``, ``date``, ``duration_minutes``, ``condition``, ``diagnosis``, ``recommended_tests``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``neurosurgeon``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Neurosurgery Consultation |
        """
        clinic=clinic or self.generate_neurosurgery_clinic(); patient=patient or self.generate_neurosurgery_patient(clinic=clinic); doc=neurosurgeon or self.generate_neurosurgeon(clinic=clinic); cond=condition or patient.get("primary_condition") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45]); fee=float(doc.get("consultation_fee",clinic.get("consultation_fee",450.0))); vat=round(fee*0.15,2); weeks=random.choice([2,4,6,8,12])
        record={"consultation_id":f"neuc2_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"neurosurgeon_id":doc.get("neurosurgeon_id"),"neurosurgeon_name":doc.get("name"),"date":day.isoformat(),"duration_minutes":dur,"condition":cond,"diagnosis":random.choice(["Confirmed "+cond,"Suspected "+cond,"Severe "+cond,"Stable "+cond]),"recommended_tests":random.sample(clinic.get("tests_available",self.TESTS),k=min(len(clinic.get("tests_available",self.TESTS)), random.randint(1,4))),"plan":random.choice(["Observation","Medication","Surgery","Spine Injection","Neuro Rehab","Gamma Knife","Further Imaging","Referral"]),"follow_up_weeks":weeks,"next_follow_up_date":(day+timedelta(weeks=weeks)).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"neurosurgeon":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","MRI ordered","Surgery discussed","Neuro exam done","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Neurosurgery Test")
    def generate_neurosurgery_test(self,clinic=None,patient=None,neurosurgeon=None,test_name=None,test_date=None,status=None,overrides=None):
        """Generates a neurosurgery test with value, flag, criticality, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``neurosurgeon`` (default ``None``): Optional neurosurgeon value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``neurosurgeon_id``, ``neurosurgeon_name``, ``test_name``, ``date``, ``value``, ``unit``, ``reference_range``, ``flag``, ``critical``, ``notified_doctor``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``neurosurgeon``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Neurosurgery Test |
        """
        clinic=clinic or self.generate_neurosurgery_clinic(); patient=patient or self.generate_neurosurgery_patient(clinic=clinic); doc=neurosurgeon or self.generate_neurosurgeon(clinic=clinic); test=test_name or random.choice(clinic.get("tests_available",self.TESTS)); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); val=round(random.uniform(0.1,320.0),2); flag=random.choice(["Normal","Normal","High","Low","Positive","Critical"]); cost=round(float(clinic.get("procedure_from",3000.0))*random.uniform(0.08,0.25),2); vat=round(cost*0.15,2)
        record={"test_id":f"neut_{secrets.token_hex(4)}","test_code":f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"neurosurgeon_id":doc.get("neurosurgeon_id"),"neurosurgeon_name":doc.get("name"),"test_name":test,"date":day.isoformat(),"value":val,"unit":random.choice(["mm","ms","mV","mg/dL","cells/uL","%"]),"reference_range":random.choice(["<10","<50","<120","0-15","Negative","Normal"]),"flag":flag,"critical":flag=="Critical","notified_doctor":random.choice([True,True,False]) if flag=="Critical" else False,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"neurosurgeon":doc,"currency":"SAR","status":status or random.choice(["ordered","completed","completed","completed","reviewed"]),"notes":random.choice(["","Imaging reviewed","Doctor notified","Repeat in 3 months","Compare with baseline"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Neurosurgery Treatment Plan")
    def generate_neurosurgery_treatment_plan(self,clinic=None,patient=None,neurosurgeon=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``neurosurgeon`` (default ``None``): Optional neurosurgeon value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``neurosurgeon_id``, ``neurosurgeon_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``goals``, ``monitoring``, ``medications``, ``physiotherapy_sessions``, ``per_visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``neurosurgeon``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Neurosurgery Treatment Plan |
        """
        clinic=clinic or self.generate_neurosurgery_clinic(); patient=patient or self.generate_neurosurgery_patient(clinic=clinic); doc=neurosurgeon or self.generate_neurosurgeon(clinic=clinic); cons=consultation or self.generate_neurosurgery_consultation(clinic=clinic,patient=patient,neurosurgeon=doc); plan_name=plan_name or random.choice(["Brain Tumor Plan","Spine Surgery Plan","Epilepsy Plan","Aneurysm Monitoring","Chiari Plan","Neuro Rehab Plan","Trigeminal Plan","Post-Op Recovery"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([4,6,8,12,16,24]); visits=max(1,(dur+3)//4); per=round(random.uniform(200,650),2); sub=round(per*visits,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"neupl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"neurosurgeon_id":doc.get("neurosurgeon_id"),"neurosurgeon_name":doc.get("name"),"consultation_id":cons.get("consultation_id"),"condition":cons.get("condition"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"visits_included":visits,"visits_completed":random.randint(0,visits),"visits_remaining":0,"goals":random.sample(["Reduce pain","Improve mobility","Seizure control","Prevent recurrence","Post-op recovery","Neurological stability"],k=random.randint(2,4)),"monitoring":random.sample(["MRI every 3 months","Clinical exam","Pain log","Physiotherapy","EEG follow-up","Medication review"],k=random.randint(2,4)),"medications":random.sample(["Levetiracetam 500mg","Carbamazepine 200mg","Gabapentin 300mg","Paracetamol","Pregabalin 75mg","Dexamethasone"],k=random.randint(1,3)),"physiotherapy_sessions":random.randint(0,24),"per_visit_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([2,4,6]))).isoformat(),"clinic":clinic,"patient":patient,"neurosurgeon":doc,"consultation":cons,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Neuro rehab referral","Medication adjusted","MRI scheduled","Review in 4 weeks"])}
        record["visits_remaining"]=max(0,visits-int(record["visits_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Neurosurgery Procedure")
    def generate_neurosurgery_procedure(self,clinic=None,patient=None,neurosurgeon=None,procedure_type=None,procedure_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a neurosurgery procedure with type, anesthesia, duration, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``neurosurgeon`` (default ``None``): Optional neurosurgeon value; the default or a generated value is used when omitted.
        - ``procedure_type`` (default ``None``): Optional procedure type override; a realistic value is chosen when omitted.
        - ``procedure_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``neurosurgeon_id``, ``neurosurgeon_name``, ``procedure_type``, ``date``, ``start_time``, ``duration_minutes``, ``operating_room``, ``anesthesia``, ``icu_days``, ``blood_units``, ``implant_used``, ``post_op_recovery_ok``, ``complications``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``neurosurgeon``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Neurosurgery Procedure |
        """
        clinic=clinic or self.generate_neurosurgery_clinic(); patient=patient or self.generate_neurosurgery_patient(clinic=clinic); doc=neurosurgeon or self.generate_neurosurgeon(clinic=clinic); ptype=procedure_type or random.choice(["Craniotomy","Discectomy","Laminectomy","Spinal Fusion","Aneurysm Clipping","VP Shunt","Gamma Knife","Carpal Tunnel Release","Brain Biopsy","Spinal Cord Stimulator"]); day=date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([60,90,120,180,240,300]); cost=round(float(clinic.get("procedure_from",5000.0))*random.uniform(0.9,2.2),2); vat=round(cost*0.15,2)
        record={"procedure_id":f"neupr_{secrets.token_hex(4)}","procedure_code":f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"neurosurgeon_id":doc.get("neurosurgeon_id"),"neurosurgeon_name":doc.get("name"),"procedure_type":ptype,"date":day.isoformat(),"start_time":random.choice(["07:30","08:30","09:30","11:00","13:00","14:30"]),"duration_minutes":dur,"operating_room":random.choice(["OR 1","OR 2","OR 3","OR 4"]),"anesthesia":random.choice(["General","General","Sedation","Local"]),"icu_days":random.randint(0,7),"blood_units":random.choice([0,1,2,3]),"implant_used":ptype in ("Spinal Fusion","VP Shunt","Spinal Cord Stimulator") or random.choice([False,False,True]),"post_op_recovery_ok":random.choice([True,True,False]),"complications":random.choice(["None","None","None","Minor bleeding","Infection"]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"neurosurgeon":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Successful procedure","ICU observation","Physio planned","Post-op follow-up"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Neurosurgery Prescription")
    def generate_neurosurgery_prescription(self,clinic=None,patient=None,neurosurgeon=None,medication=None,start_date=None,quantity=None,status=None,overrides=None):
        """Generates a neurosurgery prescription with medication, dosage, quantity, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``neurosurgeon`` (default ``None``): Optional neurosurgeon value; the default or a generated value is used when omitted.
        - ``medication`` (default ``None``): Optional medication value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``neurosurgeon_id``, ``neurosurgeon_name``, ``medication``, ``start_date``, ``dosage``, ``duration_weeks``, ``quantity``, ``unit_price``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``take_with_food``, ``avoid_driving``, ``side_effects_explained``, ``review_weeks``, ``clinic``, ``patient``, ``neurosurgeon``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Neurosurgery Prescription |
        """
        clinic=clinic or self.generate_neurosurgery_clinic(); patient=patient or self.generate_neurosurgery_patient(clinic=clinic); doc=neurosurgeon or self.generate_neurosurgeon(clinic=clinic); med=medication or random.choice(["Levetiracetam 500mg","Carbamazepine 200mg","Gabapentin 300mg","Pregabalin 75mg","Dexamethasone 4mg","Paracetamol 500mg","Morphine 10mg","Ondansetron 4mg"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); qty=int(quantity) if quantity is not None else random.randint(1,4); unit=round(random.uniform(35,480),2); cost=round(unit*qty,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"neurx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"neurosurgeon_id":doc.get("neurosurgeon_id"),"neurosurgeon_name":doc.get("name"),"medication":med,"start_date":day.isoformat(),"dosage":random.choice(["Once daily","Twice daily","Three times daily","At bedtime","As needed"]),"duration_weeks":random.choice([1,2,4,8,12]),"quantity":qty,"unit_price":unit,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"take_with_food":random.choice([True,True,False]),"avoid_driving":med in ("Morphine 10mg","Pregabalin 75mg","Carbamazepine 200mg"),"side_effects_explained":random.choice([True,True,False]),"review_weeks":random.choice([2,4,6,8,12]),"clinic":clinic,"patient":patient,"neurosurgeon":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Dosage explained","Avoid driving","Review in 4 weeks","Seizure precautions"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Neurosurgery Appointment")
    def generate_neurosurgery_appointment(self,clinic=None,patient=None,neurosurgeon=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``neurosurgeon`` (default ``None``): Optional neurosurgeon value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``neurosurgeon_id``, ``neurosurgeon_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``fasting_required``, ``clinic``, ``patient``, ``neurosurgeon``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Neurosurgery Appointment |
        """
        clinic=clinic or self.generate_neurosurgery_clinic(); patient=patient or self.generate_neurosurgery_patient(clinic=clinic); doc=neurosurgeon or self.generate_neurosurgeon(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Follow-up","Pre-Op Assessment","Post-Op Check","MRI Review","Neuro Rehab","Telehealth"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60]); fee=float(clinic.get("consultation_fee",450.0)) if apt in ("Consultation","Telehealth") else float(clinic.get("follow_up_fee",220.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"neua_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"neurosurgeon_id":doc.get("neurosurgeon_id"),"neurosurgeon_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","Pre-Op Clinic","Post-Op Clinic","Rehab Room","Telehealth"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"fasting_required":apt in ("Pre-Op Assessment","MRI Review"),"clinic":clinic,"patient":patient,"neurosurgeon":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Bring imaging CD","Fasting advised","Bring medication list","Telehealth link sent"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Neurosurgery Clinic Invoice")
    def generate_neurosurgery_clinic_invoice(self,clinic=None,consultation=None,test=None,treatment_plan=None,procedure=None,prescription=None,appointment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled neurosurgery invoice from consultations, tests, plans, procedures, prescriptions and appointments.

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
        | ${result}= | Generate Neurosurgery Clinic Invoice |
        """
        clinic=clinic or self.generate_neurosurgery_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('condition','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if test: items.append({"description":f"Test: {test.get('test_name','')}","quantity":1,"unit_price":float(test.get("cost",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if procedure: items.append({"description":f"Procedure: {procedure.get('procedure_type','')}","quantity":1,"unit_price":float(procedure.get("cost",0.0))})
        if prescription: items.append({"description":f"Prescription: {prescription.get('medication','')}","quantity":1,"unit_price":float(prescription.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if not items: items.append({"description":"Neurosurgery consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",450.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"neui_{secrets.token_hex(4)}","invoice_number":f"INV-NEU-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Procedure included","Treatment plan included"])}
        return self._merge_overrides(record,overrides)
