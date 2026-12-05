# Statement of Applicability (Markdown view of WYM-ISMS-SOA-01 v0.1 DRAFT)

> FICTIONAL SCENARIO - Wychmoor Ltd is not a real company. Portfolio artefact, not an audited implementation. Status reflects the fictional baseline gap assessment.

Source of truth: [`statement-of-applicability.xlsx`](statement-of-applicability.xlsx).

## Summary

| Theme | Controls | Implemented | Partial | Planned | Excluded |
|---|---|---|---|---|---|
| Organizational | 37 | 1 | 21 | 15 | 0 |
| People | 8 | 4 | 4 | 0 | 0 |
| Physical | 14 | 8 | 6 | 0 | 0 |
| Technological | 34 | 6 | 19 | 8 | 1 |
| **Total** | **93** | **19** | **50** | **23** | **1** |

## Controls

| Control | Title | Applicable | Justification | Risks | Status | Notes |
|---|---|---|---|---|---|---|
| 5.1 | Policies for information security | Yes | BP, CO | - | Partially implemented | Top-level Information Security Policy drafted (04-policies/01); topic-specific policies being approved by the ISMS Steering Group. |
| 5.2 | Information security roles and responsibilities | Yes | RA, BP | R16 | Partially implemented | Roles defined in the Information Security Policy and RACI; deputies for key roles still to be named. |
| 5.3 | Segregation of duties | Yes | BP | - | Partially implemented | Pull request approver must differ from author; finance payment approval separated. Not yet applied to AWS admin roles. |
| 5.4 | Management responsibilities | Yes | BP | - | Partially implemented | Managers responsible for ensuring their teams complete training and follow policies; tracked from next training cycle. |
| 5.5 | Contact with authorities | Yes | LR | - | Partially implemented | ICO contact route via DPO documented; Action Fraud and NCSC reporting to be added to incident playbook. |
| 5.6 | Contact with special interest groups | Yes | BP | - | Implemented | Security team members of the NCSC CiSP community and a local ISSA chapter. |
| 5.7 | Threat intelligence | Yes | RA, BP | - | Not implemented (planned) | Planned: consume NCSC and AWS security bulletins and vendor advisories; monthly threat summary to Steering Group. |
| 5.8 | Information security in project management | Yes | BP | - | Not implemented (planned) | Planned: security checkpoint in product discovery and project templates. |
| 5.9 | Inventory of information and other associated assets | Yes | RA, BP | - | Partially implemented | Device inventory in Intune and AWS resource tags exist; information asset register with owners in progress. |
| 5.10 | Acceptable use of information and other associated assets | Yes | RA | R15 | Partially implemented | Acceptable Use Policy drafted including generative AI rules (R15); staff acknowledgement pending. |
| 5.11 | Return of assets | Yes | RA | R05 | Partially implemented | Laptops collected at exit; checklist not consistently completed (R05). |
| 5.12 | Classification of information | Yes | BP, CO | - | Not implemented (planned) | Planned: four-level scheme (Public, Internal, Confidential, Restricted) defined in Information Security Policy. |
| 5.13 | Labelling of information | Yes | BP | - | Not implemented (planned) | Planned: Microsoft Purview sensitivity labels aligned to the classification scheme. |
| 5.14 | Information transfer | Yes | RA, CO | R15 | Partially implemented | TLS 1.2+ for all customer data in transit; rules for email and file sharing to be added to AUP (R15). |
| 5.15 | Access control | Yes | RA | R04, R12 | Partially implemented | Access Control Policy drafted (04-policies/02); least privilege not yet enforced in AWS and support tooling (R04, R12). |
| 5.16 | Identity management | Yes | RA | R05 | Partially implemented | Entra ID is the identity provider; several SaaS apps still use local accounts (R05). |
| 5.17 | Authentication information | Yes | RA | R02 | Partially implemented | Password and MFA standards defined; legacy authentication not yet blocked (R02). |
| 5.18 | Access rights | Yes | RA | R04, R05 | Not implemented (planned) | Planned: role-based provisioning and quarterly access reviews for critical systems (R04, R05). |
| 5.19 | Information security in supplier relationships | Yes | RA, CO | R07 | Not implemented (planned) | Planned: supplier security policy and risk tiering (R07). |
| 5.20 | Addressing information security within supplier agreements | Yes | RA, LR | R07 | Partially implemented | DPAs with major sub-processors; security clauses not standardised (R07). |
| 5.21 | Managing information security in the ICT supply chain | Yes | RA | R07 | Not implemented (planned) | Planned: review of critical SaaS and cloud provider assurance reports (R07). |
| 5.22 | Monitoring, review and change management of supplier services | Yes | RA | R07 | Not implemented (planned) | Planned: annual review of Tier 1 suppliers (R07). |
| 5.23 | Information security for use of cloud services | Yes | RA, CO | R01 | Partially implemented | AWS shared responsibility understood; cloud security standard and configuration monitoring planned (R01). |
| 5.24 | Information security incident management planning and preparation | Yes | RA, LR | R14 | Partially implemented | Incident Management Policy drafted (04-policies/04); playbooks pending (R14). |
| 5.25 | Assessment and decision on information security events | Yes | RA | R10, R14 | Not implemented (planned) | Planned: severity matrix and triage process (R10, R14). |
| 5.26 | Response to information security incidents | Yes | RA, LR | R14 | Not implemented (planned) | Planned: playbooks for account compromise, ransomware and data breach (R14). |
| 5.27 | Learning from information security incidents | Yes | RA | R14 | Not implemented (planned) | Planned: post-incident reviews for all Medium+ incidents (R14). |
| 5.28 | Collection of evidence | Yes | RA, LR | R14 | Not implemented (planned) | Planned: evidence handling steps in incident playbooks (R14). |
| 5.29 | Information security during disruption | Yes | RA | R08 | Not implemented (planned) | Planned: security requirements in BC/DR plan (R08). |
| 5.30 | ICT readiness for business continuity | Yes | RA, CO | R08, R16 | Partially implemented | Multi-AZ deployment; DR plan untested; RTO/RPO not formally agreed (R08). |
| 5.31 | Legal, statutory, regulatory and contractual requirements | Yes | LR | R20 | Partially implemented | Legal register started: UK GDPR, DPA 2018, PECR, Computer Misuse Act, customer contracts (R20). |
| 5.32 | Intellectual property rights | Yes | LR | - | Partially implemented | Software licences managed via procurement; open-source licence checks planned with SCA (R06). |
| 5.33 | Protection of records | Yes | LR | R20 | Partially implemented | Retention schedule exists for HR and finance; product data retention not enforced (R20). |
| 5.34 | Privacy and protection of PII | Yes | LR, CO | R20 | Partially implemented | Part-time DPO, privacy notice and DPAs in place; RoPA out of date (R20). |
| 5.35 | Independent review of information security | Yes | BP, CO | - | Partially implemented | Annual external penetration test; certification audit planned. Internal audit programme defined (05-internal-audit). |
| 5.36 | Compliance with policies, rules and standards for information security | Yes | BP | - | Not implemented (planned) | Planned: compliance checks via internal audit and monthly control metrics. |
| 5.37 | Documented operating procedures | Yes | RA | R16 | Not implemented (planned) | Planned: runbooks for critical platform operations (R16). |
| 6.1 | Screening | Yes | RA, LR | - | Implemented | Right-to-work, reference and basic DBS checks for all hires, proportionate to role, under UK law. |
| 6.2 | Terms and conditions of employment | Yes | BP, LR | - | Implemented | Employment contracts include confidentiality and information security obligations. |
| 6.3 | Information security awareness, education and training | Yes | RA | R02, R15 | Partially implemented | Induction training exists; annual training and phishing simulations planned (R02, R15). |
| 6.4 | Disciplinary process | Yes | BP, LR | - | Implemented | HR disciplinary procedure covers breaches of information security policy. |
| 6.5 | Responsibilities after termination or change of employment | Yes | RA | R05 | Partially implemented | Confidentiality survives termination; leaver access removal not timely (R05). |
| 6.6 | Confidentiality or non-disclosure agreements | Yes | BP, CO | - | Implemented | NDAs for contractors and third parties; reviewed by Legal. |
| 6.7 | Remote working | Yes | RA | R11 | Partially implemented | Hybrid working; managed laptops with VPN-less Zero Trust access via Conditional Access planned (R11). |
| 6.8 | Information security event reporting | Yes | RA | R14 | Partially implemented | Staff report via #security Slack channel and security@ mailbox; not yet formalised (R14). |
| 7.1 | Physical security perimeters | Yes | RA | R17 | Implemented | Office perimeter managed by landlord; Wychmoor floor has badge access (R17). |
| 7.2 | Physical entry | Yes | RA | R17 | Implemented | Badge access; visitors signed in at reception and escorted (R17). |
| 7.3 | Securing offices, rooms and facilities | Yes | RA | R17 | Implemented | Meeting rooms and network cabinet room lockable (R17). |
| 7.4 | Physical security monitoring | Yes | BP | - | Partially implemented | Building CCTV operated by landlord; no Wychmoor-controlled monitoring of comms room. |
| 7.5 | Protecting against physical and environmental threats | Yes | BP | - | Implemented | Landlord provides fire detection and suppression; no production systems hosted on-premises. |
| 7.6 | Working in secure areas | Yes | BP | - | Partially implemented | Network cabinet room access limited to IT; access log not kept. |
| 7.7 | Clear desk and clear screen | Yes | RA | R17 | Partially implemented | Screen lock enforced via Intune after 5 minutes; clear desk guidance in AUP (R17). |
| 7.8 | Equipment siting and protection | Yes | BP | - | Implemented | Network equipment in locked cabinet; no on-premises servers. |
| 7.9 | Security of assets off-premises | Yes | RA | R11 | Partially implemented | Laptops encrypted and managed; encryption not universal (R11). |
| 7.10 | Storage media | Yes | RA | R11 | Partially implemented | USB storage blocked by Intune for most users; exceptions not reviewed (R11). |
| 7.11 | Supporting utilities | Yes | BP | - | Implemented | Office UPS for network equipment; production availability provided by AWS (shared responsibility). |
| 7.12 | Cabling security | Yes | BP | - | Implemented | Office cabling managed by landlord in enclosed risers; limited relevance as no production systems on-premises. |
| 7.13 | Equipment maintenance | Yes | BP | - | Implemented | Laptops under vendor warranty; maintenance through approved supplier. |
| 7.14 | Secure disposal or re-use of equipment | Yes | RA, LR | - | Partially implemented | Certified disposal supplier used; certificates of destruction not consistently retained. |
| 8.1 | User endpoint devices | Yes | RA | R03, R11 | Partially implemented | Intune-managed laptops with Defender for Endpoint; BitLocker and local admin gaps (R03, R11). |
| 8.2 | Privileged access rights | Yes | RA | R04 | Not implemented (planned) | Planned: SSO-based privileged access, break-glass process and quarterly reviews (R04). |
| 8.3 | Information access restriction | Yes | RA | R12 | Partially implemented | Application tenant isolation in place; support access too broad (R12). |
| 8.4 | Access to source code | Yes | RA | R13 | Partially implemented | Private GitHub org with SSO; secret scanning not enabled (R13). |
| 8.5 | Secure authentication | Yes | RA | R02, R04 | Partially implemented | MFA for all staff; phishing-resistant MFA for admins planned (R02, R04). |
| 8.6 | Capacity management | Yes | BP, CO | R18 | Implemented | AWS auto scaling and CloudWatch capacity alarms for production. |
| 8.7 | Protection against malware | Yes | RA | R02, R03 | Implemented | Defender for Endpoint and Defender for Office 365 on all managed devices and mailboxes (R02, R03). |
| 8.8 | Management of technical vulnerabilities | Yes | RA | R06 | Partially implemented | Annual pen test and OS patching via Intune; no SCA or defined patch SLAs (R06). |
| 8.9 | Configuration management | Yes | RA | R01 | Partially implemented | Terraform for infrastructure; no secure baselines or drift detection (R01). |
| 8.10 | Information deletion | Yes | LR, CO | R20 | Not implemented (planned) | Planned: product data deletion at contract end, per DPA (R20). |
| 8.11 | Data masking | Yes | RA | R12 | Not implemented (planned) | Planned: masking of sensitive fields in support views (R12). |
| 8.12 | Data leakage prevention | Yes | RA | R15 | Not implemented (planned) | Planned: Purview DLP policies for email and endpoints; AI tool controls (R15). |
| 8.13 | Information backup | Yes | RA, CO | R03, R08, R09 | Partially implemented | Daily automated snapshots; restore testing not performed (R09). |
| 8.14 | Redundancy of information processing facilities | Yes | RA, CO | R08 | Partially implemented | Multi-AZ in a single region; cross-region backups planned (R08). |
| 8.15 | Logging | Yes | RA | R10, R12 | Partially implemented | CloudTrail and M365 audit logs enabled; not centralised (R10). |
| 8.16 | Monitoring activities | Yes | RA | R01, R10 | Not implemented (planned) | Planned: SIEM with detection use cases (R10; see SOC & SIEM project). |
| 8.17 | Clock synchronization | Yes | BP | R10 | Implemented | AWS Time Sync Service for cloud resources; Windows time via Entra-joined devices. |
| 8.18 | Use of privileged utility programs | Yes | RA | R04 | Partially implemented | Admin tools restricted to IT; local admin rights too widespread (R03, R04). |
| 8.19 | Installation of software on operational systems | Yes | RA | R03 | Partially implemented | Production deployments via CI/CD only; endpoint software installation not restricted (R03). |
| 8.20 | Networks security | Yes | RA | R01, R18 | Partially implemented | VPC security groups defined in Terraform; no automated misconfiguration checks (R01, R18). |
| 8.21 | Security of network services | Yes | RA, CO | R18 | Implemented | CloudFront with AWS WAF managed rules; TLS enforced (R18). |
| 8.22 | Segregation of networks | Yes | BP | - | Implemented | Separate VPCs and AWS accounts for production and non-production; office network separate from guest Wi-Fi. |
| 8.23 | Web filtering | Yes | RA | R15 | Not implemented (planned) | Planned: Defender for Endpoint web content filtering, including unapproved AI tools (R15). |
| 8.24 | Use of cryptography | Yes | RA, CO | R13 | Partially implemented | Encryption at rest (KMS) and in transit (TLS 1.2+); secrets management and key rotation standard pending (R13). |
| 8.25 | Secure development life cycle | Yes | RA | R06, R19 | Partially implemented | PR review and CI tests; security activities not defined per SDLC phase (R06, R19). |
| 8.26 | Application security requirements | Yes | RA, CO | - | Not implemented (planned) | Planned: security requirements checklist based on OWASP ASVS Level 2. |
| 8.27 | Secure system architecture and engineering principles | Yes | BP | - | Not implemented (planned) | Planned: documented secure architecture principles and threat modelling for major features. |
| 8.28 | Secure coding | Yes | RA | R06, R13 | Partially implemented | Linting and code review; SAST, SCA and secret scanning planned (R06, R13). |
| 8.29 | Security testing in development and acceptance | Yes | RA, CO | R06 | Partially implemented | Annual external pen test; no security tests in CI (R06). |
| 8.30 | Outsourced development | No | - | - | Excluded | Excluded: all software development is performed by Wychmoor employees. No outsourced development. Re-assess if this changes. |
| 8.31 | Separation of development, test and production environments | Yes | RA | R19 | Implemented | Separate AWS accounts for dev, staging and production (R19). |
| 8.32 | Change management | Yes | RA | R19 | Partially implemented | PR-based change for application code; infrastructure and emergency changes informal (R19). |
| 8.33 | Test information | Yes | RA, LR | - | Partially implemented | Synthetic data used in staging; occasional production data copies not formally approved. |
| 8.34 | Protection of information systems during audit testing | Yes | BP | - | Partially implemented | Pen test rules of engagement agreed; general audit testing procedure planned. |
