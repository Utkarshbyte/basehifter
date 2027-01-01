"""Unit tests for number_converter."""

import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

from number_converter import (
    binary_to_decimal,
    binary_to_hex,
    convert,
    decimal_to_binary,
    decimal_to_hex,
    hex_to_binary,
    hex_to_decimal,
)
from number_converter.cli import main


class TestCoreConversions(unittest.TestCase):
    def test_decimal_to_binary(self) -> None:
        self.assertEqual(decimal_to_binary("0"), "0")
        self.assertEqual(decimal_to_binary(10), "1010")
        self.assertEqual(decimal_to_binary("-42"), "-101010")
        self.assertEqual(decimal_to_binary("10.625"), "1010.101")

    def test_decimal_to_hex(self) -> None:
        self.assertEqual(decimal_to_hex("0"), "0")
        self.assertEqual(decimal_to_hex(255), "FF")
        self.assertEqual(decimal_to_hex("-26"), "-1A")
        self.assertEqual(decimal_to_hex("10.625"), "A.A")

    def test_hex_to_decimal(self) -> None:
        self.assertEqual(hex_to_decimal("0"), "0")
        self.assertEqual(hex_to_decimal("ff"), "255")
        self.assertEqual(hex_to_decimal("0x1A"), "26")
        self.assertEqual(hex_to_decimal("-1A"), "-26")
        self.assertEqual(hex_to_decimal("A.A"), "10.625")

    def test_binary_hex_and_octal(self) -> None:
        self.assertEqual(binary_to_decimal("1010.101"), "10.625")
        self.assertEqual(binary_to_hex("11111111"), "FF")
        self.assertEqual(hex_to_binary("FF"), "11111111")
        self.assertEqual(convert("0b1010", "bin", "oct"), "12")

    def test_aliases_and_arbitrary_bases(self) -> None:
        self.assertEqual(convert("255", "decimal", "hexa-decimal"), "FF")
        self.assertEqual(convert("Z", 36, 10), "35")
        self.assertEqual(convert("-0.0", "dec", "hex"), "0")

    def test_precision_limit(self) -> None:
        self.assertEqual(decimal_to_binary("0.1", precision=4), "0.0001")
        self.assertEqual(decimal_to_hex("0.5", precision=0), "0")

    def test_invalid_inputs_raise_value_error(self) -> None:
        for bad in ("", "   ", ".", "1.2.3", "G", "2"):
            if bad == "2":
                with self.assertRaises(ValueError):
                    binary_to_decimal(bad)
            else:
                with self.assertRaises(ValueError):
                    hex_to_decimal(bad)

        with self.assertRaises(ValueError):
            convert("10", 1, 10)
        with self.assertRaises(ValueError):
            convert("10", 10, 37)
        with self.assertRaises(ValueError):
            convert("10", "unknown", 10)


class TestCLI(unittest.TestCase):
    def test_cli_conversion(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["255", "--from", "dec", "--to", "hex"])
        self.assertEqual(code, 0)
        self.assertEqual(buf.getvalue().strip(), "FF")

    def test_cli_error(self) -> None:
        err = io.StringIO()
        with redirect_stderr(err):
            code = main(["ZZZ", "--from", "hex", "--to", "dec"])
        self.assertEqual(code, 1)
        self.assertIn("Invalid digit", err.getvalue())

    def test_cli_interactive(self) -> None:
        buf = io.StringIO()
        with patch("builtins.input", side_effect=["2", "255", "q"]), redirect_stdout(buf):
            code = main([])
        self.assertEqual(code, 0)
        self.assertIn("Result: FF", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
