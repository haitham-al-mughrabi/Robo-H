import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ElectionDataGenerator:
    """
    Robot Framework library for election/voting test data: elections, candidates,
    polling stations, voters, ballot batches, results and observers.

    Examples:
    | ${election}= | Generate Election | election_type="Municipal" |
    | ${candidate}= | Generate Candidate | election=${election} |
    | ${station}= | Generate Polling Station | region="Riyadh" |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    ELECTION_TYPES = ["Municipal", "Parliamentary", "Presidential", "Board Election", "Union Election", "Student Council", "Referendum", "Club Election", "Committee Election"]
    REGIONS = ["Riyadh", "Makkah", "Madinah", "Eastern Province", "Asir", "Tabuk", "Qassim", "Hail", "Jazan", "Najran"]
    DISTRICTS = ["Al Olaya", "Al Malqa", "Al Hamra", "Al Rawdah", "Al Yasmin", "Al Nakheel", "Al Salihiya", "Al Faisaliyah"]
    PARTIES = ["Independent", "Independent", "National Unity", "Reform Movement", "Civic Alliance", "Youth Voice", "Business Forum", "Community List"]
    POSITIONS = ["Mayor", "Council Member", "Board Member", "Chairperson", "Vice Chairperson", "Committee Member", "Representative"]
    STATION_TYPES = ["School", "Community Center", "Municipal Hall", "Sports Hall", "University", "Health Center", "Tent", "Mobile Station"]
    VOTER_STATUSES = ["eligible", "eligible", "eligible", "registered", "registered", "voted", "voted", "suspended", "deceased", "moved"]
    BALLOT_STATUSES = ["printed", "delivered", "verified", "in_use", "counted", "counted", "quarantined", "cancelled"]
    CITIES_AR = ["الرياض", "جدة", "الدمام", "مكة المكرمة", "المدينة المنورة", "الخبر"]
    FIRST_NAMES = ["Ahmed", "Sara", "Khalid", "Noura", "Omar", "Layla", "Faisal", "Reem", "Huda", "Majid", "Salem", "Mona"]
    LAST_NAMES = ["Al-Harbi", "Al-Qahtani", "Al-Otaibi", "Al-Ghamdi", "Al-Zahrani", "Al-Dosari", "Al-Shammari"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @staticmethod
    def _person():
        return f"{random.choice(ElectionDataGenerator.FIRST_NAMES)} {random.choice(ElectionDataGenerator.LAST_NAMES)}"

    @keyword("Get Election Types")
    def get_election_types(self):
        """Returns supported election types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Election Types |
        """
        return list(self.ELECTION_TYPES)

    @keyword("Get Election Positions")
    def get_election_positions(self):
        """Returns supported contest positions.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Election Positions |
        """
        return list(self.POSITIONS)

    @keyword("Generate Election")
    def generate_election(self, name=None, election_type=None, region=None, days_from_now=None, status=None):
        """Generates an election with type, dates, eligible voters, stations and turnout.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``election_type`` (default ``None``): Optional election type override; a realistic value is chosen when omitted.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``days_from_now`` (default ``None``): Optional day offset from today for the generated date/time.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``election_id``, ``election_code``, ``name``, ``election_type``, ``region``, ``scope``, ``description``, ``voting_date``, ``registration_deadline``, ``candidate_nomination_start``, ``candidate_nomination_end``, ``campaign_period_start``, ``campaign_period_end``, ``polling_hours_start``, ``polling_hours_end``, ``eligible_voters``, ``registered_voters``, ``candidates_count``, ``positions_count``, ``polling_stations_count``, ``expected_turnout_percent``, ``actual_turnout_percent``, ``votes_cast``, ``invalid_votes``, ``international_observers``, ``local_observers``, ``authority``, ``electronic_voting``, ``remote_voting``, ``mandatory_voting``, ``budget``, ``currency``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Election |
        """
        election_type = election_type or random.choice(self.ELECTION_TYPES)
        if election_type not in self.ELECTION_TYPES:
            raise ValueError(f"Unsupported election_type '{election_type}'")
        region = region or random.choice(self.REGIONS)
        voting_day = date.today() + timedelta(days=int(days_from_now) if days_from_now is not None else random.choice([-30, -7, 0, 7, 14, 30, 60]))
        eligible = random.randint(5000, 2500000)
        turnout = round(random.uniform(45, 85), 1) if voting_day <= date.today() else None
        votes_cast = int(eligible * turnout / 100.0) if turnout else 0
        return {
            "election_id": f"elec_{secrets.token_hex(4)}",
            "election_code": f"EL-{voting_day.year}-{random.randint(100, 999)}",
            "name": name or f"{region} {election_type} Election {voting_day.year}",
            "election_type": election_type,
            "region": region,
            "scope": random.choice(["National", "Regional", "Municipal", "District", "Organization", "Campus", "Local"]),
            "description": f"{election_type} election for {region} region.",
            "voting_date": voting_day.isoformat(),
            "registration_deadline": (voting_day - timedelta(days=random.randint(14, 45))).isoformat(),
            "candidate_nomination_start": (voting_day - timedelta(days=random.randint(40, 70))).isoformat(),
            "candidate_nomination_end": (voting_day - timedelta(days=random.randint(20, 39))).isoformat(),
            "campaign_period_start": (voting_day - timedelta(days=random.randint(15, 30))).isoformat(),
            "campaign_period_end": (voting_day - timedelta(days=random.randint(1, 7))).isoformat(),
            "polling_hours_start": random.choice(["07:00", "08:00", "09:00"]),
            "polling_hours_end": random.choice(["17:00", "18:00", "19:00", "20:00"]),
            "eligible_voters": eligible,
            "registered_voters": int(eligible * random.uniform(0.65, 0.98)),
            "candidates_count": random.randint(2, 120),
            "positions_count": random.randint(1, 15),
            "polling_stations_count": max(1, int(eligible / random.uniform(1500, 6000))),
            "expected_turnout_percent": round(random.uniform(45, 85), 1),
            "actual_turnout_percent": turnout,
            "votes_cast": votes_cast,
            "invalid_votes": int(votes_cast * random.uniform(0.005, 0.035)) if votes_cast else 0,
            "international_observers": random.randint(0, 300),
            "local_observers": random.randint(0, 2000),
            "authority": random.choice(["Election Commission", "Municipal Authority", "Ministry of Interior", "Organization Board", "University Administration", "Independent Committee"]),
            "electronic_voting": random.choice([False, False, True]),
            "remote_voting": random.choice([False, False, True]),
            "mandatory_voting": random.choice([False, False, True]),
            "budget": round(random.uniform(100000, 80000000), 2),
            "currency": "SAR",
            "status": status or random.choice(["announced", "registration", "campaign", "ready", "voting_day", "counting", "completed", "annulled", "cancelled"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 120))),
        }

    @keyword("Generate Candidate")
    def generate_candidate(self, election=None, name=None, position=None, party=None, status=None):
        """Generates a candidate with position, party, bio, votes and result status.

        Arguments:
        - ``election`` (default ``None``): Optional election value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``position`` (default ``None``): Optional position value; the default or a generated value is used when omitted.
        - ``party`` (default ``None``): Optional party value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``candidate_id``, ``candidate_number``, ``name``, ``election_id``, ``election_name``, ``region``, ``position``, ``party``, ``party_list``, ``gender``, ``age``, ``national_id``, ``occupation``, ``education``, ``biography``, ``slogan``, ``nomination_accepted``, ``campaign_spend``, ``currency``, ``votes_received``, ``vote_share_percent``, ``rank``, ``elected``, ``won``, ``withdrew``, ``disqualified``, ``status``.

        Example:
        | ${result}= | Generate Candidate |
        """
        election = election or self.generate_election()
        position = position or random.choice(self.POSITIONS)
        if position not in self.POSITIONS:
            position = random.choice(self.POSITIONS)
        party = party or random.choice(self.PARTIES)
        name = name or self._person()
        votes = random.randint(50, 150000) if election.get("status") in ("completed", "counting") else 0
        return {
            "candidate_id": f"cand_{secrets.token_hex(4)}",
            "candidate_number": f"C-{random.randint(1, 999):03d}",
            "name": name,
            "election_id": election.get("election_id"),
            "election_name": election.get("name"),
            "region": election.get("region"),
            "position": position,
            "party": party,
            "party_list": party if party != "Independent" else None,
            "gender": random.choice(["male", "male", "female"]),
            "age": random.randint(25, 72),
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "occupation": random.choice(["Engineer", "Doctor", "Teacher", "Business Owner", "Lawyer", "Retired Officer", "Consultant", "Professor", "Journalist"]),
            "education": random.choice(["High School", "Bachelor", "Master", "PhD", "Diploma"]),
            "biography": f"{name} is a {random.choice(['community leader', 'business owner', 'educator', 'engineer'])} running for {position}.",
            "slogan": random.choice(["Progress for All", "Your Voice Matters", "Better Services", "Transparent Governance", "Youth and Future", "Safer Neighborhoods"]),
            "nomination_accepted": random.choice([True, True, True, False]),
            "campaign_spend": round(random.uniform(0, 1500000), 2),
            "currency": "SAR",
            "votes_received": votes,
            "vote_share_percent": round(random.uniform(1, 65), 1) if votes else None,
            "rank": random.randint(1, 20) if votes else None,
            "elected": None,
            "won": False,
            "withdrew": random.choice([False, False, False, True]),
            "disqualified": random.choice([False, False, False, True]),
            "status": status or random.choice(["approved", "approved", "approved", "nominated", "campaigning", "withdrawn", "disqualified", "elected", "not_elected"]),
        }

    @keyword("Generate Polling Station")
    def generate_polling_station(self, station_name=None, station_type=None, region=None, district=None, capacity=None, status=None):
        """Generates a polling station with location, capacity, staff, equipment and accessibility.

        Arguments:
        - ``station_name`` (default ``None``): Optional station name override; a realistic value is chosen when omitted.
        - ``station_type`` (default ``None``): Optional station type override; a realistic value is chosen when omitted.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``district`` (default ``None``): Optional district value; the default or a generated value is used when omitted.
        - ``capacity`` (default ``None``): Optional capacity override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``station_id``, ``station_code``, ``name``, ``station_type``, ``region``, ``district``, ``address``, ``latitude``, ``longitude``, ``capacity``, ``registered_voters``, ``voters_assigned``, ``booths_count``, ``staff_count``, ``station_manager``, ``deputy_manager``, ``observers_expected``, ``security_officers``, ``opening_time``, ``closing_time``, ``accessible``, ``parking_available``, ``shaded_queue``, ``separate_women_section``, ``equipment``, ``power_backup``, ``network_coverage``, ``ballot_papers_received``, ``ballot_papers_used``, ``turnout_percent``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Polling Station |
        """
        region = region or random.choice(self.REGIONS)
        district = district or random.choice(self.DISTRICTS)
        station_type = station_type or random.choice(self.STATION_TYPES)
        if station_type not in self.STATION_TYPES:
            station_type = random.choice(self.STATION_TYPES)
        cap = int(capacity) if capacity is not None else random.randint(500, 4000)
        expected = int(cap * random.uniform(0.5, 0.9))
        return {
            "station_id": f"pstn_{secrets.token_hex(4)}",
            "station_code": f"PS-{region[:3].upper()}-{random.randint(1000, 9999)}",
            "name": station_name or f"{district} {station_type} Polling Station",
            "station_type": station_type,
            "region": region,
            "district": district,
            "address": f"{district}, {random.choice(['Main Street', 'School Road', 'Community Street', 'King Fahd Road'])}, {region}",
            "latitude": round(random.uniform(18.0, 31.0), 5),
            "longitude": round(random.uniform(35.0, 50.0), 5),
            "capacity": cap,
            "registered_voters": expected,
            "voters_assigned": expected,
            "booths_count": max(1, cap // random.randint(150, 400)),
            "staff_count": random.randint(4, 25),
            "station_manager": self._person(),
            "deputy_manager": self._person(),
            "observers_expected": random.randint(0, 10),
            "security_officers": random.randint(0, 6),
            "opening_time": random.choice(["07:00", "08:00", "09:00"]),
            "closing_time": random.choice(["17:00", "18:00", "19:00", "20:00"]),
            "accessible": random.choice([True, True, False]),
            "parking_available": random.choice([True, False]),
            "shaded_queue": random.choice([True, False]),
            "separate_women_section": random.choice([True, True, False]),
            "equipment": random.sample(["Ballot boxes", "Voting booths", "Electronic scanner", "Laptop", "Printer", "Generator", "CCTV", "WiFi router", "First aid kit"], k=random.randint(3, 6)),
            "power_backup": random.choice([True, True, False]),
            "network_coverage": random.choice(["good", "good", "weak", "none"]),
            "ballot_papers_received": expected + random.randint(50, 300),
            "ballot_papers_used": 0,
            "turnout_percent": None,
            "status": status or random.choice(["planned", "assigned", "ready", "ready", "open", "closed", "counting", "counted", "cancelled"]),
            "notes": random.choice(["", "High turnout expected", "Accessible entrance at back", "Generator required", "School holiday considered"]),
        }

    @keyword("Generate Voter")
    def generate_voter(self, election=None, region=None, district=None, name=None, status=None):
        """Generates a voter registration record with district, station, eligibility and status.

        Arguments:
        - ``election`` (default ``None``): Optional election value; the default or a generated value is used when omitted.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``district`` (default ``None``): Optional district value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``voter_id``, ``voter_number``, ``name``, ``name_ar``, ``gender``, ``birth_date``, ``age``, ``national_id``, ``nationality``, ``eligible``, ``region``, ``district``, ``address``, ``polling_station_id``, ``polling_station_code``, ``registered``, ``registration_date``, ``registration_channel``, ``voted``, ``voted_at``, ``voting_method``, ``contact_phone``, ``email``, ``assistance_required``, ``status``.

        Example:
        | ${result}= | Generate Voter |
        """
        election = election or self.generate_election()
        region = region or election.get("region", random.choice(self.REGIONS))
        district = district or random.choice(self.DISTRICTS)
        gender = random.choice(["male", "female"])
        age = random.randint(18, 85)
        first = random.choice(self.FIRST_NAMES)
        last = random.choice(self.LAST_NAMES)
        name = name or f"{first} {last}"
        registered = random.choice([True, True, True, False])
        voted = registered and election.get("voting_date", "2099-01-01") <= date.today().isoformat() and random.choice([True, True, False])
        return {
            "voter_id": f"vtr_{secrets.token_hex(4)}",
            "voter_number": f"V-{random.randint(10000000, 99999999)}",
            "name": name,
            "name_ar": f"{random.choice(['أحمد', 'سارة', 'خالد', 'نورة', 'عمر', 'ليلى'])} {random.choice(['الحربي', 'القحطاني', 'العتيبي', 'الغامدي'])}",
            "gender": gender,
            "birth_date": (date.today() - timedelta(days=age * 365 + random.randint(0, 364))).isoformat(),
            "age": age,
            "national_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "nationality": "Saudi" if random.random() < 0.85 else random.choice(["Egyptian", "Yemeni", "Sudanese"]),
            "eligible": age >= 18,
            "region": region,
            "district": district,
            "address": f"{random.choice(['Olaya Street', 'King Fahd Road', 'Tahlia Street'])}, {region}",
            "polling_station_id": f"pstn_{secrets.token_hex(3)}",
            "polling_station_code": f"PS-{region[:3].upper()}-{random.randint(1000, 9999)}",
            "registered": registered,
            "registration_date": (date.today() - timedelta(days=random.randint(1, 120))).isoformat() if registered else None,
            "registration_channel": random.choice(["Online portal", "Mobile app", "Municipal office", "School", "Community center", "Automatic registration"]),
            "voted": voted,
            "voted_at": self._iso(self._now() - timedelta(hours=random.randint(1, 48))) if voted else None,
            "voting_method": random.choice(["In person", "In person", "Remote", "Proxy"]) if voted else None,
            "contact_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "email": f"voter_{secrets.token_hex(3)}@example.sa",
            "assistance_required": random.choice([False, False, False, True]),
            "status": status or random.choice(self.VOTER_STATUSES),
        }

    @keyword("Generate Ballot Batch")
    def generate_ballot_batch(self, election=None, station=None, ballots_count=None, status=None):
        """Generates a ballot paper batch with serial range, distribution, reconciliation and status.

        Arguments:
        - ``election`` (default ``None``): Optional election value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``ballots_count`` (default ``None``): Optional number of ballots items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_number``, ``election_id``, ``election_name``, ``station_id``, ``station_code``, ``station_name``, ``ballot_type``, ``quantity``, ``serial_from``, ``serial_to``, ``printed_date``, ``delivered_date``, ``delivered_by``, ``received_by``, ``seal_number``, ``ballots_issued``, ``ballots_used``, ``ballots_spoiled``, ``ballots_remaining``, ``ballots_counted``, ``reconciliation_ok``, ``reconciliation_difference``, ``custody_chain``, ``transport_vehicle``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Ballot Batch |
        """
        election = election or self.generate_election()
        station = station or self.generate_polling_station(region=election.get("region"))
        count = int(ballots_count) if ballots_count is not None else int(station.get("registered_voters", 1000)) + random.randint(50, 500)
        start_serial = random.randint(100000, 9000000)
        used = random.randint(0, count) if station.get("status") in ("closed", "counting", "counted") else 0
        spoiled = random.randint(0, min(20, used)) if used else 0
        issued = used - spoiled
        remaining = count - used
        return {
            "batch_id": f"blt_{secrets.token_hex(4)}",
            "batch_number": f"BB-{random.randint(100000, 999999)}",
            "election_id": election.get("election_id"),
            "election_name": election.get("name"),
            "station_id": station.get("station_id"),
            "station_code": station.get("station_code"),
            "station_name": station.get("name"),
            "ballot_type": random.choice(["Paper Ballot", "Electronic Ballot", "Braille Ballot", "Provisional Ballot", "Absentee Ballot"]),
            "quantity": count,
            "serial_from": f"{start_serial:08d}",
            "serial_to": f"{start_serial + count - 1:08d}",
            "printed_date": (date.today() - timedelta(days=random.randint(3, 20))).isoformat(),
            "delivered_date": (date.today() - timedelta(days=random.randint(1, 10))).isoformat(),
            "delivered_by": self._person(),
            "received_by": station.get("station_manager", self._person()),
            "seal_number": f"SEAL-{random.randint(10000, 99999)}",
            "ballots_issued": used,
            "ballots_used": issued,
            "ballots_spoiled": spoiled,
            "ballots_remaining": remaining,
            "ballots_counted": issued if station.get("status") == "counted" else 0,
            "reconciliation_ok": used + remaining == count,
            "reconciliation_difference": 0 if (used + remaining == count) else random.randint(-5, 5),
            "custody_chain": random.sample(["Printed at secure facility", "Transported by police escort", "Received at station", "Opened in presence of observers", "Sealed after close", "Transferred to counting center"], k=random.randint(3, 5)),
            "transport_vehicle": random.choice(["Secure van 1", "Secure van 2", "Police escort vehicle", "Armored transport"]),
            "status": status or random.choice(self.BALLOT_STATUSES),
            "notes": random.choice(["", "Serial sequence verified", "One seal replaced", "Observer signed transfer form", "Batch quarantined for review"]),
        }

    @keyword("Generate Election Result")
    def generate_election_result(self, election=None, station=None, candidates_count=None, status=None):
        """Generates election results with candidate votes, shares, turnout and winner.

        Arguments:
        - ``election`` (default ``None``): Optional election value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``candidates_count`` (default ``None``): Optional number of candidates items; randomized when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``result_id``, ``result_number``, ``election_id``, ``election_name``, ``station_id``, ``station_code``, ``region``, ``district``, ``counting_date``, ``counting_time``, ``registered_voters``, ``ballots_cast``, ``valid_votes``, ``invalid_votes``, ``turnout_percent``, ``candidates``, ``candidates_count``, ``winner_name``, ``winner_votes``, ``margin_votes``, ``margin_percent``, ``provisional``, ``final``, ``recount_requested``, ``recount_completed``, ``observers_present``, ``signed_by_station_manager``, ``signed_by_observers``, ``complaints_count``, ``status``.

        Example:
        | ${result}= | Generate Election Result |
        """
        election = election or self.generate_election()
        station = station or None
        count = int(candidates_count) if candidates_count is not None else random.randint(2, 8)
        registered = int((station or {}).get("registered_voters", election.get("registered_voters", 50000)))
        turnout = round(random.uniform(45, 85), 1)
        total_cast = int(registered * turnout / 100.0)
        invalid = int(total_cast * random.uniform(0.005, 0.03))
        valid = total_cast - invalid
        candidates = []
        remaining = valid
        for index in range(count):
            share = remaining if index == count - 1 else int(remaining * random.uniform(0.15, 0.55))
            share = max(0, min(remaining, share))
            remaining -= share
            name = self._person()
            candidates.append({"candidate_number": index + 1, "candidate_name": name, "party": random.choice(self.PARTIES), "votes": share, "vote_share_percent": round(share * 100.0 / max(1, valid), 2)})
        candidates.sort(key=lambda item: item["votes"], reverse=True)
        for index, candidate in enumerate(candidates):
            candidate["rank"] = index + 1
            candidate["winner"] = index == 0
        return {
            "result_id": f"elr_{secrets.token_hex(5)}",
            "result_number": f"RES-{date.today().year}-{random.randint(10000, 99999)}",
            "election_id": election.get("election_id"),
            "election_name": election.get("name"),
            "station_id": (station or {}).get("station_id"),
            "station_code": (station or {}).get("station_code"),
            "region": election.get("region"),
            "district": random.choice(self.DISTRICTS),
            "counting_date": date.today().isoformat(),
            "counting_time": self._iso(self._now() - timedelta(hours=random.randint(1, 12))),
            "registered_voters": registered,
            "ballots_cast": total_cast,
            "valid_votes": valid,
            "invalid_votes": invalid,
            "turnout_percent": turnout,
            "candidates": candidates,
            "candidates_count": len(candidates),
            "winner_name": candidates[0]["candidate_name"] if candidates else None,
            "winner_votes": candidates[0]["votes"] if candidates else 0,
            "margin_votes": (candidates[0]["votes"] - candidates[1]["votes"]) if len(candidates) > 1 else candidates[0]["votes"] if candidates else 0,
            "margin_percent": round((candidates[0]["votes"] - candidates[1]["votes"]) * 100.0 / max(1, valid), 2) if len(candidates) > 1 else 100.0,
            "provisional": random.choice([True, False]),
            "final": random.choice([False, True]),
            "recount_requested": random.choice([False, False, False, True]),
            "recount_completed": False,
            "observers_present": random.randint(0, 15),
            "signed_by_station_manager": random.choice([True, True, False]),
            "signed_by_observers": random.choice([True, True, False]),
            "complaints_count": random.randint(0, 5),
            "status": status or random.choice(["preliminary", "preliminary", "verified", "verified", "official", "official", "contested", "annulled"]),
        }

    @keyword("Generate Election Observer")
    def generate_election_observer(self, election=None, station=None, name=None, observer_type=None, status=None):
        """Generates an election observer accreditation with organization, station and findings.

        Arguments:
        - ``election`` (default ``None``): Optional election value; the default or a generated value is used when omitted.
        - ``station`` (default ``None``): Optional station value; the default or a generated value is used when omitted.
        - ``name`` (default ``None``): Optional display name override.
        - ``observer_type`` (default ``None``): Optional observer type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``observer_id``, ``badge_number``, ``name``, ``observer_type``, ``organization``, ``election_id``, ``election_name``, ``station_id``, ``station_code``, ``accreditation_number``, ``accredited``, ``nationality``, ``phone``, ``check_in_time``, ``check_out_time``, ``station_opened_on_time``, ``station_closed_on_time``, ``voting_process_assessed``, ``ballot_secrecy``, ``intimidation_observed``, ``irregularities``, ``accessibility_rating``, ``recommendations``, ``report_submitted``, ``report_submitted_at``, ``status``.

        Example:
        | ${result}= | Generate Election Observer |
        """
        election = election or self.generate_election()
        station = station or self.generate_polling_station(region=election.get("region"))
        observer_type = observer_type or random.choice(["Local Observer", "International Observer", "Party Agent", "Media", "Citizen Observer"])
        name = name or self._person()
        return {
            "observer_id": f"obsv_{secrets.token_hex(4)}",
            "badge_number": f"OBS-{random.randint(10000, 99999)}",
            "name": name,
            "observer_type": observer_type,
            "organization": random.choice(["National Election Watch", "Arab Civic Network", "International IDEA", "OSCE/ODIHR", "Local NGO", "Media Outlet", "Party Representative", "Independent"]),
            "election_id": election.get("election_id"),
            "election_name": election.get("name"),
            "station_id": station.get("station_id"),
            "station_code": station.get("station_code"),
            "accreditation_number": f"ACR-{random.randint(100000, 999999)}",
            "accredited": random.choice([True, True, True, False]),
            "nationality": random.choice(["Saudi", "Saudi", "Egyptian", "Jordanian", "French", "British", "American", "Tunisian"]),
            "phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "check_in_time": random.choice(["06:45", "07:00", "07:15", "07:30", "08:00"]),
            "check_out_time": random.choice(["17:15", "18:00", "18:15", "19:15", "20:00", "20:30"]),
            "station_opened_on_time": random.choice([True, True, True, False]),
            "station_closed_on_time": random.choice([True, True, False]),
            "voting_process_assessed": random.choice(["very_good", "good", "good", "satisfactory", "poor"]),
            "ballot_secrecy": random.choice([True, True, True, False]),
            "intimidation_observed": random.choice([False, False, False, True]),
            "irregularities": random.sample(["None", "None", "Long queues", "Equipment delay", "Assistance procedures unclear", "Minor procedural error", "Signage missing", "Overcrowding"], k=random.randint(1, 2)),
            "accessibility_rating": random.choice(["good", "fair", "poor"]),
            "recommendations": random.sample(["Add more staff", "Improve signage", "Provide shade", "Additional accessible booth", "Better queue management", "Expand voter education"], k=random.randint(1, 3)),
            "report_submitted": random.choice([True, True, False]),
            "report_submitted_at": self._iso(self._now() - timedelta(hours=random.randint(1, 12))) if random.random() < 0.7 else None,
            "status": status or random.choice(["accredited", "accredited", "checked_in", "observing", "completed", "report_submitted", "withdrawn", "denied"]),
        }
