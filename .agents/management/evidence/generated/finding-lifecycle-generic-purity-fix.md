# Finding Lifecycle Generic Purity & Schema Validation Fix

**Date:** 2026-05-19
**Author:** Qoder (automated governance)
**Branch:** main
**Status:** Complete

## Problem

The agent-harness source repo contained AvaX-specific runtime composition decisions,
non-SHA fingerprints, and legacy severity values in the finding decisions registry.
The validator was too permissive, accepting these non-conforming values.

## Changes Made

### 1. finding-decisions.json — AvaX Decisions Removed

- **Before:** 177 decisions, all AvaX-specific with `avax:` prefixed fingerprints and
  `critical`/`high`/`medium`/`low` severity values
- **After:** 3 generic test/demo decisions only
  - `FD-20260519-001`: mock-scanner → FIXED (RED)
  - `FD-20260519-002`: mock-linter → FALSE_POSITIVE (INFO)
  - `FD-20260519-003`: mock-scanner → ACCEPTED_EXCEPTION (YELLOW)
- All `findingFingerprint` values are real SHA-256 64-char hex strings
- All `decisionSeverity` values use only RED/YELLOW/INFO/GREEN

### 2. finding_decisions.py — Strict Schema Validation

- Removed legacy decision types from `VALID_DECISIONS`:
  `INFO_ALLOWED`, `YELLOW_ACCEPTED`, `YELLOW_DEFERRED`
- Removed legacy severity values from `VALID_DECISION_SEVERITIES`:
  `critical`, `high`, `medium`, `low`, `info`
- Hardened fingerprint validation: only SHA-256 hex (64 lowercase chars) accepted.
  Removed `avax:` prefix and generic `:` format bypasses.

### 3. finding-decision.schema.json — Schema Alignment

- `findingFingerprint`: now requires `minLength: 64`, `maxLength: 64`,
  pattern `^[a-f0-9]{64}$`
- `decisionSeverity` enum: reduced to `["RED", "YELLOW", "INFO", "GREEN"]`
- `decision` enum: removed `INFO_ALLOWED`, `YELLOW_ACCEPTED`, `YELLOW_DEFERRED`

### 4. finding-lifecycle-test.sh — New Tests

Added Test 6b (Strict SHA-256 Fingerprint Enforcement) and Test 6c
(Strict decisionSeverity Enforcement):
- Rejects `avax:` style fingerprints → exit 2
- Rejects short non-SHA fingerprints → exit 2
- Rejects `critical` severity → exit 2
- Rejects `high` severity → exit 2

## Validation Results

### Before Fix
```
Registry: 177 decisions
Fingerprints: 177 with avax: prefix (non-SHA)
Severities: 177 with critical/high/medium/low (non-conforming)
Validator: GREEN (too permissive — accepted non-SHA and legacy severity)
```

### After Fix
```
Registry: 3 decisions (generic test/demo only)
Fingerprints: 3/3 real SHA-256 (64-char hex)
Severities: 1 RED, 1 INFO, 1 YELLOW (all conforming)
Validator: GREEN: Registry valid (3 decisions, all active)
```

### Test Results
- finding_decisions.py validate: **GREEN** (exit 0)
- finding-lifecycle-test.sh: **21/21 PASS** (GREEN)
- pilot-matrix.sh: **5/5 PASS** (GREEN)
- release-readiness.sh: Finding Lifecycle section (Section 13): **4/4 PASS**

## Remaining YELLOW Decisions

| ID | Tool | Decision | Severity | Expiry |
|---|---|---|---|---|
| FD-20260519-003 | mock-scanner | ACCEPTED_EXCEPTION | YELLOW | 2027-01-01T00:00:00Z |

## Files Modified

1. `.agents/management/evidence/indexes/finding-decisions.json` — replaced entirely
2. `.agents/skills/bin/finding_decisions.py` — hardened validation
3. `.agents/config/schemas/finding-decision.schema.json` — strict schema
4. `tests/finding-lifecycle-test.sh` — added Tests 6b and 6c
