# Fact check: great-lakes-ice-cover

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged). The build checks every annual maximum in `AMIC.txt` against `dates_AMIC.txt`; the daily maximum of each winter and lake also matches `AMIC.txt` within 0.1.

Independent checks against `archive/AMIC.txt` (column `bas` = all lakes, 54 winters 1973-2026): mean 1973-1999 58.3, last ten winters (2017-2026) 43.9; lowest 2002 11.8, 2012 12.9, 1998 14.0, 2024 16.0, 2017 19.4, 2020 19.5; highest 1979 94.7, 2014 92.3, 1977 89.9, 1994 89.0, 2015 88.8; 2026 58.3 on Feb-09 (`dates_AMIC.txt`), 2025 52.2. Per-lake means 1973-1999 vs 2017-2026: sup 70.3/48.3, hur 69.0/56.7, eri 85.5/68.8, mic 43.2/32.3, ont 32.4/22.1. Erie 2026 96.0.

Claims not in the data: the licence (GLERL notice page) and the source of the ice charts (daily/README.txt: USNIC and CIS).
