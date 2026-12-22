# 安裝與驗收
將本目錄放入支援 SKILL.md 的 Agent skills 目錄，或將 SKILL.md 作為專案指令並提供其餘檔案。Python 3 標準函式庫即可執行：
```sh
python scripts/engine.py examples/demo.json
python -m unittest discover -s tests
```
本版提供可執行的離線評分與 KPI、Agent 工作流程及串接契約。並未提供已部署的 API client、排程器、真實海巡或自動發布。外掛須在支援環境內授權並驗收。範例皆為模擬資料。
