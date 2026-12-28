import random
import secrets
from datetime import datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class TelecomDataGenerator:
    """
    Robot Framework library for telecom test data: CDRs, SMS records,
    data usage, roaming and recharge transactions.

    Examples:
    | ${cdr}= | Generate Call Detail Record |
    | ${sms}= | Generate SMS Record | direction=outbound |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CARRIERS = ["STC", "Mobily", "Zain", "Salam", "Virgin Mobile"]
    CALL_TYPES = ["VOICE_OUT", "VOICE_IN", "SMS_OUT", "SMS_IN", "DATA", "VOIP"]
    NETWORK_TYPES = ["4G", "5G", "3G", "LTE", "NR"]
    SMS_STATUSES = ["delivered", "delivered", "delivered", "pending", "failed"]
    COUNTRIES = ["Saudi Arabia", "UAE", "Bahrain", "Kuwait", "Qatar", "Oman", "Egypt", "Jordan"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    def _msisdn(self, prefix="5"):
        return f"+966{prefix}{''.join(random.choices('0123456789', k=8))}"

    def _other_party(self):
        return f"+9665{''.join(random.choices('0123456789', k=8))}"

    @keyword("Get Telecom Carriers")
    def get_telecom_carriers(self):
        """Returns the supported carrier names."""
        return list(self.CARRIERS)

    @keyword("Get Call Types")
    def get_call_types(self):
        """Returns the supported call detail record types."""
        return list(self.CALL_TYPES)

    @keyword("Generate MSISDN")
    def generate_msisdn(self, country_code="966", prefix="5"):
        """Generates an E.164 mobile number (default Saudi format)."""
        cc = str(country_code).lstrip("+")
        digits = "".join(random.choices("0123456789", k=8))
        return f"+{cc}{prefix}{digits}"

    @keyword("Generate Call Detail Record")
    def generate_call_detail_record(
        self,
        msisdn=None,
        call_type=None,
        duration_seconds=None,
        start_time=None,
    ):
        """
        Generates a call detail record (CDR).

        Returns keys: cdr_id, msisdn, other_party, call_type, start_time,
        duration_seconds, data_mb, network_type, cell_id, carrier, roaming,
        charge_amount, currency.
        """
        kind = call_type or random.choice(self.CALL_TYPES)
        if kind not in self.CALL_TYPES:
            raise ValueError(f"Unsupported call_type '{kind}'. Use: {', '.join(self.CALL_TYPES)}")
        start = start_time or self._iso(self._now() - timedelta(minutes=random.randint(1, 240)))
        is_data = kind == "DATA"
        is_sms = kind.startswith("SMS")
        duration = int(duration_seconds) if duration_seconds is not None else (
            0 if is_sms else random.randint(5, 1800)
        )
        data_mb = round(random.uniform(1, 2048), 2) if is_data else 0.0
        if is_data:
            charge = round(data_mb * random.uniform(0.02, 0.15), 2)
        elif is_sms:
            charge = round(random.uniform(0.1, 0.5), 2)
        else:
            charge = round(max(0.0, duration / 60.0) * random.uniform(0.15, 0.75), 2)
        return {
            "cdr_id": f"CDR-{secrets.token_hex(6).upper()}",
            "msisdn": msisdn or self._msisdn(),
            "other_party": None if is_data else self._other_party(),
            "call_type": kind,
            "start_time": start,
            "duration_seconds": duration,
            "data_mb": data_mb,
            "network_type": random.choice(self.NETWORK_TYPES),
            "cell_id": f"CELL-{random.randint(1000, 9999)}",
            "carrier": random.choice(self.CARRIERS),
            "roaming": random.random() < 0.12,
            "charge_amount": charge,
            "currency": "SAR",
        }

    @keyword("Generate SMS Record")
    def generate_sms_record(self, msisdn=None, direction="outbound", body=None):
        """Generates an SMS message record."""
        direction = str(direction).lower()
        sender = self._msisdn() if direction == "inbound" else (msisdn or self._msisdn())
        recipient = self._msisdn() if direction == "outbound" else (msisdn or self._msisdn())
        statuses = ["delivered", "delivered", "pending", "failed"] if direction == "outbound" else ["received", "received"]
        text = body or random.choice(
            ["Your verification code is 123456", "Your order has been shipped", "Thank you for your payment", "Your balance is low"]
        )
        return {
            "sms_id": f"SMS-{secrets.token_hex(5).upper()}",
            "direction": direction,
            "from_number": sender,
            "to_number": recipient,
            "body": text,
            "sent_at": self._iso(self._now() - timedelta(minutes=random.randint(1, 120))),
            "status": random.choice(statuses),
            "carrier": random.choice(self.CARRIERS),
            "segments": max(1, (len(text) + 159) // 160),
        }

    @keyword("Generate Data Usage Record")
    def generate_data_usage_record(self, msisdn=None, usage_mb=None, duration_seconds=None):
        """Generates a mobile data usage record."""
        start = self._now() - timedelta(minutes=random.randint(5, 300))
        duration = int(duration_seconds) if duration_seconds is not None else random.randint(60, 7200)
        end = start + timedelta(seconds=duration)
        usage = round(float(usage_mb), 2) if usage_mb is not None else round(random.uniform(5, 2048), 2)
        return {
            "usage_id": f"USG-{secrets.token_hex(5).upper()}",
            "msisdn": msisdn or self._msisdn(),
            "usage_mb": usage,
            "duration_seconds": duration,
            "network_type": random.choice(self.NETWORK_TYPES),
            "apn": random.choice(["internet", "mms", "iot", "enterprise"]),
            "started_at": self._iso(start),
            "ended_at": self._iso(end),
            "carrier": random.choice(self.CARRIERS),
            "roaming": random.random() < 0.1,
        }

    @keyword("Generate Roaming Record")
    def generate_roaming_record(self, msisdn=None, visited_country=None):
        """Generates a roaming usage summary record."""
        country = visited_country or random.choice([c for c in self.COUNTRIES if c != "Saudi Arabia"])
        start = self._now() - timedelta(days=random.randint(1, 5))
        end = start + timedelta(days=random.randint(1, 4))
        data_mb = round(random.uniform(10, 1500), 2)
        voice_minutes = round(random.uniform(0, 120), 1)
        charges = round(data_mb * 0.06 + voice_minutes * 1.25, 2)
        return {
            "roaming_id": f"ROM-{secrets.token_hex(5).upper()}",
            "msisdn": msisdn or self._msisdn(),
            "home_carrier": random.choice(self.CARRIERS),
            "visited_country": country,
            "visited_network": f"{country[:3].upper()}-{random.randint(100, 999)}",
            "start_date": start.date().isoformat(),
            "end_date": end.date().isoformat(),
            "data_mb": data_mb,
            "voice_minutes": voice_minutes,
            "charges": charges,
            "currency": "SAR",
        }

    @keyword("Generate Recharge Transaction")
    def generate_recharge_transaction(self, msisdn=None, amount=None, channel=None):
        """Generates a prepaid recharge/top-up transaction."""
        amount = float(amount) if amount is not None else float(random.choice([10, 20, 30, 50, 100, 200]))
        return {
            "recharge_id": f"RCH-{secrets.token_hex(5).upper()}",
            "msisdn": msisdn or self._msisdn(),
            "amount": amount,
            "currency": "SAR",
            "channel": channel or random.choice(["app", "ussd", "web", "pos", "bank"]),
            "status": random.choice(["completed", "completed", "completed", "pending", "failed"]),
            "carrier": random.choice(self.CARRIERS),
            "created_at": self._iso(self._now()),
        }

    @keyword("Generate CDR Batch")
    def generate_cdr_batch(self, count=3, msisdn=None):
        """Generates multiple CDRs for one subscriber with increasing timestamps."""
        base = self._now() - timedelta(hours=2)
        batch = []
        for index in range(int(count)):
            ts = self._iso(base + timedelta(minutes=index * 12))
            batch.append(
                self.generate_call_detail_record(msisdn=msisdn, start_time=ts)
            )
        return batch
