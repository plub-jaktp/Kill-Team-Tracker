# Kill Team Tracker

Score tracker, match journal, team stats and tournament meta for Kill Team.

Live site: https://plub-jaktp.github.io/Kill-Team-Tracker/

Games, favourites and collections are saved in each person's own browser (localStorage). Use Export on the Tracker tab to back them up.

## Data

Tournament data comes from [matijamandurov/kt-data](https://github.com/matijamandurov/kt-data), which its maintainer updates every Monday evening (or sooner on a manual update). Please use that repo rather than scraping the site.

The `Update data from kt-data` GitHub Action rebuilds `meta.json` and `st/` from `data.json.gz` on Monday night and Tuesday morning (UTC), and commits only when something changed. To refresh by hand, run it from the Actions tab, or locally with `scripts/update_data.sh`.
