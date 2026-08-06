#!/usr/bin/env python3
"""Validate the published CSV and JSON data without modifying either file."""

import csv
import json
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "kanji-kakusu.csv"
JSON_PATH = ROOT / "kanji-kakusu.json"


def fail(message: str) -> None:
    print(f"NG: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    try:
        CSV_PATH.read_bytes().decode("utf-8")
        JSON_PATH.read_bytes().decode("utf-8")
    except UnicodeDecodeError as error:
        fail(f"UTF-8として読み込めません: {error}")

    with CSV_PATH.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != ["kanji", "kakusu"]:
            fail(f"CSVヘッダーが不正です: {reader.fieldnames}")
        rows = list(reader)

    if any(not row["kanji"] or not row["kakusu"] for row in rows):
        fail("CSVに空欄があります")

    duplicates = [key for key, count in Counter(row["kanji"] for row in rows).items() if count > 1]
    if duplicates:
        fail(f"CSVに重複があります（{len(duplicates)}件）: {duplicates[:5]}")

    try:
        csv_data = {row["kanji"]: int(row["kakusu"]) for row in rows}
    except ValueError as error:
        fail(f"CSVに整数でない画数があります: {error}")

    if any(not 1 <= strokes <= 64 for strokes in csv_data.values()):
        fail("CSVに1～64の範囲外の画数があります")

    with JSON_PATH.open(encoding="utf-8") as file:
        pairs = json.load(file, object_pairs_hook=list)

    duplicate_json = [key for key, count in Counter(key for key, _ in pairs).items() if count > 1]
    if duplicate_json:
        fail(f"JSONに重複キーがあります（{len(duplicate_json)}件）: {duplicate_json[:5]}")

    json_data = dict(pairs)
    if any(not key for key in json_data):
        fail("JSONに空のキーがあります")
    if any(type(value) is not int for value in json_data.values()):
        fail("JSONに整数でない画数があります")
    if any(not 1 <= value <= 64 for value in json_data.values()):
        fail("JSONに1～64の範囲外の画数があります")

    if csv_data != json_data:
        csv_only = set(csv_data) - set(json_data)
        json_only = set(json_data) - set(csv_data)
        mismatches = {key for key in set(csv_data) & set(json_data) if csv_data[key] != json_data[key]}
        fail(
            f"CSVとJSONが一致しません（CSVのみ{len(csv_only)}、JSONのみ{len(json_only)}、画数不一致{len(mismatches)}）"
        )

    print(f"OK: CSV {len(rows):,}件 / JSON {len(json_data):,}件")
    print(f"OK: 重複・欠損・形式不正・画数不一致なし / 画数 {min(json_data.values())}～{max(json_data.values())}")
    print("OK: UTF-8で正常に読み込みました")


if __name__ == "__main__":
    main()
