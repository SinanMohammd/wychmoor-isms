# Information Security Incident Management Policy

| Document ID | WYM-ISMS-POL-04 |
|---|---|
| Version | 0.1 DRAFT |
| Owner | Head of Security & Compliance |
| Approver | ISMS Steering Group |
| ISO/IEC 27001:2022 Annex A | 5.5, 5.24, 5.25, 5.26, 5.27, 5.28, 6.8 |
| Related risks | R10, R14 |
| Informed by | ISO/IEC 27035, NIST SP 800-61 (incident handling lifecycle) |
| Classification | Internal |

> **Fictional scenario.** Portfolio artefact for Wychmoor Ltd (fictional).

## 1. Definitions

- **Information security event:** an occurrence that *may* indicate a breach of policy or a control failure (for example, an alert, or a suspicious email).
- **Information security incident:** one or more events that are *likely* to compromise operations or threaten information security.
- **Personal data breach:** a security breach leading to the accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data (UK GDPR Art. 4(12)).

## 2. Reporting (A.6.8)

Everyone must report suspected events **immediately** through:
- Slack **#security-incident** (monitored in business hours), or
- **security@wychmoor.example** / Outlook **Report** button for phishing, or
- out of hours: the PagerDuty security on-call number on the intranet.

Do not investigate yourself, delete evidence or contact the attacker.

## 3. Roles

| Role | Responsibility |
|---|---|
| Incident Manager (Head of Security & Compliance, or on-call deputy) | Owns the incident; coordinates response; decides severity |
| Technical leads (Platform, IT Ops, Engineering) | Containment, eradication, recovery |
| DPO / Head of Legal & Compliance | Personal data breach assessment; ICO and customer notifications |
| Communications lead (CMO) | Customer and public communications, as approved |
| Executive sponsor (CTO) | Decisions on business impact; escalation to CEO for Critical incidents |

## 4. Severity (A.5.25)

| Severity | Criteria (any one) | Response target | Escalation |
|---|---|---|---|
| **SEV1 Critical** | Confirmed breach of Restricted data; production down > 1 hour; ransomware | Respond within 15 minutes, 24/7 | CEO, Board; consider external IR retainer |
| **SEV2 High** | Suspected data breach; compromised privileged account; malware on multiple devices | Within 1 hour, 24/7 | CTO |
| **SEV3 Medium** | Single compromised user account; malware contained on one device; policy breach with data exposure | Within 4 business hours | Head of Security & Compliance |
| **SEV4 Low** | Phishing reported and not clicked; minor policy breach with no data exposure | Within 1 business day | Logged only |

## 5. Response lifecycle (A.5.26)

1. **Detect and report:** event logged in the incident tracker with a timestamp.
2. **Triage and classify:** confirm it is an incident; assign severity and Incident Manager.
3. **Contain:** limit damage (for example, disable the account, isolate the device through Defender, revoke tokens, block the IP in WAF).
4. **Eradicate:** remove the cause (malware, persistence, vulnerable configuration).
5. **Recover:** restore services from known-good state; monitor for recurrence.
6. **Post-incident review:** see section 7.

Playbooks (planned): Account compromise; Ransomware; Data breach / data exposure; Lost device; Cloud misconfiguration; DDoS.

## 6. Personal data breach and notifications

| Notification | Requirement | Owner |
|---|---|---|
| Customers (Wychmoor as processor) | Notify affected customers **without undue delay and within 48 hours** of becoming aware (contractual DPA term), so they can meet their own 72-hour duty | DPO |
| ICO (Wychmoor as controller, for example employee data) | Notify within **72 hours** of becoming aware unless unlikely to result in risk to individuals (UK GDPR Art. 33). Record all breaches, including those not reported | DPO |
| Individuals | Notify without undue delay if high risk (Art. 34) | DPO |
| Police / Action Fraud, NCSC | Where crime is suspected or for significant cyber incidents (voluntary for NCSC) | Incident Manager |
| Cyber insurer | Per policy terms, usually as soon as practicable | CFO |

## 7. Learning from incidents (A.5.27)

A blameless post-incident review is completed within **10 working days** for every SEV1 to SEV3 incident. It covers the timeline, root cause, what worked, what did not, and corrective actions with owners. Actions are tracked to closure, and trends are reported to management review. Risks are re-assessed where relevant.

## 8. Evidence (A.5.28)

Where legal action or disciplinary action is possible, evidence is preserved: logs exported with hashes, device images taken before rebuild, and chain of custody recorded. Get advice from Legal before collecting evidence from personal devices.

## 9. Testing

The incident response process is tested by an **annual tabletop exercise**, using a realistic scenario (for example, ransomware or a cloud data exposure). Results are recorded as an improvement input.
