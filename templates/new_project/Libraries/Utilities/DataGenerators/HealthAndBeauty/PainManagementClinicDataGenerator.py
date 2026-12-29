import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class PainManagementClinicDataGenerator:
    """Robot Framework library for pain-management test data: clinics, pain specialists, patients, consultations, assessments, treatment plans, procedures, prescriptions, appointments and invoices.

    Generators are dynamic, derive assessment grades, treatment plan totals, procedure and prescription totals, appointment fees and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Pain Management Clinic | city=Riyadh |
    | ${assessment}= | Generate Pain Assessment | pain_score=7 |
    | ${plan}= | Generate Pain Treatment Plan | weeks=12 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CONDITIONS=["Back Pain","Neck Pain","Sciatica","Migraine","Fibromyalgia","Arthritis","Neuropathic Pain","Post-Surgical Pain","Cancer Pain","Chronic Headache","Shoulder Pain","Knee Pain"]
    PROCEDURES=["Epidural Injection","Nerve Block","Facet Joint Injection","Radiofrequency Ablation","Trigger Point Injection","Spinal Cord Stimulator","PRP Injection","Joint Injection","Percutaneous Discectomy","Medication Management"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Pain Relief Center","Al Noor Pain Clinic","Comfort Care","Crescent Pain Management","Prime Pain Center","Oasis Pain Clinic","Falcon Pain Clinic","Restore Pain Center"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(PainManagementClinicDataGenerator.NAMES)} {random.choice(PainManagementClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Pain Conditions")
    def get_pain_conditions(self):
        """Returns supported pain conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pain Conditions |
        """
        return list(self.CONDITIONS)
    @keyword("Get Pain Procedures")
    def get_pain_procedures(self):
        """Returns supported pain management procedures.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Pain Procedures |
        """
        return list(self.PROCEDURES)
    @keyword("Generate Pain Management Clinic")
    def generate_pain_management_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates a pain management clinic with specialists, procedure rooms, equipment, services and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``specialists_count``, ``procedure_rooms``, ``recovery_beds``, ``conditions_treated``, ``procedures_available``, ``fluoroscopy_suite``, ``ultrasound_guidance``, ``radiofrequency_service``, ``spinal_stimulator_service``, ``infusion_service``, ``physical_therapy``, ``telehealth``, ``insurance_accepted``, ``consultation_fee``, ``follow_up_fee``, ``procedure_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pain Management Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"pmc_{secrets.token_hex(4)}","clinic_code":f"PM-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@painclinic.example.sa","website":f"https://www.pain_{secrets.token_hex(2)}.example.sa","specialists_count":random.randint(1,15),"procedure_rooms":random.randint(1,10),"recovery_beds":random.randint(2,20),"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(6,11)),"procedures_available":random.sample(self.PROCEDURES,k=random.randint(5,10)),"fluoroscopy_suite":random.choice([True,True,False]),"ultrasound_guidance":random.choice([True,True,False]),"radiofrequency_service":random.choice([True,True,False]),"spinal_stimulator_service":random.choice([True,True,False]),"infusion_service":random.choice([True,True,False]),"physical_therapy":random.choice([True,True,False]),"telehealth":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"consultation_fee":round(random.uniform(250,800),2),"follow_up_fee":round(random.uniform(120,350),2),"procedure_from":round(random.uniform(800,2500),2),"opening_hours":random.choice(["08:00-21:00","09:00-22:00","09:00-18:00","Sun-Thu 08:00-20:00"]),"staff_count":random.randint(10,140),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1500),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","Interventional pain","Fluoroscopy suite","Spinal stimulator","Physical therapy"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pain Specialist")
    def generate_pain_specialist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates a pain specialist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``specialist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``patients_treated``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pain Specialist |
        """
        clinic=clinic or self.generate_pain_management_clinic(); name=name or self._person()
        record={"specialist_id":f"pms_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Interventional Pain","Neuropathic Pain","Chronic Spine Pain","Cancer Pain","Headache","Musculoskeletal Pain","Pediatric Pain","Addiction Medicine"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Pain Medicine Fellowship","Interventional Pain","Ultrasound Guidance","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"patients_treated":random.randint(50,4000),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",400.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","in_procedure","on_leave","training","inactive"]),"notes":random.choice(["","Interventional expert","Bilingual","Spine specialist","Headache clinic"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pain Patient")
    def generate_pain_patient(self,clinic=None,name=None,condition=None,severity_score=None,status=None,overrides=None):
        """Generates a pain patient with condition, severity level, pain score, history and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``severity_score`` (default ``None``): Optional severity score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``severity_score``, ``severity_level``, ``pain_score``, ``pain_duration_months``, ``pain_location``, ``pain_type``, ``sleep_quality``, ``mobility_level``, ``previous_treatments``, ``medications``, ``allergies``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pain Patient |
        """
        clinic=clinic or self.generate_pain_management_clinic(); name=name or self._person(); cond=condition or random.choice(self.CONDITIONS); sev=float(severity_score) if severity_score is not None else round(random.uniform(1,10),1); level="Mild" if sev<=3 else ("Moderate" if sev<=6 else ("Severe" if sev<=8 else "Critical"))
        record={"patient_id":f"pmp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(10,90),"gender":random.choice(["Male","Female"]),"primary_condition":cond,"conditions":random.sample(self.CONDITIONS,k=random.randint(1,3)),"severity_score":sev,"severity_level":level,"pain_score":random.randint(1,10),"pain_duration_months":random.randint(1,120),"pain_location":random.choice(["Lower Back","Neck","Shoulder","Knee","Head","Abdomen","Leg","Arm"]),"pain_type":random.choice(["Sharp","Dull","Burning","Throbbing","Radiating","Stabbing"]),"sleep_quality":random.choice(["Good","Fair","Poor"]),"mobility_level":random.choice(["Independent","Assisted","Walker","Wheelchair"]),"previous_treatments":random.sample(self.PROCEDURES,k=random.randint(0,3)),"medications":random.sample(["Paracetamol","NSAID","Gabapentin","Pregabalin","Tramadol","Amitriptyline","None"],k=random.randint(1,3)),"allergies":random.sample(["NSAID","Penicillin","Latex","None"],k=random.randint(1,2)),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","in_assessment","in_treatment","follow_up","improved","discharged"]),"notes":random.choice(["","Pain score recorded","Procedure discussed","Medication reviewed","Follow-up in 4 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pain Management Consultation")
    def generate_pain_management_consultation(self,clinic=None,patient=None,specialist=None,condition=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, pain score, plan, fee, VAT, total and follow-up.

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
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``date``, ``duration_minutes``, ``condition``, ``pain_score``, ``diagnosis``, ``recommended_procedures``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pain Management Consultation |
        """
        clinic=clinic or self.generate_pain_management_clinic(); patient=patient or self.generate_pain_patient(clinic=clinic); doc=specialist or self.generate_pain_specialist(clinic=clinic); cond=condition or patient.get("primary_condition") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([20,30,45,60]); fee=float(doc.get("consultation_fee",clinic.get("consultation_fee",400.0))); vat=round(fee*0.15,2); weeks=random.choice([2,4,6,8,12])
        record={"consultation_id":f"pmc2_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"specialist_id":doc.get("specialist_id"),"specialist_name":doc.get("name"),"date":day.isoformat(),"duration_minutes":dur,"condition":cond,"pain_score":random.randint(1,10),"diagnosis":random.choice(["Confirmed "+cond,"Suspected "+cond,"Severe "+cond,"Improving "+cond]),"recommended_procedures":random.sample(clinic.get("procedures_available",self.PROCEDURES),k=min(len(clinic.get("procedures_available",self.PROCEDURES)), random.randint(1,4))),"plan":random.choice(["Medication","Physical Therapy","Injection","Nerve Block","Radiofrequency","Spinal Stimulator","Follow-up","Referral"]),"follow_up_weeks":weeks,"next_follow_up_date":(day+timedelta(weeks=weeks)).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"specialist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Injection discussed","Medication started","Physio advised","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pain Assessment")
    def generate_pain_assessment(self,clinic=None,patient=None,specialist=None,assessment_date=None,pain_score=None,function_score=None,status=None,overrides=None):
        """Generates a pain assessment with pain and function scores, grade, fee, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``assessment_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``pain_score`` (default ``None``): Optional pain score value; the default or a generated value is used when omitted.
        - ``function_score`` (default ``None``): Optional function score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``date``, ``assessment_type``, ``pain_score``, ``function_score``, ``sleep_score``, ``mobility_score``, ``score``, ``grade``, ``recommended_sessions``, ``recommended_procedure``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pain Assessment |
        """
        clinic=clinic or self.generate_pain_management_clinic(); patient=patient or self.generate_pain_patient(clinic=clinic); doc=specialist or self.generate_pain_specialist(clinic=clinic); day=date.fromisoformat(str(assessment_date)) if assessment_date else self._date_from_days(0); pain=int(pain_score) if pain_score is not None else random.randint(1,10); func=int(function_score) if function_score is not None else random.randint(20,95); score=max(0,min(100,int((100-pain*8+func)/2))); grade="A" if score>=85 else ("B" if score>=70 else ("C" if score>=50 else "D")); fee=round(random.uniform(180,550),2); vat=round(fee*0.15,2)
        record={"assessment_id":f"pma_{secrets.token_hex(4)}","assessment_code":f"ASMT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"specialist_id":doc.get("specialist_id"),"specialist_name":doc.get("name"),"date":day.isoformat(),"assessment_type":random.choice(["Initial Pain Assessment","Functional Assessment","Medication Review","Procedure Readiness","Follow-up Assessment","Disability Index"]),"pain_score":pain,"function_score":func,"sleep_score":random.randint(20,100),"mobility_score":random.randint(20,95),"score":score,"grade":grade,"recommended_sessions":random.randint(2,12),"recommended_procedure":random.choice(clinic.get("procedures_available",self.PROCEDURES)),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"specialist":doc,"currency":"SAR","status":status or random.choice(["scheduled","completed","completed","reviewed"]),"notes":random.choice(["","Pain map recorded","Functional score assessed","Procedure recommended","Reassess in 4 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pain Treatment Plan")
    def generate_pain_treatment_plan(self,clinic=None,patient=None,specialist=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a pain treatment plan with visits, goals, procedures, cost, discount, VAT and total.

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
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``goals``, ``procedures``, ``medications``, ``per_visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``specialist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pain Treatment Plan |
        """
        clinic=clinic or self.generate_pain_management_clinic(); patient=patient or self.generate_pain_patient(clinic=clinic); doc=specialist or self.generate_pain_specialist(clinic=clinic); cons=consultation or self.generate_pain_management_consultation(clinic=clinic,patient=patient,specialist=doc); plan_name=plan_name or random.choice(["Back Pain Plan","Neuropathic Pain Plan","Migraine Plan","Arthritis Plan","Post-Surgery Pain Plan","Cancer Pain Plan","Sciatica Plan","Knee Pain Plan"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([4,6,8,12,24]); visits=max(1,(dur+3)//4); per=round(random.uniform(180,650),2); sub=round(per*visits,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"pmpl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"specialist_id":doc.get("specialist_id"),"specialist_name":doc.get("name"),"consultation_id":cons.get("consultation_id"),"condition":cons.get("condition"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"visits_included":visits,"visits_completed":random.randint(0,visits),"visits_remaining":0,"goals":random.sample(["Reduce pain","Improve sleep","Restore mobility","Reduce medication","Return to work","Improve daily function"],k=random.randint(2,4)),"procedures":random.sample(clinic.get("procedures_available",self.PROCEDURES),k=min(3,len(clinic.get("procedures_available",self.PROCEDURES)))),"medications":random.sample(["Paracetamol","NSAID","Gabapentin","Pregabalin","Amitriptyline","Muscle Relaxant"],k=random.randint(1,3)),"per_visit_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([1,2,4]))).isoformat(),"clinic":clinic,"patient":patient,"specialist":doc,"consultation":cons,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Medication started","Procedure scheduled","Physio advised","Review in 2 weeks"])}
        record["visits_remaining"]=max(0,visits-int(record["visits_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pain Procedure")
    def generate_pain_procedure(self,clinic=None,patient=None,specialist=None,procedure_type=None,procedure_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a pain procedure with type, guidance, duration, cost, VAT and total.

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
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``procedure_type``, ``date``, ``start_time``, ``duration_minutes``, ``body_part``, ``guidance``, ``sedation``, ``post_procedure_ok``, ``pain_after``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pain Procedure |
        """
        clinic=clinic or self.generate_pain_management_clinic(); patient=patient or self.generate_pain_patient(clinic=clinic); doc=specialist or self.generate_pain_specialist(clinic=clinic); ptype=procedure_type or random.choice(self.PROCEDURES); day=date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45,60,90]); cost=round(random.uniform(500,5500),2); vat=round(cost*0.15,2)
        record={"procedure_id":f"pmpr_{secrets.token_hex(4)}","procedure_code":f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"specialist_id":doc.get("specialist_id"),"specialist_name":doc.get("name"),"procedure_type":ptype,"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:30","13:00","14:30","16:00"]),"duration_minutes":dur,"body_part":random.choice(["Lower Back","Neck","Shoulder","Knee","Hip","Head","Abdomen"]),"guidance":random.choice(["Fluoroscopy","Ultrasound","CT","None"]),"sedation":random.choice(["None","Local","Moderate"]),"post_procedure_ok":random.choice([True,True,False]),"pain_after":random.randint(0,8),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"specialist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Procedure completed","Pain reduced","Recovery stable","Follow-up advised"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pain Prescription")
    def generate_pain_prescription(self,clinic=None,patient=None,specialist=None,medication=None,start_date=None,quantity=None,status=None,overrides=None):
        """Generates a pain prescription with medication, dosage, quantity, cost, VAT and total.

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
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``medication``, ``start_date``, ``dosage``, ``duration_days``, ``quantity``, ``unit_price``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``complete_course``, ``take_with_food``, ``avoid_driving``, ``review_days``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pain Prescription |
        """
        clinic=clinic or self.generate_pain_management_clinic(); patient=patient or self.generate_pain_patient(clinic=clinic); doc=specialist or self.generate_pain_specialist(clinic=clinic); med=medication or random.choice(["Paracetamol 500mg","NSAID 400mg","Gabapentin 300mg","Pregabalin 75mg","Amitriptyline 10mg","Tramadol 50mg","Topical Gel","Muscle Relaxant"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); qty=int(quantity) if quantity is not None else random.randint(1,3); unit=round(random.uniform(25,350),2); cost=round(unit*qty,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"pmrx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"specialist_id":doc.get("specialist_id"),"specialist_name":doc.get("name"),"medication":med,"start_date":day.isoformat(),"dosage":random.choice(["Once daily","Twice daily","Three times daily","At night","As needed"]),"duration_days":random.choice([7,14,28,30,60]),"quantity":qty,"unit_price":unit,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"complete_course":True,"take_with_food":random.choice([True,True,False]),"avoid_driving":med in ("Tramadol 50mg","Gabapentin 300mg","Pregabalin 75mg","Amitriptyline 10mg"),"review_days":random.choice([7,14,28,60]),"clinic":clinic,"patient":patient,"specialist":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Take with food","Avoid driving","Review in 2 weeks","Side effects explained"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pain Appointment")
    def generate_pain_appointment(self,clinic=None,patient=None,specialist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates a pain clinic appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``specialist`` (default ``None``): Optional specialist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``specialist_id``, ``specialist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``bring_medications``, ``fasting_required``, ``escort_required``, ``clinic``, ``patient``, ``specialist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Pain Appointment |
        """
        clinic=clinic or self.generate_pain_management_clinic(); patient=patient or self.generate_pain_patient(clinic=clinic); doc=specialist or self.generate_pain_specialist(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Follow-up","Procedure","Assessment","Medication Review","Telehealth","Procedure Review"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60]); fee=float(clinic.get("consultation_fee",400.0)) if apt in ("Consultation","Assessment") else float(clinic.get("follow_up_fee",200.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"pma_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"specialist_id":doc.get("specialist_id"),"specialist_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","Procedure Room","Infusion Room","Telehealth"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"bring_medications":random.choice([True,True,False]),"fasting_required":apt=="Procedure","escort_required":apt=="Procedure","clinic":clinic,"patient":patient,"specialist":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Bring medications","Fasting advised","Procedure confirmed","Follow-up visit"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Pain Clinic Invoice")
    def generate_pain_clinic_invoice(self,clinic=None,consultation=None,assessment=None,treatment_plan=None,procedure=None,prescription=None,appointment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled pain clinic invoice from consultations, assessments, plans, procedures, prescriptions and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``assessment`` (default ``None``): Optional assessment value; the default or a generated value is used when omitted.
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
        | ${result}= | Generate Pain Clinic Invoice |
        """
        clinic=clinic or self.generate_pain_management_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('condition','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if assessment: items.append({"description":f"Assessment: {assessment.get('assessment_type','')}","quantity":1,"unit_price":float(assessment.get("fee",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if procedure: items.append({"description":f"Procedure: {procedure.get('procedure_type','')}","quantity":1,"unit_price":float(procedure.get("cost",0.0))})
        if prescription: items.append({"description":f"Prescription: {prescription.get('medication','')}","quantity":1,"unit_price":float(prescription.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if not items: items.append({"description":"Pain clinic consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",400.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"pmi_{secrets.token_hex(4)}","invoice_number":f"INV-PM-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Procedure included","Treatment plan included"])}
        return self._merge_overrides(record,overrides)
