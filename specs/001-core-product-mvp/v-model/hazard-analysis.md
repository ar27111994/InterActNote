# Hazard Analysis (FMEA): Core Product MVP

**Feature Branch**: `001-core-product-mvp`
**Created**: 2026-04-07
**Status**: Draft
**Source**: `specs/001-core-product-mvp/v-model/system-design.md`
**Standard**: General-Purpose FMEA

## Overview

This document presents the Failure Mode and Effects Analysis (FMEA) for Core Product MVP. Every system component (`SYS-NNN`) from `system-design.md` is assessed for potential failure modes across the operational states defined in the system design. Each hazard receives a unique `HAZ-NNN` identifier and is linked to risk control measures (`REQ-NNN` / `SYS-NNN`), enabling the traceability chain: Hazard → Mitigation → Requirement → Test Case (Matrix H).

## ID Schema

- **Hazard ID**: `HAZ-{NNN}` — 3-digit zero-padded, sequential (HAZ-001, HAZ-002, ...)
- **ID Lineage**: From `HAZ-001`, read the Mitigation column to find `REQ-NNN` / `SYS-NNN`. Consult `traceability-matrix.md` (Matrix H) for the full chain to verification test cases.

## Risk Matrix Definition

### Severity Scale

| Level | Definition |
|-------|-----------|
| Catastrophic | Death or permanent injury; complete system destruction |
| Critical | Severe injury or major system damage; immediate intervention required |
| Serious | Moderate injury or significant degradation; medical attention needed |
| Minor | Slight injury or minor degradation; first aid sufficient |
| Negligible | No injury; cosmetic or inconvenience-level impact |

### Likelihood Scale

| Level | Definition |
|-------|-----------|
| Frequent | Likely to occur often; continuously experienced |
| Probable | Will occur several times; expected to occur |
| Occasional | Likely to occur sometime; can reasonably be expected |
| Remote | Unlikely but possible; could occur in the life of the system |
| Improbable | So unlikely it can be assumed it will not occur |

### Risk Matrix (Severity × Likelihood)

| | Frequent | Probable | Occasional | Remote | Improbable |
|---|---|---|---|---|---|
| **Catastrophic** | Unacceptable | Unacceptable | Unacceptable | Undesirable | Undesirable |
| **Critical** | Unacceptable | Unacceptable | Undesirable | Undesirable | Tolerable |
| **Serious** | Unacceptable | Undesirable | Undesirable | Tolerable | Tolerable |
| **Minor** | Undesirable | Tolerable | Tolerable | Acceptable | Acceptable |
| **Negligible** | Tolerable | Acceptable | Acceptable | Acceptable | Acceptable |

## Operational States Reference

| State | Description | Source |
|-------|------------|--------|
| NORMAL | Implicit default state (no operational states defined in system-design.md) | Implicit |

⚠️ No operational states defined in system-design.md — using implicit NORMAL state. Consider adding operational states to your system design for more thorough hazard analysis.

## Hazard Register (FMEA)

