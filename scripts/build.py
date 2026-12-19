"""Build data/*.csv from the GLERL files in archive/.

    python3 scripts/build.py
"""
import csv, datetime, decimal, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "archive"
LAKES = [("sup", "Superior"), ("mic", "Michigan"), ("hur", "Huron"), ("eri", "Erie"), ("ont", "Ontario"), ("bas", "All Great Lakes")]
MONTHS = {m: i for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def day(ice_year, mon_day):
    """'Feb-27' in ice year 1973 -> 1973-02-27; Nov and Dec fall in the year before."""
    mon, d = mon_day.split("-")
    m = MONTHS[mon]
    y = ice_year - 1 if m >= 10 else ice_year
    return datetime.date(y, m, int(d))


def annual():
    lines = (A / "AMIC.txt").read_text().split("\n")
    head = lines[0].split()
    if head != ["year", "sup", "mic", "hur", "eri", "ont", "bas"]:
        raise SystemExit(f"AMIC.txt header changed: {head}")
    cover = {}
    for ln in lines[1:]:
        if ln.strip():
            v = ln.split()
            cover[int(v[0])] = dict(zip(head[1:], map(float, v[1:])))
    dlines = (A / "dates_AMIC.txt").read_text().split("\n")
    dhead = [c.strip() for c in dlines[0].split("\t") if c.strip()]
    if dhead != ["year", "Superior", "Michigan", "Huron", "Erie", "America", "All_Lakes", "year"]:
        raise SystemExit(f"dates_AMIC.txt header changed: {dhead}")  # 'America' is GLERL's label for Lake Ontario
    rows = []
    for ln in dlines[2:]:
        v = [c.strip() for c in ln.split("\t") if c.strip()]
        if not v:
            continue
        y = int(v[0])
        if int(v[-1]) != y or len(v) != 14:
            raise SystemExit(f"dates_AMIC.txt bad row: {ln!r}")
        for i, (code, name) in enumerate(LAKES):
            pct, date = float(v[1 + 2 * i]), v[2 + 2 * i]
            if abs(pct - cover[y][code]) > 0.05:
                raise SystemExit(f"{y} {name}: AMIC {cover[y][code]} vs dates file {pct}")
            rows.append({"year": y, "lake": name, "max_ice_cover_pct": cover[y][code], "max_date": day(y, date).isoformat()})
    if {r["year"] for r in rows} != set(cover):
        raise SystemExit("AMIC.txt and dates_AMIC.txt years differ")
    for r in rows:
        last10 = [decimal.Decimal(str(x["max_ice_cover_pct"])) for x in rows if x["lake"] == r["lake"] and r["year"] - 9 <= x["year"] <= r["year"]]
        avg = (sum(last10) / 10).quantize(decimal.Decimal("0.1"), rounding=decimal.ROUND_HALF_UP)  # exact decimal, half up
        r["max_ice_cover_10yr_avg"] = float(avg) if len(last10) == 10 else ""
    return rows


def daily():
    rows = []
    for code, name in LAKES:
        lines = [ln for ln in (A / f"daily_{code}.txt").read_text().split("\n") if ln.strip()]
        years = [int(y) for y in lines[0].split()]
        for ln in lines[1:]:
            v = ln.split()
            if len(v) != len(years) + 1:
                raise SystemExit(f"daily_{code}.txt bad row: {ln[:40]!r}")
            for y, x in zip(years, v[1:]):
                if x == "NA":
                    continue
                if v[0] == "Feb-29" and y % 4:
                    raise SystemExit(f"{name} {y}: value on Feb-29 in a non-leap year")
                pct = float(x)
                if not 0 <= pct <= 100:
                    raise SystemExit(f"{name} {y} {v[0]}: {pct}")
                rows.append({"date": day(y, v[0]).isoformat(), "ice_year": y, "lake": name, "ice_cover_pct": round(pct, 2)})
    order = {n: i for i, (_, n) in enumerate(LAKES)}
    rows.sort(key=lambda r: (r["date"], order[r["lake"]]))
    return rows


def write(path, rows):
    with open(ROOT / "data" / path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    a = annual()
    write("annual-maximum-ice-cover.csv", a)
    d = daily()
    write("daily-ice-cover.csv", d)
    print(len(a), "annual rows;", len(d), "daily rows")
