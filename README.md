At the peak of winter the Great Lakes are now about 44% covered in ice on average (the last ten winters), down from 58% in 1973-1999. The peak swings widely from year to year, from 95% in 1979 to 12% in 2002, but four of the six lowest peaks have come since 2012: 2012 (13%), 2024 (16%), 2017 (19%) and 2020 (20%). This dataset has the highest ice cover and its date each winter for each lake and for the five lakes together, and daily ice cover for every winter since 1972-73, from NOAA's Great Lakes Environmental Research Laboratory (GLERL).

## What stands out

- **Less ice on every lake.** Comparing the average winter peak in 1973-1999 with the last ten winters: Superior 70% to 48%, Huron 69% to 57%, Erie 86% to 69%, Michigan 43% to 32%, Ontario 32% to 22%.
- **Big swings remain.** 2014 (92%) and 2015 (89%) were among the iciest winters on record, between the lows of 2012 and 2017.
- **Last winter was near normal.** The lakes peaked at 58% on 9 February 2026, after 52% in 2025 and 16% in 2024.
- **Erie freezes most.** The shallowest lake usually comes close to freezing over (96% in 2026); deep Ontario's peak passed 40% in only 14 of the 54 winters.

## Data

- `data/annual-maximum-ice-cover.csv`: one row per winter and lake since 1973: highest ice cover (% of surface), its date and the 10-winter average.
- `data/daily-ice-cover.csv`: daily ice cover (% of surface) for each lake and the lakes together, every winter since 1972-73 (about 48,600 rows). How much of November to June each winter covers varies; days the source leaves blank are left out.

Winters are named by their January year, as GLERL does: 2026 is the winter of 2025-26.

## Caveats

- **Ice cover is from ice charts**, drawn by the US National Ice Center and the Canadian Ice Service from satellite images and other observations; GLERL turns them into lake-wide percentages. For winters 1973-2010 it interpolated between less frequent charts to get daily values, so some days are estimates.
- **The current winter is not in yet.** GLERL adds a winter to these files after it ends. For this winter as it happens, see GLERL's [CoastWatch daily ice concentration](https://apps.glerl.noaa.gov/coastwatch/webdata/statistic/ice/dat/), which is preliminary and not included here.

## Source and licence

NOAA Great Lakes Environmental Research Laboratory, [Great Lakes Ice Cover Database](https://www.glerl.noaa.gov/data/ice/) (files `AMIC.txt`, `dates_AMIC.txt` and `daily/*.txt`), retrieved 19 December 2026 and archived in `archive/`.

GLERL's [notice](https://www.glerl.noaa.gov/home/notice.html) says the information is public and may be distributed or copied, and asks for credit: NOAA Great Lakes Environmental Research Laboratory. Ice cover figures are facts, which are not copyrightable in the US.

Changes made here: the wide files (one column per winter) reshaped to one row per day and lake, dates given their full year, blank days dropped, Lake Ontario labelled consistently (GLERL's dates file calls it "America"), and the 10-winter average added.

## Upkeep

Living: updated monthly. A GitHub Actions workflow re-downloads GLERL's files on the 3rd of each month, rebuilds `data/`, checks it with the DataPressr data gate and commits any change. Expect one new winter a year, usually by early summer.
