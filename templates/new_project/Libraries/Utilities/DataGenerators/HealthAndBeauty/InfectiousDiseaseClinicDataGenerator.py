import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class InfectiousDiseaseClinicDataGenerator:
    """Robot Framework library for infectious-disease-clinic test data: clinics, specialists, patients, consultations, tests, treatment plans, procedures, prescriptions, appointments and invoices.

    Generators are dynamic, derive severity levels, test flags, treatment plan totals, procedure and prescription totals, appointment fees and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Infectious Disease Clinic | city=Riyadh |
    | ${patient}= | Generate Infectious Disease Patient | condition=Influenza | severity_score=6 |
    | ${plan}= | Generate Infectious Disease Treatment Plan | weeks=12 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CONDITIONS=["Influenza","COVID-19","Hepatitis B","Hepatitis C","Tuberculosis","Malaria","Typhoid","HIV","Dengue Fever","Measles","Cellulitis","Urinary Infection","Pneumonia","Meningitis"]
    TESTS=["PCR Test","Antigen Test","Blood Culture","Sputum Test","Serology","CBC","Liver Function","HIV Test","Malaria Smear","Chest X-Ray","CSF Analysis","Urine Culture","Viral Load","Antibiotic Sensitivity"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Infection Care Clinic","Al Noor Infectious Disease","Travel & Tropical Clinic","Crescent Infection Center","ID Clinic","Isolation Care Center","Travel Health Clinic","Infection Plus"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(InfectiousDiseaseClinicDataGenerator.NAMES)} {random.choice(InfectiousDiseaseClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Infectious Disease Conditions")
    def get_infectious_disease_conditions(self):
        """Returns supported infectious disease conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Infectious Disease Conditions |
        """
        return list(self.CONDITIONS)
    @keyword("Get Infectious Disease Tests")
    def get_infectious_disease_tests(self):
        """Returns supported infectious disease tests.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Infectious Disease Tests |
        """
        return list(self.TESTS)
    @keyword("Generate Infectious Disease Clinic")
    def generate_infectious_disease_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates an infectious disease clinic with specialists, isolation rooms, labs, services and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``specialists_count``, ``consultation_rooms``, ``isolation_rooms``, ``negative_pressure``, ``conditions_treated``, ``tests_available``, ``pcr_lab``, ``travel_vaccine_clinic``, ``tb_clinic``, ``hiv_clinic``, ``infusion_service``, ``telehealth``, ``insurance_accepted``, ``accepted_insurers``, ``consultation_fee``, ``follow_up_fee``, ``test_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Infectious Disease Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"idc_{secrets.token_hex(4)}","clinic_code":f"IDS-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@infection.example.sa","website":f"https://www.infection_{secrets.token_hex(2)}.example.sa","specialists_count":random.randint(1,15),"consultation_rooms":random.randint(2,14),"isolation_rooms":random.randint(1,12),"negative_pressure":random.choice([True,True,False]),"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(6,11)),"tests_available":random.sample(self.TESTS,k=random.randint(6,11)),"pcr_lab":random.choice([True,True,False]),"travel_vaccine_clinic":random.choice([True,True,False]),"tb_clinic":random.choice([True,True,False]),"hiv_clinic":random.choice([True,True,False]),"infusion_service":random.choice([True,True,False]),"telehealth":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"accepted_insurers":random.sample(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Saudi Enaya"],k=random.randint(1,4)),"consultation_fee":round(random.uniform(250,800),2),"follow_up_fee":round(random.uniform(120,350),2),"test_from":round(random.uniform(100,500),2),"opening_hours":random.choice(["09:00-21:00","10:00-22:00","09:00-18:00","24 hours"]),"staff_count":random.randint(10,150),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","Travel vaccines","Isolation rooms","TB clinic","PCR lab"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Infectious Disease Specialist")
    def generate_infectious_disease_specialist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an infectious disease specialist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``specialist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``patients_treated``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Infectious Disease Specialist |
        """
        clinic=clinic or self.generate_infectious_disease_clinic(); name=name or self._person()
        record={"specialist_id":f"idd_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Respiratory Infections","Tropical Medicine","HIV","Tuberculosis","Viral Hepatitis","Travel Health","Infection Control","Sepsis","Antimicrobial Stewardship"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Infectious Disease Fellowship","Infection Control","Travel Medicine","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"patients_treated":random.randint(50,4500),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",400.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","on_rounds","on_leave","training","inactive"]),"notes":random.choice(["","Travel medicine expert","Infection control","Bilingual","TB specialist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Infectious Disease Patient")
    def generate_infectious_disease_patient(self,clinic=None,name=None,condition=None,severity_score=None,status=None,overrides=None):
        """Generates a patient with condition, severity level, temperature, isolation flag and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``severity_score`` (default ``None``): Optional severity score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``severity_score``, ``severity_level``, ``temperature_c``, ``wbc_k_ul``, ``crp_mg_l``, ``oxygen_saturation_percent``, ``isolation_required``, ``travel_history``, ``symptoms``, ``vaccination_status``, ``allergies``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Infectious Disease Patient |
        """
        clinic=clinic or self.generate_infectious_disease_clinic(); name=name or self._person(); cond=condition or random.choice(self.CONDITIONS); sev=float(severity_score) if severity_score is not None else round(random.uniform(1,10),1); level="Mild" if sev<=3 else ("Moderate" if sev<=6 else ("Severe" if sev<=8 else "Critical"))
        record={"patient_id":f"idp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(1,90),"gender":random.choice(["Male","Female"]),"primary_condition":cond,"conditions":random.sample(self.CONDITIONS,k=random.randint(1,3)),"severity_score":sev,"severity_level":level,"temperature_c":round(random.uniform(36.5,40.5),1),"wbc_k_ul":round(random.uniform(2.5,25.0),1),"crp_mg_l":round(random.uniform(1,150),1),"oxygen_saturation_percent":random.randint(84,100),"isolation_required":sev>6 or cond in ("Tuberculosis","COVID-19","Measles","Meningitis"),"travel_history":random.choice([True,True,False]),"symptoms":random.sample(["Fever","Cough","Fatigue","Headache","Rash","Diarrhea","Sore throat"],k=random.randint(1,4)),"vaccination_status":random.choice(["Up to date","Partial","Unknown"]),"allergies":random.sample(["Penicillin","Sulfa","Latex","None"],k=random.randint(1,2)),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","isolated","in_treatment","follow_up","recovered","discharged"]),"notes":random.choice(["","Isolation advised","PCR ordered","Travel history reviewed","Antibiotics started"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Infectious Disease Consultation")
    def generate_infectious_disease_consultation(self,clinic=None,patient=None,specialist=None,condition=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``date``, ``duration_minutes``, ``condition``, ``diagnosis``, ``recommended_tests``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Infectious Disease Consultation |
        """
        clinic=clinic or self.generate_infectious_disease_clinic(); patient=patient or self.generate_infectious_disease_patient(clinic=clinic); doc=specialist or self.generate_infectious_disease_specialist(clinic=clinic); cond=condition or patient.get("primary_condition") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45]); fee=float(doc.get("consultation_fee",clinic.get("consultation_fee",400.0))); vat=round(fee*0.15,2); weeks=random.choice([1,2,3,4,6,8,12])
        record={"consultation_id":f"idc2_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"specialist_id":doc.get("specialist_id"),"specialist_name":doc.get("name"),"date":day.isoformat(),"duration_minutes":dur,"condition":cond,"diagnosis":random.choice(["Confirmed "+cond,"Suspected "+cond,"Severe "+cond,"Improving "+cond]),"recommended_tests":random.sample(clinic.get("tests_available",self.TESTS),k=min(len(clinic.get("tests_available",self.TESTS)), random.randint(1,4))),"plan":random.choice(["Antibiotics","Antiviral","Isolation","Hospital Admission","Observation","Vaccination","Follow-up","Referral"]),"follow_up_weeks":weeks,"next_follow_up_date":(day+timedelta(weeks=weeks)).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"specialist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","PCR ordered","Isolation advised","Antibiotics started","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Infectious Disease Test")
    def generate_infectious_disease_test(self,clinic=None,patient=None,specialist=None,test_name=None,test_date=None,status=None,overrides=None):
        """Generates an infectious disease test with value, flag, criticality, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``test_name``, ``date``, ``value``, ``unit``, ``reference_range``, ``flag``, ``critical``, ``notified_doctor``, ``notifiable_disease``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Infectious Disease Test |
        """
        clinic=clinic or self.generate_infectious_disease_clinic(); patient=patient or self.generate_infectious_disease_patient(clinic=clinic); doc=specialist or self.generate_infectious_disease_specialist(clinic=clinic); test=test_name or random.choice(clinic.get("tests_available",self.TESTS)); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); val=round(random.uniform(0.1,350.0),2); flag=random.choice(["Normal","Normal","Positive","High","Low","Critical"]); cost=round(float(clinic.get("test_from",200.0))*random.uniform(0.8,1.8),2); vat=round(cost*0.15,2)
        record={"test_id":f"idt_{secrets.token_hex(4)}","test_code":f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"specialist_id":doc.get("specialist_id"),"specialist_name":doc.get("name"),"test_name":test,"date":day.isoformat(),"value":val,"unit":random.choice(["copies/mL","IU/mL","mg/L","K/uL","mm","Positive/Negative"]),"reference_range":random.choice(["Negative","<1","<5","4-11","0-20","Not detected"]),"flag":flag,"critical":flag=="Critical","notified_doctor":random.choice([True,True,False]) if flag=="Critical" else False,"notifiable_disease":flag in ("Positive","Critical") and random.choice([True,False]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"specialist":doc,"currency":"SAR","status":status or random.choice(["ordered","completed","completed","completed","reviewed"]),"notes":random.choice(["","Sample collected","Doctor notified","Public health notified","Repeat in 2 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Infectious Disease Treatment Plan")
    def generate_infectious_disease_treatment_plan(self,clinic=None,patient=None,specialist=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``goals``, ``monitoring``, ``medications``, ``isolation_days``, ``per_visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``specialist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Infectious Disease Treatment Plan |
        """
        clinic=clinic or self.generate_infectious_disease_clinic(); patient=patient or self.generate_infectious_disease_patient(clinic=clinic); doc=specialist or self.generate_infectious_disease_specialist(clinic=clinic); cons=consultation or self.generate_infectious_disease_consultation(clinic=clinic,patient=patient,specialist=doc); plan_name=plan_name or random.choice(["Influenza Plan","COVID Recovery","Hepatitis B Plan","Hepatitis C Plan","Tuberculosis Program","HIV Care Plan","Malaria Treatment","Typhoid Plan"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([2,4,6,8,12,24]); visits=max(1,(dur+3)//4); per=round(random.uniform(180,600),2); sub=round(per*visits,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"idpl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"specialist_id":doc.get("specialist_id"),"specialist_name":doc.get("name"),"consultation_id":cons.get("consultation_id"),"condition":cons.get("condition"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"visits_included":visits,"visits_completed":random.randint(0,visits),"visits_remaining":0,"goals":random.sample(["Clear infection","Prevent transmission","Complete medication","Normalize labs","Recovery","Prevent complications"],k=random.randint(2,4)),"monitoring":random.sample(["PCR weekly","Liver function","CBC","Drug levels","Sputum test","Viral load"],k=random.randint(2,4)),"medications":random.sample(["Oseltamivir 75mg","Antibiotic Course","Tenofovir","Rifampicin","Dolutegravir","Paracetamol"],k=random.randint(1,3)),"isolation_days":random.randint(0,14),"per_visit_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([1,2,4]))).isoformat(),"clinic":clinic,"patient":patient,"specialist":doc,"consultation":cons,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Isolation advised","Medication started","Labs ordered","Review in 2 weeks"])}
        record["visits_remaining"]=max(0,visits-int(record["visits_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Infectious Disease Procedure")
    def generate_infectious_disease_procedure(self,clinic=None,patient=None,specialist=None,procedure_type=None,procedure_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates an infectious disease procedure with type, isolation, duration, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``procedure_type`` (default ``None``): Optional procedure type override; a realistic value is chosen when omitted.
        - ``procedure_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``procedure_type``, ``date``, ``start_time``, ``duration_minutes``, ``isolation_room``, ``ppe_level``, ``sedation``, ``samples_taken``, ``post_procedure_ok``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Infectious Disease Procedure |
        """
        clinic=clinic or self.generate_infectious_disease_clinic(); patient=patient or self.generate_infectious_disease_patient(clinic=clinic); doc=specialist or self.generate_infectious_disease_specialist(clinic=clinic); ptype=procedure_type or random.choice(["IV Antibiotics","Isolation Care","Lumbar Puncture","Wound Care","Oxygen Therapy","Vaccination","PPE Assessment","IV Fluid Therapy"]); day=date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([20,30,45,60,90,120]); cost=round(random.uniform(300,2800),2); vat=round(cost*0.15,2)
        record={"procedure_id":f"idpr_{secrets.token_hex(4)}","procedure_code":f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"specialist_id":doc.get("specialist_id"),"specialist_name":doc.get("name"),"procedure_type":ptype,"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:30","13:00","14:30","16:00"]),"duration_minutes":dur,"isolation_room":random.choice([True,True,False]),"ppe_level":random.choice(["Standard","Contact","Droplet","Airborne"]),"sedation":random.choice(["None","Local","Moderate"]) if "Lumbar" in ptype else "None","samples_taken":ptype=="Lumbar Puncture" or random.choice([False,False,True]),"post_procedure_ok":random.choice([True,True,False]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"specialist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Procedure completed","Isolation maintained","Recovery stable","Follow-up advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Infectious Disease Prescription")
    def generate_infectious_disease_prescription(self,clinic=None,patient=None,specialist=None,medication=None,start_date=None,quantity=None,status=None,overrides=None):
        """Generates an infectious disease prescription with medication, dosage, quantity, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``medication`` (default ``None``): Optional medication value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``medication``, ``start_date``, ``dosage``, ``duration_days``, ``quantity``, ``unit_price``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``complete_course``, ``take_with_food``, ``avoid_alcohol``, ``side_effects_explained``, ``review_days``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Infectious Disease Prescription |
        """
        clinic=clinic or self.generate_infectious_disease_clinic(); patient=patient or self.generate_infectious_disease_patient(clinic=clinic); doc=specialist or self.generate_infectious_disease_specialist(clinic=clinic); med=medication or random.choice(["Oseltamivir 75mg","Amoxicillin 500mg","Azithromycin 500mg","Tenofovir 300mg","Rifampicin 300mg","Dolutegravir 50mg","Paracetamol 500mg","IV Antibiotic"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); qty=int(quantity) if quantity is not None else random.randint(1,4); unit=round(random.uniform(35,560),2); cost=round(unit*qty,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"idrx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"specialist_id":doc.get("specialist_id"),"specialist_name":doc.get("name"),"medication":med,"start_date":day.isoformat(),"dosage":random.choice(["Once daily","Twice daily","Three times daily","Every 8 hours","With food"]),"duration_days":random.choice([3,5,7,10,14,28]),"quantity":qty,"unit_price":unit,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"complete_course":True,"take_with_food":random.choice([True,True,False]),"avoid_alcohol":med in ("Tenofovir 300mg","Rifampicin 300mg","Dolutegravir 50mg"),"side_effects_explained":random.choice([True,True,False]),"review_days":random.choice([3,7,14,28]),"clinic":clinic,"patient":patient,"specialist":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Complete course stressed","Side effects explained","Isolation advised","Review in 1 week"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Infectious Disease Appointment")
    def generate_infectious_disease_appointment(self,clinic=None,patient=None,specialist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``isolation_protocol``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Infectious Disease Appointment |
        """
        clinic=clinic or self.generate_infectious_disease_clinic(); patient=patient or self.generate_infectious_disease_patient(clinic=clinic); doc=specialist or self.generate_infectious_disease_specialist(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Follow-up","PCR Test","Vaccination","Travel Clinic","Infusion","Telehealth"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60]); fee=float(clinic.get("consultation_fee",400.0)) if apt in ("Consultation","Telehealth","Travel Clinic") else float(clinic.get("follow_up_fee",200.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"ida_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"specialist_id":doc.get("specialist_id"),"specialist_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","Isolation Room","Vaccine Room","Infusion Room","Telehealth"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"isolation_protocol":patient.get("isolation_required",False),"clinic":clinic,"patient":patient,"specialist":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Arrive with mask","Isolation protocol","Bring vaccination card","Telehealth link sent"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Infectious Disease Clinic Invoice")
    def generate_infectious_disease_clinic_invoice(self,clinic=None,consultation=None,test=None,treatment_plan=None,procedure=None,prescription=None,appointment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled infectious disease invoice from consultations, tests, plans, procedures, prescriptions and appointments.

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
        | ${result}= | Generate Infectious Disease Clinic Invoice |
        """
        clinic=clinic or self.generate_infectious_disease_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('condition','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if test: items.append({"description":f"Test: {test.get('test_name','')}","quantity":1,"unit_price":float(test.get("cost",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if procedure: items.append({"description":f"Procedure: {procedure.get('procedure_type','')}","quantity":1,"unit_price":float(procedure.get("cost",0.0))})
        if prescription: items.append({"description":f"Prescription: {prescription.get('medication','')}","quantity":1,"unit_price":float(prescription.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if not items: items.append({"description":"Infectious disease consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",400.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"idi_{secrets.token_hex(4)}","invoice_number":f"INV-IDS-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Procedure included","Treatment plan included"])}
        return self._merge_overrides(record,overrides)
