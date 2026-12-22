from contextlib import chdir, contextmanager
from decimal import Decimal
from hashlib import sha256
import csv
import json
import os
from pathlib import Path, PurePath, PurePosixPath, PureWindowsPath
from runpy import run_path
import shutil
import stat
from struct import error as StructError
import subprocess
import sys
from tempfile import TemporaryDirectory
import unicodedata as ud
import unittest
from unittest.mock import patch


CODE = Path(__file__).resolve().parents[1]
PYTHON = sys.version_info[:2]


def listing(number, title):
    (path,) = (CODE / str(number)).glob(f"*-{title}.py")
    return path


def load(number, title):
    return run_path(str(listing(number, title)))


LABEL = load(1, "etykiety_unicode")
UTF8 = load(2, "kontrakt_tekstu")
ENCODINGS = load(3, "kodowania_porownawcze")
STATION = load(4, "raport_stanowiska")
BINARY = load(5, "rekord_binarny")
PATHS = load(6, "baza_pomiarow")
FILES = load(7, "kopia_i_tekst")
REPORT = load(8, "raport_json")
PORTABLE = load(9, "przenosne_zasoby")
CATALOG = load(10, "katalog_pomiarow")
SAMPLE = b"\x00\xff\x80\x2a"


class UnicodeTests(unittest.TestCase):
    def test_e01_label_with_names_and_two_kinds_of_input(self):
        points = LABEL["describe"]("Stężenie: 18")
        point = points[3]
        self.assertEqual((point.number, point.name, point.category), (380, "LATIN SMALL LETTER Z WITH DOT ABOVE", "Ll"))
        self.assertTrue("18".isascii())
        self.assertFalse("Stężenie: 18".isascii())
        control, combining = LABEL["describe"]("\x00\u0328")
        self.assertEqual((control.name, control.category), ("<bez nazwy>", "Cc"))
        self.assertEqual((combining.category, combining.combining), ("Mn", 202))

    def test_e02_canonical_equality_preserves_original(self):
        original = "Łączność"
        decomposed = ud.normalize("NFD", original)
        self.assertEqual((len(original), len(decomposed)), (8, 11))
        self.assertNotEqual(original, decomposed)
        self.assertTrue(LABEL["canonical_equal"](original, decomposed))
        self.assertEqual(decomposed, "Ła\u0328cznos\u0301c\u0301")
        self.assertNotEqual(original.encode("utf-8"), decomposed.encode("utf-8"))

    def test_e02_distinct_labels_even_when_nfkc_would_match(self):
        equal = LABEL["canonical_equal"]
        self.assertFalse(equal("a", "ą"))
        self.assertFalse(equal("①", "1"))

    def test_e02_compatibility_and_caseless_match(self):
        self.assertEqual(ud.normalize("NFKC", "①"), "1")
        self.assertNotEqual(ud.normalize("NFC", "①"), "1")
        key = LABEL["caseless_key"]
        self.assertNotEqual("Straße".lower(), "STRASSE".lower())
        self.assertEqual(key("Straße"), key("STRASSE"))
        self.assertEqual(key("Ą"), key("a\u0328"))

    def test_e03_exact_bytes_and_round_trip(self):
        examples = {"OK": "4f4b", "ą": "c485", "INFO: próbka odłączona": "494e464f3a207072c3b3626b61206f64c582c485637a6f6e61"}
        for label, hex_bytes in examples.items():
            with self.subTest(label=label):
                payload = UTF8["pack_label"](label)
                self.assertEqual(payload.hex(), hex_bytes)
                self.assertEqual(UTF8["read_label"](payload), label)

    def test_e04_lossy_preview_and_exact_error_range(self):
        for byte in (b"\xff", b"\xfe"):
            with self.subTest(byte=byte):
                payload = b"A" + byte + b"B"
                problem = UTF8["inspect_label"](payload)
                self.assertEqual((problem.start, problem.end, problem.data), (1, 2, byte))
                with self.assertRaises(UnicodeDecodeError):
                    UTF8["read_label"](payload)
                self.assertEqual(UTF8["preview_label"](payload), "A�B")
        self.assertNotEqual(b"\xc4\x85".decode("latin-1"), "ą")
        self.assertEqual(UTF8["inspect_label"](b"A"), "A")

    def test_e04_multibyte_error_excludes_following_ascii(self):
        data = b"A\xe2\x82B"
        problem = UTF8["inspect_label"](data)
        self.assertEqual((problem.start, problem.end, problem.data), (1, 3, b"\xe2\x82"))
        with self.assertRaises(UnicodeDecodeError) as caught:
            data.decode("utf-8")
        self.assertEqual(problem.reason, caught.exception.reason)
        self.assertEqual(data.decode("utf-8", errors="replace"), "A�B")

    def test_e04_encoding_failure_and_surrogateescape_round_trip(self):
        with self.assertRaises(UnicodeEncodeError) as failure:
            UTF8["pack_label"]("A\ud800")
        self.assertEqual((failure.exception.start, failure.exception.end), (1, 2))
        source = b"A\xffB"
        escaped = source.decode("utf-8", errors="surrogateescape")
        self.assertEqual(escaped, "A\udcffB")
        self.assertEqual(escaped.encode("utf-8", errors="surrogateescape"), source)

        letter = b"A".decode("utf-8-sig", errors="surrogateescape")
        self.assertEqual(letter.encode("utf-8-sig", errors="surrogateescape"), b"\xef\xbb\xbfA")

    def test_u01_all_endian_sequences_and_round_trip(self):
        sample = "Aą€😀"
        expected = {
            "utf-8": "41c485e282acf09f9880",
            "utf-16-le": "41000501ac203dd800de",
            "utf-16-be": "0041010520acd83dde00",
            "utf-32-le": "4100000005010000ac20000000f60100",
            "utf-32-be": "0000004100000105000020ac0001f600",
        }
        actual = ENCODINGS["representations"](sample)
        self.assertEqual({name: data.hex() for name, data in actual.items()}, expected)
        for name, data in actual.items():
            self.assertEqual(data.decode(name), sample)

    def test_u01_bom_and_explicit_endianness(self):
        self.assertEqual("ą".encode("utf-8-sig"), b"\xef\xbb\xbf\xc4\x85")
        self.assertEqual(b"\xef\xbb\xbf\xc4\x85".decode("utf-8-sig"), "ą")
        self.assertEqual(b"\xef\xbb\xbf\xc4\x85".decode("utf-8"), "\ufeffą")
        for size in (16, 32):
            with self.subTest(size=size):
                name = f"utf-{size}"
                native = "ą".encode(name)
                explicit = "ą".encode(name + "-" + ("le" if sys.byteorder == "little" else "be"))
                self.assertEqual(native[size // 8:], explicit)
                self.assertEqual(native.decode(name), "ą")

    def test_u02_offsets_round_trip_and_mutated_order(self):
        for source, ends in (("Aą€😀", [0, 1, 3, 6, 10]), ("😀ąA€", [0, 4, 6, 7, 10])):
            with self.subTest(source=source):
                segments = list(ENCODINGS["utf8_segments"](source))
                self.assertEqual([(s.start, s.end) for s in segments], list(zip(ends[:-1], ends[1:])))
                payload = source.encode("utf-8")
                self.assertEqual(b"".join(s.data for s in segments), payload)
                self.assertEqual([payload[s.start:s.end].decode() for s in segments], list(source))

    def test_u02_character_and_bytes_of_each_segment(self):
        text = "Aą😀"
        for character, segment in zip(text, ENCODINGS["utf8_segments"](text), strict=True):
            self.assertEqual(segment.character, character)
            self.assertEqual(segment.data, character.encode("utf-8"))

    def test_u02_only_emit_nonempty_fragments(self):
        fragments = ENCODINGS["incremental_text"]([b"", b"\xc4", b"\x85", b""])
        self.assertEqual(list(fragments), ["ą"])

    def test_u02_decoder_defers_and_detects_truncation(self):
        sample = "Aą€😀"
        pieces = sample.encode("utf-8")
        output = ENCODINGS["incremental_text"](pieces[i:i + 1] for i in range(len(pieces)))
        self.assertEqual("".join(output), sample)
        for invalid in (b"\xc0\xaf", b"\xed\xa0\x80", b"\xf4\x90\x80\x80", b"\xe2\x82"):
            with self.subTest(invalid=invalid):
                with self.assertRaises(UnicodeDecodeError):
                    list(ENCODINGS["incremental_text"]([invalid]))
        with self.assertRaises(UnicodeEncodeError):
            list(ENCODINGS["utf8_segments"]("\ud800"))


class PresentationTests(unittest.TestCase):
    def test_e05_minimum_width_repr_and_live_state(self):
        station = STATION["Station"]("Oznaczenie bardzo długie", 45)
        before = vars(station).copy()
        self.assertTrue(STATION["report_row"](station, 0.734375).startswith(station.name))
        self.assertEqual(vars(station), before)
        station.name = "A\n12"
        station.readings = 46
        self.assertIn("46", STATION["report_row"](station, 0.734375))
        self.assertEqual(STATION["diagnostic_label"](station), "oznaczenie='A\\n12'")

    def test_e05_exact_columns_and_requested_precision(self):
        station = STATION["Station"]("A", 7)
        expected = "A" + " " * 14 + "7" + " " * 5 + "73.4%"
        self.assertEqual(STATION["report_row"](station, 0.734375, 1), expected)

    def test_e06_formats_and_boundary_values(self):
        fraction = STATION["format_fraction"]
        self.assertEqual([fraction(0.734375, p) for p in (0, 1, 2)], ["73%", "73.4%", "73.44%"])
        self.assertEqual((fraction(0, 0), fraction(1, 6)), ("0%", "100.000000%"))

    def test_e06_invalid_fraction_and_precision(self):
        fraction = STATION["format_fraction"]
        for value in (True, "0.5", None):
            with self.subTest(value=value), self.assertRaises(TypeError):
                fraction(value)
        for value in (-0.1, 2, float("nan"), float("inf")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                fraction(value)
        for places, error in ((-1, ValueError), (7, ValueError), (True, TypeError), (0.0, TypeError)):
            with self.subTest(places=places), self.assertRaises(error):
                fraction(0.5, places)

    def test_e07_sequence_and_struct(self):
        self.assertEqual(BINARY["octets"](SAMPLE), (0, 255, 128, 42))
        self.assertEqual(BINARY["octets"](b""), ())
        self.assertEqual(BINARY["unpack_sample"](memoryview(SAMPLE)), (0, 65408, 42))
        self.assertEqual(int.from_bytes(SAMPLE[1:3], "little"), 33023)
        self.assertEqual((65408).to_bytes(2, "big"), SAMPLE[1:3])
        with self.assertRaises(StructError):
            BINARY["unpack_sample"](b"")
        with self.assertRaises(UnicodeDecodeError):
            SAMPLE.decode("utf-8")

    def test_e08_independent_edits_and_bounds(self):
        edit = BINARY["replace_octet"]
        self.assertEqual(edit(SAMPLE, 3, 7), b"\x00\xff\x80\x07")
        self.assertEqual(edit(SAMPLE, 0, 1), b"\x01\xff\x80\x2a")
        self.assertEqual(SAMPLE.hex(), "00ff802a")
        for sample, index, value, error in (
            (bytearray(SAMPLE), 3, 7, TypeError), (SAMPLE, True, 7, TypeError),
            (SAMPLE, 3, False, TypeError), (SAMPLE, -1, 5, IndexError),
            (SAMPLE, 4, 0, IndexError), (b"", 0, 0, IndexError),
            (SAMPLE, 3, -1, ValueError), (SAMPLE, 3, 256, ValueError),
        ):
            with self.subTest(sample=sample, index=index, value=value), self.assertRaises(error):
                edit(sample, index, value)

    def test_e08_immutable_result_and_contiguous_record(self):
        result = BINARY["replace_octet"](SAMPLE, 3, 7)
        self.assertIs(type(result), bytes)
        with memoryview(b"01234567")[::2] as view:
            self.assertEqual(view.nbytes, 4)
            self.assertFalse(view.c_contiguous)
            with self.assertRaises(BufferError):
                BINARY["unpack_sample"](view)
            self.assertEqual(BINARY["unpack_sample"](bytes(view)), (48, 12852, 54))

    def test_shared_buffer_and_resizing(self):
        data = bytearray(SAMPLE)
        frozen = bytes(data)
        with memoryview(data)[1:3] as part:
            part[0] = 15
            self.assertEqual(data[1], 15)
            with self.assertRaises(BufferError):
                data.append(109)
        data.append(109)
        self.assertEqual(frozen, SAMPLE)


class TemporaryFixture:
    def setUp(self):
        self.base = Path(self.enterContext(TemporaryDirectory()))

    def read_with_other_cwd(self, source, function, base, expected, *args):
        for new_cwd in (self.base, self.base / "cwd"):
            new_cwd.mkdir(exist_ok=True)
            helper = (
                "from pathlib import Path\n"
                "from runpy import run_path\n"
                "import sys\n"
                "operation = run_path(sys.argv[1])[sys.argv[2]]\n"
                "print(repr(operation(Path(sys.argv[3]), *map(int, sys.argv[4:]))))"
            )
            result = subprocess.run(
                [sys.executable, "-B", "-c", helper, str(source), function, str(base), *map(str, args)],
                cwd=new_cwd, check=True, capture_output=True, text=True, timeout=10,
            )
            self.assertEqual(result.stdout.strip(), repr(expected))


class PathAndFileTests(TemporaryFixture, unittest.TestCase):
    def test_e09_exact_relative_parts_under_base(self):
        self.assertEqual(PATHS["sample_path"](self.base), self.base / "dane" / "proba.bin")

    def test_e09_path_construction_and_exclusive_write(self):
        target = PATHS["sample_path"](self.base)
        self.assertFalse(target.parent.exists())
        with self.assertRaises(ValueError):
            PATHS["sample_path"](Path("wzgledny"))
        PATHS["write_sample"](self.base, SAMPLE)
        with self.assertRaises(FileExistsError):
            PATHS["write_sample"](self.base, b"inne")
        self.assertEqual(target.read_bytes(), SAMPLE)
        self.assertEqual(os.fspath(target), str(target))

    def test_e10_cwd_and_independent_bases(self):
        main, other = (self.base / name for name in ("main", "other"))
        PATHS["write_sample"](main, SAMPLE)
        PATHS["write_sample"](other, b"inne")
        self.read_with_other_cwd(listing(6, "baza_pomiarow"), "read_sample", main, SAMPLE)
        self.assertEqual(PATHS["read_sample"](other), b"inne")

    def test_e10_missing_and_directory_in_place_of_regular_file(self):
        with self.assertRaises(FileNotFoundError):
            PATHS["read_sample"](self.base)
        PATHS["sample_path"](self.base).mkdir(parents=True)
        with self.assertRaises(IsADirectoryError):
            PATHS["read_sample"](self.base)

    def test_symlink_and_lexical_relative_are_distinct(self):
        actual = self.base / "pomiar.txt"
        actual.write_text("ą", encoding="utf-8")
        link = self.base / "link"
        link.symlink_to(actual.name)
        self.assertEqual(link.absolute(), link)
        self.assertEqual(link.resolve(strict=True), actual.resolve(strict=True))
        self.assertTrue(stat.S_ISLNK(link.lstat().st_mode))
        self.assertTrue(stat.S_ISREG(link.stat().st_mode))
        lexical = PurePosixPath("/baza/dane/../inne")
        self.assertTrue(lexical.is_relative_to(PurePosixPath("/baza") / "dane"))

    def test_e11_standard_and_preserved_newlines(self):
        original = "ą\r\nb\nc\rd".encode("utf-8")
        path = self.base / "dziennik"
        path.write_bytes(original)
        self.assertEqual(FILES["read_log"](path), "ą\nb\nc\nd")
        self.assertEqual(FILES["read_log"](path, preserve_endings=True).encode("utf-8"), original)

    def test_e11_wrong_code_read_and_csv_with_quoted_crlf(self):
        path = self.base / "test.csv"
        with self.assertRaises(FileNotFoundError):
            FILES["read_log"](path)
        path.write_bytes(b"\xff")
        with self.assertRaises(UnicodeDecodeError):
            FILES["read_log"](path)
        path.write_bytes(b'1,"a\r\nb"\r\n')
        with path.open(encoding="utf-8", newline="") as stream:
            self.assertEqual(list(csv.reader(stream)), [["1", "a\r\nb"]])

    def test_e12_empty_source_still_creates_empty_copy(self):
        source, target = self.base / "a", self.base / "b"
        source.touch()
        self.assertEqual(FILES["copy_bytes"](source, target), 0)
        self.assertEqual(target.read_bytes(), b"")

    def test_e12_copy_for_many_sizes_and_no_overwrite(self):
        source = self.base / "sample"
        source.write_bytes(SAMPLE)
        for size in (1, 2, 1024):
            target = self.base / f"copy-{size}"
            self.assertEqual(FILES["copy_bytes"](source, target, size), 4)
            self.assertEqual(target.read_bytes(), SAMPLE)
            with self.assertRaises(FileExistsError):
                FILES["copy_bytes"](source, target, size)

    def test_e12_validate_before_open_and_close_source_on_open_failure(self):
        source, target = self.base / "s", self.base / "t"
        source.write_bytes(SAMPLE)
        target.write_bytes(b"z")
        for size, error in ((0, ValueError), (-1, ValueError), (False, TypeError)):
            with self.subTest(size=size), self.assertRaises(error):
                FILES["copy_bytes"](source, target, size)
        opened = []
        real_open = Path.open

        def tracking(path, *args, **kwargs):
            stream = real_open(path, *args, **kwargs)
            opened.append(stream)
            return stream

        with patch.object(Path, "open", tracking), self.assertRaises(FileExistsError):
            FILES["copy_bytes"](source, target)
        self.assertEqual(len(opened), 1)
        self.assertTrue(opened[0].closed)
        self.assertEqual(target.read_bytes(), b"z")

    def test_e12_partial_write_and_two_closed_handles(self):
        source, target = self.base / "s", self.base / "t"
        source.write_bytes(SAMPLE)
        opened = []
        real_open = Path.open

        class FailingWriter:
            def __init__(self, stream):
                self.stream = stream
                self.writes = 0

            def write(self, data):
                self.writes += 1
                if self.writes == 2:
                    raise OSError("zapis przerwany")
                return self.stream.write(data)

        @contextmanager
        def failure_after_first(path, mode):
            with real_open(path, mode) as stream:
                opened.append(stream)
                yield FailingWriter(stream) if mode == "xb" else stream

        with patch.object(Path, "open", failure_after_first), self.assertRaisesRegex(OSError, "przerwany"):
            FILES["copy_bytes"](source, target, chunk_size=2)
        self.assertEqual(len(opened), 2)
        self.assertTrue(all(handle.closed for handle in opened))
        self.assertEqual(target.read_bytes(), SAMPLE[:2])


class ReportTests(TemporaryFixture, unittest.TestCase):
    def test_e13_round_trip_utf8_and_no_overwrite(self):
        path = self.base / "raport.json"
        report = REPORT["Report"]("Czujnik A", ("naprężenie", "napięcie"))
        REPORT["write_report"](path, report)
        self.assertEqual(REPORT["load_report"](path), report)
        self.assertIn("naprężenie".encode(), path.read_bytes())
        with self.assertRaises(FileExistsError):
            REPORT["write_report"](path, REPORT["Report"]("B", ()))
        self.assertEqual(REPORT["load_report"](path), report)

    def test_e13_invalid_input_does_not_create_target(self):
        path = self.base / "raport.json"
        for report in (REPORT["Report"]("", ()), REPORT["Report"]("A", (2,)), REPORT["Report"]("A", [])):
            with self.subTest(report=report), self.assertRaises(ValueError):
                REPORT["write_report"](path, report)
            self.assertFalse(path.exists())

    def test_e14_device_validation_and_encoding_are_separate(self):
        document = {"version": 1, "device": " \t", "count": 0, "warnings": []}
        with self.assertRaises(ValueError):
            REPORT["validate"](document)

        text = r'{"version":1,"device":"\ud800","count":0,"warnings":[]}'
        report = REPORT["validate"](REPORT["parse_document"](text))
        path = self.base / "unencodable.json"
        with self.assertRaises(UnicodeEncodeError):
            REPORT["write_report"](path, report)
        self.assertFalse(path.exists())

    def test_e14_exact_types_keys_root_and_count(self):
        base = {"version": 1, "device": "A", "count": 1, "warnings": ["ślad"]}
        for difference in (
            {"version": True}, {"count": True}, {"version": 2}, {"count": 0},
            {"warnings": [4]}, {"warnings": ("a",)}, {"device": None}, {"unexpected": True},
        ):
            with self.subTest(difference=difference), self.assertRaises(ValueError):
                REPORT["validate"](base | difference)
        for document in ([], 1, {key: value for key, value in base.items() if key != "device"}):
            with self.subTest(document=document), self.assertRaises(ValueError):
                REPORT["validate"](document)
        self.assertEqual(REPORT["validate"](base | {"count": 0, "warnings": []}).warnings, ())

    def test_e14_bad_encoding_bad_syntax_and_hooks(self):
        path = self.base / "raport.json"
        path.write_bytes(b"\xff")
        with self.assertRaises(UnicodeDecodeError):
            REPORT["load_report"](path)
        path.write_text("{", encoding="utf-8")
        with self.assertRaises(json.JSONDecodeError):
            REPORT["load_report"](path)
        for text in ('{"x":1,"x":2}', '{"outer":{"x":1,"x":2}}', "[NaN]", "[Infinity]", "[-Infinity]"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                REPORT["parse_document"](text)

    def test_decimal_and_non_string_keys(self):
        self.assertEqual(json.loads("0.1", parse_float=Decimal), Decimal("0.1"))
        serialized = json.dumps({1: "liczba", "1": "napis"})
        self.assertEqual(json.loads(serialized), {"1": "napis"})
        with self.assertRaises(ValueError):
            REPORT["parse_document"](serialized)


class PortabilityTests(TemporaryFixture, unittest.TestCase):
    def test_e15_lexical_flavours_and_case(self):
        posix, windows = PORTABLE["compare_path"](r"dane\odczyty.txt")
        self.assertEqual(posix.parts, (r"dane\odczyty.txt",))
        self.assertEqual(windows.parts, ("dane", "odczyty.txt"))
        for path, pair in (
            ("/dane/odczyty.txt", (True, False)), ("C:/dane/odczyty.txt", (False, True)),
            ("C:dane/odczyty.txt", (False, False)), ("//serwer/udział/odczyty.txt", (True, True)),
        ):
            with self.subTest(path=path):
                self.assertEqual(tuple(p.is_absolute() for p in PORTABLE["compare_path"](path)), pair)
        self.assertEqual(PureWindowsPath("ODCZYTY.TXT"), PureWindowsPath("odczyty.txt"))
        self.assertNotEqual(PurePosixPath("ODCZYTY.TXT"), PurePosixPath("odczyty.txt"))

    def test_e16_native_reading_in_another_cwd(self):
        root = self.base / "pracownia"
        data = root / "dane"
        data.mkdir(parents=True)
        (data / "odczyty.txt").write_text("sprężenie\n", encoding="utf-8")
        (data / "proba.bin").write_bytes(SAMPLE)
        self.read_with_other_cwd(
            listing(9, "przenosne_zasoby"), "read_resources", root, ("sprężenie\n", SAMPLE)
        )
        with self.assertRaises(ValueError):
            PORTABLE["read_resources"](Path("pracownia"))

    def test_e16_wrong_encoding_and_missing_sample(self):
        data = self.base / "dane"
        data.mkdir()
        log = data / "odczyty.txt"
        log.write_text("ą", encoding="utf-8")
        with self.assertRaises(FileNotFoundError):
            PORTABLE["read_resources"](self.base)
        log.write_bytes(b"\xfe")
        with self.assertRaises(UnicodeDecodeError):
            PORTABLE["read_resources"](self.base)


class CatalogTests(TemporaryFixture, unittest.TestCase):
    def setUp(self):
        super().setUp()
        self.root = self.base / "katalog"
        self.log = "INFO: początek\nWARN: temperatura\nWARN: napięcie\n"

    def update_resource(self, name, data, match_manifest):
        (self.root / name).write_bytes(data)
        if match_manifest:
            path = self.root / "manifest.json"
            manifest = json.loads(path.read_text(encoding="utf-8"))
            manifest["files"][name].update(size=len(data), sha256=sha256(data).hexdigest())
            path.write_text(json.dumps(manifest), encoding="utf-8")

    def test_e17_prefix_at_line_start_and_unicode_boundaries(self):
        count = CATALOG["warning_count"]
        self.assertEqual(count("INFO: WARN: A\nWARN: B"), 1)
        self.assertEqual(count("WARN A\nWARN B\n"), 0)
        CATALOG["build_catalog"](self.root, "INFO: A\u2028WARN: B\n")
        preview = CATALOG["verify_and_preview"](self.root, 2)
        self.assertEqual(preview.lines, ("INFO: A", "WARN: B"))
        self.assertEqual(preview.warning_count, 1)

    def test_e17_e18_reject_relative_bases(self):
        with chdir(self.base):
            CATALOG["build_catalog"](self.root, "ok")
            with self.assertRaises(ValueError):
                CATALOG["build_catalog"](Path("nowy"), "")
            with self.assertRaises(ValueError):
                CATALOG["verify_and_preview"](Path("katalog"), 0)

    def test_e17_resources_manifest_last_and_existing_catalog(self):
        order = []
        original = CATALOG["write_new"]

        def traced(path, data):
            order.append(path.relative_to(self.root).as_posix())
            original(path, data)

        with patch.dict(CATALOG["build_catalog"].__globals__, write_new=traced):
            CATALOG["build_catalog"](self.root, self.log)
        self.assertEqual(order, [*CATALOG["RESOURCES"], "manifest.json"])
        with self.assertRaises(FileExistsError):
            CATALOG["build_catalog"](self.root, self.log)
        self.assertEqual(CATALOG["verify_and_preview"](self.root, 0).warning_count, 2)

    def test_e17_partial_failure_and_initial_invalid_text(self):
        with self.assertRaises(UnicodeEncodeError):
            CATALOG["build_catalog"](self.root, "\ud800")
        self.assertFalse(self.root.exists())
        original = CATALOG["write_new"]

        def interrupted(path, data):
            if path.name == "proba.bin":
                raise OSError("przerwana budowa")
            original(path, data)

        with patch.dict(CATALOG["build_catalog"].__globals__, write_new=interrupted):
            with self.assertRaisesRegex(OSError, "przerwana"):
                CATALOG["build_catalog"](self.root, self.log)
        self.assertTrue((self.root / "dane/odczyty.txt").is_file())
        self.assertFalse((self.root / "manifest.json").exists())

    def test_e18_resource_kind_is_checked_even_for_zero_lines(self):
        CATALOG["build_catalog"](self.root, self.log)
        path = self.root / "manifest.json"
        manifest = json.loads(path.read_text(encoding="utf-8"))
        manifest["files"]["dane/proba.bin"]["kind"] = "utf-8"
        path.write_text(json.dumps(manifest), encoding="utf-8")
        with self.assertRaises(ValueError):
            CATALOG["verify_and_preview"](self.root, 0)

    def test_e18_boolean_cannot_stand_for_a_count_of_one(self):
        CATALOG["build_catalog"](self.root, "WARN: A")
        data = b'{"version": 1, "warning_count": true}\n'
        self.update_resource("dane/raport.json", data, match_manifest=True)
        with self.assertRaisesRegex(ValueError, "raport"):
            CATALOG["verify_and_preview"](self.root, 0)

    def test_e18_portable_relocation_and_preview_length(self):
        CATALOG["build_catalog"](self.root, self.log)
        moved = self.base / "przeniesiony"
        shutil.move(self.root, moved)
        preview = CATALOG["verify_and_preview"](moved, 2)
        self.assertEqual(preview.lines, ("INFO: początek", "WARN: temperatura"))
        self.assertEqual(preview.sample, SAMPLE)
        self.assertEqual(preview.warning_count, 2)
        self.read_with_other_cwd(
            listing(10, "katalog_pomiarow"), "verify_and_preview", moved, preview, 2
        )
        for value, error in ((-1, ValueError), (True, TypeError)):
            with self.subTest(value=value), self.assertRaises(error):
                CATALOG["verify_and_preview"](moved, value)

    def test_e18_same_length_content_and_semantic_mismatch(self):
        CATALOG["build_catalog"](self.root, self.log)
        self.update_resource("dane/proba.bin", b"\x00\xff\x80\x2b", False)
        with self.assertRaisesRegex(ValueError, "suma kontrolna"):
            CATALOG["verify_and_preview"](self.root, 0)
        self.update_resource("dane/proba.bin", b"\x00\xff\x80\x2b", True)
        with self.assertRaisesRegex(ValueError, "rekord"):
            CATALOG["verify_and_preview"](self.root, 2)
        self.update_resource("dane/proba.bin", SAMPLE, True)
        self.update_resource("dane/raport.json", b'{"version":1,"warning_count":0}', True)
        with self.assertRaisesRegex(ValueError, "niespójny"):
            CATALOG["verify_and_preview"](self.root, 0)

    def test_e18_missing_size_encoding_and_syntax(self):
        CATALOG["build_catalog"](self.root, self.log)
        path = self.root / "dane/proba.bin"
        path.unlink()
        with self.assertRaises(FileNotFoundError):
            CATALOG["verify_and_preview"](self.root, 1)
        self.update_resource("dane/proba.bin", b"", False)
        with self.assertRaisesRegex(ValueError, "rozmiar"):
            CATALOG["verify_and_preview"](self.root, 1)
        self.update_resource("dane/proba.bin", SAMPLE, True)
        self.update_resource("dane/raport.json", b"\xff", True)
        with self.assertRaises(UnicodeDecodeError):
            CATALOG["verify_and_preview"](self.root, 1)
        self.update_resource("dane/raport.json", b"{", True)
        with self.assertRaises(json.JSONDecodeError):
            CATALOG["verify_and_preview"](self.root, 1)

    def test_e18_closed_names_versions_and_duplicate_fields(self):
        CATALOG["build_catalog"](self.root, self.log)
        manifest = self.root / "manifest.json"
        original = json.loads(manifest.read_text(encoding="utf-8"))
        variations = (
            original | {"version": True}, original | {"version": 9},
            original | {"files": original["files"] | {"nieznana-nazwa": {}}},
        )
        for document in variations:
            with self.subTest(document=document), self.assertRaisesRegex(ValueError, "manifest"):
                manifest.write_text(json.dumps(document), encoding="utf-8")
                CATALOG["verify_and_preview"](self.root, 1)
        manifest.write_text('{"version":1,"version":2}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "powtórzona"):
            CATALOG["verify_and_preview"](self.root, 1)


class VersionTests(TemporaryFixture, unittest.TestCase):
    def test_graphemes_and_limited_nfc_branch(self):
        self.assertEqual(ud.normalize("NFC", "a\u0328")[:1], "ą")
        if PYTHON >= (3, 15):
            text = "a\u0328👩‍🔬"
            segments = ud.iter_graphemes(text)
            self.assertEqual([text[s.start:s.end] for s in segments], ["a\u0328", "👩‍🔬"])
        else:
            self.assertFalse(hasattr(ud, "iter_graphemes"))

    def test_unicode_database_changes_not_encoding(self):
        versions = {(3, 13): "15.1.0", (3, 14): "16.0.0", (3, 15): "17.0.0"}
        if PYTHON in versions:
            self.assertEqual(ud.unidata_version, versions[PYTHON])
        self.assertEqual("ą".encode("utf-8"), b"\xc4\x85")

    def test_template_interpolation_and_equivalent_explicit_format(self):
        value, spec = 80, "03d"
        self.assertEqual("Odczyt: " + format(value, spec), "Odczyt: 080")
        if PYTHON >= (3, 14):
            template = eval('t"Odczyt: {value:03d}"', {"value": value})
            item = template.interpolations[0]
            self.assertEqual((item.value, item.format_spec), (value, spec))
            self.assertEqual(template.strings, ("Odczyt: ", ""))
        else:
            with self.assertRaises(SyntaxError):
                compile('t"Odczyt: {value:03d}"', "<test>", "eval")

    def test_fromhex_buffers_and_ascii_decoding(self):
        source = b"00 ff 80 2a"
        self.assertEqual(bytes.fromhex(source.decode("ascii")), SAMPLE)
        with self.assertRaises(UnicodeDecodeError):
            b"\xff".decode("ascii")
        with self.assertRaises(ValueError):
            bytes.fromhex("0")
        if PYTHON >= (3, 14):
            self.assertEqual(bytes.fromhex(source), SAMPLE)
            self.assertEqual(bytearray.fromhex(memoryview(source)), bytearray(SAMPLE))
            with self.assertRaises(ValueError):
                bytes.fromhex(b"\xff")
        else:
            with self.assertRaises(TypeError):
                bytes.fromhex(source)

    def test_directory_modes_and_glob(self):
        self.assertTrue(PurePosixPath("logi/odczyty.txt").full_match("logi/**/*.txt"))
        self.assertFalse(PurePosixPath("archiwum/odczyty.txt").full_match("logi/**/*.txt"))
        nested = self.base / "logi" / "surowe"
        if PYTHON >= (3, 15):
            nested.mkdir(mode=0o700, parents=True, parent_mode=0o700)
        else:
            nested.parent.mkdir(mode=0o700)
            nested.mkdir(mode=0o700)
        self.assertEqual(stat.S_IMODE(nested.stat().st_mode) & 0o077, 0)
        self.assertEqual(stat.S_IMODE(nested.parent.stat().st_mode) & 0o077, 0)
        (nested / "odczyty.txt").touch()
        self.assertEqual(list(self.base.glob("**/*.txt")), [nested / "odczyty.txt"])

    def test_pathinfo_is_a_cached_observation(self):
        path = self.base / "odczyty.txt"
        path.touch()
        if PYTHON >= (3, 14):
            self.assertTrue(path.info.is_file())
        else:
            self.assertFalse(hasattr(path, "info"))
        path.unlink()
        path.mkdir()
        if PYTHON >= (3, 14):
            self.assertTrue(path.info.is_file())
            self.assertFalse(Path(path).info.is_file())
        self.assertFalse(path.is_file())
        self.assertTrue(path.is_dir())

    def test_utf8_mode_override_and_explicit_file_contract(self):
        path = self.base / "odczyty.txt"
        path.write_bytes(bytes.fromhex("c4 85"))
        program = (
            "from pathlib import Path\n"
            "import sys\n"
            "print(sys.flags.utf8_mode)\n"
            "print(ord(Path(sys.argv[1]).read_text(encoding='utf-8')))"
        )

        def invoke(*args):
            result = subprocess.run(
                [sys.executable, "-E", *args, "-c", program, str(path)],
                check=True, capture_output=True, text=True, timeout=10,
            )
            return result.stdout.splitlines()

        self.assertEqual(invoke("-X", "utf8=0"), ["0", "261"])
        self.assertEqual(invoke("-X", "utf8=1"), ["1", "261"])
        if PYTHON >= (3, 15):
            self.assertEqual(invoke(), ["1", "261"])

    def test_json_array_hook_has_old_equivalent(self):
        doc = '{"warnings":[["A"],["B"]]}'

        def freeze_arrays(value):
            if isinstance(value, list):
                return tuple(freeze_arrays(item) for item in value)
            if isinstance(value, dict):
                return {key: freeze_arrays(item) for key, item in value.items()}
            return value

        expected = freeze_arrays(json.loads(doc))
        self.assertEqual(expected["warnings"], (("A",), ("B",)))
        if PYTHON >= (3, 15):
            self.assertEqual(json.loads(doc, array_hook=tuple), expected)
        else:
            with self.assertRaises(TypeError):
                json.loads(doc, array_hook=tuple)

    def test_replacements_for_path_deprecations(self):
        old = PureWindowsPath("NUL")
        if PYTHON < (3, 15):
            with self.assertWarns(DeprecationWarning):
                self.assertTrue(old.is_reserved())
        else:
            self.assertFalse(hasattr(old, "is_reserved"))
        self.assertTrue(self.base.is_relative_to(self.base.parent / self.base.name))
        self.assertEqual(Path.from_uri(self.base.as_uri()), self.base)
        if (3, 14) <= PYTHON < (3, 19):
            with self.assertWarns(DeprecationWarning):
                PurePath(self.base).as_uri()


if __name__ == "__main__":
    unittest.main()
