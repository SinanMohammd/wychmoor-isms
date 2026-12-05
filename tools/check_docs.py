"""Document control checks (WYM-ISMS-PRO-02).

Usage: python tools/check_docs.py [repo_root]   (default: the repository containing this script)
Exits 1 if any check fails.
"""
import os
import re
import sys

ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTER = "00-document-control/document-register.md"
LABELS = {"Verified", "Performed", "Simulated", "Documented only"}
SKIP_DIRS = {".git", ".venv", ".gen-test", "__pycache__"}
LEAKS = [
    (r"[A-Za-z]:\\+Users\\+", "Windows user path"),
    (r"/(home|Users)/[A-Za-z0-9_.-]+/", "home directory path"),
    (r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "email address"),
    (r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}", "GitHub token"),
    (r"AKIA[0-9A-Z]{16}", "AWS access key ID"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
]
errors = []


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def header(text):
    """Key/value rows of the metadata table at the top of a document."""
    meta = {}
    for line in text.splitlines()[1:15]:
        if line.startswith("|") and not line.startswith("|---"):
            c = cells(line)
            if len(c) == 2:
                meta[c[0]] = c[1]
    return meta


def check_links(rel, text):
    base = os.path.dirname(rel)
    for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
        if "://" in target:
            continue
        if not os.path.exists(os.path.join(ROOT, base, target)):
            errors.append(f"{rel}: broken link {target}")


def markdown_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in filenames:
            if f.endswith(".md"):
                yield os.path.relpath(os.path.join(dirpath, f), ROOT).replace(os.sep, "/")


# 1. Register rows match the files they describe
reg_text = read(REGISTER)
rows = [cells(l) for l in reg_text.splitlines() if l.startswith("| WYM-ISMS-")]
ids = [r[0] for r in rows]
for dup in {i for i in ids if ids.count(i) > 1}:
    errors.append(f"register: duplicate ID {dup}")
for doc_id, _title, path, version, _status, owner, approver, *_ in rows:
    if not os.path.exists(os.path.join(ROOT, path)):
        errors.append(f"register: {doc_id} file not found: {path}")
        continue
    if path.endswith(".xlsx"):
        from openpyxl import load_workbook
        title = str(load_workbook(os.path.join(ROOT, path), read_only=True).worksheets[0]["A1"].value)
        if f"{doc_id} v{version}" not in title:
            errors.append(f"register: {doc_id} ID/version not in workbook title: {title!r}")
        continue
    meta = header(read(path))
    for field, expected in (("Document ID", doc_id), ("Version", version), ("Owner", owner), ("Approver", approver)):
        if expected.startswith("Not stated"):
            continue
        if meta.get(field) != expected:
            errors.append(f"register: {doc_id} {field} is {expected!r} in register but {meta.get(field)!r} in {path}")

# 2. Every document with an ID header is registered
for rel in markdown_files():
    doc_id = header(read(rel)).get("Document ID")
    if doc_id and doc_id not in ids:
        errors.append(f"{rel}: {doc_id} is not in the document register")

# 3. Evidence records: valid labels, artefacts exist, no leaks
evidence_ids = []
for rel in markdown_files():
    if not rel.startswith("evidence/"):
        continue
    text = read(rel)
    check_links(rel, text)
    for line in text.splitlines():
        if line.startswith("| E-"):
            c = cells(line)
            evidence_ids.append(c[0])
            if len(c) != 5 or c[3] not in LABELS:
                errors.append(f"{rel}: {c[0]} label must be one of {sorted(LABELS)}")
for dup in {i for i in evidence_ids if evidence_ids.count(i) > 1}:
    errors.append(f"evidence: duplicate ID {dup}")
for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "evidence")):
    for f in filenames:
        rel = os.path.relpath(os.path.join(dirpath, f), ROOT).replace(os.sep, "/")
        text = read(rel)
        for pattern, what in LEAKS:
            for m in re.finditer(pattern, text):
                errors.append(f"{rel}: possible {what}: {m.group(0)[:40]}")

# 4. Links in document control files resolve
for rel in markdown_files():
    if rel.startswith("00-document-control/") or rel.startswith(".github/"):
        check_links(rel, read(rel))

print(f"register rows: {len(rows)}, evidence records: {len(evidence_ids)}")
for e in errors:
    print("FAIL " + e)
print("DOC CHECKS " + ("FAILED" if errors else "OK"))
sys.exit(1 if errors else 0)
