"""Download NOAA GLERL's Great Lakes Ice Cover Database files into archive/.

    python3 scripts/fetch.py
"""
import pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://www.glerl.noaa.gov/data/ice/glicd/"
FILES = {"AMIC.txt": "AMIC.txt", "dates_AMIC.txt": "dates_AMIC.txt", "daily/README.txt": "daily_README.txt"}
FILES.update({f"daily/{l}.txt": f"daily_{l}.txt" for l in ("bas", "sup", "mic", "hur", "eri", "ont")})


def main():
    for src, dest in FILES.items():
        req = urllib.request.Request(BASE + src, headers={"User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"})
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
        if len(body) < 300 or b"<html" in body[:500].lower():
            raise SystemExit(f"{src}: not a data file")
        (ROOT / "archive" / dest).write_bytes(body)


if __name__ == "__main__":
    main()
