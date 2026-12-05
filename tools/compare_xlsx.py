"""Read-only check: compare sheet names and every cell value/formula of two .xlsx files."""
import sys
from openpyxl import load_workbook


def norm(v):
    # LibreOffice may store whole numbers as floats; treat 5 and 5.0 as equal.
    if isinstance(v, float) and v.is_integer():
        return int(v)
    return v


def compare(a_path, b_path):
    a, b = load_workbook(a_path), load_workbook(b_path)
    diffs = []
    if a.sheetnames != b.sheetnames:
        diffs.append(f"sheetnames: {a.sheetnames} != {b.sheetnames}")
    cells = 0
    for name in a.sheetnames:
        if name not in b.sheetnames:
            continue
        wa, wb = a[name], b[name]
        rows = max(wa.max_row, wb.max_row)
        cols = max(wa.max_column, wb.max_column)
        for r in range(1, rows + 1):
            for c in range(1, cols + 1):
                va, vb = norm(wa.cell(r, c).value), norm(wb.cell(r, c).value)
                cells += 1
                if va != vb:
                    diffs.append(f"{name}!{wa.cell(r, c).coordinate}: {va!r} != {vb!r}")
    return cells, diffs


args = sys.argv[1:]
if not args or len(args) % 2:
    print("usage: python tools/compare_xlsx.py COMMITTED.xlsx GENERATED.xlsx [COMMITTED.xlsx GENERATED.xlsx ...]", file=sys.stderr)
    print("error: expected one or more pairs of workbook paths", file=sys.stderr)
    sys.exit(2)

ok = True
for committed, generated in zip(args[0::2], args[1::2]):
    n, d = compare(committed, generated)
    print(f"{committed}: {n} cells compared, {len(d)} differences")
    for line in d[:50]:
        print("  " + line)
    ok &= not d
print("XLSX_MATCH=" + str(ok))
sys.exit(0 if ok else 1)
