import os

TEXT = """UNPAID LIST (Excel 365)
A2:B6 invoices (ID, amount), D2:D4 paid IDs. Paste in F1:
=LET(inv,A2:B6,paid,D2:D4,u,IFERROR(FILTER(inv,ISNA(MATCH(TRIM(TAKE(inv,,1)),TRIM(paid),0))*(TAKE(inv,,1)<>"")),{"-",0}),VSTACK({"Unpaid","Amount"},u,{"Total owed",SUM(TAKE(u,,-1))}))

Example A:B: INV-101 250, INV-102 180, INV-103 320, INV-104 90, INV-105 140. D: INV-102, " INV-104 ", INV-105.
F1 spills:
Unpaid | Amount
INV-101 | 250
INV-103 | 320
Total owed | 570

When: month-end chasing - paste bank-export paid IDs into D; chase list + total owed appear, no hour ticking hundreds of rows by eye.

Checklist:
- #SPILL!: clear cells below/right of F1; never type in the spill.
- Total too low: SUM ignores text amounts - convert B to numbers (Data > Text to Columns > Finish).
- Still unpaid: TRIM fixes spaces, but text 00101 never matches number 101 - same type in both ID columns.
- More rows: grow both ranges (A2:B500, D2:D500); blanks ignored, duplicate paid IDs harmless.
"""

MAX_CHARS = 1000  # bounty gate: entry text must stay within 1000 characters

if len(TEXT) > MAX_CHARS:
    raise SystemExit(f"entry text is {len(TEXT)} chars, over the {MAX_CHARS}-char gate")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT)
