import json

with open("snyk-results.json") as f:
    before = json.load(f)

with open("snyk-results-after.json") as f:
    after = json.load(f)

before_count = len(before.get("vulnerabilities", []))
after_count = len(after.get("vulnerabilities", []))

print(f"VULNERABILITY REMEDIATION SUMMARY")
print(f"=" * 40)
print(f"Before fixes: {before_count} vulnerabilities")
print(f"After fixes:  {after_count} vulnerabilities")
print(f"Fixed:        {before_count - after_count} vulnerabilities")
print(f"Success rate: {((before_count - after_count) / before_count * 100):.1f}%")

print(f"\nREMAINING VULNERABILITIES:")
print(f"=" * 30)
for vuln in after.get("vulnerabilities", []):
    severity = vuln.get("severity", "unknown")
    title = vuln.get("title", "Unknown")
    module = vuln.get("moduleName", "unknown")
    print(f"- {vuln['id']}: {title} ({module}) - {severity.upper()}")
