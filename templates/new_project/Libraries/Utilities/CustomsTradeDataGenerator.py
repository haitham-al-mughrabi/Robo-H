import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class CustomsTradeDataGenerator:
    """
    Robot Framework library for customs/import-export test data: declarations,
    HS codes, duty/tax calculations, inspections and clearances.

    Examples:
    | ${declaration}= | Generate Customs Declaration |
    | ${clearance}= | Generate Customs Clearance | declaration=${declaration} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    DECLARATION_TYPES = ["Import", "Export", "Transit", "Re-Export", "Temporary Admission", "Drawback"]
    TRANSPORT_MODES = ["Sea", "Air", "Road", "Rail", "Postal"]
    STATUSES = ["draft", "submitted", "under_review", "inspection", "cleared", "held", "rejected", "cancelled"]
    INCOTERMS = ["FOB", "CIF", "EXW", "DDP", "DAP", "FCA"]
    CURRENCIES = ["SAR", "USD", "EUR", "AED", "CNY"]
    PORTS = [
        ("SAJED", "Jeddah Islamic Port"), ("SADMM", "King Abdulaziz Port Dammam"),
        ("RUH", "King Khalid International Airport"), ("JED", "King Abdulaziz International Airport"),
        ("BATHA", "Al Batha Land Port"),
    ]
    COUNTRIES = ["China", "UAE", "USA", "Germany", "India", "Turkey", "Japan", "South Korea", "Egypt"]
    INSPECTION_TYPES = ["Document Check", "X-Ray Scan", "Physical Inspection", "Laboratory Testing", "Risk Assessment"]
    INSPECTION_RESULTS = ["pass", "pass", "pass", "fail", "hold"]
    HOLD_REASONS = ["Missing invoice", "HS code mismatch", "Restricted goods", "Valuation query", "Certificate required", "Random inspection"]
    HS_CODES = [
        ("847130", "Portable computers", 0.0),
        ("851712", "Mobile phones", 0.0),
        ("870323", "Motor cars 1500-3000cc", 0.05),
        ("300490", "Medicaments", 0.0),
        ("090121", "Roasted coffee", 0.10),
        ("610910", "Cotton t-shirts", 0.12),
        ("854442", "Electric cables", 0.05),
        ("721420", "Steel bars", 0.05),
    ]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Declaration Types")
    def get_declaration_types(self):
        """Returns supported customs declaration types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Declaration Types |
        """
        return list(self.DECLARATION_TYPES)

    @keyword("Get Transport Modes")
    def get_transport_modes(self):
        """Returns supported transport modes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Transport Modes |
        """
        return list(self.TRANSPORT_MODES)

    @keyword("Generate HS Code")
    def generate_hs_code(self, hs_code=None):
        """Generates/describes a harmonized-system goods code entry.

        Arguments:
        - ``hs_code`` (default ``None``): Optional hs code value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``hs_code``, ``description``, ``duty_rate``, ``vat_rate``, ``restricted``, ``requires_permit``.

        Example:
        | ${result}= | Generate HS Code |
        """
        if hs_code:
            match = next((row for row in self.HS_CODES if row[0] == str(hs_code)), None)
            if match:
                code, description, duty_rate = match
            else:
                code, description, duty_rate = str(hs_code), "Custom goods", round(random.uniform(0, 0.25), 2)
        else:
            code, description, duty_rate = random.choice(self.HS_CODES)
        return {
            "hs_code": code,
            "description": description,
            "duty_rate": duty_rate,
            "vat_rate": 0.15,
            "restricted": False,
            "requires_permit": random.choice([False, False, True]),
        }

    @keyword("Generate Customs Declaration")
    def generate_customs_declaration(
        self,
        declaration_type=None,
        transport_mode=None,
        status=None,
        item_count=None,
        currency="SAR",
    ):
        """Generates a customs declaration with line items and duty/VAT totals.

        Arguments:
        - ``declaration_type`` (default ``None``): Optional declaration type override; a realistic value is chosen when omitted.
        - ``transport_mode`` (default ``None``): Optional transport mode value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``item_count`` (default ``None``): Optional number of item items; randomized when omitted.
        - ``currency`` (default ``'SAR'``): ISO currency code override (for example ``SAR``).

        Returns:
        Dictionary with keys: ``declaration_id``, ``declaration_number``, ``declaration_type``, ``status``, ``importer``, ``importer_tax_number``, ``exporter``, ``origin_country``, ``port``, ``transport_mode``, ``incoterm``, ``bill_of_lading``, ``container_number``, ``items``, ``item_count``, ``customs_value``, ``duty_amount``, ``vat_amount``, ``total_payable``, ``currency``, ``declared_at``, ``code``, ``name``.

        Example:
        | ${result}= | Generate Customs Declaration |
        """
        declaration_type = declaration_type or random.choice(self.DECLARATION_TYPES)
        if declaration_type not in self.DECLARATION_TYPES:
            raise ValueError(f"Unsupported declaration_type '{declaration_type}'")
        transport_mode = transport_mode or random.choice(self.TRANSPORT_MODES)
        count = int(item_count) if item_count is not None else random.randint(1, 5)
        items = []
        customs_value = 0.0
        duty_total = 0.0
        for index in range(count):
            code, description, duty_rate = random.choice(self.HS_CODES)
            qty = random.randint(1, 500)
            unit_value = round(random.uniform(5, 2000), 2)
            line_value = round(qty * unit_value, 2)
            duty = round(line_value * duty_rate, 2)
            customs_value += line_value
            duty_total += duty
            items.append(
                {
                    "line": index + 1,
                    "hs_code": code,
                    "description": description,
                    "quantity": qty,
                    "unit_value": unit_value,
                    "customs_value": line_value,
                    "duty_rate": duty_rate,
                    "duty_amount": duty,
                }
            )
        customs_value = round(customs_value, 2)
        duty_total = round(duty_total, 2)
        vat_base = round(customs_value + duty_total, 2)
        vat = round(vat_base * 0.15, 2)
        port_code, port_name = random.choice(self.PORTS)
        return {
            "declaration_id": f"dec_{secrets.token_hex(5)}",
            "declaration_number": f"CD-{date.today().year}-{random.randint(100000, 999999)}",
            "declaration_type": declaration_type,
            "status": status or random.choice(self.STATUSES),
            "importer": random.choice(["Al Noor Trading Co.", "Gulf Imports", "Saudi Retail Group", "Desert Logistics", "Modern Industries"]),
            "importer_tax_number": f"3{''.join(random.choices('0123456789', k=14))}",
            "exporter": random.choice(["Global Tech Ltd", "Shenzhen Electronics", "EuroParts GmbH", "Gulf Supply FZE", "Nile Traders"]),
            "origin_country": random.choice(self.COUNTRIES),
            "port": {"code": port_code, "name": port_name},
            "transport_mode": transport_mode,
            "incoterm": random.choice(self.INCOTERMS),
            "bill_of_lading": f"BL-{random.randint(10000000, 99999999)}",
            "container_number": f"MSKU{random.randint(1000000, 9999999)}" if transport_mode == "Sea" else None,
            "items": items,
            "item_count": count,
            "customs_value": customs_value,
            "duty_amount": duty_total,
            "vat_amount": vat,
            "total_payable": round(duty_total + vat, 2),
            "currency": currency,
            "declared_at": self._iso(self._now()),
        }

    @keyword("Generate Customs Inspection")
    def generate_customs_inspection(self, declaration=None, inspection_type=None, result=None):
        """Generates a customs inspection record.

        Arguments:
        - ``declaration`` (default ``None``): Optional declaration value; the default or a generated value is used when omitted.
        - ``inspection_type`` (default ``None``): Optional inspection type override; a realistic value is chosen when omitted.
        - ``result`` (default ``None``): Optional result value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``inspection_id``, ``declaration_id``, ``declaration_number``, ``inspection_type``, ``result``, ``inspector``, ``location``, ``started_at``, ``completed_at``, ``findings``, ``hold_reason``, ``samples_taken``.

        Example:
        | ${result}= | Generate Customs Inspection |
        """
        declaration = declaration or self.generate_customs_declaration()
        inspection_type = inspection_type or random.choice(self.INSPECTION_TYPES)
        result = result or random.choice(self.INSPECTION_RESULTS)
        return {
            "inspection_id": f"cins_{secrets.token_hex(4)}",
            "declaration_id": declaration.get("declaration_id"),
            "declaration_number": declaration.get("declaration_number"),
            "inspection_type": inspection_type,
            "result": result,
            "inspector": f"off_{secrets.token_hex(3)}",
            "location": random.choice(["Inspection Bay 1", "Inspection Bay 2", "X-Ray Area", "Warehouse 3", "Laboratory"]),
            "started_at": self._iso(self._now() - timedelta(hours=random.randint(1, 48))),
            "completed_at": self._iso(self._now() - timedelta(hours=random.randint(0, 12))) if result != "hold" else None,
            "findings": random.choice(["No issues", "Quantity matches", "Document mismatch", "Suspected undervaluation", "Labeling issue"]),
            "hold_reason": random.choice(self.HOLD_REASONS) if result == "hold" else None,
            "samples_taken": random.choice([True, False]) if inspection_type == "Laboratory Testing" else False,
        }

    @keyword("Generate Customs Clearance")
    def generate_customs_clearance(self, declaration=None, status=None):
        """Generates a customs clearance/release record.

        Arguments:
        - ``declaration`` (default ``None``): Optional declaration value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``clearance_id``, ``declaration_id``, ``declaration_number``, ``status``, ``submitted_at``, ``cleared_at``, ``clearance_hours``, ``duty_paid``, ``vat_paid``, ``total_paid``, ``currency``, ``payment_reference``, ``release_order``, ``hold_reason``.

        Example:
        | ${result}= | Generate Customs Clearance |
        """
        declaration = declaration or self.generate_customs_declaration()
        submitted = self._now() - timedelta(hours=random.randint(2, 120))
        cleared = submitted + timedelta(hours=random.randint(1, 72)) if random.random() < 0.7 else None
        return {
            "clearance_id": f"clr_{secrets.token_hex(4)}",
            "declaration_id": declaration.get("declaration_id"),
            "declaration_number": declaration.get("declaration_number"),
            "status": status or random.choice(["pending", "cleared", "cleared", "held", "rejected", "released"]),
            "submitted_at": self._iso(submitted),
            "cleared_at": self._iso(cleared) if cleared else None,
            "clearance_hours": round((cleared - submitted).total_seconds() / 3600, 1) if cleared else None,
            "duty_paid": round(float(declaration.get("duty_amount", 0.0)), 2),
            "vat_paid": round(float(declaration.get("vat_amount", 0.0)), 2),
            "total_paid": round(float(declaration.get("total_payable", 0.0)), 2),
            "currency": declaration.get("currency", "SAR"),
            "payment_reference": f"PAY-{random.randint(100000000, 999999999)}",
            "release_order": f"RO-{random.randint(100000, 999999)}" if random.random() < 0.7 else None,
            "hold_reason": random.choice(self.HOLD_REASONS) if status == "held" else None,
        }

    @keyword("Calculate Import Duty")
    def calculate_import_duty(self, customs_value, hs_code=None, include_vat=True):
        """Calculates customs duty and VAT for a value and HS code.

        Arguments:
        - ``customs_value`` (required): Customs value value.
        - ``hs_code`` (default ``None``): Optional hs code value; the default or a generated value is used when omitted.
        - ``include_vat`` (default ``True``): Boolean flag controlling include vat.

        Returns:
        Dictionary with keys: ``hs_code``, ``customs_value``, ``duty_rate``, ``duty_amount``, ``vat_rate``, ``vat_amount``, ``total_payable``, ``currency``.

        Example:
        | ${result}= | Calculate Import Duty | ${CUSTOMS_VALUE} |
        """
        hs = self.generate_hs_code(hs_code=hs_code)
        value = round(float(customs_value), 2)
        duty = round(value * float(hs["duty_rate"]), 2)
        vat = round((value + duty) * float(hs["vat_rate"]), 2) if include_vat else 0.0
        return {
            "hs_code": hs["hs_code"],
            "customs_value": value,
            "duty_rate": hs["duty_rate"],
            "duty_amount": duty,
            "vat_rate": hs["vat_rate"] if include_vat else 0.0,
            "vat_amount": vat,
            "total_payable": round(duty + vat, 2),
            "currency": "SAR",
        }
