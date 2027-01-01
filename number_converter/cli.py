"""Command-line interface and interactive menu for the number converter."""

import argparse
import sys

from .core import convert

_MENU_OPTIONS: dict[str, tuple[str, str, str]] = {
    "1": ("Decimal -> Binary", "dec", "bin"),
    "2": ("Decimal -> Hexadecimal", "dec", "hex"),
    "3": ("Hexadecimal -> Decimal", "hex", "dec"),
    "4": ("Binary -> Decimal", "bin", "dec"),
    "5": ("Binary -> Hexadecimal", "bin", "hex"),
    "6": ("Hexadecimal -> Binary", "hex", "bin"),
}


def _run_interactive(precision: int) -> int:
    """Run an interactive conversion loop."""
    print("Number Base Converter (type 'q' to quit)")
    while True:
        print("\nChoose conversion:")
        for key, (label, _, _) in _MENU_OPTIONS.items():
            print(f"  {key}. {label}")
        print("  7. Custom base (2-36)")
        print("  q. Quit")

        choice = input("Select option: ").strip().lower()
        if choice in ("q", "quit", "exit"):
            return 0

        try:
            if choice in _MENU_OPTIONS:
                _, src, dst = _MENU_OPTIONS[choice]
            elif choice == "7":
                src = input("From base (e.g. dec, bin, oct, hex, or 2-36): ").strip()
                dst = input("To base (e.g. dec, bin, oct, hex, or 2-36): ").strip()
            else:
                print("Invalid option. Please choose 1-7 or q.")
                continue

            value = input("Input value: ").strip()
            result = convert(value, src, dst, precision=precision)
            print(f"Result: {result}")
        except ValueError as exc:
            print(f"Error: {exc}")
        except (EOFError, KeyboardInterrupt):
            print()
            return 0


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="convert",
        description="Convert numbers between Decimal, Binary, Octal, Hexadecimal, or any base 2-36.",
    )
    parser.add_argument("value", nargs="?", help="Number to convert (omit for interactive mode).")
    parser.add_argument("-f", "--from", dest="from_base", default="dec", help="Source base (default: dec).")
    parser.add_argument("-t", "--to", dest="to_base", default="hex", help="Target base (default: hex).")
    parser.add_argument(
        "-p",
        "--precision",
        type=int,
        default=8,
        help="Max fractional digits in output (default: 8).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.value is None:
        return _run_interactive(args.precision)

    try:
        print(convert(args.value, args.from_base, args.to_base, precision=args.precision))
        return 0
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
