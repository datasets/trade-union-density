Are trade unions disappearing? This dataset gives the share of employees who belong to a trade union, and the share covered by collective agreements, in 39 OECD countries from 1960, from the OECD and the Amsterdam Institute for Advanced Labour Studies (AIAS).

## What stands out

- **Membership has collapsed in much of the rich world.** In Australia union members made up 54% of employees in 1960 and 12% in 2024; in the United States 31% in 1960 and 10% in 2025; in the UK membership peaked at 52% in 1980 and was 22% in 2025.
- **The Nordic countries are the exception.** Iceland's membership is about 91%, Denmark's 68% and Sweden's 66%, in countries where unions run unemployment insurance funds.
- **Membership is not the same as coverage.** Only about 10% of French employees are union members, but 98% are covered by collective agreements, because agreements are extended to whole sectors. In the US both are about 10-11%.

## Data

- `data/union-density.csv`: one row per country and year, with union density (members as a share of employees) and collective bargaining coverage (employees covered by agreements as a share of employees who can bargain), in percent, with the OECD's flags for estimates and breaks in series.

## Method and caveats

Union density comes from administrative records of union membership or from labour force surveys, depending on the country, which affects comparisons between countries; breaks in series are flagged. Bargaining coverage is the share of employees with the right to bargain who are covered by a collective agreement, including agreements extended to non-union workers. The latest years for some countries are estimates and gaps are common, especially before 1990 and in central and eastern Europe.

## Source and licence

OECD and AIAS, [trade union density and collective bargaining coverage](https://www.oecd.org/en/data/datasets/oecdaias-ictwss-database.html), from the OECD Data Explorer's SDMX service, retrieved 19 December 2026 and archived in `archive/`. Our understanding is that the OECD's data terms permit reuse with attribution; DataHub publishes this copy under CC BY 4.0, as for its other OECD datasets (the OECD terms page refuses scripted access, so its wording is not quoted here). Credit: OECD and AIAS, Trade union density and Collective bargaining coverage.

## Upkeep

Living, updated monthly. The OECD and AIAS update the series about once a year; a GitHub Action (`.github/workflows/update.yml`) checks on the 10th of each month (`scripts/fetch.sh`), rebuilds the CSV (`scripts/build.py`) and commits it when it changes, after a data check.
