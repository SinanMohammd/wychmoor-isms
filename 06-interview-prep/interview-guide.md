# Interview Guide: How to Talk About This Project

Use this to practise explaining the project. Answers point to the artefact that backs them up, so you can show evidence rather than just describe it.

## 60-second pitch

> "I designed the core of an ISO 27001:2022 ISMS for a fictional 250-person UK SaaS company hosted on AWS and Microsoft 365. I defined context and scope, wrote a scenario-based 5x5 risk methodology with acceptance criteria, built a 20-risk register with treatment plans, and produced a Statement of Applicability covering all 93 Annex A controls, each linked to the risks that justify it. I also wrote the top-level and three topic-specific policies and a risk-based internal audit programme with a first audit plan. It's a documentation and design exercise, not a certified implementation, and I keep a log of every assumption I made."

Always state plainly that it is fictional and not audited. Interviewers respect that honesty, and it protects your credibility.

## Likely questions

| Question | Key points in your answer | Artefact |
|---|---|---|
| What changed from ISO 27001:2013 to 2022? | Annex A went from 114 controls in 14 domains to 93 in 4 themes (Organizational 37, People 8, Physical 14, Technological 34). 11 new controls, including 5.7 Threat intelligence, 5.23 Cloud services, 5.30 ICT readiness for BC, 7.4 Physical security monitoring, 8.9 Configuration management, 8.10 Information deletion, 8.11 Data masking, 8.12 DLP, 8.16 Monitoring, 8.23 Web filtering, 8.28 Secure coding. Clause changes include 6.3 Planning of changes and a stronger emphasis on processes (4.4) | SoA |
| What's the difference between the SoA and the risk treatment plan? | The SoA lists every Annex A control, whether it is applicable, why, and its status. The RTP lists actions, owners and dates to treat specific risks. Both are required (6.1.3 d and e) | SoA, risk register |
| Walk me through your risk methodology. | Scenario-based; L x I on 5-point scales; impact uses the highest of five categories; four bands with named acceptance authorities; "inherent" means with existing controls, stated explicitly for consistency | Methodology |
| Why did you exclude 8.30? | No outsourced development; all code is written in-house. The exclusion is re-assessed if that changes. Exclusions need a justification in the SoA | SoA |
| How do you choose controls: from Annex A or from risks? | From risks first. Annex A is then used as a cross-check that nothing necessary was missed (6.1.3 c). Some controls are justified by legal or contractual needs, not only by risk | SoA justification column |
| Give an example of accepting a risk. | R18 DDoS: score 8 (Medium). CloudFront and Shield Standard are in place; Shield Advanced costs about $3,000 a month plus usage, which is not justified at the current threat level. Accepted with a documented trigger for review | Risk register |
| How would you make internal audit independent in a small company? | Auditors cannot audit their own work: use an external Lead Auditor for the core clauses and cross-department trained auditors for technical areas | Audit programme A2 |
| What's the difference between a major and minor nonconformity? | Major: a requirement is not met at all, or there is a systemic failure. Minor: an isolated lapse. Give the leaver-access worked example | Audit programme Part D |
| How does the ISMS handle AI risk? | R15 shadow AI; AUP section on generative AI; links to ISO/IEC 42001 for a full AI management system | AUP section 4 |
| What are the processor breach obligations? | Processor notifies the controller without undue delay (Art. 33(2)); the controller has 72 hours to tell the ICO. Wychmoor's DPA commits to 48 hours so customers can meet their deadline | Incident policy section 6 |

## Questions to ask yourself before an interview

- Can I explain each High risk without looking at the spreadsheet?
- Can I name which risk justifies any given control in the SoA?
- Can I explain why I chose a scenario-based method over an asset-based one?

## Verify before quoting

AWS Shield Advanced pricing and Microsoft 365 licensing details change. Check current figures before quoting them in an interview.
