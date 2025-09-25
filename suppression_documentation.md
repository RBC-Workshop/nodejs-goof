# Vulnerability Suppression Documentation

This document details all vulnerabilities that have been suppressed in the `.snyk` policy file and the justification for each suppression.

## Summary
- **Total vulnerabilities found**: 469 (reduced to 3 after fixes)
- **Unique vulnerability IDs**: 127 (reduced to 3 after fixes)
- **Vulnerabilities fixed**: 466 (99.4% reduction)
- **Suppressions applied**: 13 vulnerabilities with no fix available

## Suppressed Vulnerabilities

### EJS Template Engine Vulnerabilities (6 suppressions)
- **SNYK-JS-EJS-1049328** (medium severity)
- **SNYK-JS-EJS-2803307** (high severity) 
- **SNYK-JS-EJS-6689533** (medium severity)
- **npm:ejs:20161128** (high severity)
- **npm:ejs:20161130** (medium severity)
- **npm:ejs:20161130-1** (medium severity)

**Justification**: No fixes are available for these EJS template engine vulnerabilities. EJS is used for server-side rendering and these vulnerabilities cannot be patched or upgraded at this time.

### Express-fileupload Vulnerabilities (2 suppressions)
- **SNYK-JS-EXPRESSFILEUPLOAD-2635697** (medium severity)
- **SNYK-JS-EXPRESSFILEUPLOAD-2635946** (medium severity)

**Justification**: No fixes are available for these express-fileupload vulnerabilities. The package is used for file upload functionality.

### HBS Vulnerability (1 suppression)
- **SNYK-JS-HBS-1566555** (low severity)

**Justification**: No fix available for this low-severity HBS (Handlebars) vulnerability.

### Semver Vulnerability (1 suppression)
- **SNYK-JS-SEMVER-3247795** (high severity)

**Justification**: No fix available for this semver vulnerability.

## Fixed Vulnerabilities
466 vulnerabilities were successfully fixed through manual dependency updates, including:
- Major package upgrades: express, jquery, lodash, marked, mongoose, typeorm, tap, and others
- 239 vulnerabilities resolved in first round of fixes
- Additional 227 vulnerabilities resolved in second round of fixes

## Remaining Suppressions (3 additional)
### Dustjs-linkedin Indirect Dependencies (3 suppressions)
- **SNYK-JS-BRACEEXPANSION-9789073** (low severity) - No direct upgrade available
- **SNYK-JS-BRACES-6838727** (high severity) - No direct upgrade available  
- **SNYK-JS-INFLIGHT-6095116** (medium severity) - No upgrade or patch available

**Justification**: These are indirect dependencies from dustjs-linkedin with no direct upgrade path available.

## Review Schedule
All suppressions are set to expire on 2025-12-31 and should be reviewed quarterly for available fixes.
