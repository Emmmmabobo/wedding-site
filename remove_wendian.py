from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = load_workbook("/sessions/zen-ecstatic-babbage/mnt/婚禮/婚禮試算表_精簡版.xlsx")

def contains_wendian(val):
    if val is None: return False
    return "文定" in str(val)

def row_has_wendian(ws, row):
    return any(contains_wendian(ws.cell(row=row, column=c).value) for c in range(1, ws.max_column+1))

sheets_modified = []

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    rows_to_delete = []
    for row in range(1, ws.max_row + 1):
        if row_has_wendian(ws, row):
            rows_to_delete.append(row)
    
    if rows_to_delete:
        sheets_modified.append(f"{sheet_name}: 刪除 {len(rows_to_delete)} 行 (rows {rows_to_delete})")
        # Delete from bottom up to preserve row numbers
        for row in reversed(rows_to_delete):
            ws.delete_rows(row)

print("\n".join(sheets_modified) if sheets_modified else "No changes needed")
wb.save("/sessions/zen-ecstatic-babbage/mnt/婚禮/婚禮試算表_精簡版.xlsx")
print("Done")
