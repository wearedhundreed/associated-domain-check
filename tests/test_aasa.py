import json
import unittest
from aasa_check import ENTITLEMENT, check, no_duplicates

HOST = "example.com"
APP = "EXAMPLETEAM.com.example.demo"

def verify(aasa, *domains):
    return check(aasa, {ENTITLEMENT: list(domains)}, HOST, APP)

class AssociationTests(unittest.TestCase):
    def test_modern_app_links(self):
        self.assertEqual(verify({"applinks": {"details": [{"appIDs": [APP]}]}}, f"applinks:{HOST}"), [])
    def test_legacy_app_links(self):
        self.assertEqual(verify({"applinks": {"details": [{"appID": APP}]}}, f"applinks:{HOST}"), [])
    def test_exact_host_required(self):
        self.assertTrue(verify({}, "applinks:www.example.com"))
    def test_wrong_app_identifier(self):
        self.assertTrue(verify({"webcredentials": {"apps": ["other"]}}, f"webcredentials:{HOST}"))
    def test_wrong_shape(self):
        self.assertTrue(verify({"applinks": {"details": ["bad"]}}, f"applinks:{HOST}"))
    def test_app_clip(self):
        self.assertFalse(verify({"appclips": {"apps": [APP]}}, f"appclips:{HOST}"))
    def test_duplicate_json_keys(self):
        with self.assertRaises(ValueError):
            json.loads('{"apps":[],"apps":[]}', object_pairs_hook=no_duplicates)
