import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CorporateGovernanceDataGenerator:
    """
    Robot Framework library for corporate-governance test data: board members,
    meetings, resolutions, committees, shareholders and voting results.

    Examples:
    | ${meeting}= | Generate Board Meeting |
    | ${resolution}= | Generate Resolution | meeting=${meeting} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ROLES = ["Chairman", "Vice Chairman", "CEO", "CFO", "Independent Director", "Non-Executive Director", "Board Member"]
    COMMITTEES = ["Audit", "Risk", "Nomination", "Remuneration", "Strategy", "ESG", "Investment"]
    MEETING_TYPES = ["Ordinary", "Extraordinary", "Annual General Meeting", "Committee Meeting", "Special Session"]
    MEETING_STATUSES = ["scheduled", "scheduled", "held", "held", "cancelled", "adjourned"]
    RESOLUTION_TYPES = ["Ordinary", "Special", "Board", "Shareholder", "Committee"]
    VOTE_OPTIONS = ["for", "against", "abstain"]
    COMPANIES = ["Al Noor Holdings", "Gulf Tech Industries", "Saudi Retail Group", "Desert Logistics Co.", "Riyadh Energy", "Jeddah Development"]
    FIRST = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Huda"]
    LAST = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Dosari", "Al-Ghamdi", "Al-Zahrani"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Governance Roles")
    def get_governance_roles(self):
        """Returns supported board roles.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Governance Roles |
        """
        return list(self.ROLES)

    @keyword("Get Board Committees")
    def get_board_committees(self):
        """Returns supported board committees.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Board Committees |
        """
        return list(self.COMMITTEES)

    @keyword("Generate Board Member")
    def generate_board_member(self, company=None, role=None, independent=None):
        """Generates a board member profile.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``role`` (default ``None``): ARIA role or element role to match.
        - ``independent`` (default ``None``): Optional independent value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``member_id``, ``company``, ``name``, ``role``, ``committees``, ``independent``, ``appointed_date``, ``term_end_date``, ``attendance_percent``, ``shares_held``, ``qualifications``, ``status``.

        Example:
        | ${result}= | Generate Board Member |
        """
        role = role or random.choice(self.ROLES)
        if role not in self.ROLES:
            raise ValueError(f"Unsupported role '{role}'")
        return {
            "member_id": f"bm_{secrets.token_hex(4)}",
            "company": company or random.choice(self.COMPANIES),
            "name": f"{random.choice(self.FIRST)} {random.choice(self.LAST)}",
            "role": role,
            "committees": random.sample(self.COMMITTEES, k=random.randint(0, 2)),
            "independent": bool(independent) if independent is not None else role in ("Independent Director", "Non-Executive Director"),
            "appointed_date": (date.today() - timedelta(days=random.randint(30, 3000))).isoformat(),
            "term_end_date": (date.today() + timedelta(days=random.randint(30, 1200))).isoformat(),
            "attendance_percent": round(random.uniform(60, 100), 1),
            "shares_held": random.randint(0, 500000),
            "qualifications": random.sample(["MBA", "CPA", "CFA", "LLB", "PhD", "Engineering"], k=random.randint(1, 3)),
            "status": random.choice(["active", "active", "active", "resigned", "retired"]),
        }

    @keyword("Generate Board Meeting")
    def generate_board_meeting(self, company=None, meeting_type=None, status=None):
        """Generates a board/committee meeting with agenda and attendance.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``meeting_type`` (default ``None``): Optional meeting type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``meeting_id``, ``company``, ``meeting_type``, ``title``, ``committee``, ``scheduled_at``, ``location``, ``status``, ``total_members``, ``attendees``, ``quorum_present``, ``agenda_items``, ``minutes_url``.

        Example:
        | ${result}= | Generate Board Meeting |
        """
        meeting_type = meeting_type or random.choice(self.MEETING_TYPES)
        scheduled = self._now() + timedelta(days=random.randint(-30, 30))
        total_members = random.randint(5, 15)
        attendees = random.randint(max(3, total_members - 4), total_members)
        return {
            "meeting_id": f"mtg_{secrets.token_hex(5)}",
            "company": company or random.choice(self.COMPANIES),
            "meeting_type": meeting_type,
            "title": f"{meeting_type} Board Meeting",
            "committee": random.choice(self.COMMITTEES) if meeting_type == "Committee Meeting" else None,
            "scheduled_at": self._iso(scheduled),
            "location": random.choice(["Boardroom", "Virtual - Teams", "Hybrid", "Head Office"]),
            "status": status or random.choice(self.MEETING_STATUSES),
            "total_members": total_members,
            "attendees": attendees,
            "quorum_present": attendees >= total_members // 2 + 1,
            "agenda_items": random.sample(["Approve minutes", "Review financials", "Dividend proposal", "Risk register update", "Approve budget", "CEO report", "Audit findings", "ESG update"], k=random.randint(3, 6)),
            "minutes_url": f"https://docs.example.com/minutes/{secrets.token_hex(4)}.pdf" if status == "held" else None,
        }

    @keyword("Generate Resolution")
    def generate_resolution(self, meeting=None, resolution_type=None, passed=None):
        """Generates a board/shareholder resolution with voting results.

        Arguments:
        - ``meeting`` (default ``None``): Optional meeting value; the default or a generated value is used when omitted.
        - ``resolution_type`` (default ``None``): Optional resolution type override; a realistic value is chosen when omitted.
        - ``passed`` (default ``None``): Optional passed value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``resolution_id``, ``meeting_id``, ``resolution_number``, ``resolution_type``, ``title``, ``description``, ``votes_for``, ``votes_against``, ``votes_abstain``, ``total_votes``, ``approval_percent``, ``passed``, ``status``, ``effective_date``.

        Example:
        | ${result}= | Generate Resolution |
        """
        meeting = meeting or self.generate_board_meeting()
        resolution_type = resolution_type or random.choice(self.RESOLUTION_TYPES)
        if resolution_type not in self.RESOLUTION_TYPES:
            raise ValueError(f"Unsupported resolution_type '{resolution_type}'")
        votes_for = random.randint(50, 10000)
        votes_against = random.randint(0, max(1, votes_for // 3))
        votes_abstain = random.randint(0, max(1, votes_for // 4))
        total = votes_for + votes_against + votes_abstain
        is_passed = passed if passed is not None else (votes_for / total > 0.5)
        return {
            "resolution_id": f"res_{secrets.token_hex(5)}",
            "meeting_id": meeting.get("meeting_id"),
            "resolution_number": f"R-{random.randint(1, 99):02d}",
            "resolution_type": resolution_type,
            "title": random.choice(["Approve annual budget", "Declare dividend", "Elect board member", "Approve merger", "Appoint auditor", "Amend bylaws", "Approve related-party transaction"]),
            "description": "Resolved by the board/shareholders as set out in the meeting minutes.",
            "votes_for": votes_for,
            "votes_against": votes_against,
            "votes_abstain": votes_abstain,
            "total_votes": total,
            "approval_percent": round(votes_for / total * 100, 2) if total else 0.0,
            "passed": bool(is_passed),
            "status": "passed" if is_passed else "rejected",
            "effective_date": (date.today() + timedelta(days=random.randint(0, 30))).isoformat(),
        }

    @keyword("Generate Shareholder")
    def generate_shareholder(self, company=None, shareholder_type=None):
        """Generates a shareholder register entry.

        Arguments:
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.
        - ``shareholder_type`` (default ``None``): Optional shareholder type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``shareholder_id``, ``company``, ``name``, ``shareholder_type``, ``shares_held``, ``ownership_percent``, ``voting_rights``, ``country``, ``registered_at``.

        Example:
        | ${result}= | Generate Shareholder |
        """
        kind = shareholder_type or random.choice(["Individual", "Institutional", "Founder", "Government", "Treasury"])
        shares = random.randint(1000, 100000000)
        return {
            "shareholder_id": f"sh_{secrets.token_hex(4)}",
            "company": company or random.choice(self.COMPANIES),
            "name": f"{random.choice(self.FIRST)} {random.choice(self.LAST)}" if kind == "Individual" else random.choice(["Public Investment Fund", "Al Noor Holding", "Gulf Capital Fund", "Saudi Pension Agency", "Blackrock", "Vanguard"]),
            "shareholder_type": kind,
            "shares_held": shares,
            "ownership_percent": round(random.uniform(0.1, 45.0), 2),
            "voting_rights": random.choice([True, True, True, False]),
            "country": random.choice(["Saudi Arabia", "Saudi Arabia", "UAE", "Kuwait", "USA", "UK"]),
            "registered_at": (date.today() - timedelta(days=random.randint(30, 3650))).isoformat(),
        }

    @keyword("Generate Committee Report")
    def generate_committee_report(self, committee=None, company=None):
        """Generates a board committee report/recommendation.

        Arguments:
        - ``committee`` (default ``None``): Optional committee value; the default or a generated value is used when omitted.
        - ``company`` (default ``None``): Optional company value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``company``, ``committee``, ``period``, ``chair``, ``meetings_held``, ``status``, ``key_findings``, ``recommendation``, ``presented_at``.

        Example:
        | ${result}= | Generate Committee Report |
        """
        committee = committee or random.choice(self.COMMITTEES)
        if committee not in self.COMMITTEES:
            raise ValueError(f"Unsupported committee '{committee}'")
        return {
            "report_id": f"crp_{secrets.token_hex(4)}",
            "company": company or random.choice(self.COMPANIES),
            "committee": committee,
            "period": f"{date.today().year}-Q{(date.today().month - 1) // 3 + 1}",
            "chair": f"{random.choice(self.FIRST)} {random.choice(self.LAST)}",
            "meetings_held": random.randint(1, 8),
            "status": random.choice(["draft", "approved", "presented", "filed"]),
            "key_findings": random.sample(["Controls effective", "Risk appetite exceeded", "Dividend recommendation", "Audit observations closed", "ESG targets on track", "Succession plan reviewed"], k=random.randint(2, 4)),
            "recommendation": random.choice(["Approve", "Approve with conditions", "Request further review", "Note only"]),
            "presented_at": self._iso(self._now() - timedelta(days=random.randint(0, 90))),
        }

    @keyword("Generate Proxy Vote")
    def generate_proxy_vote(self, resolution=None, shareholder=None):
        """Generates a proxy/electronic voting record for a resolution.

        Arguments:
        - ``resolution`` (default ``None``): Optional resolution value; the default or a generated value is used when omitted.
        - ``shareholder`` (default ``None``): Optional shareholder value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``proxy_vote_id``, ``resolution_id``, ``shareholder_id``, ``vote``, ``votes_cast``, ``channel``, ``cast_at``, ``confirmed``.

        Example:
        | ${result}= | Generate Proxy Vote |
        """
        resolution = resolution or self.generate_resolution()
        shareholder = shareholder or self.generate_shareholder()
        vote = random.choice(self.VOTE_OPTIONS)
        return {
            "proxy_vote_id": f"pv_{secrets.token_hex(5)}",
            "resolution_id": resolution.get("resolution_id"),
            "shareholder_id": shareholder.get("shareholder_id"),
            "vote": vote,
            "votes_cast": random.randint(100, int(shareholder.get("shares_held", 1000))),
            "channel": random.choice(["electronic", "paper", "agent", "proxy"]),
            "cast_at": self._iso(self._now() - timedelta(days=random.randint(0, 10))),
            "confirmed": random.choice([True, True, True, False]),
        }
