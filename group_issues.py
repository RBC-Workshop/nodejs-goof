import json
from collections import defaultdict

with open("snyk-results.json") as f:
    results = json.load(f)

grouped = defaultdict(list)
for vuln in results.get("vulnerabilities", []):
    grouped[vuln["id"]].append(vuln)

print(f"Total vulnerabilities found: {len(results.get('vulnerabilities', []))}")
print(f"Unique vulnerability IDs: {len(grouped)}")
print("\nGrouped vulnerabilities:")
for vid, items in grouped.items():
    print(f"{vid}: {len(items)} occurrence(s)")
