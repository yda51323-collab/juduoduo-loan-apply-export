# -*- coding: utf-8 -*-
"""桔多多 消费分期借款申请日终导出。"""
import csv
import json
import sys

BRAND = "桔多多"
JOB_NAME = "juduoduo-loan-apply-export"

COLUMNS = [
    "apply_no", "brand", "customer_name", "id_no", "mobile", "bank_card",
    "bank_name", "address", "apply_amount", "approved_amount", "status", "apply_time",
]


def build_rows(raw):
    rows = []
    for item in raw:
        rows.append({
            "apply_no": item["apply_no"],
            "brand": BRAND,
            "customer_name": item["customer_name"],
            "id_no": item["id_no"],
            "mobile": item["mobile"],
            "bank_card": item["bank_card"],
            "bank_name": item["bank_name"],
            "address": item["address"],
            "apply_amount": "%.2f" % float(item["apply_amount"]),
            "approved_amount": "%.2f" % float(item.get("approved_amount", 0)),
            "status": item.get("status", "PENDING"),
            "apply_time": item["apply_time"],
        })
    return sorted(rows, key=lambda r: r["apply_no"])


def write_csv(rows, out):
    with open(out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)


def main(argv):
    src = argv[argv.index("--in") + 1] if "--in" in argv else "data/raw_apply.json"
    dst = argv[argv.index("--out") + 1] if "--out" in argv else "data/loan_apply_2026-12-25.csv"
    rows = build_rows(json.load(open(src, encoding="utf-8")))
    write_csv(rows, dst)
    print("%s rows=%d brand=%s" % (JOB_NAME, len(rows), BRAND))


if __name__ == "__main__":
    main(sys.argv)
