# Follow-Up Memo: IBM i Security & Resiliency Review — Meridian Health

**Date:** 2026-07-28
**Attendees:** Dana Whitfield (Account Lead, us), Marcus Ilic (Solutions Engineer, us), Priya Nandakumar (VP Infrastructure, Meridian Health), Tom Baugher (IBM i Systems Manager, Meridian Health)

---

## 1. Meeting Summary

Meridian Health's infrastructure team met with our account team for a review
of their IBM i (AS/400) environment's security posture and disaster-recovery
readiness. The meeting was prompted by an internal audit finding gaps in
patch cadence and a board-level directive to reassess ransomware
preparedness following an incident at a peer hospital system. Meridian is
evaluating whether to expand our engagement to include a formal HA/DR
assessment; no commitment was made in the meeting, but the tone was urgent
and receptive.

## 2. Key Discussion Points

- **Patch and vulnerability management**: Meridian's IBM i partitions are
  running PTF levels 8–14 months behind current, flagged in their Q2 internal
  audit. Tom noted patching is deprioritized because their change window
  requires a full downtime cycle they've struggled to schedule.
- **Ransomware preparedness**: Priya raised specific concern about backup
  immutability — Meridian's current IBM i backups are replicated but not
  air-gapped or immutable, meaning a compromised admin credential could reach
  the backup copies. This was the most emphasized concern in the meeting.
- **HA/DR posture**: Their DR plan assumes a 24-hour RTO, but it hasn't been
  tested in over 18 months. Tom acknowledged the last test uncovered
  replication lag issues that were never fully resolved.
- **Competitive context**: Priya mentioned they are also getting a pitch from
  a competing MSP that is positioning around "zero-trust IBM i" — she asked
  whether our offering includes anything comparable.
- **Budget and timing**: Priya indicated a security/resiliency budget line
  exists for the current fiscal year but needs board sign-off; she wants a
  proposal in hand before the next board meeting in five weeks.

## 3. Relevant Market Context

- **Ransomware attack on a peer regional hospital system** (Healthcare IT
  Security Bulletin, 2026-07-15) — A mid-sized hospital network in the same
  region disclosed a ransomware incident in which attackers reached backup
  infrastructure because backups were replicated but not immutable,
  resulting in a multi-week recovery. This is directly relevant: it is the
  same backup-immutability gap Priya raised as her top concern, and it is
  very likely the peer incident that prompted Meridian's board directive in
  the first place.
- **New IBM i ransomware-resilience compliance guidance** (IBM i Security
  Advisory Group, 2026-07-10) — Updated guidance recommending immutable,
  air-gapped backup copies for IBM i environments handling regulated health
  data, with an informal expectation that healthcare IT audits will begin
  checking for it. Relevant because it gives Meridian's board a concrete,
  externally validated reason to fund the fix Priya already flagged as a gap.

*(Excluded: a signal on general cloud-storage pricing trends and a signal on
an unrelated ERP vendor's product launch were reviewed and excluded — neither
connects to a topic discussed in this meeting.)*

## 4. Business Impact

Meridian's stated urgency is real and externally reinforced, not just
internally generated: the peer-hospital ransomware incident and the new
compliance guidance both point at the exact same gap — non-immutable
backups — that Priya independently identified as her top concern. That
alignment significantly increases the odds of near-term budget approval, but
it also means Meridian is likely to hear the same framing from the competing
MSP, so a fast, specific proposal has real competitive value. The 5-week
window to the board meeting is a hard external deadline, not a soft one.

## 5. Recommended Actions

- Propose a formal HA/DR and backup-immutability assessment, **explicitly
  scoped to the ransomware-backup gap** — the peer-hospital incident and the
  new compliance guidance both justify leading with this as the centerpiece
  of the proposal rather than a broader, more generic security review. This
  is a change from our default proposal structure: the market context
  supports front-loading the immutable-backup remediation as the
  headline recommendation, both because it directly answers the concern
  Priya raised and because it gives the board an external, non-negotiable
  reason to fund it now rather than in a future cycle.
- Given the five-week board deadline, compress our normal proposal timeline
  and deliver a draft scope and budget-ready summary within two weeks rather
  than our standard four, so Meridian has time to socialize it internally
  before the board meeting.
- Address the competitive "zero-trust IBM i" question directly in the
  proposal rather than waiting for it to resurface — position our
  immutable-backup and patch-cadence remediation as functionally equivalent
  to what the competing MSP is pitching, using the same peer-incident and
  compliance-guidance context to differentiate on urgency and evidence
  rather than terminology.

## 6. Owners and Timelines

| Next Step | Owner | Timeline |
|---|---|---|
| Draft HA/DR + backup-immutability assessment proposal, scoped per Section 5 | Dana Whitfield | Within 2 weeks (2026-08-11) |
| Pull current PTF levels and patch history for the proposal's baseline section | Marcus Ilic | Within 1 week (2026-08-04) |
| Confirm internal budget-approval process and share board meeting date/format | Priya Nandakumar (Meridian) | Before next check-in (2026-08-04) |
| Provide last DR test results and replication-lag findings for reference | Tom Baugher (Meridian) | Within 1 week (2026-08-04) |
| Internal review of draft proposal before sending to Meridian | Dana Whitfield + Marcus Ilic | 2026-08-13 (TBD — pending draft completion) |
