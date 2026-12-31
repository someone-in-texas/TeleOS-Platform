"""Shared input vectors also run through the Swift and JavaScript readers."""
import json
from pathlib import Path
import unittest
from contract.source_moves import validate, LIMIT

FIXTURE = json.loads((Path(__file__).resolve().parents[1] / "contract/fixtures/source-moves.json").read_bytes())
SAMPLE = FIXTURE["independent"]
XML = SAMPLE["xml"]
APPEND = SAMPLE["second"]
LISTING = SAMPLE["listing"]


class Moves(unittest.TestCase):
    def decode(self, xml=XML, rows=(LISTING,)):
        return validate(xml.encode(), SAMPLE["shop"], rows)

    def test_recorded_legacy_review_and_merged_placements(self):
        g = FIXTURE["gallery"]
        old, new = g["previous"], g["conflict"]
        self.assertEqual((old["version"], new["version"]), ("1.2.0", "1.2.7"))
        for entry in (old, new):
            self.assertEqual(entry["review"]["commit"], entry["listing"]["commit"])
            self.assertEqual(entry["placements"], 2)
        paths = validate(g["companion"].encode(), g["id"], [new["listing"]])
        self.assertEqual(len(paths), 1)
        self.assertEqual(paths[old["listing"]["id"]], [
            (entry["listing"]["url"].lower(), entry["listing"]["owner"], entry["listing"]["repository"],
             entry["listing"].get("subdirectory")) for entry in (old, new)
        ])
        with self.assertRaises(ValueError):
            validate(g["companion"].encode(), g["id"], [old["listing"]])

    def test_skipped_editions_never_create_two_routes(self):
        key = LISTING["id"]
        current = self.decode()[key]
        later = dict(LISTING, url="https://github.com/second/studio", owner="12", repository="33",
                     subdirectory="Star Game")
        joined = XML.replace("</sourceMoves>", APPEND + "</sourceMoves>")
        self.assertEqual(self.decode(joined, [later])[key][:2], current)
        self.assertEqual(self.decode(joined, [])[key][-1][-1], "Star Game")
        newer = validate(joined.encode(), SAMPLE["shop"], [], self.decode())
        for earlier in (XML, XML.replace("Games/Stars", "Other")):
            with self.assertRaises(ValueError):
                validate(earlier.encode(), SAMPLE["shop"], [], newer)
        with self.assertRaises(ValueError):
            self.decode(joined)

    def test_publisher_text_is_data_and_xml_spacing_is_exact(self):
        message = XML.replace("Stars moved", "The label xmlns=Stars moved")
        self.assertEqual(self.decode("\ufeff" + message.replace("<move ", "\n\t<move ")), self.decode())
        for scalar in "\u00a0\u0085\u200b\ufeff":
            with self.subTest(scalar=scalar), self.assertRaises(ValueError):
                self.decode(XML.replace("<from ", scalar + "<from "))

    def test_reject_unsafe_xml_and_inconsistent_endpoints(self):
        for name, before, after in SAMPLE["invalid"]:
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.decode(XML.replace(before, after, 1))
        for invalid in ("", XML + " " * LIMIT, XML.replace("</sourceMoves>", APPEND * 2 + "</sourceMoves>"),
                        XML.replace("</sourceMoves>", APPEND.replace("studio/stars", "studio/other") +
                                    "</sourceMoves>"),
                        XML.replace("</sourceMoves>", APPEND.replace('second/studio" owner="12" repository="33"',
                                    'studio/old" owner="11" repository="31"').replace("Star Game", "Games/Stars")
                                    + "</sourceMoves>")):
            with self.assertRaises(ValueError):
                self.decode(invalid, [])
        for modified in (dict(owner="22"), dict(kind="controller"), dict(commit="0" * 40), dict(id="test.other"),
                         dict(subdirectory="other"), dict(url="https://github.com/studio/other")):
            with self.assertRaises(ValueError):
                self.decode(rows=[dict(LISTING, **modified)])

    def test_limits(self):
        def hop(i, game=0):
            def attr(n):
                return f'url="https://github.com/test/run{n}" owner="1" repository="{n + 1}"'
            return (f'<move id="test.game{game}" kind="cartridge">'
                    f'<from {attr(i)}/><to {attr(i + 1)}/></move>')

        def chain(steps):
            return '<sourceMoves format="1" shop="studio.shop">' + ''.join(steps) + '</sourceMoves>'

        self.assertEqual(len(self.decode(chain(hop(i) for i in range(8)), [])["test.game0"]), 9)
        for invalid in (chain(hop(i) for i in range(9)), chain(hop(i * 2, i) for i in range(129))):
            with self.assertRaises(ValueError):
                self.decode(invalid, [])
