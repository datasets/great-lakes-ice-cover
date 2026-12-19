"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
SRC = "https://www.glerl.noaa.gov/data/ice/"
LAKE = F("lake", "string", "Superior, Michigan, Huron, Erie, Ontario, or All Great Lakes (the five lakes together).",
         constraints={"enum": ["Superior", "Michigan", "Huron", "Erie", "Ontario", "All Great Lakes"]})
pkg = {
    "name": "great-lakes-ice-cover",
    "title": "Great Lakes Ice Cover since 1973",
    "description": "At the peak of winter the Great Lakes are now about 44% covered in ice on average (2017-2026), down from 58% in 1973-1999, and four of the six lowest peaks have come since 2012. Annual maximum ice cover and its date for each lake and the lakes together, and daily ice cover every winter since 1973, from NOAA's Great Lakes Environmental Research Laboratory.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "Great Lakes ice cover", "Great Lakes ice cover 2026", "Great Lakes maximum ice cover by year", "Lake Superior ice cover",
        "Lake Michigan ice", "Lake Erie ice cover", "Lake Huron ice", "Lake Ontario ice", "NOAA GLERL ice data",
        "Great Lakes winter climate change", "daily lake ice concentration", "Great Lakes Ice Cover Database",
    ],
    "licenses": [{"name": "other-pd", "title": "NOAA GLERL considers this public information that may be distributed or copied, and asks for credit; ice cover figures are facts, not copyrightable in the US. Credit NOAA Great Lakes Environmental Research Laboratory.",
                  "path": "https://www.glerl.noaa.gov/home/notice.html"}],
    "sources": [{"title": "NOAA Great Lakes Environmental Research Laboratory (GLERL), Great Lakes Ice Cover Database (from US National Ice Center and Canadian Ice Service ice charts)", "path": SRC}],
    "upkeep": {"mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 400,
               "gate": {"resources": {"annual-maximum": {"key": ["year", "lake"], "maxKeyLoss": 0, "minRows": 320},
                                      "daily": {"key": ["date", "lake"], "maxKeyLoss": 0, "minRows": 48000}}}},
    "resources": [
        {"path": "data/annual-maximum-ice-cover.csv", "name": "annual-maximum", "title": "Highest ice cover each winter, by lake, since 1973",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("year", "integer", "Winter, named by its January year (2026 is the winter of 2025-26)."),
             LAKE,
             F("max_ice_cover_pct", "number", "Highest share of the lake's surface covered by ice that winter, in percent."),
             F("max_date", "date", "Date of the highest ice cover (the first such date if it was reached more than once)."),
             F("max_ice_cover_10yr_avg", "number", "Average of the highest ice cover over this and the nine previous winters (blank for the first nine winters)."),
         ], "primaryKey": ["year", "lake"]}},
        {"path": "data/daily-ice-cover.csv", "name": "daily", "title": "Daily ice cover by lake, every winter since 1972-73",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("date", "date", "Day."),
             F("ice_year", "integer", "Winter, named by its January year (November and December 2025 belong to 2026)."),
             LAKE,
             F("ice_cover_pct", "number", "Share of the lake's surface covered by ice that day, in percent. Days the source leaves blank (not recorded) are left out; zero means open water. For winters 1973-2010 GLERL interpolated between less frequent ice charts, so some daily values are estimates."),
         ], "primaryKey": ["date", "lake"]}},
    ],
    "views": [{
        "name": "peak-ice",
        "title": "Peak winter ice on the Great Lakes averaged 44% in 2017-2026, down from 58% in 1973-1999",
        "description": "Highest ice cover of each winter on the five Great Lakes together, 1973 to 2026 (dots), and the 10-winter average (line). Winters are named by their January year.",
        "resourceName": "annual-maximum",
        "specType": "plot",
        "spec": {
            "height": 340, "marginLeft": 45,
            "x": {"tickFormat": "d", "label": "Winter (January year)", "domain": [1972, 2027]},
            "y": {"grid": True, "label": "Highest ice cover (% of lake surface)", "domain": [0, 100]},
            "marks": [
                {"type": "dot", "x": "year", "y": "max_ice_cover_pct", "fill": "#8b929d", "stroke": "#8b929d", "r": 3,
                 "filter": {"field": "lake", "eq": "All Great Lakes"}},
                {"type": "line", "x": "year", "y": "max_ice_cover_10yr_avg", "stroke": "#111827", "strokeWidth": 2.5, "tip": False,
                 "filter": [{"field": "lake", "eq": "All Great Lakes"}, {"field": "max_ice_cover_10yr_avg", "notNull": True}]},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
