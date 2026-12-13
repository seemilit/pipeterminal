# PipeTerminal

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

**在 Windows 上連線到 Linux 伺服器、傳輸檔案，把重複的部署步驟做成視覺化流程。**

- **主機** · 儲存 SSH 連線和常用目錄，開啟終端機執行指令，透過 SFTP 上傳或下載檔案。
- **流程** · 將 Git 操作、建置、上傳、指令碼和健康檢查串在一起。每次部署都能重複執行同一條流程，並查看各步驟的輸出。

[GitHub 下載](https://github.com/seemilit/pipeterminal/releases) · [Gitee 下載](https://gitee.com/seemilit/pipeterminal/releases)

![PipeTerminal 流程編輯器依序顯示建置 Java 應用程式、上傳 JAR、執行部署指令碼和確認服務就緒。](docs/guide/zh_TW/images/pipeterminal-workflow-editor.svg)

*v0.0.31 的 Java 服務部署範例。箭頭表示執行順序。*

## [圖解手冊](docs/guide/zh_TW/README.md) · [流程](docs/guide/zh_TW/workflows.md) · [節點](docs/guide/zh_TW/nodes.md) · [主機](docs/guide/zh_TW/hosts.md) · [設定](docs/guide/zh_TW/settings.md) · [疑難排解](docs/guide/zh_TW/troubleshooting.md)

在流程編輯器、主機設定、設定或 Shell 執行面板點選 **AI**，即可查看當前畫面的簡短說明。 [本機設定助手](docs/guide/zh_TW/README.md#本機設定助手)

## 下載與安裝

在發行頁的附件中選一種 Windows x64 套件。

| 使用方式 | 套件 |
| --- | --- |
| 安裝到電腦 | `PipeTerminal-Premium-Setup-x64-<version>.exe` |
| 免安裝使用 | `PipeTerminal-Premium-x64-<version>.zip`. 解壓縮後執行 `PipeTerminal.exe`. |

GitHub 的 **Source code** 附件是原始碼壓縮檔。

## 快速上手

**先在本機試跑** · 建立流程，把「等待」拖到畫布，連接 **開始 → 等待**。設為 3 秒後點選 **執行**，執行頁會自動開啟。無需伺服器、Git 或 Maven。

![先在本機試跑](docs/guide/zh_TW/images/first-run.svg)

**連線到伺服器** · 開啟 **主機**，點選 **＋**，填入伺服器位址、SSH 連接埠、使用者名稱和登入憑證。儲存後按兩下主機即可開啟終端機。首次連線時，請向管理員確認 SSH 主機指紋。在終端機點選 **檔案傳輸** 即可上傳或下載。 [SFTP 使用說明](docs/guide/zh_TW/hosts.md#上傳和下載)。

先開啟目的資料夾。上傳時在右側選遠端目錄，下載時在左側選本機目錄。

![檔案傳輸，左側為本機，右側為遠端](docs/guide/zh_TW/images/sftp.svg)

## 區域網路部署佇列

多人共用測試環境時，在 **設定 → 區域網路協作** 開啟廣播，從流程編輯頁頂端的 **佇列** 建立或加入並綁定同一個佇列。只有完整執行會排隊。單一節點、多選與從此處執行都會直接開始。

![教學示意圖 · 綁定流程並加入排隊](docs/guide/zh_TW/images/lan-queue.svg)

[查看操作步驟 · 區域網路部署佇列](docs/guide/zh_TW/workflows.md#區域網路部署佇列)

## 匯出與匯入設定

換電腦時，從左側 **匯出** 同時勾選流程和使用的主機。到新電腦開啟同一入口，切換至 **匯入**，輸入遷移密碼。預設會替同名設定加上序號，保留原有設定。

![教學示意圖 · 在原電腦選擇流程與主機](docs/guide/zh_TW/images/transfer-select.svg)

[查看操作步驟 · 匯出與匯入設定](docs/guide/zh_TW/settings.md#匯出與匯入設定)

免費版可以看到這兩個入口，使用時需要 Plus 授權。

## 功能圖解

<details>
<summary>新增與連接步驟</summary>

在「流程」建立項目，從模組庫拖曳模組到畫布，也可使用「新增流程」選單。從步驟的連接端點拖到下一步可設定執行順序。常用模組包括 Git 拉取、提交推送與分支合併、Maven 打包、上傳 JAR／檔案／資料夾、Windows 與 Linux 指令或指令碼，以及喚醒伺服器、等待和健康檢查。

![介面示意 · 新增與連接步驟](docs/guide/zh_TW/images/pipeterminal-add-step.svg)

點選連線上的 **＋** 即可插入步驟。若要部署到兩台主機，可在建置後分支，再將兩條路徑匯合，等兩邊完成再繼續。

![新增與連接步驟](docs/guide/zh_TW/images/join.svg)

</details>

<details>
<summary>設定步驟參數</summary>

選取畫布上的步驟並開啟參數窗。Maven 步驟指定含有 `pom.xml` 的專案目錄與產物名稱，JAR 上傳步驟則選擇產物、主機與目標目錄。可以為各步驟命名，方便查看執行狀態。

![介面示意 · 設定步驟參數](docs/guide/zh_TW/images/pipeterminal-node-parameters.svg)

</details>

<details>
<summary>設定命令與指令碼</summary>

本機操作使用 Windows 命令／指令碼，遠端操作使用 Linux 命令／指令碼。選擇執行方式和解譯器，依需要填寫工作目錄、參數及逾時。遠端步驟還要指定已儲存的主機。圖中範例只輸出文字與目前目錄。

![介面示意 · 設定命令與指令碼](docs/guide/zh_TW/images/pipeterminal-script.svg)

</details>

<details>
<summary>連線到主機與傳輸檔案</summary>

新增主機時，填寫位址、SSH 連接埠、使用者名稱及認證方式。儲存後按兩下主機開啟終端機，頂端會顯示連線狀態。也可儲存常用與預設目錄，透過「檔案傳輸」上傳或下載並查看進度。

![介面示意 · 連線到主機與傳輸檔案](docs/guide/zh_TW/images/pipeterminal-host-connection.svg)

</details>

<details>
<summary>查看流程執行狀態</summary>

在編輯頁點選「執行」來啟動流程。執行頁顯示進度和各步驟狀態。選取步驟或使用輸出篩選器可查看個別記錄。執行時可以停止，歷次執行可從「執行記錄」查看。

![介面示意 · 查看流程執行狀態](docs/guide/zh_TW/images/pipeterminal-workflow-run.svg)

點選畫布空白處可查看全部輸出。將終端機分頁拖到執行頁右側，就能並排查看服務日誌與執行進度。

![查看流程執行狀態](docs/guide/zh_TW/images/panes.svg)

</details>

<details>
<summary>切換主題</summary>

從齒輪開啟 **設定 → 外觀**，分別選擇主介面與 Shell 主題，確認預覽後儲存。

佇列表格、檔案清單和傳輸清單會跟隨主介面主題。滑鼠移過時顏色較淡，選取後顏色更明顯。

![切換主題](docs/guide/zh_TW/images/shell-theme.svg)

</details>

## 範例 · 部署 Java 服務

先在本機安裝 JDK 和 Maven，並在 **主機** 加入一台 Linux 測試伺服器。確認 SSH 帳號可以上傳 JAR 和執行部署指令碼，並先單獨驗證指令碼。

新建流程，從 **開始** 依序連接下面四個步驟。

| 步驟 | 模組 | 設定 |
| --- | --- | --- |
| 1. 建置 Java 應用程式 | **建置 → Maven 打包** | 選擇包含 `pom.xml` 的專案目錄，為產物命名，例如 `demo-app`。 |
| 2. 上傳 JAR | **檔案上傳 → JAR 套件** | 選擇產物、測試伺服器與上傳目錄，例如 `/opt/demo/incoming`。需要時開啟自動建立目錄。 |
| 3. 執行部署指令碼 | **命令與指令碼 → Linux 命令/指令碼** | 在同一台伺服器設定工作目錄和啟動指令。指令碼需使用第 2 步上傳的 JAR。 |
| 4. 確認服務就緒 | **流程控制 → 健康檢查** | 在同一台伺服器執行檢查指令。結束碼為 0 表示通過，可設定檢查間隔、最長等待時間與連續成功次數。 |

若應用程式已啟用 Spring Boot Actuator，且測試伺服器可以存取健康端點，可執行 `curl -fsS http://127.0.0.1:8080/actuator/health`，將連接埠和路徑換成實際值。健康檢查能確認部署指令碼結束後，服務已可回應請求。

在執行頁點選步驟可查看輸出，也可在編輯頁的 **執行記錄** 回顧。要找回先前儲存的設定，請查看[歷史版本](docs/guide/zh_TW/workflows.md#檢視和恢復歷史版本)。
