import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class ForestryDataGenerator:
    """
    Robot Framework library for forestry/timber test data: forest stands, tree
    inventory plots, timber permits, logging operations, fire risk assessments,
    reforestation projects, nursery batches and wood lot sales.

    Examples:
    | ${stand}= | Generate Forest Stand | species="Acacia" |
    | ${permit}= | Generate Timber Permit | stand=${stand} |
    | ${sale}= | Generate Wood Lot Sale | stand=${stand} |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SPECIES = ["Acacia", "Sidr", "Saudi Oak", "Juniper", "Tamarisk", "Date Palm", "Eucalyptus", "Ghaf", "Samar", "Arta", "Pine", "Cypress"]
    REGIONS = ["Asir", "Jazan", "Al Bahah", "Tabuk", "Hail", "Madinah", "Riyadh", "Qassim", "Eastern Province"]
    FOREST_TYPES = ["Mountain Forest", "Arid Woodland", "Plantation", "Mangrove", "Nature Reserve", "Riparian Forest", "Urban Forest", "Wadi Woodland"]
    HEALTH_GRADES = ["healthy", "healthy", "healthy", "moderate", "stressed", "diseased", "dead"]
    FIRE_RISKS = ["low", "moderate", "high", "extreme"]
    PERMIT_PURPOSES = ["Timber Harvest", "Thinning", "Sanitation Cutting", "Firewood Collection", "Deadwood Removal", "Research Sampling", "Trail Clearing"]
    LOGGING_METHODS = ["Selective Cutting", "Shelterwood", "Clear Cutting", "Thinning", "Sanitation Harvest"]
    SOIL_TYPES = ["Sandy Loam", "Clay", "Loam", "Rocky", "Sandy", "Volcanic", "Alluvial"]
    TREE_GRADES = ["A", "B", "C"]
    STATUSES = ["planned", "active", "active", "completed", "completed", "suspended", "cancelled"]
    CITIES = ["Abha", "Khamis Mushait", "Jazan", "Al Bahah", "Tabuk", "Hail", "Madinah", "Riyadh", "Buraidah"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Tree Species")
    def get_tree_species(self):
        """Returns supported tree species.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Tree Species |
        """
        return list(self.SPECIES)

    @keyword("Get Forest Types")
    def get_forest_types(self):
        """Returns supported forest/woodland types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Forest Types |
        """
        return list(self.FOREST_TYPES)

    @keyword("Generate Forest Stand")
    def generate_forest_stand(self, forest_name=None, region=None, species=None, area_hectares=None, status=None):
        """Generates a forest stand with area, age, tree density, volume and fire risk.

        Arguments:
        - ``forest_name`` (default ``None``): Optional forest name override; a realistic value is chosen when omitted.
        - ``region`` (default ``None``): Optional region value; the default or a generated value is used when omitted.
        - ``species`` (default ``None``): Optional fish species override.
        - ``area_hectares`` (default ``None``): Optional area hectares value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``stand_id``, ``stand_code``, ``forest_name``, ``region``, ``forest_type``, ``protected_area``, ``main_species``, ``species_mix``, ``area_hectares``, ``age_years``, ``avg_height_m``, ``avg_diameter_cm``, ``trees_per_hectare``, ``estimated_trees``, ``volume_per_hectare_m3``, ``total_volume_m3``, ``annual_growth_m3``, ``canopy_cover_percent``, ``elevation_m``, ``soil_type``, ``slope_percent``, ``water_source``, ``health_grade``, ``fire_risk``, ``carbon_stock_tons``, ``biodiversity_score``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Forest Stand |
        """
        species = species or random.choice(self.SPECIES)
        if species not in self.SPECIES:
            raise ValueError(f"Unsupported species '{species}'")
        region = region or random.choice(self.REGIONS)
        area = round(float(area_hectares), 2) if area_hectares is not None else round(random.uniform(5, 2500), 2)
        age = random.randint(5, 180)
        height = round(random.uniform(3, 28), 1)
        diameter = round(random.uniform(8, 85), 1)
        trees_per_ha = random.randint(80, 1200)
        volume_per_ha = round(trees_per_ha * 0.001 * diameter * diameter * height * 0.45, 1)
        return {
            "stand_id": f"fst_{secrets.token_hex(4)}",
            "stand_code": f"FS-{region[:3].upper()}-{random.randint(1000, 9999)}",
            "forest_name": forest_name or f"{region} {random.choice(['Highland', 'Wadi', 'Desert', 'Mountain', 'Community', 'Protected', 'Royal'])} Forest",
            "region": region,
            "forest_type": random.choice(self.FOREST_TYPES),
            "protected_area": random.choice([True, False]),
            "main_species": species,
            "species_mix": random.sample(self.SPECIES, k=random.randint(1, 4)),
            "area_hectares": area,
            "age_years": age,
            "avg_height_m": height,
            "avg_diameter_cm": diameter,
            "trees_per_hectare": trees_per_ha,
            "estimated_trees": int(area * trees_per_ha),
            "volume_per_hectare_m3": volume_per_ha,
            "total_volume_m3": round(area * volume_per_ha, 1),
            "annual_growth_m3": round(area * random.uniform(1.0, 8.0), 1),
            "canopy_cover_percent": random.randint(15, 95),
            "elevation_m": random.randint(100, 2800),
            "soil_type": random.choice(self.SOIL_TYPES),
            "slope_percent": random.randint(0, 45),
            "water_source": random.choice(["Rainfed", "Wadi", "Groundwater", "Irrigation", "Mixed"]),
            "health_grade": random.choice(self.HEALTH_GRADES),
            "fire_risk": random.choice(self.FIRE_RISKS),
            "carbon_stock_tons": round(area * random.uniform(8, 90), 1),
            "biodiversity_score": random.randint(1, 10),
            "status": status or random.choice(["active", "active", "active", "protected", "under_management", "degraded", "harvested"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 1000))),
        }

    @keyword("Generate Tree Inventory Record")
    def generate_tree_inventory_record(self, stand=None, plot_id=None, species=None, dbh_cm=None, height_m=None):
        """Generates a tree measurement record for a forest inventory plot.

        Arguments:
        - ``stand`` (default ``None``): Optional stand value; the default or a generated value is used when omitted.
        - ``plot_id`` (default ``None``): Optional plot identifier; generated when omitted.
        - ``species`` (default ``None``): Optional fish species override.
        - ``dbh_cm`` (default ``None``): Optional dbh cm value; the default or a generated value is used when omitted.
        - ``height_m`` (default ``None``): Optional height m value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``record_id``, ``plot_id``, ``stand_id``, ``stand_code``, ``tree_tag``, ``species``, ``latitude``, ``longitude``, ``dbh_cm``, ``height_m``, ``crown_diameter_m``, ``crown_ratio_percent``, ``age_years``, ``bark_thickness_mm``, ``stem_quality``, ``health``, ``damage_type``, ``estimated_volume_m3``, ``timber_grade``, ``measured_by``, ``measured_date``, ``notes``.

        Example:
        | ${result}= | Generate Tree Inventory Record |
        """
        stand = stand or self.generate_forest_stand()
        species = species or stand.get("main_species", random.choice(self.SPECIES))
        if species not in self.SPECIES:
            species = random.choice(self.SPECIES)
        dbh = round(float(dbh_cm), 1) if dbh_cm is not None else round(random.uniform(5, 110), 1)
        height = round(float(height_m), 1) if height_m is not None else round(random.uniform(2.5, 30), 1)
        measured = date.today() - timedelta(days=random.randint(0, 90))
        return {
            "record_id": f"tin_{secrets.token_hex(4)}",
            "plot_id": plot_id or f"PLOT-{random.randint(1, 60):02d}",
            "stand_id": stand.get("stand_id"),
            "stand_code": stand.get("stand_code"),
            "tree_tag": f"T-{random.randint(10000, 99999)}",
            "species": species,
            "latitude": round(random.uniform(17.0, 28.0), 5),
            "longitude": round(random.uniform(40.0, 46.0), 5),
            "dbh_cm": dbh,
            "height_m": height,
            "crown_diameter_m": round(random.uniform(1.0, 12.0), 1),
            "crown_ratio_percent": random.randint(20, 95),
            "age_years": max(1, int(dbh * random.uniform(0.4, 1.5))),
            "bark_thickness_mm": round(random.uniform(2, 35), 1),
            "stem_quality": random.choice(["straight", "slight_lean", "forked", "multiple_stems", "damaged"]),
            "health": random.choice(self.HEALTH_GRADES),
            "damage_type": random.choice(["None", "None", "None", "Insect", "Fungal", "Fire", "Drought", "Storm", "Grazing", "Cutting"]),
            "estimated_volume_m3": round((dbh / 100.0) ** 2 * 3.1416 / 4.0 * height * random.uniform(0.35, 0.55), 3),
            "timber_grade": random.choice(self.TREE_GRADES),
            "measured_by": f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal', 'Sara'])} {random.choice(['Al-Asiri', 'Al-Ghamdi', 'Al-Harbi', 'Al-Qahtani'])}",
            "measured_date": measured.isoformat(),
            "notes": random.choice(["", "Good timber form", "Signs of drought", "Suitable for retention", "Marked for thinning", "Wildlife cavity"]),
        }

    @keyword("Generate Timber Permit")
    def generate_timber_permit(self, applicant=None, stand=None, volume_m3=None, purpose=None, status=None):
        """Generates a timber harvest permit with volume, fee, validity and conditions.

        Arguments:
        - ``applicant`` (default ``None``): Optional applicant value; the default or a generated value is used when omitted.
        - ``stand`` (default ``None``): Optional stand value; the default or a generated value is used when omitted.
        - ``volume_m3`` (default ``None``): Optional volume m3 value; the default or a generated value is used when omitted.
        - ``purpose`` (default ``None``): Optional purpose value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``permit_id``, ``permit_number``, ``application_number``, ``applicant_name``, ``applicant_id``, ``applicant_phone``, ``stand_id``, ``stand_code``, ``forest_name``, ``region``, ``purpose``, ``species``, ``approved_volume_m3``, ``harvested_volume_m3``, ``issue_date``, ``valid_until``, ``validity_days``, ``days_remaining``, ``fee_per_m3``, ``permit_fee``, ``reforestation_deposit``, ``currency``, ``conditions``, ``inspection_required``, ``status``, ``approved_by``, ``created_at``.

        Example:
        | ${result}= | Generate Timber Permit |
        """
        stand = stand or self.generate_forest_stand()
        purpose = purpose or random.choice(self.PERMIT_PURPOSES)
        if purpose not in self.PERMIT_PURPOSES:
            purpose = "Timber Harvest"
        volume = round(float(volume_m3), 2) if volume_m3 is not None else round(random.uniform(5, 800), 2)
        fee_per_m3 = round(random.uniform(15, 85), 2)
        fee = round(volume * fee_per_m3, 2)
        issued = date.today() - timedelta(days=random.randint(0, 30))
        validity = random.choice([30, 60, 90, 180, 365])
        expiry = issued + timedelta(days=validity)
        return {
            "permit_id": f"tpr_{secrets.token_hex(4)}",
            "permit_number": f"TP-{issued.year}-{random.randint(10000, 99999)}",
            "application_number": f"APP-{random.randint(100000, 999999)}",
            "applicant_name": applicant or f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal', 'Saeed'])} {random.choice(['Al-Asiri', 'Al-Ghamdi', 'Al-Harbi', 'Al-Qahtani'])}",
            "applicant_id": f"1{random.randint(10, 99)}{random.randint(100000, 999999)}{random.randint(0, 9)}",
            "applicant_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "stand_id": stand.get("stand_id"),
            "stand_code": stand.get("stand_code"),
            "forest_name": stand.get("forest_name"),
            "region": stand.get("region"),
            "purpose": purpose,
            "species": stand.get("main_species", random.choice(self.SPECIES)),
            "approved_volume_m3": volume,
            "harvested_volume_m3": 0.0 if expiry >= date.today() else round(volume * random.uniform(0.7, 1.0), 2),
            "issue_date": issued.isoformat(),
            "valid_until": expiry.isoformat(),
            "validity_days": validity,
            "days_remaining": (expiry - date.today()).days,
            "fee_per_m3": fee_per_m3,
            "permit_fee": fee,
            "reforestation_deposit": round(volume * random.uniform(5, 20), 2),
            "currency": "SAR",
            "conditions": random.sample(["Cut only marked trees", "Leave seed trees", "Protect watercourses", "Reforest 2:1 ratio", "No harvesting in nesting season", "Submit harvest report within 14 days"], k=random.randint(2, 4)),
            "inspection_required": random.choice([True, True, False]),
            "status": status or random.choice(["submitted", "under_review", "approved", "approved", "active", "expired", "rejected", "cancelled"]),
            "approved_by": f"{random.choice(['Ahmed', 'Khalid', 'Omar'])} {random.choice(['Al-Asiri', 'Al-Ghamdi'])}",
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 45))),
        }

    @keyword("Generate Logging Operation")
    def generate_logging_operation(self, stand=None, contractor=None, volume_m3=None, status=None):
        """Generates a logging operation with method, dates, volume, crew and compliance.

        Arguments:
        - ``stand`` (default ``None``): Optional stand value; the default or a generated value is used when omitted.
        - ``contractor`` (default ``None``): Optional contractor value; the default or a generated value is used when omitted.
        - ``volume_m3`` (default ``None``): Optional volume m3 value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``operation_id``, ``operation_code``, ``stand_id``, ``stand_code``, ``forest_name``, ``region``, ``contractor``, ``supervisor``, ``method``, ``species``, ``start_date``, ``end_date``, ``duration_days``, ``planned_volume_m3``, ``harvested_volume_m3``, ``remaining_volume_m3``, ``completion_percent``, ``trees_marked``, ``trees_removed``, ``crew_size``, ``equipment``, ``safety_incidents``, ``compliance_status``, ``environmental_impact``, ``reforestation_required``, ``status``, ``notes``, ``created_at``.

        Example:
        | ${result}= | Generate Logging Operation |
        """
        stand = stand or self.generate_forest_stand()
        contractor = contractor or random.choice(["Saudi Forest Services", "Asir Timber Co.", "Green Harvest Contractors", "Regional Forestry Unit", "Local Cooperative"])
        planned = round(float(volume_m3), 2) if volume_m3 is not None else round(random.uniform(20, 1500), 2)
        start = date.today() + timedelta(days=random.choice([-30, -7, 1, 7, 14, 30]))
        days = random.randint(3, 60)
        harvested = round(planned * random.uniform(0.0, 1.0), 2) if start <= date.today() else 0.0
        return {
            "operation_id": f"log_{secrets.token_hex(4)}",
            "operation_code": f"LOG-{start.year}-{random.randint(100, 999)}",
            "stand_id": stand.get("stand_id"),
            "stand_code": stand.get("stand_code"),
            "forest_name": stand.get("forest_name"),
            "region": stand.get("region"),
            "contractor": contractor,
            "supervisor": f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal'])} {random.choice(['Al-Asiri', 'Al-Ghamdi', 'Al-Harbi'])}",
            "method": random.choice(self.LOGGING_METHODS),
            "species": stand.get("main_species", random.choice(self.SPECIES)),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=days)).isoformat(),
            "duration_days": days,
            "planned_volume_m3": planned,
            "harvested_volume_m3": harvested,
            "remaining_volume_m3": round(max(0.0, planned - harvested), 2),
            "completion_percent": round(harvested * 100.0 / planned, 1) if planned else 0.0,
            "trees_marked": int(planned / random.uniform(0.4, 1.8)),
            "trees_removed": int(harvested / random.uniform(0.4, 1.8)) if harvested else 0,
            "crew_size": random.randint(4, 35),
            "equipment": random.sample(["Chainsaws", "Forwarder", "Skidder", "Log truck", "Crane", "Wood chipper", "Drone survey"], k=random.randint(2, 5)),
            "safety_incidents": random.choice([0, 0, 0, 1, 2]),
            "compliance_status": random.choice(["compliant", "compliant", "compliant", "minor_noncompliance", "major_noncompliance"]),
            "environmental_impact": random.choice(["low", "low", "moderate", "high"]),
            "reforestation_required": random.choice([True, True, False]),
            "status": status or random.choice(self.STATUSES),
            "notes": random.choice(["", "Access road needs repair", "Weather delay expected", "Replanting scheduled", "Inspection passed"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 60))),
        }

    @keyword("Generate Fire Risk Assessment")
    def generate_fire_risk_assessment(self, stand=None, risk_level=None, assessed_by=None):
        """Generates a forest fire risk assessment with weather, fuel and mitigation.

        Arguments:
        - ``stand`` (default ``None``): Optional stand value; the default or a generated value is used when omitted.
        - ``risk_level`` (default ``None``): Optional risk level value; the default or a generated value is used when omitted.
        - ``assessed_by`` (default ``None``): Optional assessed by value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``assessment_id``, ``assessment_number``, ``stand_id``, ``stand_code``, ``forest_name``, ``region``, ``assessment_date``, ``assessed_by``, ``risk_level``, ``fire_danger_index``, ``temperature_c``, ``relative_humidity_percent``, ``wind_speed_kmh``, ``wind_direction``, ``fuel_moisture_percent``, ``fuel_load``, ``fuel_type``, ``slope_percent``, ``ignition_sources``, ``water_sources``, ``mitigation_actions``, ``next_review_date``, ``alert_issued``, ``status``.

        Example:
        | ${result}= | Generate Fire Risk Assessment |
        """
        stand = stand or self.generate_forest_stand()
        risk = risk_level or random.choice(self.FIRE_RISKS)
        if str(risk).lower() not in self.FIRE_RISKS:
            risk = random.choice(self.FIRE_RISKS)
        temp = random.randint(25, 48)
        humidity = random.randint(8, 55)
        wind = round(random.uniform(0, 60), 1)
        fuel_moisture = round(random.uniform(4, 25), 1)
        today = date.today()
        return {
            "assessment_id": f"fra_{secrets.token_hex(4)}",
            "assessment_number": f"FRA-{today.year}-{random.randint(1000, 9999)}",
            "stand_id": stand.get("stand_id"),
            "stand_code": stand.get("stand_code"),
            "forest_name": stand.get("forest_name"),
            "region": stand.get("region"),
            "assessment_date": today.isoformat(),
            "assessed_by": assessed_by or f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal'])} {random.choice(['Al-Asiri', 'Al-Ghamdi', 'Al-Harbi'])}",
            "risk_level": risk,
            "fire_danger_index": random.randint(1, 100),
            "temperature_c": temp,
            "relative_humidity_percent": humidity,
            "wind_speed_kmh": wind,
            "wind_direction": random.choice(["N", "NE", "E", "SE", "S", "SW", "W", "NW"]),
            "fuel_moisture_percent": fuel_moisture,
            "fuel_load": random.choice(["low", "moderate", "high", "very_high"]),
            "fuel_type": random.choice(["Leaf litter", "Dry grass", "Brush", "Deadwood", "Pine needles", "Mixed"]),
            "slope_percent": random.randint(0, 45),
            "ignition_sources": random.sample(["Campfires", "BBQ", "Vehicles", "Power lines", "Lightning", "Arson", "Farm burning", "None identified"], k=random.randint(1, 3)),
            "water_sources": random.sample(["Fire hydrant", "Water tank", "Wadi", "Fire station 12 km", "Helicopter pad"], k=random.randint(1, 3)),
            "mitigation_actions": random.sample(["Create firebreaks", "Remove deadwood", "Patrol schedule", "Public awareness signs", "Restrict access", "Water tank placement", "Prescribed burn"], k=random.randint(1, 4)),
            "next_review_date": (today + timedelta(days=random.choice([1, 3, 7, 14, 30]))).isoformat(),
            "alert_issued": risk in ("high", "extreme"),
            "status": random.choice(["current", "current", "requires_action", "closed"]),
        }

    @keyword("Generate Reforestation Project")
    def generate_reforestation_project(self, name=None, stand=None, area_hectares=None, species=None, status=None):
        """Generates a reforestation project with seedlings, planting progress and funding.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.
        - ``stand`` (default ``None``): Optional stand value; the default or a generated value is used when omitted.
        - ``area_hectares`` (default ``None``): Optional area hectares value; the default or a generated value is used when omitted.
        - ``species`` (default ``None``): Optional fish species override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``project_id``, ``project_code``, ``name``, ``stand_id``, ``region``, ``area_hectares``, ``species``, ``seedlings_planned``, ``seedlings_planted``, ``planting_progress_percent``, ``seedlings_survived``, ``survival_percent``, ``planting_density_per_ha``, ``start_date``, ``end_date``, ``maintenance_years``, ``irrigation_system``, ``contractor``, ``funding_amount``, ``funding_source``, ``currency``, ``carbon_credits_expected``, ``monitoring_frequency``, ``status``, ``created_at``.

        Example:
        | ${result}= | Generate Reforestation Project |
        """
        stand = stand or self.generate_forest_stand()
        species = species or stand.get("main_species", random.choice(self.SPECIES))
        area = round(float(area_hectares), 2) if area_hectares is not None else round(random.uniform(5, 500), 2)
        density = random.choice([400, 625, 900, 1100, 1600])
        seedlings = int(area * density)
        planted = min(seedlings, int(seedlings * random.uniform(0.0, 1.0)))
        start = date.today() - timedelta(days=random.randint(0, 180))
        end = start + timedelta(days=random.randint(90, 500))
        funding = round(area * random.uniform(1500, 8000), 2)
        return {
            "project_id": f"rfp_{secrets.token_hex(4)}",
            "project_code": f"RF-{start.year}-{random.randint(100, 999)}",
            "name": name or f"{random.choice(['Green Belt', 'Desert to Forest', 'Wadi Revival', 'Mountain Reforestation', 'Future Forest'])} - {stand.get('region', random.choice(self.REGIONS))}",
            "stand_id": stand.get("stand_id"),
            "region": stand.get("region", random.choice(self.REGIONS)),
            "area_hectares": area,
            "species": species,
            "seedlings_planned": seedlings,
            "seedlings_planted": planted,
            "planting_progress_percent": round(planted * 100.0 / seedlings, 1) if seedlings else 0.0,
            "seedlings_survived": int(planted * random.uniform(0.65, 1.0)) if planted else 0,
            "survival_percent": round(random.uniform(55, 96), 1) if planted else None,
            "planting_density_per_ha": density,
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "maintenance_years": random.choice([2, 3, 5]),
            "irrigation_system": random.choice(["Drip", "Water truck", "Rainfed", "Wadi flood", "Solar pump"]),
            "contractor": random.choice(["Saudi Green Co.", "Asir Reforestation", "Desert Bloom", "Local Cooperative", "Government Forestry Unit"]),
            "funding_amount": funding,
            "funding_source": random.choice(["Ministry of Environment", "Saudi Green Initiative", "Corporate CSR", "International Grant", "Municipal Budget"]),
            "currency": "SAR",
            "carbon_credits_expected": round(area * random.uniform(2, 12), 1),
            "monitoring_frequency": random.choice(["Monthly", "Quarterly", "Every 6 months"]),
            "status": status or random.choice(["planned", "approved", "in_progress", "in_progress", "completed", "suspended"]),
            "created_at": self._iso(self._now() - timedelta(days=random.randint(1, 90))),
        }

    @keyword("Generate Forest Nursery Batch")
    def generate_forest_nursery_batch(self, species=None, quantity=None, nursery_location=None, status=None):
        """Generates a forestry nursery seedling batch with germination and readiness.

        Arguments:
        - ``species`` (default ``None``): Optional fish species override.
        - ``quantity`` (default ``None``): Optional item or ticket quantity.
        - ``nursery_location`` (default ``None``): Optional nursery location value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``batch_id``, ``batch_number``, ``species``, ``seed_lot``, ``seed_origin``, ``quantity_sown``, ``seeds_germinated``, ``germination_percent``, ``seedlings_ready``, ``sown_date``, ``ready_date``, ``days_until_ready``, ``age_days``, ``container_type``, ``substrate``, ``fertilizer_schedule``, ``irrigation``, ``shade_house``, ``disease_present``, ``disease``, ``nursery_location``, ``cost_per_seedling``, ``currency``, ``status``, ``notes``.

        Example:
        | ${result}= | Generate Forest Nursery Batch |
        """
        species = species or random.choice(self.SPECIES)
        if species not in self.SPECIES:
            raise ValueError(f"Unsupported species '{species}'")
        qty = int(quantity) if quantity is not None else random.choice([1000, 5000, 10000, 25000, 50000, 100000])
        sown = date.today() - timedelta(days=random.randint(15, 400))
        ready_days = random.choice([90, 120, 180, 240, 365])
        ready = sown + timedelta(days=ready_days)
        germ = round(random.uniform(45, 98), 1)
        return {
            "batch_id": f"nrs_{secrets.token_hex(4)}",
            "batch_number": f"NB-{sown.year}-{random.randint(1000, 9999)}",
            "species": species,
            "seed_lot": f"SL-{random.randint(10000, 99999)}",
            "seed_origin": random.choice(["Local collection", "Regional seed bank", "National seed center", "Imported certified"]),
            "quantity_sown": qty,
            "seeds_germinated": int(qty * germ / 100.0),
            "germination_percent": germ,
            "seedlings_ready": max(0, int(qty * germ / 100.0 * random.uniform(0.75, 0.98))),
            "sown_date": sown.isoformat(),
            "ready_date": ready.isoformat(),
            "days_until_ready": (ready - date.today()).days,
            "age_days": (date.today() - sown).days,
            "container_type": random.choice(["Root trainer", "Polybag", "Seedling tray", "Air-prune pot"]),
            "substrate": random.choice(["Peat/perlite mix", "Sandy loam mix", "Coir mix", "Local soil mix"]),
            "fertilizer_schedule": random.choice(["Weekly", "Bi-weekly", "Monthly", "Slow release"]),
            "irrigation": random.choice(["Drip", "Sprinkler", "Manual", "Mist bench"]),
            "shade_house": random.choice([True, False]),
            "disease_present": random.choice([False, False, False, True]),
            "disease": random.choice(["None", "Root rot", "Damping off", "Mildew"]),
            "nursery_location": nursery_location or random.choice(["Riyadh Nursery", "Asir Nursery", "Jazan Nursery", "Tabuk Nursery", "Al Bahah Nursery"]),
            "cost_per_seedling": round(random.uniform(0.8, 6.5), 2),
            "currency": "SAR",
            "status": status or random.choice(["sowing", "growing", "growing", "ready", "ready", "dispatched", "discarded"]),
            "notes": random.choice(["", "Healthy root development", "Needs pricking out", "Ready for spring planting", "Replace damaged trays"]),
        }

    @keyword("Generate Wood Lot Sale")
    def generate_wood_lot_sale(self, stand=None, buyer_name=None, volume_m3=None, species=None, status=None):
        """Generates a wood lot sale with volume, grade, price, VAT and delivery.

        Arguments:
        - ``stand`` (default ``None``): Optional stand value; the default or a generated value is used when omitted.
        - ``buyer_name`` (default ``None``): Optional buyer name override; a realistic value is chosen when omitted.
        - ``volume_m3`` (default ``None``): Optional volume m3 value; the default or a generated value is used when omitted.
        - ``species`` (default ``None``): Optional fish species override.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``sale_id``, ``lot_number``, ``stand_id``, ``stand_code``, ``forest_name``, ``region``, ``species``, ``timber_grade``, ``volume_m3``, ``average_diameter_cm``, ``average_length_m``, ``moisture_percent``, ``price_per_m3``, ``subtotal``, ``transport_cost``, ``vat``, ``total``, ``currency``, ``buyer_name``, ``buyer_phone``, ``sale_date``, ``delivery_date``, ``delivery_location``, ``payment_terms``, ``payment_status``, ``permit_verified``, ``status``, ``responsible_forester``, ``notes``.

        Example:
        | ${result}= | Generate Wood Lot Sale |
        """
        stand = stand or self.generate_forest_stand()
        species = species or stand.get("main_species", random.choice(self.SPECIES))
        volume = round(float(volume_m3), 2) if volume_m3 is not None else round(random.uniform(10, 600), 2)
        grade = random.choice(self.TREE_GRADES)
        price_per_m3 = round(random.uniform(80, 900) * (1.3 if grade == "A" else (1.0 if grade == "B" else 0.65)), 2)
        subtotal = round(volume * price_per_m3, 2)
        transport = random.choice([0.0, 0.0, round(random.uniform(200, 3500), 2)])
        vat = round((subtotal + transport) * 0.15, 2)
        today = date.today()
        return {
            "sale_id": f"wls_{secrets.token_hex(5)}",
            "lot_number": f"WL-{today.year}-{random.randint(1000, 9999)}",
            "stand_id": stand.get("stand_id"),
            "stand_code": stand.get("stand_code"),
            "forest_name": stand.get("forest_name"),
            "region": stand.get("region"),
            "species": species,
            "timber_grade": grade,
            "volume_m3": volume,
            "average_diameter_cm": round(random.uniform(15, 65), 1),
            "average_length_m": random.choice([2.0, 2.5, 3.0, 4.0, 6.0]),
            "moisture_percent": round(random.uniform(12, 45), 1),
            "price_per_m3": price_per_m3,
            "subtotal": subtotal,
            "transport_cost": transport,
            "vat": vat,
            "total": round(subtotal + transport + vat, 2),
            "currency": "SAR",
            "buyer_name": buyer_name or random.choice(["Riyadh Wood Industries", "Gulf Timber Trading", "Saudi Furniture Co.", "Desert Sawmill", "Local Contractor"]),
            "buyer_phone": f"+9665{random.choice(['0', '3', '4', '5', '6', '8', '9'])}{''.join(random.choices('0123456789', k=7))}",
            "sale_date": today.isoformat(),
            "delivery_date": (today + timedelta(days=random.choice([3, 5, 7, 14, 21]))).isoformat(),
            "delivery_location": random.choice(["Buyer sawmill", "Riyadh Industrial City", "Dammam Port", "Project site", "Buyer warehouse"]),
            "payment_terms": random.choice(["Full payment before delivery", "50% deposit, 50% on delivery", "Net 15", "Net 30"]),
            "payment_status": random.choice(["paid", "paid", "partial", "pending"]),
            "permit_verified": random.choice([True, True, True, False]),
            "status": status or random.choice(["available", "reserved", "sold", "sold", "delivered", "cancelled"]),
            "responsible_forester": f"{random.choice(['Ahmed', 'Khalid', 'Omar', 'Faisal'])} {random.choice(['Al-Asiri', 'Al-Ghamdi', 'Al-Harbi'])}",
            "notes": random.choice(["", "Buyer to arrange transport", "Grade A export quality", "Stacked at roadside landing", "Moisture certificate provided"]),
        }
