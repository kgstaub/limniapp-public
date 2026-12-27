"""Writes w/stations.js: the names of all FOEN stations, for the headings on /w/.

Run it when FOEN adds or renames stations: python3 tools/stations.py
"""
import json
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "w" / "stations.js"
QUERY = """
PREFIX schema: <http://schema.org/>
SELECT DISTINCT ?id ?name ?water FROM <https://lindas.admin.ch/foen/hydro> WHERE {
  ?station a <http://example.com/HydroMeasuringStation> ; schema:identifier ?id ;
           schema:name ?name ; schema:containedInPlace/schema:name ?water .
}"""

request = urllib.request.Request(
    "https://lindas.admin.ch/query", data=urllib.parse.urlencode({"query": QUERY}).encode(),
    headers={"Accept": "application/sparql-results+json"})
with urllib.request.urlopen(request, timeout=30) as answer:
    rows = json.load(answer)["results"]["bindings"]
stations = {r["id"]["value"]: [r["name"]["value"].strip(), r["water"]["value"].strip()] for r in rows}
assert len(stations) > 200, f"only {len(stations)} stations"
lines = ",\n".join(f"{json.dumps(i)}: {json.dumps(stations[i], ensure_ascii=False)}" for i in sorted(stations, key=int))
OUT.write_text(f"// FOEN stations: name, water. Made by tools/stations.py\nconst STATIONS = {{\n{lines}\n}};\n", encoding="utf-8")
print(len(stations), "stations")
