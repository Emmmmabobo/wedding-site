from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = load_workbook("/sessions/zen-ecstatic-babbage/mnt/婚禮/婚禮試算表_精簡版.xlsx")

COLOR_HEADER = "2E4057"
COLOR_SECTION = "E8EEF4"
COLOR_DONE = "D6EAD6"
COLOR_WHITE = "FFFFFF"

def fill(hex_color):
    return PatternFill("solid", start_color=hex_color, fgColor=hex_color)

def thin_border():
    s = Side(style="thin", color="CCCCCC")
    return Border(left=s, right=s, top=s, bottom=s)

def set_header_row(ws, row, cols_data, bg=COLOR_HEADER):
    for col, (val, width) in enumerate(cols_data, 1):
        c = ws.cell(row=row, column=col, value=val)
        c.font = Font(name="Arial", bold=True, color="FFFFFF", size=11)
        c.fill = fill(bg)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = thin_border()
        ws.column_dimensions[get_column_letter(col)].width = width

def set_section_row(ws, row, text, ncols):
    c = ws.cell(row=row, column=1, value=text)
    c.font = Font(name="Arial", bold=True, size=10, color="2E4057")
    c.fill = fill(COLOR_SECTION)
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=ncols)

def set_data_row(ws, row, values, bg=COLOR_WHITE):
    for col, val in enumerate(values, 1):
        c = ws.cell(row=row, column=col, value=val)
        c.font = Font(name="Arial", size=10)
        c.fill = fill(bg)
        c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        c.border = thin_border()

# ─────────────────────────────────────────────────────────────
# 新工作表：喜帖 & 喜餅 分發
# ─────────────────────────────────────────────────────────────
ws = wb.create_sheet("💌 喜帖喜餅分發")
ws.sheet_view.showGridLines = False

set_header_row(ws, 1, [
    ("編號", 6), ("姓名", 14), ("方別", 8), ("關係", 10),
    ("地址", 30), ("喜帖寄出", 10), ("喜帖收到確認", 12),
    ("喜餅份數", 10), ("喜餅寄出", 10), ("喜餅收到確認", 12),
    ("備註", 20)
])
ws.freeze_panes = ws.cell(row=2, column=1)
ws.row_dimensions[1].height = 22

sections = [
    ("女方親戚", 15),
    ("男方親戚", 15),
    ("女方同事/朋友", 10),
    ("男方同事/朋友", 10),
    ("廠商（喜餅）", 10),
]

r = 2
for section_name, count in sections:
    set_section_row(ws, r, f"  {section_name}", 11)
    ws.row_dimensions[r].height = 18
    r += 1
    for i in range(1, count + 1):
        set_data_row(ws, r, [i, "", section_name, "", "", "☐", "☐", "", "☐", "☐", ""])
        ws.row_dimensions[r].height = 18
        r += 1

# 統計小結
r += 1
ws.cell(row=r, column=1, value="統計").font = Font(name="Arial", bold=True, size=10, color="2E4057")
ws.cell(row=r, column=1).fill = fill(COLOR_SECTION)
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=11)
r += 1
set_data_row(ws, r, ["", "喜帖總份數", "", "", "", f"=COUNTIF(F3:F{r-2},\"✅\")", "", "", "", "", ""])
r += 1
set_data_row(ws, r, ["", "喜餅總份數", "", "", "", "", "", f"=SUM(H3:H{r-2})", "", "", ""])

wb.save("/sessions/zen-ecstatic-babbage/mnt/婚禮/婚禮試算表_精簡版.xlsx")
print("Done")
