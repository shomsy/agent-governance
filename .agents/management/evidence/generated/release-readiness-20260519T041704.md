# Release Readiness Report

**Timestamp:** 20260519T041704
**Status:** RED

## Summary

- Total: 43
- Passed: 36
- Failed: 4
- Warnings: 6

## Blocking Failures

- verify-governance.sh: exit_code=14, output=🔍 [KERNEL] Verifying Agent Harness Governance at /home/shomsy/projects/agent-harness...
🔍 [KERNEL] Checking Anti-Bloat Policy...
✅ [KERNEL] Anti-Bloat Gates Passed.
🔍 [KERNEL] Detecting Orphan/Noise E
- leakage-scan: api-service-20260519T041705 (nodejs): exit_code=1, output==============================================
PROFILE LEAKAGE SCANNER v2
=============================================
Pilot:   /tmp/agent-harness-pilot-matrix/api-service-20260519T041705/
Language: n
- leakage-scan: clean-empty-repo-20260519T041705 (unknown): exit_code=1, output==============================================
PROFILE LEAKAGE SCANNER v2
=============================================
Pilot:   /tmp/agent-harness-pilot-matrix/clean-empty-repo-20260519T041705/
Langua
- leakage-scan: node-cli-20260519T041705 (nodejs): exit_code=1, output==============================================
PROFILE LEAKAGE SCANNER v2
=============================================
Pilot:   /tmp/agent-harness-pilot-matrix/node-cli-20260519T041705/
Language: node
