import random
import secrets
from datetime import date, datetime, timedelta, timezone
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class GenomicsDataGenerator:
    """
    Robot Framework library for genomics/life-science test data: biosamples,
    genes, variants, sequencing runs, assays and interpretation reports.

    Examples:
    | ${sample}= | Generate Biosample |
    | ${variant}= | Generate Genetic Variant |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    SAMPLE_TYPES = ["Whole Blood", "Saliva", "Tissue", "Buccal Swab", "Plasma", "Urine"]
    SAMPLE_STATUSES = ["collected", "received", "processing", "sequenced", "stored", "failed", "destroyed"]
    DNA_QUALITIES = ["high", "high", "medium", "low"]
    GENES = ["BRCA1", "BRCA2", "TP53", "EGFR", "KRAS", "CFTR", "HBB", "APOE", "MTHFR", "PAH"]
    CHROMOSOMES = [str(i) for i in range(1, 23)] + ["X", "Y", "MT"]
    VARIANT_TYPES = ["SNV", "Insertion", "Deletion", "CNV", "Fusion", "Repeat Expansion"]
    VARIANT_CLASSIFICATIONS = ["Pathogenic", "Likely Pathogenic", "VUS", "Likely Benign", "Benign"]
    BASES = ["A", "C", "G", "T"]
    PLATFORMS = ["Illumina NovaSeq 6000", "Illumina NextSeq 550", "PacBio Revio", "Oxford Nanopore PromethION", "Ion Torrent Genexus"]
    RUN_STATUSES = ["planned", "running", "completed", "completed", "failed", "aborted"]
    ASSAY_TYPES = ["WGS", "WES", "Panel", "RNA-Seq", "Targeted PCR", "Methylation Array"]
    REPORT_STATUSES = ["draft", "review", "signed_out", "signed_out", "amended"]
    CONDITIONS = ["Hereditary Breast Cancer", "Cystic Fibrosis", "Lynch Syndrome", "Sickle Cell Disease", "Familial Hypercholesterolemia", "Unknown"]

    def _now(self):
        return datetime.now(timezone.utc).replace(microsecond=0)

    def _iso(self, dt):
        return dt.isoformat().replace("+00:00", "Z")

    @keyword("Get Sample Types")
    def get_sample_types(self):
        """Returns supported biosample types.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Sample Types |
        """
        return list(self.SAMPLE_TYPES)

    @keyword("Get Variant Classifications")
    def get_variant_classifications(self):
        """Returns supported ACMG-style variant classifications.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Variant Classifications |
        """
        return list(self.VARIANT_CLASSIFICATIONS)

    @keyword("Generate Biosample")
    def generate_biosample(self, sample_type=None, status=None, patient_id=None):
        """Generates a biospecimen record with quality metrics.

        Arguments:
        - ``sample_type`` (default ``None``): Optional sample type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.
        - ``patient_id`` (default ``None``): Optional patient identifier; generated when omitted.

        Returns:
        Dictionary with keys: ``sample_id``, ``patient_id``, ``sample_type``, ``collection_date``, ``received_date``, ``volume_ml``, ``concentration_ng_ul``, ``dna_integrity_number``, ``quality``, ``storage_location``, ``storage_temperature_c``, ``status``, ``consent_obtained``.

        Example:
        | ${result}= | Generate Biosample |
        """
        sample_type = sample_type or random.choice(self.SAMPLE_TYPES)
        if sample_type not in self.SAMPLE_TYPES:
            raise ValueError(f"Unsupported sample_type '{sample_type}'")
        return {
            "sample_id": f"SMP-{secrets.token_hex(4).upper()}",
            "patient_id": patient_id or f"PT-{secrets.token_hex(4).upper()}",
            "sample_type": sample_type,
            "collection_date": (date.today() - timedelta(days=random.randint(0, 60))).isoformat(),
            "received_date": (date.today() - timedelta(days=random.randint(0, 30))).isoformat(),
            "volume_ml": round(random.uniform(0.5, 12), 2),
            "concentration_ng_ul": round(random.uniform(5, 500), 1),
            "dna_integrity_number": round(random.uniform(3.0, 9.8), 1),
            "quality": random.choice(self.DNA_QUALITIES),
            "storage_location": f"Biobank-{random.randint(1, 5)}-{random.choice(['A', 'B', 'C'])}-{random.randint(1, 99):02d}",
            "storage_temperature_c": random.choice([-80, -20, 4]),
            "status": status or random.choice(self.SAMPLE_STATUSES),
            "consent_obtained": random.choice([True, True, True, False]),
        }

    @keyword("Generate Gene")
    def generate_gene(self, symbol=None, chromosome=None):
        """Generates a gene reference record.

        Arguments:
        - ``symbol`` (default ``None``): Ticker/symbol value.
        - ``chromosome`` (default ``None``): Optional chromosome value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``gene_id``, ``symbol``, ``chromosome``, ``start_position``, ``end_position``, ``strand``, ``biotype``, ``transcript_count``, ``associated_conditions``.

        Example:
        | ${result}= | Generate Gene |
        """
        symbol = symbol or random.choice(self.GENES)
        chromosome = chromosome or random.choice(self.CHROMOSOMES)
        start = random.randint(10000, 200000000)
        return {
            "gene_id": f"ENSG{random.randint(100000000000, 999999999999)}",
            "symbol": symbol,
            "chromosome": chromosome,
            "start_position": start,
            "end_position": start + random.randint(500, 2500000),
            "strand": random.choice(["+", "-"]),
            "biotype": random.choice(["protein_coding", "lncRNA", "miRNA", "pseudogene"]),
            "transcript_count": random.randint(1, 40),
            "associated_conditions": random.sample(self.CONDITIONS, k=random.randint(0, 2)),
        }

    @keyword("Generate Genetic Variant")
    def generate_genetic_variant(self, gene=None, variant_type=None, classification=None):
        """Generates a genetic variant with genomic coordinates and classification.

        Arguments:
        - ``gene`` (default ``None``): Optional gene value; the default or a generated value is used when omitted.
        - ``variant_type`` (default ``None``): Optional variant type override; a realistic value is chosen when omitted.
        - ``classification`` (default ``None``): Optional classification value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``variant_id``, ``gene``, ``chromosome``, ``position``, ``reference_allele``, ``alternate_allele``, ``variant_type``, ``hgvs_c``, ``hgvs_p``, ``zygosity``, ``allele_frequency``, ``classification``, ``consequence``, ``associated_condition``.

        Example:
        | ${result}= | Generate Genetic Variant |
        """
        gene = gene or self.generate_gene()
        variant_type = variant_type or random.choice(self.VARIANT_TYPES)
        if variant_type not in self.VARIANT_TYPES:
            raise ValueError(f"Unsupported variant_type '{variant_type}'")
        classification = classification or random.choice(self.VARIANT_CLASSIFICATIONS)
        if classification not in self.VARIANT_CLASSIFICATIONS:
            raise ValueError(f"Unsupported classification '{classification}'")
        ref = random.choice(self.BASES)
        alt = random.choice([b for b in self.BASES if b != ref])
        position = random.randint(10000, 200000000)
        return {
            "variant_id": f"VAR-{secrets.token_hex(4).upper()}",
            "gene": gene.get("symbol", random.choice(self.GENES)),
            "chromosome": gene.get("chromosome", random.choice(self.CHROMOSOMES)),
            "position": position,
            "reference_allele": ref,
            "alternate_allele": alt,
            "variant_type": variant_type,
            "hgvs_c": f"c.{random.randint(1, 3000)}{ref}>{alt}",
            "hgvs_p": f"p.{random.choice(['Arg', 'Gly', 'Leu', 'Pro', 'Val'])}{random.randint(10, 900)}{random.choice(['His', 'Asp', 'Ser', 'Ter'])}",
            "zygosity": random.choice(["heterozygous", "homozygous", "hemizygous"]),
            "allele_frequency": round(random.uniform(0.00001, 0.35), 5),
            "classification": classification,
            "consequence": random.choice(["missense_variant", "nonsense_variant", "frameshift_variant", "splice_site_variant", "synonymous_variant"]),
            "associated_condition": random.choice(gene.get("associated_conditions", []) or self.CONDITIONS),
        }

    @keyword("Generate Sequencing Run")
    def generate_sequencing_run(self, platform=None, assay_type=None, status=None):
        """Generates a sequencing instrument run with QC metrics.

        Arguments:
        - ``platform`` (default ``None``): Optional platform value; the default or a generated value is used when omitted.
        - ``assay_type`` (default ``None``): Optional assay type override; a realistic value is chosen when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``run_id``, ``platform``, ``instrument_serial``, ``assay_type``, ``flowcell_id``, ``sample_count``, ``read_count_millions``, ``q30_percent``, ``cluster_density_k_mm2``, ``status``, ``started_at``, ``completed_at``.

        Example:
        | ${result}= | Generate Sequencing Run |
        """
        platform = platform or random.choice(self.PLATFORMS)
        assay_type = assay_type or random.choice(self.ASSAY_TYPES)
        if assay_type not in self.ASSAY_TYPES:
            raise ValueError(f"Unsupported assay_type '{assay_type}'")
        started = self._now() - timedelta(days=random.randint(0, 20))
        return {
            "run_id": f"RUN-{secrets.token_hex(4).upper()}",
            "platform": platform,
            "instrument_serial": f"INST-{random.randint(1000, 9999)}",
            "assay_type": assay_type,
            "flowcell_id": f"FC-{secrets.token_hex(6).upper()}",
            "sample_count": random.randint(1, 96),
            "read_count_millions": round(random.uniform(1, 1200), 1),
            "q30_percent": round(random.uniform(70, 98), 1),
            "cluster_density_k_mm2": round(random.uniform(150, 2500), 1),
            "status": status or random.choice(self.RUN_STATUSES),
            "started_at": self._iso(started),
            "completed_at": self._iso(started + timedelta(hours=random.randint(6, 72))) if random.random() < 0.7 else None,
        }

    @keyword("Generate Assay Result")
    def generate_assay_result(self, sample=None, run=None, assay_type=None):
        """Generates an assay/sample result record.

        Arguments:
        - ``sample`` (default ``None``): Optional sample value; the default or a generated value is used when omitted.
        - ``run`` (default ``None``): Optional run value; the default or a generated value is used when omitted.
        - ``assay_type`` (default ``None``): Optional assay type override; a realistic value is chosen when omitted.

        Returns:
        Dictionary with keys: ``assay_result_id``, ``sample_id``, ``run_id``, ``assay_type``, ``mean_coverage_depth``, ``percent_bases_20x``, ``variants_detected``, ``qc_status``, ``result_file``, ``analyzed_at``, ``bioinformatician``.

        Example:
        | ${result}= | Generate Assay Result |
        """
        sample = sample or self.generate_biosample()
        run = run or self.generate_sequencing_run()
        assay_type = assay_type or run.get("assay_type", random.choice(self.ASSAY_TYPES))
        return {
            "assay_result_id": f"asy_{secrets.token_hex(5)}",
            "sample_id": sample.get("sample_id"),
            "run_id": run.get("run_id"),
            "assay_type": assay_type,
            "mean_coverage_depth": round(random.uniform(20, 300), 1),
            "percent_bases_20x": round(random.uniform(75, 99.9), 1),
            "variants_detected": random.randint(0, 50000),
            "qc_status": random.choice(["pass", "pass", "pass", "warning", "fail"]),
            "result_file": f"s3://genomics-results/{secrets.token_hex(4)}.vcf",
            "analyzed_at": self._iso(self._now()),
            "bioinformatician": f"bio_{secrets.token_hex(3)}",
        }

    @keyword("Generate Interpretation Report")
    def generate_interpretation_report(self, sample=None, variant=None, status=None):
        """Generates a clinical genomics interpretation report.

        Arguments:
        - ``sample`` (default ``None``): Optional sample value; the default or a generated value is used when omitted.
        - ``variant`` (default ``None``): Optional variant value; the default or a generated value is used when omitted.
        - ``status`` (default ``None``): Optional status override; a realistic status is chosen when omitted.

        Returns:
        Dictionary with keys: ``report_id``, ``sample_id``, ``patient_id``, ``variant_id``, ``gene``, ``classification``, ``clinical_significance``, ``condition``, ``recommendation``, ``status``, ``signed_by``, ``reported_at``, ``version``.

        Example:
        | ${result}= | Generate Interpretation Report |
        """
        sample = sample or self.generate_biosample()
        variant = variant or self.generate_genetic_variant()
        return {
            "report_id": f"rpt_{secrets.token_hex(5)}",
            "sample_id": sample.get("sample_id"),
            "patient_id": sample.get("patient_id"),
            "variant_id": variant.get("variant_id"),
            "gene": variant.get("gene"),
            "classification": variant.get("classification"),
            "clinical_significance": random.choice(["Actionable", "Actionable", "Uncertain", "Informational"]),
            "condition": variant.get("associated_condition"),
            "recommendation": random.choice([
                "Genetic counseling recommended",
                "Consider targeted therapy",
                "Cascade testing for family members",
                "Periodic screening advised",
                "No clinical action required",
            ]),
            "status": status or random.choice(self.REPORT_STATUSES),
            "signed_by": f"dr_{secrets.token_hex(3)}",
            "reported_at": self._iso(self._now() - timedelta(days=random.randint(0, 14))),
            "version": f"{random.randint(1, 3)}.{random.randint(0, 5)}",
        }
