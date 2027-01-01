# Number Converter

Unified Python number base converter merging:
- `Decimal-to-Hexa-Decimal`
- `Decimal-to-Hexadecimal`
- `Decimal-to-binary`
- `Hexa-Decimal-to-Decimal`

Supports **Decimal (10)**, **Binary (2)**, **Octal (8)**, **Hexadecimal (16)**, and any custom base from **2 to 36**, including negative and fractional numbers using exact rational arithmetic (`fractions.Fraction`).

## Usage

### Interactive Mode

```bash
python convert.py
```

### Command-Line Mode

```bash
# Decimal to Hexadecimal
python convert.py 255 --from dec --to hex
# Output: FF

# Decimal to Binary (with fraction)
python convert.py 10.625 -f dec -t bin
# Output: 1010.101

# Hexadecimal to Decimal
python convert.py 0x1A -f hex -t dec
# Output: 26
```

### Python API

```python
from number_converter import convert, decimal_to_binary, decimal_to_hex, hex_to_decimal

decimal_to_binary("10.625")  # "1010.101"
decimal_to_hex(255)          # "FF"
hex_to_decimal("A.A")        # "10.625"
convert("11111111", "bin", "hex")  # "FF"
```

## Running Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT — see [LICENSE](LICENSE).
