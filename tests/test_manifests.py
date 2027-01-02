import unittest

from contract import manifests as m
from contract.safety import Invalid
from tools.core import ROOT

FIXTURES = ROOT / "contract/fixtures"


def files(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


class ManifestTests(unittest.TestCase):
    def test_optional_bounded_save_contract_for_local_and_shop_games(self):
        data = files(FIXTURES / "Bench")
        manifest = data["cartridge.xml"]
        declaration = (b'<portableSaves api="1" model="independent" slots="6" schema="1" '
                       b'validator="validators/pilot-v1.json"/>')
        label = "site/validators/pilot-v1.json"
        asset = (ROOT / "contract/saves/v1/fixtures/pilot-v1.json").read_bytes()
        for shop in (False, True):
            def admit(xml, raw=asset, sources=None):
                game = manifest.replace(b"</cartridge>", xml + b"</cartridge>")
                inputs = {**data, label: raw}
                if sources is not None:
                    inputs["site/teleos-save-migration.json"] = sources
                return m.cartridge(m.parse(game, "cartridge"), inputs, shop)
            self.assertEqual(admit(declaration)[0], "example.bench")
            self.assertEqual(admit(declaration.replace(b'independent', b'shared').replace(b'"6"', b'"1"'))[0],
                             "example.bench")
            migration = (b'{"version":1,"slots":[{"slot":6,"keys":["progress","fallback"],'
                         b'"maxBytes":4096,"versions":{"format":2},"receipt":"old.6"}]}')
            self.assertEqual(admit(declaration, sources=migration)[0], "example.bench")
            for bad in [b'', b' ' * 32769, b'\xff', migration * 2, migration.replace(b'fallback', b'progress'),
                        migration.replace(b'old.6', b'progress'), migration.replace(b'4096', b'8388609'),
                        migration.replace(b'"format":2', b'"format":false'), migration.replace(b':6', b':7'),
                        migration.replace(b'progress', b'https://other'), migration.replace(b':1,', b':2,'),
                        migration.replace(b':1,', b':1,"version":1,'),
                        migration.replace(b'"slot"', b'"origin":"other","slot"')]:
                with self.assertRaises(Invalid):
                    admit(declaration, sources=bad)
            with self.assertRaises(Invalid):
                admit(b"", sources=migration)
            for xml in [declaration * 2, declaration.replace(b"independent", b"shared"),
                        declaration.replace(b'"6"', b'"33"'), declaration.replace(b'api="1"', b'api="2"'),
                        declaration.replace(b'validators/', b'../'), declaration.replace(b'/pilot', b'/missing')]:
                with self.assertRaises(Invalid):
                    admit(xml)
            for raw in [b'', b' ' * 131073, b'{}', b'{"type":"object","additionalProperties":true}',
                        b'{"type":"object","properties":{},"additionalProperties":false,"$ref":"x"}',
                        b'{"type":"object","properties":{},"additionalProperties":false,"ty\\u0070e":"object"}']:
                with self.assertRaises(Invalid):
                    admit(declaration, raw)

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
            (b'product="Example', b'product="Ex&#x200f;ample'),
            (b'vendor="Example', b'vendor="Ex&#x09;ample'),
        ])
        self.reject_changes("controller", "Keys", [
            (b'east="south"', b'east="east"'), (b'south="east"', b'south="capture"'),
            (b"-leftY", b"leftX"), (b"<match ", b"<unknown "),
        ])

    def test_controller_numbers_match_the_signed_hex_reader(self):
        pad = files(FIXTURES / "Pad")["Controller.xml"]
        xml = pad.replace(b"0xf00d", b"0X+F00D").replace(b"0x1234", b"0x-0").replace(
            b'format="u8"', b'format="s8" min="0x-80" center="-0" max="0x+7f"')
        self.assertEqual(m.validate("controller", {"Controller.xml": xml}), ("example.test-pad", "1.0"))
        for value in (b"0x-81", b"0x+80", b"0x-0", b"0x-", b"-0x80", b"0x--4", b"0x5x", b"+1.0"):
            with self.subTest(value=value), self.assertRaises(Invalid):
                m.validate("controller", {"Controller.xml": xml.replace(b"0x-80", value)})
        self.reject_changes("cartridge", "Bench", [
            (b'max="4"', b'max="0x+4"'), (b'network=', b'viewportWidth="0x400" network='),
        ])

    def test_controller_match_conflicts_use_canonical_spelling_without_case_folding(self):
        keys = files(FIXTURES / "Keys")["Controller.xml"].replace(b"Example Keys", b"Caf&#xe9;")
        seen = set()
        duplicate = keys.replace(b"<buttons", b'<match vendor="Cafe&#x301;"/><buttons')
        with self.assertRaisesRegex(Invalid, "ambiguous match"):
            m.validate("controller", {"Controller.xml": duplicate}, seen)
        self.assertFalse(seen)
        m.validate("controller", {"Controller.xml": keys}, seen)
        other = keys.replace(b"example.keys", b"example.other").replace(b"Caf&#xe9;", b"Cafe&#x301;")
        with self.assertRaisesRegex(Invalid, "ambiguous match"):
            m.validate("controller", {"Controller.xml": other}, seen)
        m.validate("controller", {"Controller.xml": other.replace(b"match vendor", b"match category")}, seen)
        m.validate("controller", {"Controller.xml": other.replace(b"Cafe", b"cafe")}, seen)

    def test_controller_comparison_keeps_decomposed_labels_within_the_host_byte_limit(self):
        source = (FIXTURES / "Pad/Controller.xml").read_text(encoding="utf-8")
        accent = "e\u0301"
        name = accent * 64
        product = accent * 120
        xml = source.replace('name="Test Pad"', f'name="{name}"').replace("Example Test Pad", product)
        package = {"Controller.xml": xml.encode()}
        self.assertEqual(m.validate("controller", package), ("example.test-pad", "1.0"))
        self.assertEqual(package["Controller.xml"], xml.encode())
        # The HID gamepad ID also includes ten ASCII prefix characters.
        double = "u\u0308\u0301"
        fits = xml.replace(name, double * 43 + "x" * 21, 1)
        m.validate("controller", {"Controller.xml": fits.encode()})
        long_id = xml.replace(name, double * 44 + "x" * 20, 1)
        with self.assertRaisesRegex(Invalid, "frame limit"):
            m.validate("controller", {"Controller.xml": long_id.encode()})
        # A decomposed Hangul syllable occupies nine bytes before NFC.
        syllable = "\u1100\u1161\u11a8"
        for invalid in (xml.replace(name, name + "x", 1), xml.replace(product, product + "x"),
                        xml.replace(product, syllable * 54), xml.replace(name, syllable * 27, 1)):
            with self.assertRaises(Invalid):
                m.validate("controller", {"Controller.xml": invalid.encode()})

    def test_hid_identity_ignores_usage_and_compares_canonical_product_names(self):
        seen = set()
        xml = files(FIXTURES / "Pad")["Controller.xml"].replace(b'product="Example Test Pad"', b'product="D&#xfa;o"')
        with self.assertRaises(Invalid):
            m.validate("controller", {"Controller.xml": xml.replace(b'bytes="4"', b'bytes="2"')}, seen)
        self.assertFalse(seen)
        m.validate("controller", {"Controller.xml": xml}, seen)
        second = xml.replace(b"example.test-pad", b"example.other").replace(b"Example Test Pad", b"Other")
        second = second.replace(b"D&#xfa;o", b"Du&#x301;o").replace(b"gamepad", b"joystick")
        with self.assertRaisesRegex(Invalid, "duplicate device"):
            m.validate("controller", {"Controller.xml": second}, seen)
        m.validate("controller", {"Controller.xml": second.replace(b"USB", b"Bluetooth")}, seen)

    def test_gallery_versions_are_individually_pinned(self):
        import json
        profile = json.loads((ROOT / "contract/profiles/official.json").read_text())
        shop = next(row for row in profile["resources"] if row["kind"] == "shop")
        self.assertEqual(m.GALLERY[shop["version"]], shop["files"]["TeleOS-Shop.xml"])
        self.assertEqual(set(m.GALLERY), {"1.2.0", "1.2.1", "1.2.2", "1.2.3", "1.2.8", "1.2.12"})
        self.assertEqual(len(set(m.GALLERY.values())), len(m.GALLERY))
        self.assertEqual(set(m.GALLERY_MOVES), {"1.2.8", "1.2.12"})
        self.assertEqual(m.GALLERY_MOVES["1.2.12"], m.GALLERY_MOVES["1.2.8"])
        base = files(FIXTURES)[m.MANIFEST["shop"]].replace(b"example.signal-shop", b"org.teleos.game-gallery")
        for version in (*m.GALLERY, "1.2.4"):
            fake = base.replace(b"<version>1.0.0", b"<version>" + version.encode())
            with self.assertRaisesRegex(Invalid, "unreviewed Gallery"):
                m.validate("shop", {m.MANIFEST["shop"]: fake})

    def test_invalid_shops(self):
        self.reject_changes("shop", ".", [
            (b'version="1.0"', b'version="1.1"'),
            (b'encoding="UTF-8"', b'encoding="latin1"'),
            (b'<?xml ', b'<?xml ' + b' ' * 257),
            (b'<shop ', b'<shop xmlns = "" '),
            (b'Pad</folder>', b' Pad </folder>'),
            (b'Signal Shop', b'Signal&#x200f; Shop'),
            (b'Signal Shop', b'Signal&#x2028; Shop'),
            (b'format="1"', b'format="2"'), (b"example.signal-shop", b"org.teleos.game-gallery"),
            (b"Play together", b"FEATURED"), (b"<folder>Pad", b"<folder>Bench"),
            (b"example.test-pad", b"example.bench"), (b"example.test-pad", b"missing.package"),
            (b"<folder>Pad", b"<folder>../Pad"), (b"1.0.0", b"latest"),
        ])

    def test_repository_source_names(self):
        for pair in (b"a-/b", b"a--b/c", b"a/b.", b"a/b.git.GIT/", b"a/.b", b"a//b",
                     b"a" * 40 + b"/b", b"a/" + b"b" * 101, b"a/b?tag=1"):
            self.reject_changes("cartridge", "Bench", [
                (b"<title>", b"<repository>https://github.com/" + pair + b"</repository><title>")])
        data = files(FIXTURES / "Bench")
        data["cartridge.xml"] = data["cartridge.xml"].replace(
            b"<title>", b"<repository>https://github.com/owner-name/a_b.git/</repository><title>")
        self.assertEqual(m.validate("cartridge", data)[0], "example.bench")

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
