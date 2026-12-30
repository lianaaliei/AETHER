"""Saves a fresh copy of the NASA Exoplanet Archive table AETHER uses.

The archive does not allow browser requests from other sites, so this runs
daily in GitHub Actions and writes data/planets.json next to the app.
"""
import json, urllib.parse, urllib.request, datetime

TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?format=json&query="
Q1 = ("select top 300 pl_name,hostname,pl_bmasse,pl_rade,pl_orbsmax,pl_orbper,pl_eqt,pl_insol,st_teff,st_rad,st_mass,"
      "st_lum,sy_dist,disc_year,discoverymethod from pscomppars where pl_bmasse is not null and pl_orbsmax is not null "
      "and pl_rade is not null order by disc_year desc")
Q2 = "select count(*) as n from pscomppars"


def get(q):
    with urllib.request.urlopen(TAP + urllib.parse.quote(q), timeout=120) as r:
        return json.loads(r.read())


rows, count = get(Q1), get(Q2)[0]["n"]
if rows:
    json.dump({"fetched_at": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ"), "count": count, "rows": rows},
              open("data/planets.json", "w"), separators=(",", ":"))
    print(len(rows), "planets,", count, "confirmed")
