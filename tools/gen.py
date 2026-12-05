import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule
from openpyxl.worksheet.datavalidation import DataValidation
from data import RISKS, SOA

# Usage: python tools/gen.py [output_dir]  (default: the repository root, which overwrites the committed outputs)
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for sub in ("02-risk-management", "03-statement-of-applicability"):
    os.makedirs(os.path.join(OUT, sub), exist_ok=True)
HDR = PatternFill("solid", fgColor="1F3864")
HF = Font(bold=True, color="FFFFFF")
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")
BAND_FILL = {"Low": "C6EFCE", "Medium": "FFEB9C", "High": "F8CBAD", "Critical": "FF7C80"}
DISCLAIMER = "FICTIONAL SCENARIO - Wychmoor Ltd is not a real company. Portfolio artefact, not an audited implementation."


def band(s):
    return "Low" if s <= 4 else "Medium" if s <= 9 else "High" if s <= 16 else "Critical"


def header(ws, row, cols, widths):
    for i, (c, w) in enumerate(zip(cols, widths), 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.fill, cell.font, cell.alignment, cell.border = HDR, HF, Alignment(wrap_text=True, vertical="center"), BORDER
        ws.column_dimensions[cell.column_letter].width = w


def band_formula(ref):
    return f'=IF({ref}<=4,"Low",IF({ref}<=9,"Medium",IF({ref}<=16,"High","Critical")))'


def add_band_cf(ws, rng):
    for b, col in BAND_FILL.items():
        ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[f'"{b}"'], fill=PatternFill("solid", fgColor=col)))


# ---------------- Risk register ----------------
wb = Workbook()
ws = wb.active
ws.title = "Risk Register"
ws["A1"] = "Wychmoor Ltd - Information Security Risk Register (WYM-ISMS-REG-01 v0.1 DRAFT)"
ws["A1"].font = Font(bold=True, size=14)
ws["A2"] = DISCLAIMER
ws["A2"].font = Font(italic=True, color="C00000")
cols = ["Risk ID", "Asset / process", "Threat", "Vulnerability", "Risk description", "Risk owner",
        "Inherent L", "Inherent I", "Inherent score", "Inherent rating", "Existing controls",
        "Treatment option", "Planned treatment actions", "Annex A controls", "Residual L (target)",
        "Residual I (target)", "Residual score", "Residual rating", "Target date", "Status"]
widths = [8, 26, 22, 34, 46, 22, 9, 9, 9, 11, 36, 11, 50, 18, 10, 10, 9, 11, 12, 10]
header(ws, 4, cols, widths)
for r, rk in enumerate(RISKS, 5):
    (rid, asset, threat, vuln, desc, owner, L, I, existing, treat, actions, annex, rL, rI, target, status) = rk
    vals = [rid, asset, threat, vuln, desc, owner, L, I, f"=G{r}*H{r}", band_formula(f"I{r}"), existing,
            treat, actions, annex, rL, rI, f"=O{r}*P{r}", band_formula(f"Q{r}"), target, status]
    for c, v in enumerate(vals, 1):
        cell = ws.cell(row=r, column=c, value=v)
        cell.alignment, cell.border = WRAP, BORDER
last = 4 + len(RISKS)
add_band_cf(ws, f"J5:J{last}")
add_band_cf(ws, f"R5:R{last}")
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", showErrorMessage=True)
ws.add_data_validation(dv)
for rng in (f"G5:H{last}", f"O5:P{last}"):
    dv.add(rng)
dv2 = DataValidation(type="list", formula1='"Treat,Accept,Avoid,Transfer"')
ws.add_data_validation(dv2)
dv2.add(f"L5:L{last}")
ws.freeze_panes = "B5"
ws.auto_filter.ref = f"A4:T{last}"

# Scales sheet
sc = wb.create_sheet("Scales & Criteria")
sc["A1"] = "Likelihood scale"
sc["A1"].font = Font(bold=True, size=12)
header(sc, 2, ["Score", "Level", "Description"], [8, 16, 90])
LIK = [(1, "Rare", "Not expected in the next 3 years; no known occurrences in the sector"),
       (2, "Unlikely", "Could occur within 3 years; has happened elsewhere in the sector"),
       (3, "Possible", "Could occur within 12 months; weaknesses known and threat active"),
       (4, "Likely", "Expected within 12 months; has happened to Wychmoor or close peers"),
       (5, "Almost certain", "Expected within 3 months or already occurring")]
