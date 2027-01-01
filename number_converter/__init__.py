"""Unified number base converter (Decimal, Binary, Octal, Hexadecimal, and bases 2-36)."""

from .core import (
    BASE_ALIASES,
    binary_to_decimal,
    binary_to_hex,
    convert,
    decimal_to_binary,
    decimal_to_hex,
    hex_to_binary,
    hex_to_decimal,
    resolve_base,
)

__all__ = [
    "BASE_ALIASES",
    "binary_to_decimal",
    "binary_to_hex",
    "convert",
    "decimal_to_binary",
    "decimal_to_hex",
    "hex_to_binary",
    "hex_to_decimal",
    "resolve_base",
]
