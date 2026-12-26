"""Independent calculation for the frozen published interoperability vectors."""
from decimal import Decimal
import hashlib
import json
import unittest

from tools.core import ROOT

VECTORS = ROOT / "contract/saves/v1/fixtures"


def encoded(value):
    # These three vectors have no subnormal values or large exponents.
    if isinstance(value, Decimal):
        return format(value, 'f')
    if type(value) is list:
        return "[" + ",".join(map(encoded, value)) + "]"
    if type(value) is dict:
        return "{" + ",".join(encoded(k) + ":" + encoded(value[k])
                              for k in sorted(value, key=lambda s: s.encode("utf-16-be"))) + "}"
    return json.dumps(value, ensure_ascii=False, allow_nan=False)


def digest(value):
    return hashlib.sha256(encoded(value).encode()).hexdigest()


class SaveVectorTests(unittest.TestCase):
    def test_comet_revision_chain_and_all_bytes(self):
        prior, lineage = None, []
        for i, expected in enumerate(json.loads((VECTORS / "cases.json").read_bytes())["examples"], 1):
            raw = (VECTORS / f"ivy-{i:02}.json").read_bytes()
            package = json.loads(raw, parse_float=Decimal)
            self.assertEqual(encoded(package).encode(), raw)
            self.assertEqual(len(raw), expected["bytes"])
            self.assertEqual(package.pop("sha256"), expected["checksum"])
            self.assertEqual(digest(package), expected["checksum"])
            entry, = package["entries"]
            identity = package["cartridgeId"]
            self.assertEqual(entry["lineage"], lineage)
            state = digest([identity, entry["schema"], entry["payload"]])
            self.assertEqual(state, expected["state"])
            prior = digest(["teleos.revision", 2, identity, package["model"], entry["saveId"], prior, state])
            self.assertEqual(entry["revisionId"], prior)
            self.assertEqual(prior, expected["revision"])
            lineage.append(state)
