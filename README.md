Are trade unions disappearing? This dataset gives the share of employees who belong to a trade union, and the share covered by collective agreements, in 38 OECD countries and the OECD average from 1960, from the OECD and the Amsterdam Institute for Advanced Labour Studies (AIAS).

## What stands out

- **Membership has collapsed in much of the rich world.** In Australia union members made up 54% of employees in 1960 and 12% in 2024; in the United States 31% in 1960 and 10% in 2025; in the UK membership peaked at 52% in 1980 and was 22% in 2025.
- **Membership stays highest in the Nordic countries.** Iceland's was about 91% in 2023, Denmark's 68%, Sweden's 66% and Finland's and Norway's 53% in 2025. Belgium comes next, with 45% in 2024, up from 37% in 1960. In Denmark and Sweden unemployment insurance is run through union-linked funds (the "Ghent system"); in Iceland the state pays it. Sweden has fallen from 84% in 1993.
- **Membership is not the same as coverage.** Only about 10% of French employees were union members in 2019 (the latest figure), but 98% are covered by collective agreements, because agreements are extended to whole sectors. In the US both are about 10-11%.

## Data

- `data/union-density.csv`: one row per country and year, with union density (members as a share of employees) and collective bargaining coverage (employees covered by agreements as a share of employees who can bargain), in percent, with the OECD's flags for estimates and breaks in series.

## Method and caveats

Union density comes from labour force surveys where possible and otherwise from adjusted administrative records of membership (excluding retired, unemployed and self-employed members), which affects comparisons between countries. Long-run comparisons cross breaks in series where sources changed, for example Australia's move from union records to the ABS survey in 1992, so 1960 and recent values are not strictly comparable; breaks are flagged. Bargaining coverage is the share of employees with the right to bargain who are covered by a collective agreement, including agreements extended to non-union workers. The latest years for some countries are estimates and gaps are common, especially before 1990 and in central and eastern Europe.

## Source and licence

OECD and AIAS, [trade union density and collective bargaining coverage](https://www.oecd.org/en/data/datasets/oecdaias-ictwss-database.html), from the OECD Data Explorer's SDMX service, retrieved 19 December 2026 and archived in `archive/`. Under the OECD's [open-by-default policy](https://www.oecd.org/en/about/oecd-open-by-default-policy.html), CC BY 4.0 is the default licence for OECD data and publications since 1 July 2024, with earlier content available on similar terms; the series are co-owned with AIAS. DataHub publishes this copy under CC BY 4.0. Credit: OECD and AIAS, Trade union density and Collective bargaining coverage.

## Upkeep

Frozen snapshot of 19 December 2026. The OECD and AIAS update the series about once a year; the OECD's data service refuses automated requests from GitHub's servers, so the snapshot is refreshed by hand: `scripts/fetch.sh` downloads the series and `scripts/build.py` rebuilds the CSV.
