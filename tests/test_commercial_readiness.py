import importlib.util
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("commercial", ROOT / "scripts/check-commercial-readiness.py")
commercial = importlib.util.module_from_spec(spec)
spec.loader.exec_module(commercial)

class CommercialTests(unittest.TestCase):
    def test_current_inventory(self):
        data = json.loads((ROOT / "config/commercial-components.json").read_text())
        commercial.blockers(data)

    def test_missing_inventory(self):
        with self.assertRaises(ValueError):
            commercial.blockers({"components": []})

    def test_evidence_required(self):
        entries = [{"service": name, "status": "approved"} for name in commercial.REQUIRED]
        self.assertEqual(set(commercial.blockers({"components": entries})), commercial.REQUIRED)
        for entry in entries:
            entry.update(license_evidence="review", branding_evidence="test", reviewed_version="1")
        self.assertEqual(commercial.blockers({"components": entries}), [])
