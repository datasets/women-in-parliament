Women hold 27% of the seats in the world's national parliaments, up from 12% in 1997. Progress has been steady but slow, and uneven: seven countries, led by Rwanda with 64%, now have at least as many women members as men, while Oman, Tuvalu and Yemen have none. This dataset gives the share of seats held by women in the lower or single house of every country's parliament, each year from 1997 to 2025, with world and regional averages, from the Inter-Parliamentary Union via the World Bank.

## What stands out

- **At least half the seats are held by women** in Rwanda (64%), Cuba (56%), Nicaragua (55%), Bolivia (51%), Mexico (50%), Andorra and the United Arab Emirates (50%).
- **Latin America leads the regions** with 37%, ahead of Europe and Central Asia (32%) and North America (30%); South Asia is lowest at 11%, and the Middle East and North Africa (with Afghanistan and Pakistan) at 17%.
- **Among large democracies the gap is wide**: the UK (41%), France (36%), Germany (32%) and the US (29%), against Japan (16%) and India (14%).
- **21 countries still have fewer than 10% women members.**

## Data

- `data/countries.csv`: one row per country and year (184 countries in 2025): the percentage of seats held by women, with the country's World Bank region and income group.
- `data/regions.csv`: the same for the world, World Bank regions and income groups.

The figures cover the lower or single house only, and are as of a reference date each year (IPU reports the position at 1 January or the latest election). Many countries use quotas (Rwanda, Mexico and Bolivia among them); in some, such as Cuba, Nicaragua and the UAE, the legislature has limited power or members are partly appointed, so a high share does not always mean women have more power. A country is missing in years when its parliament was dissolved or suspended.

## Source and licence

Inter-Parliamentary Union, [Parline](https://data.ipu.org/), as published in the World Bank's World Development Indicators, [SG.GEN.PARL.ZS](https://data.worldbank.org/indicator/SG.GEN.PARL.ZS). World Bank data are licensed [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by). Please credit the Inter-Parliamentary Union and the World Bank.

## Upkeep

Updated monthly. A scheduled job (`scripts/build.py`) fetches the indicator from the World Bank API, rebuilds both files and commits them when the data has changed, after a data check. The World Bank adds a new year once a year.
