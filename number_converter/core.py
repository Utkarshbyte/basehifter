"""Core base-conversion logic using exact rational arithmetic."""

from fractions import Fraction

DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

BASE_ALIASES: dict[str, int] = {
    "bin": 2,
    "binary": 2,
    "2": 2,
    "oct": 8,
    "octal": 8,
    "8": 8,
    "dec": 10,
    "decimal": 10,
    "10": 10,
    "hex": 16,
    "hexa": 16,
    "hexadecimal": 16,
    "hexa-decimal": 16,
    "16": 16,
}

_BASE_PREFIXES: dict[int, tuple[str, ...]] = {
    2: ("0b", "0B"),
    8: ("0o", "0O"),
    16: ("0x", "0X"),
}


def resolve_base(base: int | str) -> int:
    """Resolve a base integer or name alias (e.g. 'dec', 'hex', 'bin') to an int in [2, 36]."""
    if isinstance(base, bool):
        raise ValueError(f"Invalid base: {base!r}")
    if isinstance(base, int):
        if 2 <= base <= 36:
            return base
        raise ValueError(f"Base must be between 2 and 36, got {base}")
    if isinstance(base, str):
        key = base.strip().lower()
        if key in BASE_ALIASES:
            return BASE_ALIASES[key]
        if key.isdigit():
            num = int(key)
            if 2 <= num <= 36:
                return num
    raise ValueError(f"Unsupported base: {base!r}")


def _parse_number(raw: str, base: int) -> tuple[bool, int, Fraction]:
    """Parse a string in the given base into (is_negative, integer_part, fractional_part)."""
    text = raw.strip()
    if not text:
        raise ValueError("Input value cannot be empty.")

    is_negative = False
    if text[0] in ("+", "-"):
        is_negative = text[0] == "-"
        text = text[1:].strip()

    for prefix in _BASE_PREFIXES.get(base, ()):
        if text.startswith(prefix):
            text = text[len(prefix) :]
            break

    if not text or text == ".":
        raise ValueError(f"Invalid number {raw!r} for base {base}.")

    parts = text.split(".")
    if len(parts) > 2:
        raise ValueError(f"Invalid number {raw!r}: multiple decimal points.")

    int_str = parts[0].upper()
    frac_str = parts[1].upper() if len(parts) == 2 else ""

    valid_digits = set(DIGITS[:base])
    for ch in int_str + frac_str:
        if ch not in valid_digits:
            raise ValueError(f"Invalid digit {ch!r} in {raw!r} for base {base}.")

    int_val = int(int_str, base) if int_str else 0
    frac_val = Fraction(int(frac_str, base), base ** len(frac_str)) if frac_str else Fraction(0)
    return is_negative, int_val, frac_val


def _format_number(
    is_negative: bool,
    int_val: int,
    frac_val: Fraction,
    base: int,
    precision: int,
) -> str:
    """Format (is_negative, integer_part, fractional_part) into the target base."""
    if precision < 0:
        raise ValueError(f"Precision must be non-negative, got {precision}")

    if int_val == 0:
        int_out = "0"
    else:
        digits: list[str] = []
        q = int_val
        while q > 0:
            q, rem = divmod(q, base)
            digits.append(DIGITS[rem])
        int_out = "".join(reversed(digits))

    frac_digits: list[str] = []
    remaining = frac_val
    for _ in range(precision):
        if remaining == 0:
            break
        remaining *= base
        digit = int(remaining)
        frac_digits.append(DIGITS[digit])
        remaining -= digit

    frac_out = "".join(frac_digits).rstrip("0")
    result = f"{int_out}.{frac_out}" if frac_out else int_out

    if is_negative and (int_val != 0 or frac_out):
        return f"-{result}"
    return result


def convert(
    value: str | int | float,
    from_base: int | str,
    to_base: int | str,
    precision: int = 8,
) -> str:
    """Convert a number (integer or fractional) from `from_base` to `to_base`."""
    src_base = resolve_base(from_base)
    dst_base = resolve_base(to_base)
    is_neg, int_val, frac_val = _parse_number(str(value), src_base)
    return _format_number(is_neg, int_val, frac_val, dst_base, precision)


def decimal_to_binary(value: str | int | float, precision: int = 8) -> str:
    """Convert a decimal number to binary."""
    return convert(value, 10, 2, precision=precision)


def decimal_to_hex(value: str | int | float, precision: int = 8) -> str:
    """Convert a decimal number to hexadecimal."""
    return convert(value, 10, 16, precision=precision)


def hex_to_decimal(value: str, precision: int = 8) -> str:
    """Convert a hexadecimal number to decimal."""
    return convert(value, 16, 10, precision=precision)


def binary_to_decimal(value: str, precision: int = 8) -> str:
    """Convert a binary number to decimal."""
    return convert(value, 2, 10, precision=precision)


def binary_to_hex(value: str, precision: int = 8) -> str:
    """Convert a binary number to hexadecimal."""
    return convert(value, 2, 16, precision=precision)


def hex_to_binary(value: str, precision: int = 8) -> str:
    """Convert a hexadecimal number to binary."""
    return convert(value, 16, 2, precision=precision)
