#!/bin/sh
# Download the OECD/AIAS trade union density (TUD) and collective bargaining coverage (CBC) series into archive/.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
for f in TUD CBC; do
  curl -fsSL -A "$ua" "https://sdmx.oecd.org/public/rest/data/OECD.ELS.SAE,DSD_TUD_CBC@DF_$f,1.0/all?format=csvfilewithlabels" -o "archive/oecd-$f.csv"
done
