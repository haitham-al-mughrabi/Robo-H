import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ChemicalDataGenerator:
    """
    Robot Framework library for chemical/safety test data: chemical substances,
    safety data sheets, hazard labels, storage compatibility and exposure readings.

    Examples:
    | ${chem}= | Generate Chemical Substance |
    | ${sds}= | Generate Safety Data Sheet | chemical=${chem} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    CHEMICALS = [
        ("Acetone", "67-64-1", "Flammable", "H225, H319, H336"),
        ("Sodium Hydroxide", "1310-73-2", "Corrosive", "H314"),
        ("Hydrochloric Acid", "7647-01-0", "Corrosive", "H290, H314, H335"),
        ("Ethanol", "64-17-5", "Flammable", "H225, H319"),
        ("Hydrogen Peroxide", "7722-84-1", "Oxidizer", "H271, H302, H314"),
        ("Ammonia", "7664-41-7", "Toxic Gas", "H221, H314, H331, H410"),
        ("Methanol", "67-56-1", "Flammable/Toxic", "H225, H301, H311, H331, H370"),
        ("Sulfuric Acid", "7664-93-9", "Corrosive", "H290, H314"),
    ]
    HAZARD_CLASSES = ["Flammable", "Corrosive", "Oxidizer", "Toxic", "Toxic Gas", "Flammable/Toxic", "Compressed Gas", "Irritant", "Carcinogen", "Environmental Hazard"]
    STORAGE_CONDITIONS = ["Room temperature", "Cool and dry", "Refrigerated 2-8C", "Flammable cabinet", "Corrosive cabinet", "Inert atmosphere"]
    UNITS = ["ppm", "mg/m3", "mg/L", "g/L", "%"]
    PICTograms = ["Flame", "Corrosion", "Exclamation Mark", "Skull and Crossbones", "Health Hazard", "Gas Cylinder", "Environment"]
    LOCATIONS = ["Lab A", "Lab B", "Chemical Store 1", "Chemical Store 2", "Plant Floor", "Warehouse"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Chemical Names")
    def get_chemical_names(self):
        """Returns sample chemical substance names.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Chemical Names |
        """
        return [item[0] for item in self.CHEMICALS]

    @keyword("Get Hazard Classes")
    def get_hazard_classes(self):
        """Returns supported GHS hazard classes.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Hazard Classes |
        """
        return list(self.HAZARD_CLASSES)

    @keyword("Generate Chemical Substance")
    def generate_chemical_substance(self, name=None, cas_number=None, hazard_class=None):
        """Generates a chemical substance master-data record.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``cas_number`` (default ``None``): Optional cas number value; the default or a generated value is used when omitted.
        - ``hazard_class`` (default ``None``): Optional hazard class value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``chemical_id``, ``name``, ``cas_number``, ``un_number``, ``hazard_class``, ``hazard_codes``, ``pictograms``, ``signal_word``, ``formula``, ``molecular_weight``, ``storage_condition``, ``supplier``, ``status``.

        Example:
        | ${result}= | Generate Chemical Substance |
        """
        if name is None and cas_number is None:
            name, cas_number, hazard_class_default, h_codes = random.choice(self.CHEMICALS)
        else:
            name = name or "Test Chemical"
            cas_number = cas_number or f"{random.randint(100, 9999)}-{random.randint(10, 99)}-{random.randint(1, 9)}"
            hazard_class_default = random.choice(self.HAZARD_CLASSES)
            h_codes = f"H{random.randint(200, 399)}"
        hazard_class = hazard_class or hazard_class_default
        if hazard_class not in self.HAZARD_CLASSES:
            raise ValueError(f"Unsupported hazard_class '{hazard_class}'")
        return {
            "chemical_id": f"chem_{secrets.token_hex(4)}",
            "name": name,
            "cas_number": cas_number,
            "un_number": f"UN{random.randint(1000, 3999)}",
            "hazard_class": hazard_class,
            "hazard_codes": [code.strip() for code in h_codes.split(",")],
            "pictograms": random.sample(self.PICTograms, k=random.randint(1, 3)),
            "signal_word": "Danger" if any(term in hazard_class for term in ("Corrosive", "Toxic", "Carcinogen")) else "Warning",
            "formula": random.choice(["C3H6O", "NaOH", "HCl", "C2H5OH", "H2O2", "NH3", "CH3OH", "H2SO4"]),
            "molecular_weight": round(random.uniform(18, 400), 2),
            "storage_condition": random.choice(self.STORAGE_CONDITIONS),
            "supplier": random.choice(["Sigma-Aldrich", "Merck", "Thermo Fisher", "SABIC", "Local Chemicals Co."]),
            "status": random.choice(["active", "active", "restricted", "banned"]),
        }

    @keyword("Generate Safety Data Sheet")
    def generate_safety_data_sheet(self, chemical=None, revision=None):
        """Generates an SDS metadata record with revision and hazard summary.

        Arguments:
        - ``chemical`` (default ``None``): Optional chemical value; the default or a generated value is used when omitted.
        - ``revision`` (default ``None``): Optional revision value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``sds_id``, ``chemical_id``, ``chemical_name``, ``cas_number``, ``revision``, ``revision_date``, ``language``, ``supplier``, ``emergency_phone``, ``flash_point_c``, ``boiling_point_c``, ``lethal_dose_ld50``, ``storage_condition``, ``disposal_method``, ``status``.

        Example:
        | ${result}= | Generate Safety Data Sheet |
        """
        chemical = chemical or self.generate_chemical_substance()
        return {
            "sds_id": f"sds_{secrets.token_hex(4)}",
            "chemical_id": chemical.get("chemical_id"),
            "chemical_name": chemical.get("name"),
            "cas_number": chemical.get("cas_number"),
            "revision": int(revision) if revision is not None else random.randint(1, 8),
            "revision_date": (date.today() - timedelta(days=random.randint(1, 1000))).isoformat(),
            "language": random.choice(["English", "Arabic", "English/Arabic"]),
            "supplier": chemical.get("supplier", "Unknown"),
            "emergency_phone": f"+966{random.randint(11, 59)}{random.randint(1000000, 9999999)}",
            "flash_point_c": random.randint(-20, 120),
            "boiling_point_c": random.randint(35, 350),
            "lethal_dose_ld50": f"{random.randint(50, 5000)} mg/kg" if random.random() < 0.6 else None,
            "storage_condition": chemical.get("storage_condition"),
            "disposal_method": random.choice(["Incinerate at licensed facility", "Neutralize and dilute", "Return to supplier", "Hazardous waste contractor"]),
            "status": random.choice(["current", "current", "superseded"]),
        }

    @keyword("Generate Hazard Label")
    def generate_hazard_label(self, chemical=None, container_id=None):
        """Generates a GHS container hazard label record.

        Arguments:
        - ``chemical`` (default ``None``): Optional chemical value; the default or a generated value is used when omitted.
        - ``container_id`` (default ``None``): Optional container identifier; generated when omitted.

        Returns:
        Dictionary with keys: ``label_id``, ``container_id``, ``chemical_name``, ``cas_number``, ``signal_word``, ``hazard_codes``, ``pictograms``, ``precautionary_codes``, ``net_quantity``, ``supplier``, ``expiry_date``, ``printed_at``.

        Example:
        | ${result}= | Generate Hazard Label |
        """
        chemical = chemical or self.generate_chemical_substance()
        return {
            "label_id": f"lbl_{secrets.token_hex(4)}",
            "container_id": container_id or f"CNT-{random.randint(1000, 9999)}",
            "chemical_name": chemical.get("name"),
            "cas_number": chemical.get("cas_number"),
            "signal_word": chemical.get("signal_word"),
            "hazard_codes": chemical.get("hazard_codes", []),
            "pictograms": chemical.get("pictograms", []),
            "precautionary_codes": random.sample(["P210", "P260", "P280", "P305+P351+P338", "P301+P310", "P501"], k=random.randint(2, 4)),
            "net_quantity": f"{random.randint(1, 200)} {'L' if random.random() < 0.6 else 'kg'}",
            "supplier": chemical.get("supplier"),
            "expiry_date": (date.today() + timedelta(days=random.randint(30, 900))).isoformat(),
            "printed_at": self._iso(self._now()),
        }

    @keyword("Generate Chemical Storage Record")
    def generate_chemical_storage_record(self, chemical=None, location=None, quantity=None):
        """Generates a chemical storage/inventory entry.

        Arguments:
        - ``chemical`` (default ``None``): Optional chemical value; the default or a generated value is used when omitted.
        - ``location`` (default ``None``): Optional location value; the default or a generated value is used when omitted.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.

        Returns:
        Dictionary with keys: ``storage_id``, ``chemical_id``, ``chemical_name``, ``location``, ``cabinet``, ``quantity``, ``unit``, ``container_count``, ``compatible_storage``, ``incompatible_with``, ``last_inventory_check``, ``custodian``.

        Example:
        | ${result}= | Generate Chemical Storage Record |
        """
        chemical = chemical or self.generate_chemical_substance()
        return {
            "storage_id": f"stg_{secrets.token_hex(4)}",
            "chemical_id": chemical.get("chemical_id"),
            "chemical_name": chemical.get("name"),
            "location": location or random.choice(self.LOCATIONS),
            "cabinet": f"C{random.randint(1, 20)}-{random.choice(['F', 'C', 'G'])}",
            "quantity": round(float(quantity), 2) if quantity is not None else round(random.uniform(0.5, 500), 2),
            "unit": random.choice(["L", "kg", "mL", "g"]),
            "container_count": random.randint(1, 20),
            "compatible_storage": random.choice([True, True, True, False]),
            "incompatible_with": random.sample([item[0] for item in self.CHEMICALS if item[0] != chemical.get("name")], k=min(len([item[0] for item in self.CHEMICALS if item[0] != chemical.get("name")]), random.randint(0, 2))),
            "last_inventory_check": (date.today() - timedelta(days=random.randint(1, 90))).isoformat(),
            "custodian": f"emp_{secrets.token_hex(3)}",
        }

    @keyword("Generate Exposure Measurement")
    def generate_exposure_measurement(self, chemical=None, unit=None):
        """Generates a workplace exposure monitoring reading.

        Arguments:
        - ``chemical`` (default ``None``): Optional chemical value; the default or a generated value is used when omitted.
        - ``unit`` (default ``None``): Optional storage unit dictionary used to link fields.

        Returns:
        Dictionary with keys: ``measurement_id``, ``chemical_name``, ``location``, ``worker_role``, ``duration_minutes``, ``measured_value``, ``limit_value``, ``unit``, ``exceeded``, ``exceedance_percent``, ``measured_at``, ``instrument``.

        Example:
        | ${result}= | Generate Exposure Measurement |
        """
        chemical = chemical or self.generate_chemical_substance()
        unit = unit or random.choice(self.UNITS)
        measured = round(random.uniform(0.1, 250), 2)
        limit = round(random.uniform(10, 200), 2)
        return {
            "measurement_id": f"exp_{secrets.token_hex(4)}",
            "chemical_name": chemical.get("name"),
            "location": random.choice(self.LOCATIONS),
            "worker_role": random.choice(["Lab Technician", "Operator", "Maintenance", "Cleaner", "Supervisor"]),
            "duration_minutes": random.choice([15, 30, 60, 120, 240, 480]),
            "measured_value": measured,
            "limit_value": limit,
            "unit": unit,
            "exceeded": measured > limit,
            "exceedance_percent": round(max(0.0, (measured - limit) / limit * 100), 1) if limit else 0.0,
            "measured_at": self._iso(self._now() - timedelta(hours=random.randint(1, 72))),
            "instrument": random.choice(["Gas Detector A", "Passive Sampler", "Photoionization Detector", "Dosimeter"]),
        }
