# Threads-Playwright
Threads 自動爬文做數據分析。

## Windsor.ai 連線設定

目前專案尚無執行程式或 Windsor.ai API 呼叫；以下僅建立安全的憑證設定範本。

- 本機使用：複製 `.env.example` 為 `.env`，並填入 Windsor.ai API key。
- GitHub Actions 使用：在儲存庫的 **Settings → Secrets and variables → Actions** 建立名為 `WINDSOR_API_KEY` 的 repository secret。

請勿將真實 API key 提交至 Git。`.env` 已加入 `.gitignore`。後續實作 API 連線時，需再依 Windsor.ai 的資料來源及查詢需求設定 API 請求。
