import random, secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library

@library(doc_format='ROBOT')
class EdTechPlatformDataGenerator:
    """Robot Framework library for edtech-platform test data: platforms, instructors, students, courses, enrollments, live classes, quizzes, certificates, corporate training contracts and invoices.

    Generators are dynamic, derive course margins, enrollment totals and discounts, live-class fees, quiz grades, certificate eligibility, contract totals and invoice totals from linked records and accept optional explicit arguments plus an ``overrides`` dictionary.

    Examples:
    | ${platform}= | Generate EdTech Platform | city=Riyadh |
    | ${course}= | Generate EdTech Course | lessons=24 | price=499 |
    | ${enrollment}= | Generate EdTech Enrollment | months=12 |
    """
    ROBOT_LIBRARY_SCOPE='GLOBAL'; ROBOT_LIBRARY_VERSION='1.0.0'
    SUBJECTS=["Programming","Data Science","Mathematics","Physics","English","Arabic","Design","Cybersecurity","Cloud Computing","AI","Finance","Project Management","Digital Marketing","Leadership","Accounting","UI/UX"]
    PLANS={"Monthly":149.0,"Quarterly":399.0,"Annual":1299.0,"Student Annual":799.0,"Professional":1999.0,"Corporate Seat":1499.0}
    CITIES=["Riyadh","Jeddah","Dammam","Khobar","Makkah","Madinah","AlUla","Tabuk","Qassim"]
    DISTRICTS=["Al Olaya","Al Malqa","Al Hamra","Al Rawdah","Al Yasmin","Al Nakheel","Al Sahafah","Al Muruj"]
    NAMES=["Ahmed","Sara","Khalid","Noura","Omar","Layla","Faisal","Reem","Huda","Majid"]; LASTS=["Al-Harbi","Al-Qahtani","Al-Otaibi","Al-Ghamdi","Al-Zahrani","Al-Shehri"]
    PLATFORMS=["EduNova","Al Noor Academy","SkillBridge","LearnSphere","Falcon Learning","BrightPath","CodeCraft Academy","Knowledge Hub"]
    def _now(self): return datetime.now(timezone.utc).replace(microsecond=0)
    def _iso(self,dt): return dt.isoformat().replace("+00:00","Z")
    @staticmethod
    def _person(): return f"{random.choice(EdTechPlatformDataGenerator.NAMES)} {random.choice(EdTechPlatformDataGenerator.LASTS)}"
    @staticmethod
    def _merge_overrides(record,overrides):
        if overrides:
            if not isinstance(overrides,dict): raise TypeError("overrides must be a dictionary")
            record.update(overrides)
        return record
    def _date_from_days(self,days): return self._now().date()+timedelta(days=int(days if days is not None else random.randint(0,21)))
    @keyword("Get EdTech Subjects")
    def get_edtech_subjects(self):
        """Returns supported edtech subjects.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get EdTech Subjects |
        """
        return list(self.SUBJECTS)
    @keyword("Get EdTech Plans")
    def get_edtech_plans(self):
        """Returns supported edtech subscription plans.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get EdTech Plans |
        """
        return list(self.PLANS.keys())
    @keyword("Generate EdTech Platform")
    def generate_edtech_platform(self,name=None,city=None,status=None,overrides=None):
        """Generates an edtech platform with instructors, courses, plans, features, languages and status.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``city`` (default ``None``): Optional city name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``platform_id``, ``platform_code``, ``name``, ``founder_name``, ``ceo_name``, ``city``, ``district``, ``address``, ``phone``, ``email``, ``website``, ``instructors_count``, ``courses_count``, ``students_count``, ``subjects``, ``plans``, ``languages``, ``live_classes``, ``mobile_app``, ``offline_access``, ``certificates``, ``corporate_training``, ``government_training``, ``university_partnerships``, ``ai_tutor``, ``interactive_labs``, ``payment_plans``, ``regional_pricing``, ``currency``, ``rating``, ``reviews_count``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate EdTech Platform |
        """
        city=city or random.choice(self.CITIES); name=name or f"{random.choice(self.PLATFORMS)} {city}"
        record={"platform_id":f"edp_{secrets.token_hex(4)}","platform_code":f"EDU-{city[:3].upper()}-{random.randint(10,99)}","name":name,"founder_name":self._person(),"ceo_name":self._person(),"city":city,"district":random.choice(self.DISTRICTS),"address":f"{random.choice(['King Fahd Road','Olaya Street','Tahlia Street','Digital City'])}, {city}","phone":f"+96611{random.randint(1000000,9999999)}","email":f"support_{secrets.token_hex(3)}@edtech.example.sa","website":f"https://www.edtech_{secrets.token_hex(2)}.example.sa","instructors_count":random.randint(5,300),"courses_count":random.randint(10,900),"students_count":random.randint(100,50000),"subjects":random.sample(self.SUBJECTS,k=random.randint(4,9)),"plans":list(self.PLANS.keys()),"languages":random.sample(["Arabic","English","French","Spanish","Turkish"],k=random.randint(1,3)),"live_classes":random.choice([True,True,True]),"mobile_app":random.choice([True,True,True]),"offline_access":random.choice([True,True,False]),"certificates":random.choice([True,True,False]),"corporate_training":random.choice([True,True,False]),"government_training":random.choice([True,True,False]),"university_partnerships":random.choice([True,False]),"ai_tutor":random.choice([True,False]),"interactive_labs":random.choice([True,True,False]),"payment_plans":random.choice([True,True,False]),"regional_pricing":random.choice([True,False]),"currency":"SAR","rating":round(random.uniform(4.0,4.9),1),"reviews_count":random.randint(10,3000),"status":status or random.choice(["active","active","growing","maintenance","inactive"]),"notes":random.choice(["","Live classes","Arabic content","Corporate training","Certificates included"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate EdTech Instructor")
    def generate_edtech_instructor(self,platform=None,name=None,specialty=None,status=None,overrides=None):
        """Generates an instructor with specialty, certifications, experience, rating and hourly rate.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``specialty`` (default ``None``): Optional technician/artist specialty override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``instructor_id``, ``instructor_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``specialty``, ``certifications``, ``experience_years``, ``students_taught``, ``courses_published``, ``languages``, ``hourly_rate``, ``rating``, ``reviews_count``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate EdTech Instructor |
        """
        platform=platform or self.generate_edtech_platform(); name=name or self._person()
        record={"instructor_id":f"edins_{secrets.token_hex(4)}","instructor_code":f"INS-{random.randint(10000,99999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@instructor.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","specialty":specialty or random.choice(platform.get("subjects",self.SUBJECTS)),"certifications":random.sample(["Teaching Certificate","Subject Matter Expert","Instructional Design","Python Certification","Cloud Certification","Data Analytics Certificate","Project Management","UX Certification"],k=random.randint(1,4)),"experience_years":random.randint(1,25),"students_taught":random.randint(20,5000),"courses_published":random.randint(1,40),"languages":random.sample(["Arabic","English","French","Spanish","Turkish"],k=random.randint(1,3)),"hourly_rate":round(random.uniform(150,650),2),"rating":round(random.uniform(4.1,5.0),1),"reviews_count":random.randint(5,1800),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","teaching","recording","on_leave","inactive"]),"notes":random.choice(["","Top rated","Bilingual","Part-time","Industry expert"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate EdTech Student")
    def generate_edtech_student(self,platform=None,name=None,student_type=None,status=None,overrides=None):
        """Generates a student with type, contact, interests, progress and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``student_type`` (default ``None``): Optional student type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``student_id``, ``student_code``, ``platform_id``, ``platform_name``, ``name``, ``email``, ``phone``, ``student_type``, ``city``, ``job_title``, ``interests``, ``preferred_language``, ``courses_completed``, ``certificates_earned``, ``progress_percent``, ``average_quiz_score``, ``streak_days``, ``subscription_plan``, ``subscription_active``, ``referral_source``, ``platform``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate EdTech Student |
        """
        platform=platform or self.generate_edtech_platform(); name=name or self._person()
        record={"student_id":f"edstu_{secrets.token_hex(4)}","student_code":f"STU-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"name":name,"email":f"{name.lower().replace(' ','.')}_{random.randint(10,99)}@student.example.sa","phone":f"+9665{random.choice('0345689')}{''.join(random.choices('0123456789',k=7))}","student_type":student_type or random.choice(["Professional","University Student","School Student","Career Switcher","Corporate Learner","Lifelong Learner","Teacher"]),"city":random.choice(self.CITIES),"job_title":random.choice(["Software Developer","Analyst","Teacher","Student","Manager","Engineer","Designer","Marketer"]),"interests":random.sample(self.SUBJECTS,k=random.randint(2,5)),"preferred_language":random.choice(["Arabic","English","Bilingual"]),"courses_completed":random.randint(0,60),"certificates_earned":random.randint(0,20),"progress_percent":random.randint(0,100),"average_quiz_score":round(random.uniform(40,100),1),"streak_days":random.randint(0,180),"subscription_plan":random.choice(list(self.PLANS.keys())),"subscription_active":random.choice([True,True,False]),"referral_source":random.choice(["Website","Social Media","School","Employer","Friend","Ad","University"]),"platform":platform,"currency":"SAR","status":status or random.choice(["active","active","active","trial","inactive","completed"]),"notes":random.choice(["","Loves quizzes","Career changer","Active streak","Corporate learner"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate EdTech Course")
    def generate_edtech_course(self,platform=None,instructor=None,title=None,subject=None,lessons=None,price=None,overrides=None):
        """Generates a course with subject, lessons, duration, price, cost, margin, ratings and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``title`` (default ``None``): Optional title override.
        - ``subject`` (default ``None``): Optional subject value; the default or a generated value is used when omitted.
        - ``lessons`` (default ``None``): Optional lessons value; the default or a generated value is used when omitted.
        - ``price`` (default ``None``): Optional price override (SAR).
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``course_id``, ``course_code``, ``platform_id``, ``platform_name``, ``instructor_id``, ``instructor_name``, ``title``, ``subject``, ``level``, ``lessons_count``, ``duration_minutes``, ``price``, ``cost_price``, ``margin_amount``, ``margin_percent``, ``language``, ``certificate_included``, ``live_sessions``, ``interactive_labs``, ``projects_count``, ``quizzes_count``, ``assignments_count``, ``downloadable_resources``, ``subtitles``, ``rating``, ``reviews_count``, ``enrollments_count``, ``updated_date``, ``platform``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate EdTech Course |
        """
        platform=platform or self.generate_edtech_platform(); instructor=instructor or self.generate_edtech_instructor(platform=platform); subject=subject or random.choice(platform.get("subjects",self.SUBJECTS)); title=title or f"{random.choice(['Mastering','Complete','Practical','Ultimate','Intro to'])} {subject}"; count=int(lessons) if lessons is not None else random.randint(8,72); price=float(price) if price is not None else round(random.uniform(199,1499),2); cost=round(price*random.uniform(0.3,0.55),2)
        record={"course_id":f"edc_{secrets.token_hex(4)}","course_code":f"COURSE-{random.randint(1000,9999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"instructor_id":instructor.get("instructor_id"),"instructor_name":instructor.get("name"),"title":title,"subject":subject,"level":random.choice(["Beginner","Intermediate","Advanced","All Levels"]),"lessons_count":count,"duration_minutes":count*random.choice([12,15,20,25,35]),"price":price,"cost_price":cost,"margin_amount":round(price-cost,2),"margin_percent":round((price-cost)/price*100.0,1) if price else 0.0,"language":random.choice(["Arabic","English","Bilingual"]),"certificate_included":random.choice([True,True,False]),"live_sessions":random.choice([True,False]),"interactive_labs":random.choice([True,True,False]),"projects_count":random.randint(0,15),"quizzes_count":random.randint(2,30),"assignments_count":random.randint(0,20),"downloadable_resources":random.randint(0,40),"subtitles":random.sample(["Arabic","English","French","Spanish"],k=random.randint(1,3)),"rating":round(random.uniform(4.0,5.0),1),"reviews_count":random.randint(0,3000),"enrollments_count":random.randint(0,15000),"updated_date":self._date_from_days(-random.randint(0,400)).isoformat(),"platform":platform,"instructor":instructor,"currency":"SAR","status":random.choice(["published","published","published","draft","archived","coming_soon"]),"notes":random.choice(["","Bestseller","New content","Includes projects","Certificate included"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate EdTech Enrollment")
    def generate_edtech_enrollment(self,platform=None,student=None,course=None,plan=None,months=None,start_date=None,discount_percent=None,status=None,overrides=None):
        """Generates an enrollment with plan, period, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``plan`` (default ``None``): Optional plan/package name override.
        - ``months`` (default ``None``): Optional months value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``enrollment_id``, ``enrollment_number``, ``platform_id``, ``student_id``, ``student_name``, ``course_id``, ``course_title``, ``plan``, ``start_date``, ``end_date``, ``months``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``courses_included``, ``live_classes_included``, ``certificate_access``, ``mentor_support``, ``payment_method``, ``paid``, ``platform``, ``student``, ``course``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate EdTech Enrollment |
        """
        platform=platform or self.generate_edtech_platform(); student=student or self.generate_edtech_student(platform=platform); course=course or self.generate_edtech_course(platform=platform); plan=plan if plan in self.PLANS else random.choice(list(self.PLANS.keys())); dur=int(months) if months is not None else (1 if "Monthly" in plan else (3 if "Quarterly" in plan else 12)); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); base=float(self.PLANS[plan]); sub=round(base*dur/(1 if plan=="Monthly" else (3 if plan=="Quarterly" else 12)),2); dp=float(discount_percent) if discount_percent is not None else (15 if dur>=12 else (8 if dur>=6 else 0)); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"enrollment_id":f"edenr_{secrets.token_hex(4)}","enrollment_number":f"ENR-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"student_id":student.get("student_id"),"student_name":student.get("name"),"course_id":course.get("course_id"),"course_title":course.get("title"),"plan":plan,"start_date":day.isoformat(),"end_date":(day+timedelta(days=dur*30 if dur<12 else 365)).isoformat(),"months":dur,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"courses_included":"all" if plan in ("Annual","Professional") else random.choice([1,2,3,"all"]),"live_classes_included":random.choice([True,True,False]),"certificate_access":True,"mentor_support":random.choice([True,False]),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Online","Installments"]),"paid":random.choice([True,True,False]),"platform":platform,"student":student,"course":course,"currency":"SAR","status":status or random.choice(["active","active","pending","trial","expired","cancelled"]),"notes":random.choice(["","Upgraded plan","Annual discount","Corporate learner","Renewal reminder set"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Live Class Session")
    def generate_live_class_session(self,platform=None,course=None,instructor=None,topic=None,session_date=None,duration_minutes=None,students=None,status=None,overrides=None):
        """Generates a live class session with attendees, duration, fee, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``instructor`` (default ``None``): Optional instructor dictionary used to link fields.
        - ``topic`` (default ``None``): Optional topic value; the default or a generated value is used when omitted.
        - ``session_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``duration_minutes`` (default ``None``): Optional duration in minutes.
        - ``students`` (default ``None``): Optional students value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``session_id``, ``session_code``, ``platform_id``, ``course_id``, ``course_title``, ``instructor_id``, ``instructor_name``, ``topic``, ``date``, ``start_time``, ``duration_minutes``, ``platform_tool``, ``registered_students``, ``attended_students``, ``recording_made``, ``chat_enabled``, ``breakout_rooms``, ``live_coding``, ``poll_count``, ``questions_count``, ``average_feedback``, ``subtotal``, ``vat_percent``, ``vat_amount``, ``total``, ``platform``, ``course``, ``instructor``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Live Class Session |
        """
        platform=platform or self.generate_edtech_platform(); course=course or self.generate_edtech_course(platform=platform); instructor=instructor or self.generate_edtech_instructor(platform=platform); topic=topic or random.choice(["Q&A Session","Live Workshop","Code Review","Case Study","Exam Prep","Project Showcase","Guest Speaker","Doubt Clearing"]); day=date.fromisoformat(str(session_date)) if session_date else self._date_from_days(0); dur=int(duration_minutes) if duration_minutes is not None else random.choice([30,45,60,90,120]); count=int(students) if students is not None else random.randint(5,80); sub=round(float(instructor.get("hourly_rate",300.0))*dur/60.0,2); vat=round(sub*0.15,2)
        record={"session_id":f"edlive_{secrets.token_hex(4)}","session_code":f"LIVE-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"course_id":course.get("course_id"),"course_title":course.get("title"),"instructor_id":instructor.get("instructor_id"),"instructor_name":instructor.get("name"),"topic":topic,"date":day.isoformat(),"start_time":random.choice(["09:00","10:00","13:00","16:00","18:00","19:00","20:00"]),"duration_minutes":dur,"platform_tool":random.choice(["Zoom","Google Meet","Microsoft Teams","Custom Classroom","Webinar"]),"registered_students":count,"attended_students":random.randint(0,count),"recording_made":random.choice([True,True,False]),"chat_enabled":True,"breakout_rooms":random.choice([True,False]),"live_coding":random.choice([True,False]),"poll_count":random.randint(0,5),"questions_count":random.randint(0,60),"average_feedback":round(random.uniform(3.5,5.0),1),"subtotal":sub,"vat_percent":15.0,"vat_amount":vat,"total":round(sub+vat,2),"platform":platform,"course":course,"instructor":instructor,"currency":"SAR","status":status or random.choice(["scheduled","live","completed","completed","completed","cancelled"]),"notes":random.choice(["","Recording shared","Great engagement","Q&A heavy","Follow-up workshop"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Quiz Assessment")
    def generate_quiz_assessment(self,platform=None,course=None,student=None,quiz_title=None,quiz_date=None,questions=None,status=None,overrides=None):
        """Generates a quiz assessment with correctness, score, grade, pass status and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``quiz_title`` (default ``None``): Optional quiz title override; generated when omitted.
        - ``quiz_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``questions`` (default ``None``): Optional questions value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_code``, ``platform_id``, ``course_id``, ``course_title``, ``student_id``, ``student_name``, ``quiz_title``, ``date``, ``questions_total``, ``questions_correct``, ``questions_incorrect``, ``score_percent``, ``grade``, ``passed``, ``pass_mark_percent``, ``time_limit_minutes``, ``time_taken_minutes``, ``attempt_number``, ``attempts_allowed``, ``feedback_provided``, ``review_session``, ``platform``, ``course``, ``student``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Quiz Assessment |
        """
        platform=platform or self.generate_edtech_platform(); course=course or self.generate_edtech_course(platform=platform); student=student or self.generate_edtech_student(platform=platform); title=quiz_title or random.choice(["Module Quiz","Final Exam","Practice Quiz","Pop Quiz","Certification Exam","Midterm"]); day=date.fromisoformat(str(quiz_date)) if quiz_date else self._date_from_days(0); total=int(questions) if questions is not None else random.randint(5,50); correct=random.randint(0,total); score=round(correct/total*100.0,1) if total else 0.0; grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=70 else ("D" if score>=60 else "F"))); passed=score>=70
        record={"assessment_id":f"edq_{secrets.token_hex(4)}","assessment_code":f"QUIZ-{day.strftime('%Y%m%d')}-{random.randint(100,999)}","platform_id":platform.get("platform_id"),"course_id":course.get("course_id"),"course_title":course.get("title"),"student_id":student.get("student_id"),"student_name":student.get("name"),"quiz_title":title,"date":day.isoformat(),"questions_total":total,"questions_correct":correct,"questions_incorrect":total-correct,"score_percent":score,"grade":grade,"passed":passed,"pass_mark_percent":70.0,"time_limit_minutes":max(5,total*2),"time_taken_minutes":random.randint(1,max(6,total*2)),"attempt_number":random.randint(1,4),"attempts_allowed":random.choice([1,2,3,5]),"feedback_provided":random.choice([True,True,False]),"review_session":random.choice([True,False]),"platform":platform,"course":course,"student":student,"currency":"SAR","status":status or random.choice(["assigned","in_progress","completed","completed","graded","retake_required"]),"notes":random.choice(["","Great result","Retake advised","Passed certification","Review recommended"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate EdTech Certificate")
    def generate_edtech_certificate(self,platform=None,student=None,course=None,completion_date=None,score_percent=None,status=None,overrides=None):
        """Generates a certificate with eligibility, final score, grade, issue date, expiry and status.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``student`` (default ``None``): Optional student value; the default or a generated value is used when omitted.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``completion_date`` (default ``None``): Optional date override (ISO ``YYYY-MM-DD``); derived when omitted.
        - ``score_percent`` (default ``None``): Optional score percent value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``certificate_id``, ``certificate_number``, ``platform_id``, ``platform_name``, ``student_id``, ``student_name``, ``course_id``, ``course_title``, ``instructor_name``, ``completion_date``, ``final_score_percent``, ``grade``, ``eligible``, ``issued``, ``issue_date``, ``expiry_date``, ``credential_url``, ``duration_hours``, ``skills``, ``verification_code``, ``pdf_generated``, ``platform``, ``student``, ``course``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate EdTech Certificate |
        """
        platform=platform or self.generate_edtech_platform(); student=student or self.generate_edtech_student(platform=platform); course=course or self.generate_edtech_course(platform=platform); day=date.fromisoformat(str(completion_date)) if completion_date else self._date_from_days(0); score=float(score_percent) if score_percent is not None else round(random.uniform(55,100),1); grade="A" if score>=90 else ("B" if score>=80 else ("C" if score>=70 else ("D" if score>=60 else "F"))); eligible=score>=70
        record={"certificate_id":f"edcert_{secrets.token_hex(4)}","certificate_number":f"CERT-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"student_id":student.get("student_id"),"student_name":student.get("name"),"course_id":course.get("course_id"),"course_title":course.get("title"),"instructor_name":course.get("instructor_name"),"completion_date":day.isoformat(),"final_score_percent":score,"grade":grade,"eligible":eligible,"issued":eligible and random.choice([True,True,False]),"issue_date":(day+timedelta(days=random.choice([0,1,3,7]))).isoformat() if eligible else None,"expiry_date":(day+timedelta(days=random.choice([730,1095,1825]))).isoformat() if eligible else None,"credential_url":f"https://verify.edtech.example.sa/cert_{secrets.token_hex(3)}","duration_hours":round(float(course.get("duration_minutes",600) or 600)/60.0,1),"skills":random.sample(course.get("subject","") if isinstance(course.get("subject"),list) else [str(course.get("subject","Programming")),"Problem Solving","Practical Application","Communication","Digital Skills"],k=min(len(course.get("subject","") if isinstance(course.get("subject"),list) else [str(course.get("subject","Programming")),"Problem Solving","Practical Application","Communication","Digital Skills"]), 3)),"verification_code":f"VR-{secrets.token_hex(3).upper()}","pdf_generated":eligible and random.choice([True,True,False]),"platform":platform,"student":student,"course":course,"currency":"SAR","status":status or random.choice(["eligible","issued","issued","pending","revoked"]),"notes":random.choice(["","Credential shareable","PDF ready","HR verified","Requires final project"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate Corporate Training Contract")
    def generate_corporate_training_contract(self,platform=None,company_name=None,course=None,seats=None,price_per_seat=None,start_date=None,status=None,overrides=None):
        """Generates a corporate training contract with seats, pricing, discount, VAT and total.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``company_name`` (default ``None``): Optional company name override.
        - ``course`` (default ``None``): Optional course value; the default or a generated value is used when omitted.
        - ``seats`` (default ``None``): Optional seats value; the default or a generated value is used when omitted.
        - ``price_per_seat`` (default ``None``): Optional price per seat value; the default or a generated value is used when omitted.
        - ``start_date`` (default ``None``): Start date value (ISO date).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``contract_id``, ``contract_number``, ``platform_id``, ``platform_name``, ``company_name``, ``contact_name``, ``contact_email``, ``course_id``, ``course_title``, ``start_date``, ``end_date``, ``seats``, ``price_per_seat``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``delivery_mode``, ``dedicated_account_manager``, ``custom_content``, ``progress_reporting``, ``certification_included``, ``invoice_terms``, ``renewal_option``, ``platform``, ``course``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Corporate Training Contract |
        """
        platform=platform or self.generate_edtech_platform(); course=course or self.generate_edtech_course(platform=platform); company=company_name or random.choice(["Al Noor Group","Gulf Industries","Saudi Tech","Crescent Bank","Desert Telecom","Falcon Logistics","Oasis Retail","Cedar Consulting"]); count=int(seats) if seats is not None else random.randint(5,250); pps=float(price_per_seat) if price_per_seat is not None else round(float(course.get("price",499.0))*random.uniform(0.55,0.9),2); day=date.fromisoformat(str(start_date)) if start_date else self._date_from_days(0); sub=round(count*pps,2); dp=15 if count>=100 else (10 if count>=50 else (5 if count>=20 else 0)); disc=round(sub*dp/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"contract_id":f"edctr_{secrets.token_hex(4)}","contract_number":f"CTR-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"company_name":company,"contact_name":self._person(),"contact_email":f"training_{secrets.token_hex(3)}@company.example.sa","course_id":course.get("course_id"),"course_title":course.get("title"),"start_date":day.isoformat(),"end_date":(day+timedelta(days=random.choice([90,180,365]))).isoformat(),"seats":count,"price_per_seat":pps,"subtotal":sub,"discount_percent":dp,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"delivery_mode":random.choice(["Live Online","On-site","Blended","Self-paced"]),"dedicated_account_manager":random.choice([True,True,False]),"custom_content":random.choice([True,True,False]),"progress_reporting":True,"certification_included":random.choice([True,True,False]),"invoice_terms":random.choice(["Net 15","Net 30","Net 45","50% upfront"]),"renewal_option":random.choice([True,False]),"platform":platform,"course":course,"currency":"SAR","status":status or random.choice(["draft","negotiating","signed","active","active","completed","cancelled"]),"notes":random.choice(["","Custom content","Blended delivery","Quarterly reporting","Renewal opportunity"])}
        return self._merge_overrides(record,overrides)
    @keyword("Generate EdTech Invoice")
    def generate_edtech_invoice(self,platform=None,enrollment=None,live_class=None,corporate_contract=None,enrollments=None,discount_percent=None,status=None,overrides=None):
        """Generates a reconciled edtech invoice from enrollments, live classes and corporate contracts.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``enrollment`` (default ``None``): Optional enrollment value; the default or a generated value is used when omitted.
        - ``live_class`` (default ``None``): Optional live class value; the default or a generated value is used when omitted.
        - ``corporate_contract`` (default ``None``): Optional corporate contract value; the default or a generated value is used when omitted.
        - ``enrollments`` (default ``None``): Optional enrollments value; the default or a generated value is used when omitted.
        - ``discount_percent`` (default ``None``): Optional discount percentage (0-100).
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``overrides`` (default ``None``): Optional overrides value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``invoice_id``, ``invoice_number``, ``platform_id``, ``platform_name``, ``line_items``, ``subtotal``, ``discount_percent``, ``discount_amount``, ``vat_percent``, ``vat_amount``, ``total``, ``currency``, ``issued_at``, ``due_date``, ``payment_method``, ``platform``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate EdTech Invoice |
        """
        platform=platform or self.generate_edtech_platform(); enrollments=list(enrollments or ([] if enrollment is None else [enrollment])); items=[]
        for item in enrollments:
            items.append({"description":f"Enrollment: {item.get('course_title','Course')} ({item.get('plan','')})","quantity":1,"unit_price":float(item.get("subtotal",0.0))})
        if live_class: items.append({"description":f"Live class: {live_class.get('topic','')}","quantity":1,"unit_price":float(live_class.get("subtotal",0.0))})
        if corporate_contract: items.append({"description":f"Corporate training: {corporate_contract.get('company_name','')} ({corporate_contract.get('seats',0)} seats)","quantity":1,"unit_price":float(corporate_contract.get("subtotal",0.0))})
        if not items: items.append({"description":"EdTech subscription","quantity":1,"unit_price":float(self.PLANS["Monthly"])})
        sub=round(sum(float(i["quantity"])*float(i["unit_price"]) for i in items),2); ep=float(discount_percent) if discount_percent is not None else random.choice([0,0,5,10]); disc=round(sub*ep/100.0,2); vat=round((sub-disc)*0.15,2)
        record={"invoice_id":f"edi_{secrets.token_hex(4)}","invoice_number":f"INV-EDU-{random.randint(100000,999999)}","platform_id":platform.get("platform_id"),"platform_name":platform.get("name"),"line_items":items,"subtotal":sub,"discount_percent":ep,"discount_amount":disc,"vat_percent":15.0,"vat_amount":vat,"total":round(sub-disc+vat,2),"currency":"SAR","issued_at":self._iso(self._now()),"due_date":(self._now().date()+timedelta(days=15)).isoformat(),"payment_method":random.choice(["Card","Apple Pay","Bank Transfer","Online","Cheque"]),"platform":platform,"status":status or random.choice(["issued","paid","paid","partial","overdue","void"]),"notes":random.choice(["","Includes VAT","Corporate contract","Live class included","Subscription included"])}
        return self._merge_overrides(record,overrides)
