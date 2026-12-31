# pay_app.py - build a monthly pay application, or roll last month's forward
# Follows the arithmetic of an AIA G702/G703. It is not the AIA form itself.
import sys
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font
from openpyxl.worksheet.table import Table

RETAINAGE = 0.10
HEAD = ["Item", "Description", "Scheduled", "Previous", "This period",
        "Stored", "Total to date", "Percent", "Balance", "Retainage"]

# item, description, scheduled value, previous work, this period, stored materials
LINES = [
    ("01", "General conditions", 120000, 30000, 10000, 0),
    ("03", "Concrete",           310000, 240000, 45000, 0),
    ("05", "Structural steel",   280000, 60000, 90000, 35000),
    ("08", "Curtain wall",       190000, 0, 0, 25000),
    ("26", "Electrical",         100000, 5000, 12000, 0),
]

def build(lines, number, contract, changes, prior_certs, path):
    book = Workbook()
    s = book.active
    s.title = "Schedule of values"          # does the job of the G703
    s.append(HEAD)
    for r, line in enumerate(lines, start=2):
        s.append(list(line) + [f"=D{r}+E{r}+F{r}", f"=IF(C{r}=0,0,G{r}/C{r})",
                               f"=C{r}-G{r}", f"=ROUND(G{r}*{RETAINAGE},2)"])
        s[f"H{r}"].number_format = "0%"
        for col in "CDEFGIJ":
            s[f"{col}{r}"].number_format = "#,##0.00"
    end = len(lines) + 1
    s.add_table(Table(displayName="SOV", ref=f"A1:J{end}"))
    for col, width in zip("ABCDEFGHIJ", [7, 24] + [14] * 8):
        s.column_dimensions[col].width = width

    def total(col):
        return f"=SUM('Schedule of values'!{col}2:{col}{end})"

    c = book.create_sheet("Application", 0)  # does the job of the G702
    c.append([f"Application for payment no. {number}"])
    for label, value in [
        ("1. Original contract sum", contract),
        ("2. Net change by change orders", changes),
        ("3. Contract sum to date", "=B2+B3"),
        ("4. Total completed and stored", total("G")),
        ("5. Retainage", total("J")),
        ("6. Total earned less retainage", "=B5-B6"),
        ("7. Less previous certificates", prior_certs),
        ("8. Current payment due", "=B7-B8"),
        ("9. Balance to finish, with retainage", "=B4-B7"),
        ("Check: schedule of values minus line 3 (must be 0)", total("C") + "-B4"),
    ]:
        c.append([label, value])
        c.cell(c.max_row, 2).number_format = "#,##0.00"
    c["A1"].font = c["A9"].font = c["B9"].font = Font(bold=True)
    c.column_dimensions["A"].width, c.column_dimensions["B"].width = 52, 18
    book.save(path)

    # Do the same math again here, so the two can be compared
    done = sum(d + e + f for _, _, _, d, e, f in lines)
    held = sum(round((d + e + f) * RETAINAGE, 2) for _, _, _, d, e, f in lines)
    print(f"{path}: line 4 = {done:,.2f}, line 6 = {done - held:,.2f}, "
          f"due = {done - held - prior_certs:,.2f}")
    if sum(line[2] for line in lines) != contract + changes:
        print("  STOP: the schedule of values does not equal the contract sum")
    for item, name, value, d, e, f in lines:
        if d + e + f > value:
            print(f"  STOP: {item} {name} is billed past 100%")
    return done - held

def roll(old, number, path):
    """Next month: last month's work becomes 'Previous'. Stored stays until installed."""
    book = load_workbook(old)
    s, c = book["Schedule of values"], book["Application"]
    lines = [(a, b, v, d + e, 0, f) for a, b, v, d, e, f in
             s.iter_rows(min_row=2, max_col=6, values_only=True)]
    done = [d + e + f for _, _, _, d, e, f in lines]
    line_6 = sum(done) - sum(round(x * RETAINAGE, 2) for x in done)
    build(lines, number, c["B2"].value, c["B3"].value, line_6, path)

if __name__ == "__main__":
    if len(sys.argv) == 4:                   # python pay_app.py old.xlsx 5 new.xlsx
        roll(sys.argv[1], sys.argv[2], sys.argv[3])
    else:
        # application 3 certified $301,500 of work after retainage
        build(LINES, 4, 985000, 15000, 301500, "pay-app-04.xlsx")
