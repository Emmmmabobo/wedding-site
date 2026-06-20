from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = load_workbook("/sessions/zen-ecstatic-babbage/mnt/婚禮/婚禮試算表_精簡版.xlsx")

COLOR_HEADER  = "2E4057"
COLOR_SECTION = "E8EEF4"
COLOR_DONE    = "D6EAD6"
COLOR_URGENT  = "FDECEA"
COLOR_YELLOW  = "FFF8E1"
COLOR_WHITE   = "FFFFFF"

def fill(c): return PatternFill("solid", start_color=c, fgColor=c)
def thin_border():
    s = Side(style="thin", color="CCCCCC")
    return Border(left=s, right=s, top=s, bottom=s)
def hdr_font(): return Font(name="Arial", bold=True, color="FFFFFF", size=11)
def body_font(bold=False): return Font(name="Arial", size=10, bold=bold)
def center(): return Alignment(horizontal="center", vertical="center", wrap_text=True)
def left(): return Alignment(horizontal="left", vertical="center", wrap_text=True)

def set_header_row(ws, row, cols):
    for col, (val, width) in enumerate(cols, 1):
        c = ws.cell(row=row, column=col, value=val)
        c.font = hdr_font(); c.fill = fill(COLOR_HEADER)
        c.alignment = center(); c.border = thin_border()
        ws.column_dimensions[get_column_letter(col)].width = width

def set_section(ws, row, text, ncols):
    c = ws.cell(row=row, column=1, value=f"  {text}")
    c.font = Font(name="Arial", bold=True, size=10, color="2E4057")
    c.fill = fill(COLOR_SECTION); c.alignment = left()
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=ncols)
    ws.row_dimensions[row].height = 18

def set_row(ws, row, vals, bg=COLOR_WHITE, height=18):
    for col, val in enumerate(vals, 1):
        c = ws.cell(row=row, column=col, value=val)
        c.font = body_font(); c.fill = fill(bg)
        c.alignment = left(); c.border = thin_border()
    ws.row_dimensions[row].height = height

# ── 1. 移除會議記錄 ──────────────────────────────────────────
if "📝 會議記錄" in wb.sheetnames:
    del wb["📝 會議記錄"]

# ── 2. 移除舊的賓客名單 & 喜帖喜餅分發，重建整合版 ─────────────
for name in ["👥 賓客名單", "💌 喜帖喜餅分發"]:
    if name in wb.sheetnames:
        del wb[name]

ws_g = wb.create_sheet("👥 賓客 & 喜帖喜餅", 3)  # 插在預算表後面
ws_g.sheet_view.showGridLines = False

set_header_row(ws_g, 1, [
    ("編號", 6), ("姓名", 14), ("方別", 10), ("關係", 10),
    ("邀請類型", 12), ("桌次", 8), ("地址", 30),
    ("喜帖寄出", 10), ("喜帖確認", 10),
    ("喜餅份數", 10), ("喜餅寄出", 10), ("喜餅確認", 10),
    ("備註", 20)
])
ws_g.freeze_panes = "A2"
ws_g.row_dimensions[1].height = 22

# 說明列
note = ws_g.cell(row=2, column=1,
    value="邀請類型：宴客（有座位）/ 僅喜餅（不來宴席）/ 廠商喜餅")
note.font = Font(name="Arial", size=9, italic=True, color="888888")
note.fill = fill("F5F5F5")
ws_g.merge_cells(start_row=2, start_column=1, end_row=2, end_column=13)
ws_g.row_dimensions[2].height = 16

sections_g = [
    ("女方親戚", 15),
    ("男方親戚", 15),
    ("女方同事／朋友", 12),
    ("男方同事／朋友", 12),
    ("僅喜餅（不宴客）", 20),
    ("廠商（喜餅）", 10),
]

r = 3
for sec, count in sections_g:
    set_section(ws_g, r, sec, 13); r += 1
    invite_type = "宴客" if "喜餅" not in sec and "廠商" not in sec else (
        "廠商喜餅" if "廠商" in sec else "僅喜餅")
    for i in range(1, count + 1):
        set_row(ws_g, r, [i, "", sec, "", invite_type, "", "", "☐", "☐", "", "☐", "☐", ""])
        r += 1

# ── 3. 重建廠商管理（加付款里程碑 + 下一步行動） ────────────────
if "🏪 廠商管理" in wb.sheetnames:
    del wb["🏪 廠商管理"]

ws_v = wb.create_sheet("🏪 廠商管理", 1)  # 排在婚前準備清單後
ws_v.sheet_view.showGridLines = False

set_header_row(ws_v, 1, [
    ("廠商類型", 12), ("廠商名稱", 14), ("聯絡人", 10), ("IG/網站", 18),
    ("報價", 12), ("簽約", 8),
    ("訂金金額", 12), ("訂金已付", 10),
    ("尾款金額", 12), ("尾款已付", 10), ("尾款付款時間", 14),
    ("下一步行動", 24), ("截止日", 12),
    ("窗口評價", 20), ("備註", 20)
])
ws_v.freeze_panes = "A2"
ws_v.row_dimensions[1].height = 22

vendors = [
    ("主持人",   "Linda",    "琳達", "@linda_nowhere",
     "NT$16,800", "✅",
     "NT$3,000", "✅",
     "NT$13,800", "☐", "婚禮當天",
     "確認是否加購小管家", "盡快",
     "超好溝通、很細心", "情感型"),

    ("婚攝",    "老崴攝影",  "",    "",
     "NT$38,000", "⬜",
     "", "☐",
     "", "☐", "",
     "盡快簽約", "盡快",
     "", ""),

    ("婚錄",    "",         "",    "",
     "", "⬜",
     "", "☐",
     "", "☐", "",
     "詢問報價", "2026/08",
     "", ""),

    ("新娘秘書", "",         "",    "",
     "", "⬜",
     "", "☐",
     "", "☐", "",
     "詢問報價（已逾期）", "盡快",
     "", ""),

    ("婚紗公司", "",         "",    "",
     "", "⬜",
     "", "☐",
     "", "☐", "",
     "7/18 前確認", "2026/07/18",
     "", ""),

    ("婚禮佈置", "",         "",    "",
     "", "⬜",
     "", "☐",
     "", "☐", "",
     "9 月初詢價", "2026/09",
     "", ""),

    ("喜餅廠商", "",         "",    "",
     "", "⬜",
     "", "☐",
     "", "☐", "",
     "9 月初確認", "2026/09",
     "", ""),
]

for i, v in enumerate(vendors, 2):
    bg = COLOR_DONE if v[5] == "✅" else (COLOR_URGENT if v[12] == "盡快" else COLOR_WHITE)
    set_row(ws_v, i, v, bg)

wb.save("/sessions/zen-ecstatic-babbage/mnt/婚禮/婚禮試算表_精簡版.xlsx")
print("Done. Sheets:", wb.sheetnames)
