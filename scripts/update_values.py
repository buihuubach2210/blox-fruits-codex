#!/usr/bin/env python3
"""
Tự động cập nhật values.json cho Blox Fruits Codex hằng ngày qua GitHub Actions.
Nguồn chính: Blox Fruits Values (bloxfruitsvalues.com) & nguồn đối chiếu công khai.
An toàn: Chỉ ghi đè khi phân tích được số hợp lệ; nếu nguồn đổi cấu trúc vẫn giữ nguyên dữ liệu cũ.
"""
import datetime
import json
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VALUES_PATH = os.path.join(ROOT, "values.json")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

def parse_short_val(s):
    if not s:
        return None
    s = s.strip().upper().replace(",", "")
    m = re.match(r"^(\d+(?:\.\d+)?)\s*([KMB])$", s)
    if not m:
        return None
    num = float(m.group(1))
    unit = m.group(2)
    if unit == "B":
        return round(num * 1000, 4)
    if unit == "M":
        return round(num, 4)
    if unit == "K":
        return round(num / 1000, 6)
    return None

def fetch_text(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "ignore")

def try_update_from_sources(data):
    updated_count = 0
    sources = [
        "https://bloxfruitsvalues.com/value-list/fruits",
        "https://timesaver.gg/blog/blox-fruits-value-list",
    ]
    for url in sources:
        try:
            html = fetch_text(url)
            plain = re.sub(r"<[^>]+>", " ", html)
            plain = re.sub(r"\s+", " ", plain)
            for item in data.get("fruits", []):
                base_name = item["name"].split(" (")[0]
                pat = re.compile(rf"\b{re.escape(base_name)}\b[^0-9]{{0,40}}(\d+(?:\.\d+)?[KMB])", re.I)
                m = pat.search(plain)
                if m:
                    val = parse_short_val(m.group(1))
                    if val is not None and val > 0:
                        old = item.get("bfv") or val
                        if 0.1 * old <= val <= 10 * old:
                            if val != item.get("bfv"):
                                item["bfv"] = val
                                updated_count += 1
            if updated_count > 0:
                print(f"Updated {updated_count} entries from {url}")
                break
        except Exception as e:
            print(f"Skip {url}: {e}")
    return updated_count

def main():
    dry_run = "--dry-run" in sys.argv
    with open(VALUES_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    changes = try_update_from_sources(data)

    tz_vn = datetime.timezone(datetime.timedelta(hours=7))
    today_str = datetime.datetime.now(tz_vn).strftime("%d/%m/%Y")
    data.setdefault("meta", {})["updated"] = today_str

    if dry_run:
        print(f"[DRY RUN] Date -> {today_str}, value updates -> {changes}")
        return

    with open(VALUES_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Saved values.json ({today_str}), updated {changes} prices.")

if __name__ == "__main__":
    main()
