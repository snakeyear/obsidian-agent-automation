# Obsidian Agent Automation Scripts

這是一個包含自動化腳本與 AI 代理人（Agent）工作流指令的專案，專門用來自動整理與豐富化 [Obsidian](https://obsidian.md/) 知識圖譜。

## 腳本說明
本專案包含了三個主要的 Python 腳本：

1. `add_yaml.py`：掃描目錄中所有的 Markdown 筆記，若發現沒有 YAML 表頭（Frontmatter）的筆記，會自動幫它補上標準的屬性格式（包含 aliases, tags, date 與 status），方便未來進行資料庫查詢。
2. `auto_link.py`：語意分析與「自動雙向連結」腳本。它會抓取 Vault 中現有所有的筆記標題，然後掃描各篇筆記的內文，如果在文中提及了這些專有名詞或概念，就會自動將它們用 `[[ ]]` 括起來，瞬間讓孤立的筆記建立起複雜的雙向連結綱要。
3. `make_moc.py`：自動生成導航樞紐（MOC - Map of Content）。它會依照目錄結構或是特定資料夾（如 Projects, Areas, Resources），自動產生對應的整合連結目錄（例如 `MOC-Projects.md`、`000-Master-MOC.md`），讓你可以從高處俯瞰整個知識庫。

## AI 工作流 (Skill Workflow)

除了自動化腳本之外，本專案還附帶了一個 AI 代理人工作流設定檔：

- `_agents/workflows/obsidian_ingest.md`
  這個檔案是寫給 Antigravity (或相符的 AI 助手) 讀取的「技能指令」。當使用者把一篇網文或未整理的段落丟給 AI 時，AI 會依照此工作流：
  1. 理解內容，並決定要把它歸檔到哪個主題目錄下。
  2. 自動產生具有 Obsidian 格式的 YAML 標頭與內文。
  3. 寫入 Markdown 檔案。
  4. 背景自動觸發 `auto_link.py` 與 `make_moc.py`，保持全知識庫的關聯圖譜零死角。

## 如何使用

- **手動執行腳本**：
  確保有安裝 Python 環境，然後在命令列執行對應腳本即可。
  ```bash
  python auto_link.py
  ```
  *(記得先修改腳本中的 `target_dir` 路徑為你的 Obsidian Vault 實際路徑)*

- **透過 AI 執行**：
  若是你在能夠讀取 `_agents/workflows` 的 AI 環境下，只需對話輸入 `/obsidian_ingest [你的想法或文章]`，剩下的交給 AI 處理。