for i, row in enumerate(LIK, 3):
    for c, v in enumerate(row, 1):
        sc.cell(row=i, column=c, value=v).border = BORDER
sc["A10"] = "Impact scale (use the highest applicable category)"
sc["A10"].font = Font(bold=True, size=12)
header(sc, 11, ["Score", "Level", "Financial", "Customer / contractual", "Legal / regulatory", "Operational", "Reputational"],
       [8, 16, 26, 32, 32, 30, 30])
IMP = [(1, "Negligible", "< £10k", "No customer impact", "No breach of obligations", "< 1 hour degradation", "No external awareness"),
       (2, "Minor", "£10k - £50k", "Single customer complaint", "Minor breach, no notification", "< 4 hours outage of internal tool", "Limited local awareness"),
       (3, "Moderate", "£50k - £250k", "Several customers affected; SLA credit", "Reportable to ICO, low harm", "Production outage < 8 hours", "Trade press coverage"),
       (4, "Major", "£250k - £1m", "Key customer loss or contract breach", "ICO investigation likely", "Production outage 8 - 48 hours", "National media coverage"),
       (5, "Severe", "> £1m", "Multiple key customers lost", "Enforcement action or significant fine", "Outage > 48 hours or permanent data loss", "Sustained loss of market trust")]
for i, row in enumerate(IMP, 12):
    for c, v in enumerate(row, 1):
        cell = sc.cell(row=i, column=c, value=v)
        cell.border, cell.alignment = BORDER, WRAP
sc["A19"] = "Risk rating and acceptance criteria"
sc["A19"].font = Font(bold=True, size=12)
header(sc, 20, ["Score", "Rating", "Required action and acceptance authority"], [8, 16, 90])
CRIT = [("1 - 4", "Low", "Acceptable. Risk owner may accept. Review annually."),
        ("5 - 9", "Medium", "Treat where cost-effective, or accept with Head of Security & Compliance approval. Review 6-monthly."),
        ("10 - 16", "High", "Must be treated. Residual High risk may only be accepted by the CTO with ISMS Steering Group visibility. Review quarterly."),
        ("20 - 25", "Critical", "Immediate treatment required. Only the CEO may accept, temporarily, with a dated plan. Review monthly.")]
for i, row in enumerate(CRIT, 21):
    for c, v in enumerate(row, 1):
        cell = sc.cell(row=i, column=c, value=v)
        cell.border, cell.alignment = BORDER, WRAP
    sc.cell(row=i, column=2).fill = PatternFill("solid", fgColor=BAND_FILL[row[1]])

# Heat map sheet (counts computed live from register)
hm = wb.create_sheet("Heat Map")
hm["A1"] = "Inherent risk heat map (count of risks)"
hm["A1"].font = Font(bold=True, size=12)
hm["I1"] = "Residual (target) risk heat map"
hm["I1"].font = Font(bold=True, size=12)
for off, lc, ic in ((0, "G", "H"), (8, "O", "P")):
    hm.cell(row=2, column=1 + off, value="Likelihood ↓ / Impact →").font = Font(bold=True)
    for i in range(1, 6):
        hm.cell(row=2, column=1 + off + i, value=i).font = Font(bold=True)
    for li, L in enumerate(range(5, 0, -1)):
        r = 3 + li
        hm.cell(row=r, column=1 + off, value=L).font = Font(bold=True)
        for I in range(1, 6):
            f = f"=COUNTIFS('Risk Register'!{lc}5:{lc}{last},{L},'Risk Register'!{ic}5:{ic}{last},{I})"
            cell = hm.cell(row=r, column=1 + off + I, value=f)
            cell.fill = PatternFill("solid", fgColor=BAND_FILL[band(L * I)])
            cell.alignment = Alignment(horizontal="center")
            cell.border = BORDER
hm.column_dimensions["A"].width = 22
hm.column_dimensions["I"].width = 22
wb.save(os.path.join(OUT, "02-risk-management", "risk-register.xlsx"))