| HAZ ID | Component | Failure Mode | Operational State | Effect | Severity | Likelihood | Risk Level | Mitigation | Residual Risk |
|--------|-----------|-------------|-------------------|--------|----------|-----------|------------|------------|---------------|
| HAZ-001 | SYS-001 | Overlay orchestration does not restore a matched-call session after the app process was killed or restarted by the OS. | NORMAL | Incoming or outgoing call context is missing, so the user answers without notes and may miss critical relationship guidance. | Serious | Occasional | Undesirable | REQ-001, REQ-003, REQ-015, REQ-NF-001, SYS-004 | Tolerable with process-recovery checks and notification fallback. |
| HAZ-002 | SYS-002 | Dropped-call draft autosave or restore fails during the grace-period workflow. | NORMAL | Post-call note text is lost or restored incompletely, causing irreversible context loss after hang-up. | Serious | Occasional | Undesirable | REQ-011, REQ-012, REQ-021, REQ-NF-005, SYS-012 | Tolerable with local draft journaling and restore validation. |
| HAZ-003 | SYS-003 | Account export, deletion, or recovery runs against the wrong active account context. | NORMAL | A user may delete or export another account scope, or lose access to their own data-management controls. | Critical | Remote | Undesirable | REQ-034, REQ-035, REQ-036, REQ-079, REQ-CN-013, SYS-014 | Tolerable with single-user session binding and re-auth confirmation. |
| HAZ-004 | SYS-004 | Permission and capability evaluation marks a denied or unsupported Android feature as available. | NORMAL | Overlay, call-log, or recording actions fail at runtime after the UI implied they were safe to use. | Serious | Occasional | Undesirable | REQ-030, REQ-031, REQ-032, REQ-061, REQ-CN-005, REQ-CN-012 | Tolerable with explicit degraded-mode routing and visible rationale states. |
| HAZ-005 | SYS-005 | Contact workspace aggregation composes notes, recordings, or call history for the wrong contact. | NORMAL | The user sees another contact's private relationship context and may act on incorrect or sensitive data. | Critical | Remote | Undesirable | REQ-037, REQ-038, REQ-041, REQ-044, SYS-010 | Tolerable with contact-identity reconciliation before render. |
| HAZ-006 | SYS-006 | Reminder scheduling fails to persist or re-register pending reminders after reboot or process recovery. | NORMAL | The user misses a promised follow-up reminder and loses trust in reminder commitments tied to notes. | Serious | Occasional | Undesirable | REQ-045, REQ-048, REQ-049, REQ-050, REQ-NF-007, SYS-013 | Tolerable with boot-time replay and schedule integrity checks. |
| HAZ-007 | SYS-007 | Call-history filtering or note-badge resolution hides actionable calls that actually have notes. | NORMAL | Follow-up calls appear lower priority, causing delayed callbacks or missed contact context during review. | Minor | Probable | Tolerable | REQ-052, REQ-053, REQ-055, REQ-056, SYS-010 | Acceptable with cached badge recomputation and filter-reset affordances. |
| HAZ-008 | SYS-008 | Recording capability detection or start/stop control reports success when the device path cannot produce a usable recording. | NORMAL | The user believes a call was captured, but no valid recording exists or speakerphone safeguards were skipped. | Serious | Occasional | Undesirable | REQ-057, REQ-058, REQ-060, REQ-061, REQ-062, REQ-CN-005 | Tolerable with capability gating, status verification, and disabled unsupported controls. |
| HAZ-009 | SYS-009 | Persisted settings revert to stale defaults after restart, especially for grace period, DND override, and storage warnings. | NORMAL | Overlay timing or suppression behavior violates the user's last known safety and preference choices. | Serious | Remote | Tolerable | REQ-066, REQ-068, REQ-069, REQ-070, REQ-073 | Acceptable with atomic preference snapshots and startup validation. |
| HAZ-010 | SYS-010 | Number normalization or caller matching resolves a live call to the wrong contact. | NORMAL | Notes for one person are shown during another person's call, creating privacy leakage and wrong-call decisions. | Critical | Remote | Undesirable | REQ-001, REQ-014, REQ-075, REQ-NF-004, REQ-CN-001 | Tolerable with strict E.164 normalization and unknown-caller fallback. |
| HAZ-011 | SYS-011 | Entitlement enforcement produces a false allow or false block for notes, reminders, recordings, or tags. | NORMAL | Free-tier users may bypass limits or paid users may be blocked from permitted workflows at decision time. | Serious | Remote | Tolerable | REQ-027, REQ-042, REQ-043, REQ-051, REQ-067, REQ-NF-006, REQ-CN-002, REQ-CN-003 | Acceptable with cached snapshot validation and local threshold cross-checks. |
| HAZ-012 | SYS-012 | Offline sync queue drops, duplicates, or replays local mutations incorrectly after a cloud outage. | NORMAL | Notes, reminders, recordings, exports, or deletions diverge between local and cloud state, leaving unresolved data integrity gaps. | Critical | Occasional | Undesirable | REQ-033, REQ-035, REQ-036, REQ-063, REQ-074, REQ-NF-009, REQ-CN-006 | Tolerable with durable queue records, replay idempotency, and local-only status tracking. |
| HAZ-013 | SYS-013 | Notification channels are missing or dispatch fails for dropped-call prompts and reminders. | NORMAL | The user never receives the required follow-up prompt or reminder alert after relying on the app to surface it. | Serious | Occasional | Undesirable | REQ-013, REQ-048, REQ-050, REQ-CN-007, SYS-015 | Tolerable with channel preflight checks and retryable dispatch fallback. |
| HAZ-014 | SYS-014 | App-lock, biometric, PIN, or recovery protection fails to balance access recovery and destructive-flow protection. | NORMAL | A legitimate user may be locked out of the main UI, or destructive account actions may execute without strong enough verification. | Critical | Remote | Undesirable | REQ-071, REQ-072, REQ-080, REQ-081, SYS-003 | Tolerable with layered recovery plus explicit destructive-action re-authentication. |
| HAZ-015 | SYS-015 | Warning and limitation messaging is not rendered for unsupported recording, local-only sync, or account-data actions. | NORMAL | The user assumes an operation succeeded even though the system is degraded, unsupported, or still pending. | Serious | Remote | Tolerable | REQ-047, REQ-061, REQ-066, REQ-CN-005, SYS-012 | Acceptable with simplified fallback copy and mandatory error surfaces. |
| HAZ-016 | SYS-001 / ARCH-002 | Overlay session coordination races a call-waiting or simultaneous-call switch event and leaves the previous caller active. | NORMAL | The overlay shows notes for the wrong caller during multi-call handling, creating privacy leakage and wrong in-call decisions. | Critical | Occasional | Undesirable | REQ-076, REQ-077, SYS-001, SYS-010 | Tolerable with serialized caller-context transitions and switch acknowledgement. |
| HAZ-017 | SYS-006 / SYS-013 / ARCH-011 | Notification dispatch registers reminder or dropped-call delivery before channel readiness or reboot restoration is confirmed. | NORMAL | Reminder and dropped-call notifications silently disappear after restart or first use even though scheduling appeared successful. | Serious | Occasional | Undesirable | REQ-013, REQ-048, REQ-050, REQ-CN-007, SYS-013 | Tolerable with channel-exists prechecks and post-registration verification. |
| HAZ-018 | SYS-012 / SYS-003 / ARCH-017 | Sync queue replay resumes after sign-out, account deletion, or account switching with stale user identity attached. | NORMAL | Deferred note, upload, export, or delete operations apply to the wrong user scope and corrupt account isolation. | Critical | Remote | Undesirable | REQ-033, REQ-035, REQ-079, REQ-CN-013, SYS-003, SYS-012 | Tolerable with queue scoping by authenticated user and queue purge on session change. |

## Progressive Deepening (Architecture-Level)

Architecture-level hazards were identified and appended as HAZ-016 through HAZ-018 for caller-switch race handling, notification channel/dispatch ordering, and stale-user sync replay.

## Coverage Summary

| Metric | Count |
|--------|-------|
| Total System Components (SYS) | 15 |
| Components with ≥1 HAZ | 15 / 15 (100%) |
| Total Hazards (HAZ) | 18 |
| System-level hazards | 15 |
| Architecture-level hazards | 3 (progressive deepening) |

### Severity Distribution

| Severity | Count | Percentage |
|----------|-------|------------|
| Catastrophic | 0 | 0% |
| Critical | 7 | 38.9% |
| Serious | 10 | 55.6% |
| Minor | 1 | 5.6% |
| Negligible | 0 | 0% |

### Risk Level Distribution

| Risk Level | Count | Percentage |
|------------|-------|------------|
| Unacceptable | 0 | 0% |
| Undesirable | 14 | 77.8% |
| Tolerable | 4 | 22.2% |
| Acceptable | 0 | 0% |

### Operational State Distribution

| State | Hazard Count |
|-------|-------------|
| NORMAL | 18 |
| ALL | 0 |

## Uncovered Components

None — full coverage achieved.
