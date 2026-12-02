"""Compare two predictions on the same observed targets. Uses the Python standard library."""

import argparse
import csv
import json
import math

FIELDS = ("target", "observed", "baseline", "candidate")


def number(cell, field, line):
    if not cell.strip():
        return None
    try:
        value = float(cell)
    except ValueError as exc:
        raise ValueError(f"line {line}: invalid number in {field}") from exc
    if not math.isfinite(value):
        raise ValueError(f"line {line}: nonfinite number in {field}")
    return value


def reduction(reference, candidate):
    return 100 * (1 - candidate / reference) if reference else None


def compare(stream):
    reader = csv.DictReader(stream, strict=True)
    header = reader.fieldnames or []
    if len(header) != len(set(header)) or not set(FIELDS).issubset(header):
        raise ValueError("expected unique CSV columns including " + ", ".join(FIELDS))
    seen = set()
    missing = dict.fromkeys(FIELDS[1:], 0)
    errors = {"baseline": [], "candidate": []}
    for row in reader:
        line = reader.line_num
        if None in row or any(cell is None for cell in row.values()):
            raise ValueError(f"line {line}: column count differs from header")
        target = row["target"].strip()
        if not target or target in seen:
            raise ValueError(f"line {line}: empty or duplicate target key")
        seen.add(target)
        values = {f: number(row[f], f, line) for f in missing}
        for field, value in values.items():
            if value is None:
                missing[field] += 1
        if None in values.values():
            continue
        for model in errors:
            errors[model].append(abs(values[model] - values["observed"]))
    count = len(errors["baseline"])
    if count == 0:
        raise ValueError(f"no complete pairs among {len(seen)} records")
    scores = {}
    for model, seq in errors.items():
        scale = max(seq)
        if scale == 0:
            scores[model] = {"mae": 0.0, "rmse": 0.0}
            continue
        # Scaling first keeps small errors from vanishing when they are squared.
        normalized = [error / scale for error in seq]
        scores[model] = {
            "mae": scale * (math.fsum(normalized) / count),
            "rmse": scale * math.sqrt(math.fsum(x * x for x in normalized) / count),
        }
    return {
        "total_rows": len(seen), "observed_rows": len(seen) - missing["observed"],
        "pair_count": count, "missing_by_column": missing, **scores,
        "relative_reduction_pct": {
            key: reduction(scores["baseline"][key], scores["candidate"][key])
            for key in ("mae", "rmse")
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", help="UTF-8 CSV with one unique target per forecast case")
    args = parser.parse_args()
    try:
        with open(args.csv_path, encoding="utf-8-sig", newline="") as stream:
            result = compare(stream)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, csv.Error, OverflowError) as exc:
        parser.exit(2, f"paired_errors: {exc}\n")


if __name__ == "__main__":
    main()
