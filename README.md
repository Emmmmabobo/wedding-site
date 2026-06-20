# 婚禮籌備平台 - Wedding Site

將 Google Sheet 資料自動同步到 Supabase，提供完整的婚禮籌備解決方案。

## 功能

- ✅ Google Sheets 自動同步 → Supabase
- ✅ RSVP 線上回覆
- ✅ 座位查詢
- ✅ 照片上傳
- ✅ 工作人員面板
- ✅ 實時資料更新

## 快速開始

### 環境設置

1. 複製 `.env.local.example` 為 `.env.local`
2. 填入你的 Supabase 和 Google Sheets 凭証

```
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_service_role_key
GOOGLE_SHEET_ID=your_sheet_id
GOOGLE_SERVICE_ACCOUNT=your_json_credentials
```

### 本地開發

```bash
npm install
npm run dev
```

### 部署到 Vercel

1. Push 到 GitHub
2. 連接 Vercel
3. 設置環境變數
4. 自動部署 ✨

## API Endpoints

- `POST /api/sync-google-sheet` - 同步 Google Sheet
- `GET /api/guests` - 取得賓客列表
- `POST /api/rsvp` - 提交 RSVP
- `GET /api/seating` - 查詢座位
- `POST /api/auth` - 工作人員認證

## 資料庫結構

### guests 表

```
guest_id (主鍵)
name
category
relation
phone
line
address
expected_count
rsvp_status
actual_count
diet
children
table_number
gift_amount
checked_in
notes
synced_at
```

## 技術棧

- **Frontend**: HTML + CSS + JavaScript (無框架)
- **Backend**: Vercel Functions (Node.js)
- **Database**: Supabase PostgreSQL
- **Data Source**: Google Sheets
- **Hosting**: Vercel

## 授權

© 2026 Will & Emma
