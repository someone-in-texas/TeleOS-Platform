"""Synthetic release-input examples for the content guard."""
import unittest

from contract.safety import Invalid, check_content


class ContentTests(unittest.TestCase):
    def blocked(self, value):
        with self.assertRaisesRegex(Invalid, "possible credential"):
            check_content(value)

    def test_case_sensitive_markers_and_limits(self):
        markers = [b"-----BEGIN RSA " + b"PRIVATE KEY-----", b"github_pat_" + b"_" * 30, b"AKIA" + b"0" * 16]
        markers.extend(b"gh" + bytes([kind]) + b"_" + b"0" * 30 for kind in b"pousr")
        for marker in markers:
            self.blocked(b"\xff" + marker + b"\0")
            check_content(marker[:-1])
            check_content(marker.swapcase())

    def test_local_paths_inside_binary_data(self):
        for path in (b"/Users/" + b"sample/", b"/home/" + b"sample/",
                     b"x:" + b"\\Users\\sample\\", b"Q:" + b"\\Users\\sample\\"):
            self.blocked(b"\x80" + path + b"\xff")
            check_content(path[:-1])
            check_content(path.swapcase())
        check_content(b"1:\\Users\\sample\\")

    def test_case_insensitive_assignment_forms(self):
        fields = [b"PaSsWoRd"]
        for first, last in ((b"api", b"KEY"), (b"ACCESS", b"token"), (b"CliEnt", b"Secret")):
            fields.extend(first + separator + last for separator in (b"", b"_", b"-"))
        for field in fields:
            self.blocked(field + b"'\r\n:\t'" + b"x" * 6)
            self.blocked(field + b' = "' + b"\xff" * 6)
            check_content(field + b"='" + b"x" * 5 + b"'\n")
            check_content(field + b'="' + b"xx\nxxxx")

    def test_url_bounds(self):
        for start in (b"HTtP://", b"hTtPS://"):
            for n in (1, 200):
                self.blocked(start + b"x" * n + b":" + b"y" * n + b"@")
            for n in (0, 201):
                check_content(start + b"x" * n + b":y@")
                check_content(start + b"x:" + b"y" * n + b"@")
            check_content(start + b"x/y:z@")

    def test_split_prefixes_long_values_and_earlier_decoys(self):
        boundary = 1024**2
        filler = b"\0" * boundary
        for cut in range(1, 9):
            self.blocked(filler[:-cut] + b"pASSword:\t'" + b"x" * 6)
        self.blocked(filler[:-1] + b"HttPS://a:b@")
        self.blocked(b"Api_Key" + b" " * (boundary + 1) + b"= '" + b"z" * 6)
        self.blocked(b"client label" + filler + b'CLIENT-secret="' + b"a" * 6)
        self.blocked(b"access list" + filler + b'accessTOKEN="' + b"a" * 6)
        check_content(b"password hint" + filler + b"API reference")
