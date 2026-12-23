import unittest

from contract import manifests as m
from contract.safety import Invalid
from tools.core import ROOT

FIXTURES = ROOT / "contract/fixtures"


def files(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


class ManifestTests(unittest.TestCase):
    def test_valid_packages_and_repeated_shelf(self):
        for kind, folder, expected in (
            ("cartridge", "Bench", ("example.bench", "1.0.0")),
            ("controller", "Keys", ("example.keys", "1.1")),
            ("controller", "Pad", ("example.test-pad", "1.0")),
            ("shop", ".", ("example.signal-shop", "1.0.0")),
        ):
            self.assertEqual(m.validate(kind, files(FIXTURES / folder)), expected)

    def test_negative_files_and_unsafe_xml(self):
        for kind, name in m.MANIFEST.items():
            bad = (ROOT / "tests/fixtures/invalid" / name).read_bytes()
            for data in (bad, b"", b"\x00", b"<!DOCTYPE a>" + bad, b"\xff", b"<wrong/>",
                         b"x" * (m.LIMITS[kind] + 1)):
                with self.subTest(kind=kind, prefix=data[:20]), self.assertRaises(Invalid):
                    m.validate(kind, {name: data})

    def reject_changes(self, kind, folder, edits):
        data = files(FIXTURES / folder)
        name = m.MANIFEST[kind]
        for old, new in edits:
            with self.subTest(old=old, new=new):
                self.assertIn(old, data[name])
                with self.assertRaises(Invalid):
                    m.validate(kind, {**data, name: data[name].replace(old, new)})

    def test_invalid_games(self):
        self.reject_changes("cartridge", "Bench", [
            (b"example.bench", b"Bad.ID"), (b"example.bench", b"a-.b"),
            (b"Signal Bench", b""), (b"<title>", b"<title>More</title><title>"),
            (b"managed", b"arbitrary"), (b"offline", b"http"),
            (b'max="4"', b'max="5"'), (b'min="1"', b'min="0"'),
            (b"<runtime ", b'<runtime viewportWidth="639" '),
            (b"site", b".."), (b"index.html", b"missing.html"),
            (b"log.html", b"index.html"), (b"web", b"native"),
            (b"<players ", b"<minimumTeleOSVersion>01</minimumTeleOSVersion><players "),
            (b"<players ", b"<updated>2026-02-30</updated><players "),
            (b"<players ", b"<updatePolicy>daily</updatePolicy><players "),
            (b"<players ", b"<repository>file:///bad</repository><players "),
            (b"<players ", b"<icon src=\"missing.png\"/><players "),
        ])

    def test_invalid_controllers(self):
        self.reject_changes("controller", "Pad", [
            (b"example.test-pad", b"teleos.switch-pro"), (b'"hid"', b'"switch-pro"'),
            (b'"standard"', b'"xbox"'), (b'"USB"', b'"other"'), (b'bytes="4"', b'bytes="0"'),
            (b'byte="1"', b'byte="0"'), (b'bit="1"', b'bit="0"'),
            (b'"south"', b'"capture"'), (b'byte="2"', b'byte="1"'),
            (b'"u8"', b'"s16le"'), (b'"leftX"', b'"other"'),
            (b'bit="2"', b'bit="8"'), (b"<hat ", b'<hat first="2" '),
            (b"0xf00d", b"0x0000"), (b'format="u8"', b'format="u8" center="255"'),
            (b'<match vendor=', b'<match category="overlap" vendor='),
        ])
        self.reject_changes("controller", "Keys", [
            (b'east="south"', b'east="east"'), (b'south="east"', b'south="capture"'),
            (b"-leftY", b"leftX"), (b"<match ", b"<unknown "),
        ])

    def test_invalid_shops(self):
        self.reject_changes("shop", ".", [
            (b'format="1"', b'format="2"'), (b"example.signal-shop", b"org.teleos.game-gallery"),
            (b"Play together", b"FEATURED"), (b"<folder>Pad", b"<folder>Bench"),
            (b"example.test-pad", b"example.bench"), (b"example.test-pad", b"missing.package"),
            (b"<folder>Pad", b"<folder>../Pad"), (b"1.0.0", b"latest"),
        ])

    def test_exact_folder_identity_plain_paths_and_shop_icon_budget(self):
        data = files(FIXTURES)
        shop = m.MANIFEST["shop"]
        for bad in (b"~Pad", b"P%61d", b"Pad#"):
            modified = {**data, shop: data[shop].replace(b">Pad<", b">" + bad + b"<"),
                        bad.decode() + "/Controller.xml": data["Pad/Controller.xml"]}
            with self.subTest(bad=bad), self.assertRaises(Invalid):
                m.validate("shop", modified)
        both = {**data, "Bench/Controller.xml": data["Pad/Controller.xml"]}
        with self.assertRaises(Invalid):
            m.validate("shop", both)
        both[shop] = both[shop].replace(b">Pad<", b">Bench<")
        with self.assertRaises(Invalid):
            m.validate("shop", both)
        data["Bench/cartridge.xml"] = data["Bench/cartridge.xml"].replace(
            b"<players", b'<icon src="art.png"/><players')
        data["Bench/art.png"] = b"\x89PNG\r\n\x1a\n" + bytes(4 * 1024**2)
        with self.assertRaises(Invalid):
            m.validate("shop", data)