# ---------------- SoA ----------------
STATUS = {"I": "Implemented", "P": "Partially implemented", "N": "Not implemented (planned)", "X": "Excluded"}
JUST = {"RA": "Risk assessment", "LR": "Legal/regulatory", "CO": "Contractual", "BP": "Business requirement / good practice"}
THEME = {"5": "Organizational", "6": "People", "7": "Physical", "8": "Technological"}
risk_by_ctrl = {}
for rk in RISKS:
    for c in [x.strip() for x in rk[11].split(",")]:
        risk_by_ctrl.setdefault(c, []).append(rk[0])

wb = Workbook()
ws = wb.active
ws.title = "Statement of Applicability"
ws["A1"] = "Wychmoor Ltd - Statement of Applicability, ISO/IEC 27001:2022 Annex A (WYM-ISMS-SOA-01 v0.1 DRAFT)"
ws["A1"].font = Font(bold=True, size=14)
ws["A2"] = DISCLAIMER + " Status reflects the fictional baseline gap assessment."
ws["A2"].font = Font(italic=True, color="C00000")
ws["A3"] = "Justification codes: RA = Risk assessment, LR = Legal/regulatory, CO = Contractual, BP = Business requirement / good practice"
cols = ["Control", "Theme", "Control title", "Applicable?", "Justification for inclusion / exclusion", "Linked risks",
        "Implementation status", "Implementation notes / planned actions", "Control owner"]
header(ws, 5, cols, [9, 15, 44, 11, 30, 16, 24, 70, 26])
OWNER = {"5": "Head of Security & Compliance", "6": "Head of People", "7": "Office Manager", "8": "CTO"}
OWNER_OVR = {"5.31": "Head of Legal & Compliance", "5.32": "Head of Legal & Compliance", "5.33": "Head of Legal & Compliance",
             "5.34": "Head of Legal & Compliance", "5.20": "Head of Legal & Compliance", "5.16": "IT Operations Manager",
             "5.17": "IT Operations Manager", "8.1": "IT Operations Manager", "8.7": "IT Operations Manager", "8.23": "IT Operations Manager",
             "8.25": "Head of Engineering", "8.26": "Head of Engineering", "8.27": "Head of Engineering", "8.28": "Head of Engineering",
             "8.29": "Head of Engineering", "8.32": "Head of Engineering", "8.4": "Head of Engineering", "8.30": "Head of Engineering",
             "7.9": "IT Operations Manager", "7.10": "IT Operations Manager", "7.14": "IT Operations Manager", "7.13": "IT Operations Manager",
             "6.3": "Head of Security & Compliance", "6.8": "Head of Security & Compliance"}
for r, (cid, title, app, just, st, notes) in enumerate(SOA, 6):
    j = "Not applicable" if app == "N" else "; ".join(JUST[x.strip()] for x in just.split(","))
    vals = [cid, THEME[cid.split(".")[0]], title, "Yes" if app == "Y" else "No", j,
            ", ".join(risk_by_ctrl.get(cid, [])) or "-", STATUS[st], notes,
            OWNER_OVR.get(cid, OWNER[cid.split(".")[0]])]
    for c, v in enumerate(vals, 1):
        cell = ws.cell(row=r, column=c, value=v)
        cell.alignment, cell.border = WRAP, BORDER
slast = 5 + len(SOA)
for txt, col in (("Implemented", "C6EFCE"), ("Partially implemented", "FFEB9C"), ("Not implemented (planned)", "F8CBAD"), ("Excluded", "D9D9D9")):
    ws.conditional_formatting.add(f"G6:G{slast}", CellIsRule(operator="equal", formula=[f'"{txt}"'], fill=PatternFill("solid", fgColor=col)))
ws.freeze_panes = "D6"
ws.auto_filter.ref = f"A5:I{slast}"

sm = wb.create_sheet("Summary")
sm["A1"] = "Implementation status by theme (live formulas)"
sm["A1"].font = Font(bold=True, size=12)
header(sm, 3, ["Theme", "Controls", "Implemented", "Partially implemented", "Not implemented (planned)", "Excluded", "% implemented (of applicable)"],
       [16, 10, 13, 20, 24, 10, 26])
rng_t, rng_s = f"'Statement of Applicability'!B6:B{slast}", f"'Statement of Applicability'!G6:G{slast}"
for i, th in enumerate(["Organizational", "People", "Physical", "Technological"], 4):
    sm.cell(row=i, column=1, value=th)
    sm.cell(row=i, column=2, value=f'=COUNTIF({rng_t},"{th}")')
    for c, s in enumerate(["Implemented", "Partially implemented", "Not implemented (planned)", "Excluded"], 3):
        sm.cell(row=i, column=c, value=f'=COUNTIFS({rng_t},"{th}",{rng_s},"{s}")')
    sm.cell(row=i, column=7, value=f"=IFERROR(C{i}/(B{i}-F{i}),0)").number_format = "0%"
