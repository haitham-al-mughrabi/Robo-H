import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class OphthalmologyClinicDataGenerator:
    """Robot Framework library for ophthalmology-clinic test data: clinics, ophthalmologists, patients, consultations, eye tests, treatment plans, procedures, prescriptions, appointments and invoices.

    Generators are dynamic, derive severity levels, test results, treatment plan totals, procedure and prescription totals, appointment fees and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${clinic}= | Generate Ophthalmology Clinic | city=Riyadh |
    | ${patient}= | Generate Ophthalmology Patient | condition=Glaucoma | severity_score=7 |
    | ${plan}= | Generate Ophthalmology Treatment Plan | weeks=12 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    CONDITIONS=["Myopia","Hyperopia","Astigmatism","Cataract","Glaucoma","Macular Degeneration","Dry Eye","Conjunctivitis","Strabismus","Amblyopia","Diabetic Retinopathy","Keratoconus"]
    PROCEDURES=["Eye Exam","Visual Field Test","OCT Scan","Cataract Surgery","LASIK","Glaucoma Surgery","Retinal Laser","Intravitreal Injection","Corneal Cross-Linking","Eyelid Surgery","Strabismus Surgery","Contact Lens Fitting"]
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    CLINICS=["Eye Care Center","Al Noor Ophthalmology","Vision Plus Clinic","Crescent Eye Clinic","Clear Sight Center","Oasis Eye Clinic","Falcon Vision","Prime Eye Care"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(OphthalmologyClinicDataGenerator.NAMES)} {random.choice(OphthalmologyClinicDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get Ophthalmology Conditions")
    def get_ophthalmology_conditions(self):
        """Returns supported ophthalmology conditions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ophthalmology Conditions |
        """
        return list(self.CONDITIONS)
    @keyword("Get Ophthalmology Procedures")
    def get_ophthalmology_procedures(self):
        """Returns supported ophthalmology procedures and eye tests.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Ophthalmology Procedures |
        """
        return list(self.PROCEDURES)
    @keyword("Generate Ophthalmology Clinic")
    def generate_ophthalmology_clinic(self,name=None,city=None,status=None,overrides=None):
        """Generates an ophthalmology clinic with doctors, rooms, equipment, services and fees.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``clinic_id``, ``clinic_code``, ``name``, ``medical_director``, ``clinic_manager``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``specialists_count``, ``consultation_rooms``, ``laser_suites``, ``operating_rooms``, ``conditions_treated``, ``procedures_available``, ``oct_machine``, ``visual_field_machine``, ``lasik_service``, ``cataract_service``, ``glaucoma_service``, ``pediatric_eye_care``, ``optical_shop``, ``insurance_accepted``, ``consultation_fee``, ``follow_up_fee``, ``test_from``, ``opening_hours``, ``staff_count``, ``rating``, ``reviews_count``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ophthalmology Clinic |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.CLINICS)} {city}"
        record={"clinic_id":f"oph_{secrets.token_hex(4)}","clinic_code":f"OPH-{city[:3].upper()}-{random.randint(10,99)}","name":name,"medical_director":self._person(),"clinic_manager":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Al Malqa Street'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"care_{secrets.token_hex(3)}@ophthalmology.example.sa","website":f"https://www.eye_{secrets.token_hex(2)}.example.sa","specialists_count":random.randint(1,15),"consultation_rooms":random.randint(2,12),"laser_suites":random.randint(0,4),"operating_rooms":random.randint(0,4),"conditions_treated":random.sample(self.CONDITIONS,k=random.randint(6,11)),"procedures_available":random.sample(self.PROCEDURES,k=random.randint(6,11)),"oct_machine":random.choice([True,True,False]),"visual_field_machine":random.choice([True,True,False]),"lasik_service":random.choice([True,True,False]),"cataract_service":random.choice([True,True,False]),"glaucoma_service":random.choice([True,True,False]),"pediatric_eye_care":random.choice([True,True,False]),"optical_shop":random.choice([True,True,False]),"insurance_accepted":random.choice([True,True,False]),"consultation_fee":round(random.uniform(200,750),2),"follow_up_fee":round(random.uniform(100,320),2),"test_from":round(random.uniform(100,500),2),"opening_hours":random.choice(["09:00-21:00","10:00-22:00","09:00-18:00","Sun-Thu 09:00-20:00"]),"staff_count":random.randint(10,140),"rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,1600),"currency":"SAR","status":status or random.choice(["open","open","busy","maintenance","closed"]),"notes":random.choice(["","LASIK center","Cataract surgery","Glaucoma clinic","Pediatric eye care"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ophthalmologist")
    def generate_ophthalmologist(self,clinic=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an ophthalmologist with specialty, certifications, languages, experience and fee.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``ophthalmologist_id``, ``doctor_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``specialty``, ``license_number``, ``certifications``, ``experience_years``, ``patients_treated``, ``languages``, ``consultation_fee``, ``rating``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ophthalmologist |
        """
        clinic=clinic or self.generate_ophthalmology_clinic(); name=name or self._person()
        record={"ophthalmologist_id":f"ophd_{secrets.token_hex(4)}","doctor_code":f"DR-{random.randint(10000,99999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@doctor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(["Cataract","Glaucoma","Retina","LASIK","Pediatric Ophthalmology","Cornea","Neuro-Ophthalmology","Oculoplastics"]),"license_number":f"MED-{random.randint(10000,99999)}","certifications":random.sample(["Saudi Board","Arab Board","Ophthalmology Fellowship","Retina Fellowship","LASIK Certification","First Aid"],k=random.randint(1,4)),"experience_years":random.randint(1,30),"patients_treated":random.randint(50,4500),"languages":random.sample(["Arabic","English","French","Urdu","Tagalog"],k=random.randint(1,3)),"consultation_fee":float(clinic.get("consultation_fee",400.0)),"rating":round(random.uniform(4.1,5.0),1),"clinic":clinic,"currency":"SAR","status":status or random.choice(["active","on_duty","in_surgery","on_leave","training","inactive"]),"notes":random.choice(["","Retina expert","LASIK surgeon","Bilingual","Pediatric specialist"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ophthalmology Patient")
    def generate_ophthalmology_patient(self,clinic=None,name=None,condition=None,severity_score=None,status=None,overrides=None):
        """Generates a patient with eye condition, severity level, visual acuity, eye pressure and contacts.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``severity_score`` (default ``None``): Optional severity score value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``patient_id``, ``patient_code``, ``clinic_id``, ``clinic_name``, ``name``, ``email``, ``phone``, ``age``, ``gender``, ``primary_condition``, ``conditions``, ``severity_score``, ``severity_level``, ``right_eye_acuity``, ``left_eye_acuity``, ``right_eye_pressure_mmhg``, ``left_eye_pressure_mmhg``, ``glasses_required``, ``contact_lens_user``, ``diabetes``, ``family_history``, ``symptoms``, ``allergies``, ``insurance_provider``, ``clinic``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ophthalmology Patient |
        """
        clinic=clinic or self.generate_ophthalmology_clinic(); name=name or self._person(); cond=condition or random.choice(self.CONDITIONS); sev=float(severity_score) if severity_score is not None else round(random.uniform(1,10),1); level="Mild" if sev<=3 else ("Moderate" if sev<=6 else ("Severe" if sev<=8 else "Critical"))
        record={"patient_id":f"ophp_{secrets.token_hex(4)}","patient_code":f"PAT-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@patient.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","age":random.randint(1,90),"gender":random.choice(["Male","Female"]),"primary_condition":cond,"conditions":random.sample(self.CONDITIONS,k=random.randint(1,3)),"severity_score":sev,"severity_level":level,"right_eye_acuity":random.choice(["20/20","20/25","20/30","20/40","20/60","20/100","20/200"]),"left_eye_acuity":random.choice(["20/20","20/25","20/30","20/40","20/60","20/100","20/200"]),"right_eye_pressure_mmhg":round(random.uniform(10,28),1),"left_eye_pressure_mmhg":round(random.uniform(10,28),1),"glasses_required":random.choice([True,True,False]),"contact_lens_user":random.choice([True,False]),"diabetes":random.choice([True,False]),"family_history":random.choice([True,True,False]),"symptoms":random.sample(["Blurred vision","Eye pain","Redness","Watery eyes","Light sensitivity","Floaters","Headaches"],k=random.randint(1,4)),"allergies":random.sample(["Drops","Penicillin","Latex","None"],k=random.randint(1,2)),"insurance_provider":random.choice(["Bupa","Tawuniya","MedGulf","Al Rajhi Takaful","Self-pay"]),"clinic":clinic,"currency":"SAR","status":status or random.choice(["new","active","in_treatment","follow_up","post_op","recovered","discharged"]),"notes":random.choice(["","Glasses prescribed","Drops prescribed","Cataract evaluation","Follow-up in 2 weeks"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ophthalmology Consultation")
    def generate_ophthalmology_consultation(self,clinic=None,patient=None,ophthalmologist=None,condition=None,consultation_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates a consultation with diagnosis, plan, fee, VAT, total and follow-up.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``ophthalmologist`` (default ``None``): Optional ophthalmologist value; the default or a generated value is used when omitted.
        - ``condition`` (default ``None``): Optional condition value; the default or a generated value is used when omitted.
        - ``consultation_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``consultation_id``, ``consultation_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``ophthalmologist_id``, ``ophthalmologist_name``, ``date``, ``duration_minutes``, ``condition``, ``diagnosis``, ``recommended_tests``, ``plan``, ``follow_up_weeks``, ``next_follow_up_date``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``ophthalmologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ophthalmology Consultation |
        """
        clinic=clinic or self.generate_ophthalmology_clinic(); patient=patient or self.generate_ophthalmology_patient(clinic=clinic); doc=ophthalmologist or self.generate_ophthalmologist(clinic=clinic); cond=condition or patient.get("primary_condition") or random.choice(self.CONDITIONS); day=date.fromisoformat(str(consultation_date)) if consultation_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45]); fee=float(doc.get("consultation_fee",clinic.get("consultation_fee",400.0))); vat=round(fee*0.15,2); weeks=random.choice([1,2,3,4,6,8,12])
        record={"consultation_id":f"ophc_{secrets.token_hex(4)}","consultation_code":f"CONS-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"ophthalmologist_id":doc.get("ophthalmologist_id"),"ophthalmologist_name":doc.get("name"),"date":day.isoformat(),"duration_minutes":dur,"condition":cond,"diagnosis":random.choice(["Confirmed "+cond,"Suspected "+cond,"Severe "+cond,"Improving "+cond]),"recommended_tests":random.sample(clinic.get("procedures_available",self.PROCEDURES),k=min(len(clinic.get("procedures_available",self.PROCEDURES)), random.randint(1,4))),"plan":random.choice(["Observation","Eye Drops","Glasses","Contact Lenses","Laser Treatment","Surgery","Follow-up","Referral"]),"follow_up_weeks":weeks,"next_follow_up_date":(day+timedelta(weeks=weeks)).isoformat(),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"clinic":clinic,"patient":patient,"ophthalmologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Drops prescribed","Surgery discussed","Visual field ordered","Follow-up booked"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ophthalmology Eye Test")
    def generate_ophthalmology_eye_test(self,clinic=None,patient=None,ophthalmologist=None,test_name=None,test_date=None,status=None,overrides=None):
        """Generates an eye test with visual acuity, eye pressure, result flag, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``ophthalmologist`` (default ``None``): Optional ophthalmologist value; the default or a generated value is used when omitted.
        - ``test_name`` (default ``None``): Optional test name override; a realistic value is chosen when omitted.
        - ``test_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``test_id``, ``test_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``ophthalmologist_id``, ``ophthalmologist_name``, ``test_name``, ``date``, ``right_eye_value``, ``left_eye_value``, ``unit``, ``normal_range``, ``flag``, ``critical``, ``notified_doctor``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``ophthalmologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ophthalmology Eye Test |
        """
        clinic=clinic or self.generate_ophthalmology_clinic(); patient=patient or self.generate_ophthalmology_patient(clinic=clinic); doc=ophthalmologist or self.generate_ophthalmologist(clinic=clinic); test=test_name or random.choice(["Visual Acuity Test","Eye Pressure Test","Visual Field Test","OCT Scan","Retina Exam","Color Vision Test","Corneal Topography","Slit Lamp Exam","Pupil Dilation"]); day=date.fromisoformat(str(test_date)) if test_date else self._date_from_days(0); val=round(random.uniform(0.1,35.0),2); flag=random.choice(["Normal","Normal","Borderline","Abnormal","Critical"]); cost=round(float(clinic.get("test_from",200.0))*random.uniform(0.8,1.8),2); vat=round(cost*0.15,2)
        record={"test_id":f"opht_{secrets.token_hex(4)}","test_code":f"TEST-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"ophthalmologist_id":doc.get("ophthalmologist_id"),"ophthalmologist_name":doc.get("name"),"test_name":test,"date":day.isoformat(),"right_eye_value":val,"left_eye_value":round(random.uniform(0.1,35.0),2),"unit":random.choice(["mmHg","mm","diopters","logMAR","score"]),"normal_range":random.choice(["10-21 mmHg","20/20","<1.0","<20 um","Normal"]),"flag":flag,"critical":flag=="Critical","notified_doctor":random.choice([True,True,False]) if flag=="Critical" else False,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"ophthalmologist":doc,"currency":"SAR","status":status or random.choice(["ordered","completed","completed","completed","reviewed"]),"notes":random.choice(["","Test completed","Doctor notified","Repeat in 1 month","OCT images saved"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ophthalmology Treatment Plan")
    def generate_ophthalmology_treatment_plan(self,clinic=None,patient=None,ophthalmologist=None,consultation=None,plan_name=None,start_date=None,weeks=None,status=None,overrides=None):
        """Generates a treatment plan with visits, goals, medications, cost, discount, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``ophthalmologist`` (default ``None``): Optional ophthalmologist value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``plan_name`` (default ``None``): Optional plan name override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``weeks`` (default ``None``): Optional weeks value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``plan_id``, ``plan_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``ophthalmologist_id``, ``ophthalmologist_name``, ``consultation_id``, ``condition``, ``plan_name``, ``start_date``, ``end_date``, ``weeks``, ``visits_included``, ``visits_completed``, ``visits_remaining``, ``goals``, ``monitoring``, ``medications``, ``per_visit_fee``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``review_date``, ``clinic``, ``patient``, ``ophthalmologist``, ``consultation``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ophthalmology Treatment Plan |
        """
        clinic=clinic or self.generate_ophthalmology_clinic(); patient=patient or self.generate_ophthalmology_patient(clinic=clinic); doc=ophthalmologist or self.generate_ophthalmologist(clinic=clinic); cons=consultation or self.generate_ophthalmology_consultation(clinic=clinic,patient=patient,ophthalmologist=doc); plan_name=plan_name or random.choice(["Glaucoma Control Plan","Cataract Plan","Dry Eye Plan","Retina Plan","Myopia Control Plan","Post-LASIK Plan","Strabismus Plan","Keratoconus Plan"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); dur=int(weeks) if weeks is not None else random.choice([2,4,6,8,12,24]); visits=max(1,(dur+3)//4); per=round(random.uniform(180,650),2); sub=round(per*visits,2); dp=10 if dur>=12 else 0; disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"plan_id":f"ophpl_{secrets.token_hex(4)}","plan_code":f"PLAN-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"ophthalmologist_id":doc.get("ophthalmologist_id"),"ophthalmologist_name":doc.get("name"),"consultation_id":cons.get("consultation_id"),"condition":cons.get("condition"),"plan_name":plan_name,"start_date":day.isoformat(),"end_date":(day+timedelta(weeks=dur)).isoformat(),"weeks":dur,"visits_included":visits,"visits_completed":random.randint(0,visits),"visits_remaining":0,"goals":random.sample(["Control eye pressure","Improve vision","Prevent progression","Reduce inflammation","Recover after surgery","Maintain eye health"],k=random.randint(2,4)),"monitoring":random.sample(["Eye pressure weekly","Visual field","OCT scan","Retina exam","Visual acuity","Corneal topography"],k=random.randint(2,4)),"medications":random.sample(["Timolol Drops","Latanoprost Drops","Artificial Tears","Antibiotic Drops","Steroid Drops","Lubricant Gel"],k=random.randint(1,3)),"per_visit_fee":per,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"review_date":(day+timedelta(weeks=random.choice([1,2,4]))).isoformat(),"clinic":clinic,"patient":patient,"ophthalmologist":doc,"consultation":cons,"currency":"SAR","status":status or random.choice(["draft","active","active","completed","cancelled"]),"notes":random.choice(["","Drops started","Monitor pressure","Follow-up in 2 weeks","OCT scheduled"])}
        record["visits_remaining"]=max(0,visits-int(record["visits_completed"]))
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ophthalmology Procedure")
    def generate_ophthalmology_procedure(self,clinic=None,patient=None,ophthalmologist=None,procedure_type=None,procedure_date=None,duration_minutes=None,status=None,overrides=None):
        """Generates an ophthalmology procedure with type, duration, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``ophthalmologist`` (default ``None``): Optional ophthalmologist value; the default or a generated value is used when omitted.
        - ``procedure_type`` (default ``None``): Optional procedure type override; a realistic value is chosen when omitted.
        - ``procedure_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``procedure_id``, ``procedure_code``, ``clinic_id``, ``patient_id``, ``patient_name``, ``ophthalmologist_id``, ``ophthalmologist_name``, ``procedure_type``, ``date``, ``start_time``, ``duration_minutes``, ``eye``, ``anesthesia``, ``operating_room``, ``lens_implanted``, ``post_procedure_ok``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``clinic``, ``patient``, ``ophthalmologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ophthalmology Procedure |
        """
        clinic=clinic or self.generate_ophthalmology_clinic(); patient=patient or self.generate_ophthalmology_patient(clinic=clinic); doc=ophthalmologist or self.generate_ophthalmologist(clinic=clinic); ptype=procedure_type or random.choice(["Cataract Surgery","LASIK","Glaucoma Surgery","Retinal Laser","Intravitreal Injection","Corneal Cross-Linking","Eyelid Surgery","Strabismus Surgery"]); day=date.fromisoformat(str(procedure_date)) if procedure_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([15,20,30,45,60,90]); cost=round(random.uniform(500,6500),2); vat=round(cost*0.15,2)
        record={"procedure_id":f"ophpr_{secrets.token_hex(4)}","procedure_code":f"PROC-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"ophthalmologist_id":doc.get("ophthalmologist_id"),"ophthalmologist_name":doc.get("name"),"procedure_type":ptype,"date":day.isoformat(),"start_time":random.choice(["08:00","09:00","10:00","11:30","13:00","14:30","16:00"]),"duration_minutes":dur,"eye":random.choice(["Right","Left","Both"]),"anesthesia":random.choice(["Topical","Local","Sedation","General"]),"operating_room":random.choice(["OR 1","OR 2","Laser Suite","Minor OR"]),"lens_implanted":ptype=="Cataract Surgery" or random.choice([False,False,True]),"post_procedure_ok":random.choice([True,True,False]),"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"clinic":clinic,"patient":patient,"ophthalmologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","in_progress","completed","completed","completed","cancelled"]),"notes":random.choice(["","Procedure completed","Post-op drops advised","Vision improving","Follow-up next day"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ophthalmology Prescription")
    def generate_ophthalmology_prescription(self,clinic=None,patient=None,ophthalmologist=None,medication=None,start_date=None,quantity=None,status=None,overrides=None):
        """Generates an ophthalmology prescription with medication, dosage, quantity, cost, VAT and total.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``ophthalmologist`` (default ``None``): Optional ophthalmologist value; the default or a generated value is used when omitted.
        - ``medication`` (default ``None``): Optional medication value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``prescription_id``, ``prescription_number``, ``clinic_id``, ``patient_id``, ``patient_name``, ``ophthalmologist_id``, ``ophthalmologist_name``, ``medication``, ``start_date``, ``dosage``, ``eye``, ``duration_days``, ``quantity``, ``unit_price``, ``cost``, ``vat_percent``, ``vat_amount``, ``total``, ``complete_course``, ``shake_well``, ``avoid_contact_lenses``, ``review_days``, ``clinic``, ``patient``, ``ophthalmologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ophthalmology Prescription |
        """
        clinic=clinic or self.generate_ophthalmology_clinic(); patient=patient or self.generate_ophthalmology_patient(clinic=clinic); doc=ophthalmologist or self.generate_ophthalmologist(clinic=clinic); med=medication or random.choice(["Timolol Drops","Latanoprost Drops","Artificial Tears","Antibiotic Drops","Steroid Drops","Lubricant Gel","Atropine Drops","Anti-inflammatory Drops"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); qty=int(quantity) if quantity is not None else random.randint(1,3); unit=round(random.uniform(35,420),2); cost=round(unit*qty,2); vat=round(cost*0.15,2)
        record={"prescription_id":f"ophrx_{secrets.token_hex(4)}","prescription_number":f"RX-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"ophthalmologist_id":doc.get("ophthalmologist_id"),"ophthalmologist_name":doc.get("name"),"medication":med,"start_date":day.isoformat(),"dosage":random.choice(["Once daily","Twice daily","Three times daily","Every 8 hours","As needed"]),"eye":random.choice(["Right","Left","Both"]),"duration_days":random.choice([7,14,28,30,60,90]),"quantity":qty,"unit_price":unit,"cost":cost,"vat_percent":15.0,"vat_amount":vat,"total":round(cost+vat,2),"complete_course":True,"shake_well":random.choice([True,True,False]),"avoid_contact_lenses":med in ("Antibiotic Drops","Steroid Drops","Lubricant Gel"),"review_days":random.choice([7,14,28,60]),"clinic":clinic,"patient":patient,"ophthalmologist":doc,"currency":"SAR","status":status or random.choice(["prescribed","prescribed","dispensed","in_use","completed","cancelled"]),"notes":random.choice(["","Complete course stressed","Shake before use","Review in 2 weeks","Avoid contact lenses"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ophthalmology Appointment")
    def generate_ophthalmology_appointment(self,clinic=None,patient=None,ophthalmologist=None,appointment_type=None,start_date=None,status=None,overrides=None):
        """Generates an appointment with schedule, duration, fee, VAT and status.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``patient`` (default ``None``): Optional patient value; the default or a generated value is used when omitted.
        - ``ophthalmologist`` (default ``None``): Optional ophthalmologist value; the default or a generated value is used when omitted.
        - ``appointment_type`` (default ``None``): Optional appointment type override; a realistic value is chosen when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``appointment_id``, ``appointment_code``, ``clinic_id``, ``clinic_name``, ``patient_id``, ``patient_name``, ``ophthalmologist_id``, ``ophthalmologist_name``, ``appointment_type``, ``date``, ``start_time``, ``start_at``, ``end_at``, ``duration_minutes``, ``room``, ``fee``, ``vat_percent``, ``vat_amount``, ``total``, ``reminder_sent``, ``dilate_eyes``, ``bring_glasses``, ``clinic``, ``patient``, ``ophthalmologist``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ophthalmology Appointment |
        """
        clinic=clinic or self.generate_ophthalmology_clinic(); patient=patient or self.generate_ophthalmology_patient(clinic=clinic); doc=ophthalmologist or self.generate_ophthalmologist(clinic=clinic); apt=appointment_type or random.choice(["Consultation","Follow-up","Eye Test","Pre-Op","Post-Op","Laser Consultation","Contact Lens Fitting"]); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(None); st=random.choice(["08:30","09:30","10:30","11:30","13:00","14:30","16:00"]); h,m=(int(x) for x in st.split(":")[:2]); starts=datetime(day.year,day.month,day.day,h,m,tzinfo=timezone.utc); dur=random.choice([15,20,30,45,60]); fee=float(clinic.get("consultation_fee",400.0)) if apt in ("Consultation","Laser Consultation") else float(clinic.get("follow_up_fee",200.0)); vat=round(fee*0.15,2)
        record={"appointment_id":f"opha_{secrets.token_hex(4)}","appointment_code":f"APT-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"patient_id":patient.get("patient_id"),"patient_name":patient.get("name"),"ophthalmologist_id":doc.get("ophthalmologist_id"),"ophthalmologist_name":doc.get("name"),"appointment_type":apt,"date":day.isoformat(),"start_time":st,"start_at":self._iso(starts),"end_at":self._iso(starts+timedelta(minutes=dur)),"duration_minutes":dur,"room":random.choice(["Room 1","Room 2","Eye Test Room","Laser Suite","Operating Room"]),"fee":fee,"vat_percent":15.0,"vat_amount":vat,"total":round(fee+vat,2),"reminder_sent":random.choice([True,True,False]),"dilate_eyes":apt in ("Eye Test","Consultation","Follow-up"),"bring_glasses":random.choice([True,True,False]),"clinic":clinic,"patient":patient,"ophthalmologist":doc,"currency":"SAR","status":status or random.choice(["scheduled","confirmed","checked_in","completed","cancelled","no_show"]),"notes":random.choice(["","Bring glasses","Eyes may be dilated","Post-op check","Follow-up appointment"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Ophthalmology Clinic Invoice")
    def generate_ophthalmology_clinic_invoice(self,clinic=None,consultation=None,eye_test=None,treatment_plan=None,procedure=None,prescription=None,appointment=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled ophthalmology invoice from consultations, tests, plans, procedures, prescriptions and appointments.

        Arguments:
        - ``clinic`` (default ``None``): Optional clinic value; the default or a generated value is used when omitted.
        - ``consultation`` (default ``None``): Optional consultation value; the default or a generated value is used when omitted.
        - ``eye_test`` (default ``None``): Optional eye test value; the default or a generated value is used when omitted.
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
        | ${result}= | Generate Ophthalmology Clinic Invoice |
        """
        clinic=clinic or self.generate_ophthalmology_clinic(); items=[]
        if consultation: items.append({"description":f"Consultation: {consultation.get('condition','')}","quantity":1,"unit_price":float(consultation.get("fee",0.0))})
        if eye_test: items.append({"description":f"Eye test: {eye_test.get('test_name','')}","quantity":1,"unit_price":float(eye_test.get("cost",0.0))})
        if treatment_plan: items.append({"description":f"Treatment plan: {treatment_plan.get('plan_name','')}","quantity":1,"unit_price":float(treatment_plan.get("subtotal",0.0))})
        if procedure: items.append({"description":f"Procedure: {procedure.get('procedure_type','')}","quantity":1,"unit_price":float(procedure.get("cost",0.0))})
        if prescription: items.append({"description":f"Prescription: {prescription.get('medication','')}","quantity":1,"unit_price":float(prescription.get("cost",0.0))})
        if appointment: items.append({"description":f"{appointment.get('appointment_type','Appointment')}","quantity":1,"unit_price":float(appointment.get("fee",0.0))})
        if not items: items.append({"description":"Ophthalmology consultation","quantity":1,"unit_price":float(clinic.get("consultation_fee",400.0))})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"ophi_{secrets.token_hex(4)}","invoice_number":f"INV-OPH-{random.randint(100000,999999)}","clinic_id":clinic.get("clinic_id"),"clinic_name":clinic.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=14)).isoformat(),"insurance_covered_percent":random.choice([0,20,40,60,80]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Insurance","Cash"]),"clinic":clinic,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Insurance claim ready","Procedure included","Treatment plan included"])}
        return self._merge_overrides(record,overrides)
