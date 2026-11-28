import copy
import json
import unittest
from pathlib import Path
from jsonschema.exceptions import ValidationError
from tools.validate_catalog import validate, render

ROOT = Path(__file__).resolve().parents[1]

class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog = json.loads((ROOT / "ops-catalog.json").read_text())

    def test_canonical_and_generated_doc(self):
        validate(self.catalog)
        self.assertEqual(render(self.catalog), (ROOT / "PRODUCT-CATALOG.md").read_text())

    def reject(self, mutate):
        value = copy.deepcopy(self.catalog)
        mutate(value)
        with self.assertRaises((ValueError, ValidationError)):
            validate(value)

    def test_duplicate_identity(self):
        self.reject(lambda c: c["products"].__setitem__(1, c["products"][0]))

    def test_missing_product(self):
        self.reject(lambda c: c["products"].pop())

    def test_wrong_category(self):
        self.reject(lambda c: c["products"][0].update(category="Security and Trust"))

    def test_unknown_dependency(self):
        self.reject(lambda c: c["products"][0]["dependencies"]["mandatory"].append("unknownops"))

    def test_cycle(self):
        def mutate(c):
            a, b = c["products"][:2]
            a["dependencies"]["mandatory"] = [b["id"]]
            b["dependencies"]["mandatory"] = [a["id"]]
        self.reject(mutate)

    def test_unearned_maturity(self):
        self.reject(lambda c: c["products"][7].update(maturity="Production ready"))

    def test_missing_evidence(self):
        self.reject(lambda c: c["products"][0]["verificationEvidence"].pop("coreRun"))

    def test_duplicate_tagline(self):
        self.reject(lambda c: c["products"][1].update(tagline=c["products"][0]["tagline"]))

    def test_release_not_authorized(self):
        self.reject(lambda c: c["products"][0].update(maturity="Developer Preview"))