sm.cell(row=8, column=1, value="Total").font = Font(bold=True)
for c in "BCDEF":
    sm[f"{c}8"] = f"=SUM({c}4:{c}7)"
sm["G8"] = "=IFERROR(C8/(B8-F8),0)"
sm["G8"].number_format = "0%"
wb.save(os.path.join(OUT, "03-statement-of-applicability", "statement-of-applicability.xlsx"))

# ---------------- Markdown mirrors for GitHub ----------------
def md_escape(s):
    return str(s).replace("|", "\\|")

lines = ["# Risk Register (Markdown view of WYM-ISMS-REG-01 v0.1 DRAFT)", "", f"> {DISCLAIMER}", "",
         "Source of truth: [`risk-register.xlsx`](risk-register.xlsx). Scores use the 5x5 method in [`risk-assessment-methodology.md`](risk-assessment-methodology.md).", "",
         "| ID | Risk | Owner | Inherent (LxI) | Treatment | Annex A | Residual target (LxI) |",
         "|---|---|---|---|---|---|---|"]
for rk in RISKS:
    s, rs = rk[6] * rk[7], rk[12] * rk[13]
    lines.append(f"| {rk[0]} | {md_escape(rk[4])} | {rk[5]} | {s} {band(s)} ({rk[6]}x{rk[7]}) | {rk[9]} | {rk[11]} | {rs} {band(rs)} ({rk[12]}x{rk[13]}) |")
inh = Counter(band(r[6] * r[7]) for r in RISKS)
res = Counter(band(r[12] * r[13]) for r in RISKS)
lines += ["", "## Summary", "", "| Rating | Inherent | Residual target |", "|---|---|---|"]
for b in ("Critical", "High", "Medium", "Low"):
    lines.append(f"| {b} | {inh.get(b, 0)} | {res.get(b, 0)} |")
with open(os.path.join(OUT, "02-risk-management", "risk-register.md"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines) + "\n")

lines = ["# Statement of Applicability (Markdown view of WYM-ISMS-SOA-01 v0.1 DRAFT)", "", f"> {DISCLAIMER} Status reflects the fictional baseline gap assessment.", "",
         "Source of truth: [`statement-of-applicability.xlsx`](statement-of-applicability.xlsx).", ""]
cnt = Counter((THEME[c[0].split(".")[0]], c[4]) for c in SOA)
lines += ["## Summary", "", "| Theme | Controls | Implemented | Partial | Planned | Excluded |", "|---|---|---|---|---|---|"]
for th in ["Organizational", "People", "Physical", "Technological"]:
    tot = sum(v for (t, _), v in cnt.items() if t == th)
    lines.append(f"| {th} | {tot} | {cnt[(th,'I')]} | {cnt[(th,'P')]} | {cnt[(th,'N')]} | {cnt[(th,'X')]} |")
tc = Counter(c[4] for c in SOA)
lines.append(f"| **Total** | **{len(SOA)}** | **{tc['I']}** | **{tc['P']}** | **{tc['N']}** | **{tc['X']}** |")
lines += ["", "## Controls", "", "| Control | Title | Applicable | Justification | Risks | Status | Notes |", "|---|---|---|---|---|---|---|"]
for (cid, title, app, just, st, notes) in SOA:
    lines.append(f"| {cid} | {title} | {'Yes' if app=='Y' else 'No'} | {just} | {', '.join(risk_by_ctrl.get(cid, [])) or '-'} | {STATUS[st]} | {md_escape(notes)} |")
with open(os.path.join(OUT, "03-statement-of-applicability", "statement-of-applicability.md"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines) + "\n")

print("inherent", dict(inh), "residual", dict(res), "soa", dict(tc))
# sanity: every risk control ref exists in SoA and is applicable
ids = {c[0]: c[2] for c in SOA}
for rk in RISKS:
    for c in [x.strip() for x in rk[11].split(",")]:
        assert c in ids and ids[c] == "Y", (rk[0], c)
print("cross-reference check OK")
