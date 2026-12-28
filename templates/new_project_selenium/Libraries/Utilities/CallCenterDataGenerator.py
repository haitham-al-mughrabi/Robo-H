import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CallCenterDataGenerator:
    """
    Robot Framework library for call-center test data: agents, queues, call
    records, IVR sessions, wrap-up codes and agent schedules.

    Examples:
    | ${agent}= | Generate Call Center Agent |
    | ${call}= | Generate Call Record | agent=${agent} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    QUEUES = ["Sales", "Support", "Billing", "Technical", "Complaints", "VIP", "Arabic Support"]
    CHANNELS = ["voice", "chat", "email", "social"]
    CALL_STATUSES = ["completed", "completed", "completed", "abandoned", "missed", "transferred", "voicemail"]
    SENTIMENTS = ["positive", "neutral", "neutral", "negative"]
    WRAP_UP_CODES = ["Resolved", "Follow-up Required", "Escalated", "Transferred", "No Action", "Callback Scheduled"]
    SKILLS = ["Arabic", "English", "Technical", "Billing", "Sales", "Retention", "VIP"]
    AGENT_STATUSES = ["available", "busy", "busy", "away", "offline", "on_break"]
    AGENT_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Huda"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Call Queues")
    def get_call_queues(self):
        """Returns supported call-center queues."""
        return list(self.QUEUES)

    @keyword("Get Wrap Up Codes")
    def get_wrap_up_codes(self):
        """Returns supported wrap-up codes."""
        return list(self.WRAP_UP_CODES)

    @keyword("Generate Call Center Agent")
    def generate_call_center_agent(self, name=None, queue=None, status=None):
        """Generates a call-center agent profile."""
        name = name or f"{random.choice(self.AGENT_NAMES)} {random.choice(['Al-Harbi', 'Al-Qahtani', 'Al-Otaibi', 'Al-Dosari'])}"
        return {
            "agent_id": f"agt_{secrets.token_hex(4)}",
            "name": name,
            "email": f"{name.lower().replace(' ', '.')}@callcenter.example.com",
            "extension": f"{random.randint(1000, 9999)}",
            "queue": queue or random.choice(self.QUEUES),
            "skills": random.sample(self.SKILLS, k=random.randint(2, 4)),
            "status": status or random.choice(self.AGENT_STATUSES),
            "shift": random.choice(["morning", "evening", "night"]),
            "supervisor": f"{random.choice(self.AGENT_NAMES)} {random.choice(['Al-Harbi', 'Al-Qahtani'])}",
            "hired_at": (date.today() - timedelta(days=random.randint(30, 1200))).isoformat(),
            "quality_score": round(random.uniform(70, 100), 1),
        }

    @keyword("Generate Call Record")
    def generate_call_record(self, agent=None, queue=None, caller_number=None, status=None):
        """Generates a voice call record with wait/handle/wrap-up durations."""
        agent = agent or self.generate_call_center_agent()
        queue = queue or agent.get("queue") or random.choice(self.QUEUES)
        status = status or random.choice(self.CALL_STATUSES)
        started = self._now() - timedelta(minutes=random.randint(1, 480))
        wait_seconds = random.randint(0, 420)
        handle_seconds = 0 if status in ("abandoned", "missed") else random.randint(20, 1800)
        wrap_seconds = random.randint(10, 180) if status == "completed" else 0
        ended = started + timedelta(seconds=wait_seconds + handle_seconds + wrap_seconds)
        return {
            "call_id": f"call_{secrets.token_hex(6)}",
            "queue": queue,
            "channel": random.choice(self.CHANNELS),
            "caller_number": caller_number or f"+9665{''.join(random.choices('0123456789', k=8))}",
            "agent_id": agent.get("agent_id") if status not in ("abandoned", "missed") else None,
            "status": status,
            "started_at": self._iso(started),
            "ended_at": self._iso(ended),
            "wait_seconds": wait_seconds,
            "handle_seconds": handle_seconds,
            "wrap_seconds": wrap_seconds,
            "total_seconds": wait_seconds + handle_seconds + wrap_seconds,
            "first_contact_resolution": status == "completed" and random.random() < 0.72,
            "sentiment": random.choice(self.SENTIMENTS),
            "wrap_up_code": random.choice(self.WRAP_UP_CODES) if status == "completed" else None,
            "recording_url": f"https:// recordings.example.com/{secrets.token_hex(4)}" if random.random() < 0.8 else None,
        }

    @keyword("Generate IVR Session")
    def generate_ivr_session(self, caller_number=None, completed=True):
        """Generates an IVR self-service session with menu path and outcome."""
        started = self._now() - timedelta(minutes=random.randint(1, 240))
        steps = random.randint(1, 6)
        path = [str(random.randint(1, 9)) for _ in range(steps)]
        duration = random.randint(10, 360)
        return {
            "ivr_session_id": f"ivr_{secrets.token_hex(6)}",
            "caller_number": caller_number or f"+9665{''.join(random.choices('0123456789', k=8))}",
            "started_at": self._iso(started),
            "duration_seconds": duration,
            "language": random.choice(["Arabic", "English"]),
            "menu_path": path,
            "outcome": random.choice(["self_service_completed", "transferred_to_agent", "abandoned", "timeout"]) if completed else "abandoned",
            "selected_option": path[-1] if path else None,
            "transferred_to_queue": random.choice(self.QUEUES) if random.random() < 0.4 else None,
        }

    @keyword("Generate Agent Schedule")
    def generate_agent_schedule(self, agent=None, schedule_date=None):
        """Generates an agent shift schedule with break and adherence metrics."""
        agent = agent or self.generate_call_center_agent()
        shift_date = schedule_date or date.today().isoformat()
        shift = agent.get("shift", "morning")
        start_hour = {"morning": 8, "evening": 16, "night": 0}.get(shift, 8)
        duration = random.choice([6, 7, 8, 9])
        break_minutes = random.choice([30, 45, 60])
        return {
            "schedule_id": f"sch_{secrets.token_hex(4)}",
            "agent_id": agent.get("agent_id"),
            "date": shift_date,
            "shift": shift,
            "start_time": f"{start_hour:02d}:00",
            "end_time": f"{(start_hour + duration) % 24:02d}:00",
            "scheduled_minutes": duration * 60,
            "break_minutes": break_minutes,
            "adherence_percent": round(random.uniform(75, 100), 1),
            "status": random.choice(["scheduled", "completed", "completed", "absent", "leave"]),
        }
