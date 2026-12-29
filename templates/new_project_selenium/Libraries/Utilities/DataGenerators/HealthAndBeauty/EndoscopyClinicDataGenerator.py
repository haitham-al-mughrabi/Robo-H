import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class EndoscopyClinicDataGenerator:
    """Robot Framework library for endoscopy-clinic test data: clinics, endoscopists, patients, consultations, procedures, biopsies, treatment plans, prescriptions, appointments and invoices.

    Generators are dynamic, derive procedure scores and grades, biopsy pathology flags, treatment plan totals, prescription totals, appointment fees and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Endoscopy Clinic | city=Riyadh |
    | ${procedure}= | Generate Endoscopy Procedure | procedure_type=Colonoscopy |
    | ${biopsy}= | Generate Endoscopy Biopsy | pathology=Benign |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    PROCEDURES=["Upper Endoscopy","Colonoscopy","Sigmoidoscopy","ERCP","Endoscopic Ultrasound","Bronchoscopy","Capsule Endoscopy","Polypectomy","Biopsy","Dilation","Foreign Body Removal","Hemostasis"]
    CONDITIONS=["Gastritis","Ulcer","Polyp","Reflux","Celiac Disease","IBD","Bleeding","Stricture","Tumor","Barrett Esophagus","Varices","Malabsorption"]
    SEDATIONS=["None","Topical","Conscious","Deep","General"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Endoscopy Center","Al Noor Endoscopy","ClearView Clinic","Crescent Endoscopy","Prime Scope Center","Oasis Endoscopy","Falcon Endoscopy","Digestive Care Clinic"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(EndoscopyClinicDataGenerator.NAMES)} {random.choice(EndoscopyClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Endoscopy Procedures")
    def get_endoscopy_procedures(self):
        """Returns supported endoscopy procedures.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Endoscopy Procedures |
        """
        return list(self.PROCEDURES)
    @keyword("Get Endoscopy Sedations")
    def get_endoscopy_sedations(self):
        """Returns supported endoscopy sedation levels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Endoscopy Sedations |
        """
        return list(self.SEDATIONS)
    @keyword("Generate Endoscopy Clinic")
    def generate_endoscopy_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates an endoscopy clinic with specialists, procedure rooms, equipment, services and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``endoscopists_count``, ``procedure_rooms``, ``recovery_beds``, ``procedures_available``, ``conditions_treated``, ``upper_endoscopy``, ``colonoscopy_service``, ``ercp_service``, ``eus_service``, ``bronchoscopy_service``, ``capsule_endoscopy``, ``pathology_lab``, ``anesthesia_service``, ``sedation_available``, ``haccp``, ``insurance_accepted``, ``consultation_fee``, ``follow_up_fee``, ``procedure_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endoscopy Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"end_{secrets.token_hex(4)}","clinic_code":f"END-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"scope_{secrets.token_hex(3)}@endoscopy.example.sa","website":f"https://www.endoscopy_{secrets.token_hex(2)}.example.sa","endoscopists_count":random.randint(1,15),"procedure_rooms":random.randint(1,10),"recovery_beds":random.randint(2,25),"procedures_available":random.sample(self.PROCEDURES,k=random.randint(6,11)),"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(6,11)),"upper_endoscopy":random.choice([True,True,True]),"colonoscopy_service":random.choice([True,True,True]),"ercp_service":random.choice([True,True,False]),"eus_service":random.choice([True,True,False]),"bronchoscopy_service":random.choice([True,True,False]),"capsule_endoscopy":random.choice([True,False]),"pathology_lab":random.choice([True,True,False]),"anesthesia_service":random.choice([True,True,True]),"sedation_available":True,"haccp":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"consultation_fee":round(random.uniform(200,750),2),"follow_up_fee":round(random.uniform(100,320),2),"procedure_from":round(random.uniform(500,1500),2),"opening_hours":random.choice(["08:00-22:00","07:00-23:00","24 hours","Sun-Thu 08:00-20:00"]),"staff_count":random.randint(10,160),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1800),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","Colonoscopy service","Pathology lab","Sedation available","ERCP center"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endoscopist")
    def generate_endoscopist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an endoscopist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``endoscopist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``procedures_performed``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endoscopist |
        """
        clinic=clinic or self.generate_endoscopy_clinic(); name=name or self._person()
        record={"endoscopist_id":f"endd_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Upper GI","Colonoscopy","ERCP","EUS","Bronchoscopy","Capsule Endoscopy","Therapeutic Endoscopy","Pediatric Endoscopy"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Gastroenterology Fellowship","Endoscopy Certification","Advanced Endoscopy","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"procedures_performed":random.randint(100,8000),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",400.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","in_procedure","on_leave","training","inactive"]),"notes":random.choice(["","ERCP expert","Colonoscopy specialist","Bilingual","Advanced endoscopy"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endoscopy Patient")
    def generate_endoscopy_patient(self,clinic=None,name=None,condition=None,severity_score=None,status=None,overrides=None):
        """Generates an endoscopy patient with condition, severity level, prep status and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``severity_score`` (default ``None``): Optional severity score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``severity_score``, ``severity_level``, ``symptoms``, ``bowel_prep_done``, ``fasting_hours``, ``medications``, ``allergies``, ``pregnant``, ``previous_endoscopy``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endoscopy Patient |
        """
        clinic=clinic or self.generate_endoscopy_clinic(); name=name or self._person(); cond=condition or random.choice(self.CONDITIONS); sev=float(severity_score) if severity_score is not None else round(random.uniform(1,10),1); level="Mild" if sev<=3 else ("Moderate" if sev<=6 else ("Severe" if sev<=8 else "Critical"))
        record={"patient_id":f"endp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(1,90),"gender":random.choice(["Male","Female"]),"primary_condition":cond,"conditions":random.sample(self.CONDITIONS,k=random.randint(1,3)),"severity_score":sev,"severity_level":level,"symptoms":random.sample(["Abdominal pain","Heartburn","Bleeding","Weight loss","Nausea","Bloating","Difficulty swallowing","Diarrhea"],k=random.randint(1,4)),"bowel_prep_done":random.choice([True,True,False]),"fasting_hours":random.choice([6,8,10,12]),"medications":random.sample(["Blood thinner","Aspirin","Insulin","None"],k=random.randint(1,2)),"allergies":random.sample(["Sedation","Latex","Penicillin","None"],k=random.randint(1,2)),"pregnant":random.choice([False,False,False,True]),"previous_endoscopy":random.choice([True,False]),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","scheduled","prepared","scoped","recovery","discharged"]),"notes":random.choice(["","Bowel prep done","Fasting advised","Blood thinner reviewed","Consent signed"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endoscopy Consultation")
    def generate_endoscopy_consultation(self,clinic=None,patient=None,endoscopist=None,condition=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``endoscopist`` (default ``None``): Optional endoscopist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``endoscopist_id``, ``endoscopist_name``, ``date``, ``duration_minutes``, ``condition``, ``diagnosis``, ``recommended_procedures``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``endoscopist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endoscopy Consultation |
        """
        clinic=clinic or self.generate_endoscopy_clinic(); patient=patient or self.generate_endoscopy_patient(clinic=clinic); doc=endoscopist or self.generate_endoscopist(clinic=clinic); cond=condition or patient.get("primary_condition") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45]); fee=float(doc.get("consultation_fee",clinic.get("consultation_fee",400.0))); vat=round(fee*0.15,2); weeks=random.choice([1,2,3,4,6,8])
        record={"consultation_id":f"endc_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"endoscopist_id":doc.get("endoscopist_id"),"endoscopist_name":doc.get("name"),"date":day.isoformat(),"duration_minutes":dur,"condition":cond,"diagnosis":random.choice(["Confirmed "+cond,"Suspected "+cond,"Severe "+cond,"Improving "+cond]),"recommended_procedures":random.sample(clinic.get("procedures_available",self.PROCEDURES),k=min(len(clinic.get("procedures_available",self.PROCEDURES)), random.randint(1,4))),"plan":random.choice(["Upper Endoscopy","Colonoscopy","Biopsy","Medication","Diet Change","Follow-up","Observation","Referral"]),"follow_up_weeks":weeks,"next_follow_up_date":(day+timedelta(weeks=weeks)).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"endoscopist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Scope recommended","Prep explained","Biopsy discussed","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endoscopy Procedure")
    def generate_endoscopy_procedure(self,clinic=None,patient=None,endoscopist=None,procedure_type=None,procedure_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates an endoscopy procedure with type, sedation, findings, grade, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``endoscopist`` (default ``None``): Optional endoscopist value; the default or a generated value is used when omitted.
        - ``procedure_type`` (default ``None``): Optional procedure type override; a realistic value is chosen when omitted.
        - ``procedure_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``endoscopist_id``, ``endoscopist_name``, ``procedure_type``, ``date``, ``start_time``, ``duration_minutes``, ``sedation``, ``room``, ``findings_count``, ``findings``, ``score``, ``grade``, ``critical``, ``biopsy_taken``, ``polyps_removed``, ``post_procedure_ok``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``endoscopist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endoscopy Procedure |
        """
        clinic=clinic or self.generate_endoscopy_clinic(); patient=patient or self.generate_endoscopy_patient(clinic=clinic); doc=endoscopist or self.generate_endoscopist(clinic=clinic); ptype=procedure_type or random.choice(self.PROCEDURES); day=date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45,60,90]); findings=random.randint(0,5); cost=round(float(clinic.get("procedure_from",800.0))*random.uniform(0.8,2.0),2); vat=round(cost*0.15,2); score=max(0,100-findings*random.randint(8,15)); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=65 else "D"))
        record={"procedure_id":f"endpr_{secrets.token_hex(4)}","procedure_code":f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"endoscopist_id":doc.get("endoscopist_id"),"endoscopist_name":doc.get("name"),"procedure_type":ptype,"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:30","13:00","14:30","16:00"]),"duration_minutes":dur,"sedation":random.choice(self.SEDATIONS),"room":random.choice(["Endo Room 1","Endo Room 2","Procedure Room","Recovery Room"]),"findings_count":findings,"findings":random.sample(["Normal","Inflammation","Polyp","Ulcer","Bleeding","Stricture","Tumor","Barrett"],k=min(max(1,findings),8)),"score":score,"grade":grade,"critical":findings>=4,"biopsy_taken":random.choice([True,True,False]),"polyps_removed":random.randint(0,5),"post_procedure_ok":random.choice([True,True,False]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"endoscopist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Procedure completed","Recovery stable","Biopsy taken","Follow-up advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endoscopy Biopsy")
    def generate_endoscopy_biopsy(self,clinic=None,patient=None,endoscopist=None,procedure=None,biopsy_date=None,pathology=None,status=None,overrides=None):
        """Generates an endoscopy biopsy with pathology result, grade, fee, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``endoscopist`` (default ``None``): Optional endoscopist value; the default or a generated value is used when omitted.
        - ``procedure`` (default ``None``): Optional procedure value; the default or a generated value is used when omitted.
        - ``biopsy_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``pathology`` (default ``None``): Optional pathology value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``biopsy_id``, ``biopsy_code``, ``clinic_id``, ``procedure_id``, ``patient_id``, ``patient_name``, ``endoscopist_id``, ``endoscopist_name``, ``date``, ``site``, ``samples_count``, ``pathology``, ``malignant``, ``dysplasia``, ``h_pylori``, ``grade``, ``report_ready``, ``pathologist_name``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``procedure``, ``patient``, ``endoscopist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endoscopy Biopsy |
        """
        clinic=clinic or self.generate_endoscopy_clinic(); patient=patient or self.generate_endoscopy_patient(clinic=clinic); doc=endoscopist or self.generate_endoscopist(clinic=clinic); procedure=procedure or self.generate_endoscopy_procedure(clinic=clinic,patient=patient,endoscopist=doc); day=date.fromisoformat(str(biopsy_date)) if biopsy_date else self._date_from_days(0); path=pathology or random.choice(["Benign","Inflammatory","Dysplasia","Malignant","Inconclusive"]); fee=round(random.uniform(250,900),2); vat=round(fee*0.15,2)
        record={"biopsy_id":f"endb_{secrets.token_hex(4)}","biopsy_code":f"BIO-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"procedure_id":procedure.get("procedure_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"endoscopist_id":doc.get("endoscopist_id"),"endoscopist_name":doc.get("name"),"date":day.isoformat(),"site":random.choice(["Stomach","Duodenum","Colon","Esophagus","Rectum","Ileum"]),"samples_count":random.randint(1,6),"pathology":path,"malignant":path=="Malignant","dysplasia":path=="Dysplasia","h_pylori":random.choice([True,False]),"grade":random.choice(["A","B","C","D"]),"report_ready":random.choice([True,True,False]),"pathologist_name":self._person(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"procedure":procedure,"patient":patient,"endoscopist":doc,"currency":"SAR","status":status or random.choice(["collected","processing","completed","completed","reviewed"]),"notes":random.choice(["","Biopsy collected","Pathology processing","Report ready","Follow-up advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endoscopy Treatment Plan")
    def generate_endoscopy_treatment_plan(self,clinic=None,patient=None,endoscopist=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``endoscopist`` (default ``None``): Optional endoscopist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``endoscopist_id``, ``endoscopist_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``goals``, ``medications``, ``diet_plan``, ``per_visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``endoscopist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endoscopy Treatment Plan |
        """
        clinic=clinic or self.generate_endoscopy_clinic(); patient=patient or self.generate_endoscopy_patient(clinic=clinic); doc=endoscopist or self.generate_endoscopist(clinic=clinic); cons=consultation or self.generate_endoscopy_consultation(clinic=clinic,patient=patient,endoscopist=doc); plan_name=plan_name or random.choice(["Gastritis Plan","Ulcer Plan","Reflux Plan","Polyp Surveillance","IBD Plan","Celiac Plan","Bleeding Plan","Post-Procedure Plan"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([2,4,8,12,24]); visits=max(1,(dur+3)//4); per=round(random.uniform(180,650),2); sub=round(per*visits,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"endpl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"endoscopist_id":doc.get("endoscopist_id"),"endoscopist_name":doc.get("name"),"consultation_id":cons.get("consultation_id"),"condition":cons.get("condition"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"visits_included":visits,"visits_completed":random.randint(0,visits),"visits_remaining":0,"goals":random.sample(["Control inflammation","Heal ulcer","Clear bleeding","Prevent polyps","Manage reflux","Improve digestion"],k=random.randint(2,4)),"medications":random.sample(["PPI 40mg","Antibiotic Course","Antispasmodic","Probiotic","Iron Supplement","Steroid"],k=random.randint(1,3)),"diet_plan":random.choice(["Low Acid","Soft Diet","High Fiber","Low FODMAP","Gluten-Free","Regular"]),"per_visit_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([1,2,4]))).isoformat(),"clinic":clinic,"patient":patient,"endoscopist":doc,"consultation":cons,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Medication started","Diet explained","Follow-up in 2 weeks","Repeat scope planned"])}
        record["visits_remaining"]=max(0,visits-int(record["visits_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endoscopy Prescription")
    def generate_endoscopy_prescription(self,clinic=None,patient=None,endoscopist=None,medication=None,start_date=None,quantity=None,status=None,overrides=None):
        """Generates an endoscopy prescription with medication, dosage, quantity, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``endoscopist`` (default ``None``): Optional endoscopist value; the default or a generated value is used when omitted.
        - ``medication`` (default ``None``): Optional medication value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``endoscopist_id``, ``endoscopist_name``, ``medication``, ``start_date``, ``dosage``, ``duration_days``, ``quantity``, ``unit_price``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``complete_course``, ``take_with_food``, ``avoid_alcohol``, ``review_days``, ``clinic``, ``patient``, ``endoscopist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endoscopy Prescription |
        """
        clinic=clinic or self.generate_endoscopy_clinic(); patient=patient or self.generate_endoscopy_patient(clinic=clinic); doc=endoscopist or self.generate_endoscopist(clinic=clinic); med=medication or random.choice(["PPI 40mg","Antibiotic Course","Antispasmodic","Probiotic","Iron Supplement","Steroid","Laxative Prep","Anti-nausea"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); qty=int(quantity) if quantity is not None else random.randint(1,3); unit=round(random.uniform(35,420),2); cost=round(unit*qty,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"endrx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"endoscopist_id":doc.get("endoscopist_id"),"endoscopist_name":doc.get("name"),"medication":med,"start_date":day.isoformat(),"dosage":random.choice(["Once daily","Twice daily","Three times daily","Before procedure","As needed"]),"duration_days":random.choice([3,5,7,14,28]),"quantity":qty,"unit_price":unit,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"complete_course":True,"take_with_food":random.choice([True,True,False]),"avoid_alcohol":random.choice([True,False]),"review_days":random.choice([3,7,14,28]),"clinic":clinic,"patient":patient,"endoscopist":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Complete course stressed","Take with food","Prep instructions given","Review in 1 week"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endoscopy Appointment")
    def generate_endoscopy_appointment(self,clinic=None,patient=None,endoscopist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``endoscopist`` (default ``None``): Optional endoscopist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``endoscopist_id``, ``endoscopist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``fasting_required``, ``escort_required``, ``bowel_prep_required``, ``clinic``, ``patient``, ``endoscopist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endoscopy Appointment |
        """
        clinic=clinic or self.generate_endoscopy_clinic(); patient=patient or self.generate_endoscopy_patient(clinic=clinic); doc=endoscopist or self.generate_endoscopist(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Procedure","Follow-up","Biopsy Review","Pre-Procedure","Post-Procedure","Sedation Check"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60]); fee=float(clinic.get("procedure_from",800.0)) if apt=="Procedure" else float(clinic.get("follow_up_fee",200.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"enda_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"endoscopist_id":doc.get("endoscopist_id"),"endoscopist_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Endo Room 1","Endo Room 2","Consultation Room","Recovery Room"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"fasting_required":apt in ("Procedure","Sedation Check"),"escort_required":apt=="Procedure","bowel_prep_required":apt=="Procedure","clinic":clinic,"patient":patient,"endoscopist":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Bring escort","Bowel prep required","Fasting advised","Biopsy review"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Endoscopy Clinic Invoice")
    def generate_endoscopy_clinic_invoice(self,clinic=None,consultation=None,procedure=None,biopsy=None,treatment_plan=None,prescription=None,appointment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled endoscopy invoice from consultations, procedures, biopsies, plans, prescriptions and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``procedure`` (default ``None``): Optional procedure value; the default or a generated value is used when omitted.
        - ``biopsy`` (default ``None``): Optional biopsy value; the default or a generated value is used when omitted.
        - ``treatment_plan`` (default ``None``): Optional treatment plan value; the default or a generated value is used when omitted.
        - ``prescription`` (default ``None``): Optional prescription value; the default or a generated value is used when omitted.
        - ``appointment`` (default ``None``): Optional appointment dictionary used to link fields.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``clinic_id``, ``clinic_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``insurance_covered_percent``, ``payment_method``, ``clinic``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Endoscopy Clinic Invoice |
        """
        clinic=clinic or self.generate_endoscopy_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('condition','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if procedure: items.append({"description":f"Procedure: {procedure.get('procedure_type','')}","quantity":1,"unit_price":float(procedure.get("cost",0.0))})
        if biopsy: items.append({"description":f"Biopsy ({biopsy.get('site','')})","quantity":1,"unit_price":float(biopsy.get("fee",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if prescription: items.append({"description":f"Prescription: {prescription.get('medication','')}","quantity":1,"unit_price":float(prescription.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if not items: items.append({"description":"Endoscopy consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",400.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"endi_{secrets.token_hex(4)}","invoice_number":f"INV-END-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Procedure included","Biopsy included"])}
        return self._merge_overrides(record,overrides)
