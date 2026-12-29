import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SurveyDataGenerator:
    """
    Robot Framework library for survey/questionnaire test data: surveys,
    questions, responses, NPS/CSAT summaries and survey invitations.

    Examples:
    | ${survey}= | Generate Survey |
    | ${response}= | Generate Survey Response | survey=${survey} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    QUESTION_TYPES = ["single_choice", "multiple_choice", "rating", "nps", "text", "yes_no", "dropdown"]
    SURVEY_STATUSES = ["draft", "active", "active", "closed", "archived"]
    CHANNELS = ["email", "sms", "web", "app", "qr"]
    SEGMENTS = ["customers", "employees", "visitors", "patients", "students", "all"]
    LIKERT = ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]
    SURVEY_TOPICS = ["Customer Satisfaction", "Employee Engagement", "Product Feedback", "Event Feedback", "Website Usability", "Support Experience", "Training Evaluation"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Question Types")
    def get_question_types(self):
        """Returns supported survey question types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Question Types |
        """
        return list(self.QUESTION_TYPES)

    @keyword("Get Survey Channels")
    def get_survey_channels(self):
        """Returns supported survey distribution channels.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Survey Channels |
        """
        return list(self.CHANNELS)

    @keyword("Generate Survey")
    def generate_survey(self, title=None, channel=None, status=None, question_count=None):
        """Generates a survey definition with question count and metadata.

        Arguments:
        - ``title`` (default ``None``): Optional title override.
        - ``channel`` (default ``None``): Optional channel value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``question_count`` (default ``None``): Optional number of question items; randomized when omitted.

        Returns:
        Dictionary with keys: ``survey_id``, ``title``, ``description``, ``status``, ``channel``, ``segment``, ``language``, ``anonymous``, ``question_count``, ``estimated_minutes``, ``start_date``, ``end_date``, ``owner``, ``created_at``.

        Example:
        | ${result}= | Generate Survey |
        """
        count = int(question_count) if question_count is not None else random.randint(3, 12)
        start = date.today() - timedelta(days=random.randint(0, 20))
        return {
            "survey_id": f"srv_{secrets.token_hex(5)}",
            "title": title or random.choice(self.SURVEY_TOPICS),
            "description": "Help us improve by answering a few short questions.",
            "status": status or random.choice(self.SURVEY_STATUSES),
            "channel": channel or random.choice(self.CHANNELS),
            "segment": random.choice(self.SEGMENTS),
            "language": random.choice(["ar", "en", "both"]),
            "anonymous": random.choice([True, True, False]),
            "question_count": count,
            "estimated_minutes": max(1, count // 2),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=random.randint(7, 60))).isoformat(),
            "owner": f"usr_{secrets.token_hex(3)}",
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 30))),
        }

    @keyword("Generate Survey Question")
    def generate_survey_question(self, survey=None, question_type=None, required=None):
        """Generates a survey question with type-appropriate options.

        Arguments:
        - ``survey`` (default ``None``): Optional survey value; the default or a generated value is used when omitted.
        - ``question_type`` (default ``None``): Optional question type override; a realistic value is chosen when omitted.
        - ``required`` (default ``None``): Optional required value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``question_id``, ``survey_id``, ``order``, ``type``, ``text``, ``options``, ``required``, ``scale``.

        Example:
        | ${result}= | Generate Survey Question |
        """
        survey = survey or self.generate_survey()
        question_type = question_type or random.choice(self.QUESTION_TYPES)
        if question_type not in self.QUESTION_TYPES:
            raise ValueError(f"Unsupported question_type '{question_type}'")
        options = []
        if question_type == "single_choice":
            options = random.sample(["Very satisfied", "Satisfied", "Neutral", "Dissatisfied", "Very dissatisfied"], k=5)
        elif question_type == "multiple_choice":
            options = random.sample(["Price", "Quality", "Support", "Speed", "Ease of use", "Features"], k=4)
        elif question_type == "rating":
            options = [str(i) for i in range(1, 6)]
        elif question_type == "yes_no":
            options = ["Yes", "No"]
        elif question_type == "dropdown":
            options = random.sample(["Daily", "Weekly", "Monthly", "Rarely", "Never"], k=4)
        return {
            "question_id": f"qst_{secrets.token_hex(4)}",
            "survey_id": survey.get("survey_id"),
            "order": random.randint(1, int(survey.get("question_count", 5))),
            "type": question_type,
            "text": random.choice([
                "How satisfied are you with our service?",
                "How likely are you to recommend us?",
                "What could we improve?",
                "How easy was it to complete your task?",
                "Which features do you use most?",
            ]),
            "options": options,
            "required": random.choice([True, True, False]) if required is None else bool(required),
            "scale": "1-5" if question_type == "rating" else ("0-10" if question_type == "nps" else None),
        }

    @keyword("Generate Survey Response")
    def generate_survey_response(self, survey=None, respondent_id=None, question_count=None):
        """Generates a full survey response with answers for each question.

        Arguments:
        - ``survey`` (default ``None``): Optional survey value; the default or a generated value is used when omitted.
        - ``respondent_id`` (default ``None``): Optional respondent identifier; generated when omitted.
        - ``question_count`` (default ``None``): Optional number of question items; randomized when omitted.

        Returns:
        Dictionary with keys: ``response_id``, ``survey_id``, ``respondent_id``, ``channel``, ``answers``, ``completed``, ``submitted_at``, ``duration_seconds``, ``device``.

        Example:
        | ${result}= | Generate Survey Response |
        """
        survey = survey or self.generate_survey()
        count = int(question_count) if question_count is not None else int(survey.get("question_count", 5))
        answers = []
        for index in range(count):
            q = self.generate_survey_question(survey=survey, question_type=random.choice(self.QUESTION_TYPES))
            qtype = q["type"]
            if qtype == "single_choice":
                answer = random.choice(q["options"])
            elif qtype == "multiple_choice":
                answer = random.sample(q["options"], k=random.randint(1, len(q["options"])))
            elif qtype == "rating":
                answer = random.randint(1, 5)
            elif qtype == "nps":
                answer = random.randint(0, 10)
            elif qtype == "yes_no":
                answer = random.choice(["Yes", "No"])
            elif qtype == "dropdown":
                answer = random.choice(q["options"])
            else:
                answer = random.choice(["Great service", "Could be faster", "Loved it", "No comments", "Needs improvement"])
            answers.append({"question_id": q["question_id"], "type": qtype, "answer": answer})
        submitted = self._now() - timedelta(days=random.randint(0, 20))
        return {
            "response_id": f"rsp_{secrets.token_hex(5)}",
            "survey_id": survey.get("survey_id"),
            "respondent_id": respondent_id or (None if survey.get("anonymous") else f"usr_{secrets.token_hex(4)}"),
            "channel": survey.get("channel", "web"),
            "answers": answers,
            "completed": random.choice([True, True, True, False]),
            "submitted_at": self._iso(submitted),
            "duration_seconds": random.randint(30, 900),
            "device": random.choice(["mobile", "desktop", "tablet"]),
        }

    @keyword("Generate Survey Invitation")
    def generate_survey_invitation(self, survey=None, recipient_email=None, status=None):
        """Generates a survey invitation/reminder record.

        Arguments:
        - ``survey`` (default ``None``): Optional survey value; the default or a generated value is used when omitted.
        - ``recipient_email`` (default ``None``): Optional recipient email value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``invitation_id``, ``survey_id``, ``recipient_email``, ``recipient_name``, ``channel``, ``token``, ``sent_at``, ``status``, ``reminder_count``, ``link``.

        Example:
        | ${result}= | Generate Survey Invitation |
        """
        survey = survey or self.generate_survey()
        return {
            "invitation_id": f"inv_{secrets.token_hex(5)}",
            "survey_id": survey.get("survey_id"),
            "recipient_email": recipient_email or f"recipient_{secrets.token_hex(3)}@example.com",
            "recipient_name": f"{random.choice(['Ahmed', 'Sara', 'Khalid', 'Noura', 'Omar'])} {random.choice(['Al-Harbi', 'Al-Qahtani'])}",
            "channel": survey.get("channel", "email"),
            "token": secrets.token_urlsafe(16),
            "sent_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))),
            "status": status or random.choice(["sent", "sent", "opened", "completed", "bounced", "unsubscribed"]),
            "reminder_count": random.randint(0, 2),
            "link": f"https://survey.example.com/s/{secrets.token_hex(4)}",
        }

    @keyword("Generate NPS Summary")
    def generate_nps_summary(self, response_count=None, nps_score=None):
        """Generates an NPS summary with promoters/passives/detractors and score.

        Arguments:
        - ``response_count`` (default ``None``): Optional number of response items; randomized when omitted.
        - ``nps_score`` (default ``None``): Optional nps score value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``summary_id``, ``period``, ``responses``, ``promoters``, ``passives``, ``detractors``, ``nps_score``, ``promoter_percent``, ``detractor_percent``, ``benchmark``, ``computed_at``.

        Example:
        | ${result}= | Generate NPS Summary |
        """
        count = int(response_count) if response_count is not None else random.randint(50, 5000)
        promoters = int(count * random.uniform(0.25, 0.65))
        detractors = int(count * random.uniform(0.05, 0.35))
        passives = max(0, count - promoters - detractors)
        nps = nps_score if nps_score is not None else round((promoters - detractors) / count * 100, 1) if count else 0.0
        return {
            "summary_id": f"nps_{secrets.token_hex(4)}",
            "period": f"{date.today().year}-{date.today().month:02d}",
            "responses": count,
            "promoters": promoters,
            "passives": passives,
            "detractors": detractors,
            "nps_score": nps,
            "promoter_percent": round(promoters / count * 100, 1) if count else 0.0,
            "detractor_percent": round(detractors / count * 100, 1) if count else 0.0,
            "benchmark": random.choice(["below_average", "average", "above_average", "world_class"]),
            "computed_at": self._iso(self._now()),
        }

    @keyword("Generate CSAT Summary")
    def generate_csat_summary(self, response_count=None):
        """Generates a CSAT summary from 1-5 ratings.

        Arguments:
        - ``response_count`` (default ``None``): Optional number of response items; randomized when omitted.

        Returns:
        Dictionary with keys: ``summary_id``, ``responses``, ``satisfied``, ``neutral``, ``dissatisfied``, ``csat_percent``, ``average_rating``, ``computed_at``.

        Example:
        | ${result}= | Generate CSAT Summary |
        """
        count = int(response_count) if response_count is not None else random.randint(20, 2000)
        satisfied = int(count * random.uniform(0.55, 0.95))
        neutral = int((count - satisfied) * random.uniform(0.2, 0.6))
        dissatisfied = max(0, count - satisfied - neutral)
        csat = round(satisfied / count * 100, 1) if count else 0.0
        return {
            "summary_id": f"csat_{secrets.token_hex(4)}",
            "responses": count,
            "satisfied": satisfied,
            "neutral": neutral,
            "dissatisfied": dissatisfied,
            "csat_percent": csat,
            "average_rating": round(random.uniform(3.2, 4.8), 2),
            "computed_at": self._iso(self._now()),
        }
