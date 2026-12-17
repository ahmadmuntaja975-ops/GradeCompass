"""Plan the average mark needed on remaining coursework to reach a target grade."""
import argparse
import json
from pathlib import Path
def analyze(completed, target):
    weight = sum(w for w, _ in completed)
    if not 0 <= weight < 100 or any(not (0 <= m <= 100 and w >= 0) for w, m in completed):
        raise ValueError("Invalid weight or mark")
    earned = sum(w * m / 100 for w, m in completed)
    remaining = 100 - weight
    needed = max(0, (target - earned) * 100 / remaining)
    return dict(earned=earned, remaining=remaining, required=round(needed, 3),
                attainable=needed <= 100, maximum=earned + remaining)


EXAMPLE = {'completed': [[20, 80], [30, 90]], 'target': 85}


def self_test():
    output = analyze(**EXAMPLE)
    if not (output["required"] == 84):
        raise AssertionError(output)
    print("Reference case passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Input JSON file")
    parser.add_argument("--test", action="store_true", help="Check reference case")
    parser.add_argument("--example", action="store_true", help="Print example input")
    args = parser.parse_args()
    if args.test:
        return self_test()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else EXAMPLE
        value = data if args.example else analyze(**data)
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
