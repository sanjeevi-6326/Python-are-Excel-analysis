import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
df = pd.read_csv("orders.csv"); n = len(df) + 1
wb = Workbook(); d = wb.active; d.title = "Data"
d.append(list(df.columns))
for r in df.itertuples(index=False): d.append(list(r))
a = wb.create_sheet("Answers"); c = wb.create_sheet("Customers")
def rng(col): return f"Data!${col}$2:${col}${n}"
amt = rng("H")
a.append(["Q1 Total sales", f"=SUM({amt})"]); a.append(["Q2 Average order value", f"=AVERAGE({amt})"])
def block(title, keys, col):
    a.append([]); a.append([title, "Sales"])
    for k in keys:
        row = a.max_row + 1
        a.append([k, f"=SUMIFS({amt},{rng(col)},A{row})"])
block("Q3 City", sorted(df.city.unique()), "D")
block("Q4 Month", sorted(df.month.unique()), "F")
names = sorted(df.name.unique()); m = len(names) + 1
c.append(["Customer", "Sales", "Rank key"])
for i, name in enumerate(names, 2):
    c.append([name, f"=SUMIFS({amt},{rng('C')},A{i})", f"=B{i}+ROW()/100000"])
a.append([]); a.append(["Q5 Top 5 customers", "Sales"])
for k in range(1, 6):
    pos = f"MATCH(LARGE(Customers!$C$2:$C${m},{k}),Customers!$C$2:$C${m},0)"
    a.append([f"=INDEX(Customers!$A$2:$A${m},{pos})", f"=INDEX(Customers!$B$2:$B${m},{pos})"])
for ws in wb:
    for row in ws.iter_rows():
        for x in row:
            x.font = Font(name="Arial")
            if x.column == 2 and ws.title != "Data": x.number_format = "#,##0"
    for col in "ABCDEFGH": ws.column_dimensions[col].width = 24 if col == "A" else 16
for row in a.iter_rows():
    if row[0].value and (row[1].value == "Sales"):
        for x in row: x.font = Font(name="Arial", bold=True, color="FFFFFF"); x.fill = PatternFill("solid", fgColor="1F4E78")
wb.save("analysis.xlsx")
