# PipeTerminal

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

**在 Windows 上連線到 Linux 伺服器、傳輸檔案，把重複的部署步驟做成視覺化流程。**

- **主機** · 儲存 SSH 連線和常用目錄，開啟終端機執行指令，透過 SFTP 上傳或下載檔案。
- **流程** · 將 Git 操作、建置、上傳、指令碼和健康檢查串在一起。每次部署都能重複執行同一條流程，並查看各步驟的輸出。

[GitHub 下載](https://github.com/seemilit/pipeterminal/releases) · [Gitee 下載](https://gitee.com/seemilit/pipeterminal/releases)

![PipeTerminal 流程編輯器依序顯示建置 Java 應用程式、上傳 JAR、執行部署指令碼和確認服務就緒。](docs/images/pipeterminal-workflow-editor.png)

*v0.0.31 的 Java 服務部署範例。箭頭表示執行順序。*

## 下載與安裝

在發行頁的附件中選一種 Windows x64 套件。

| 使用方式 | 套件 |
| --- | --- |
| 安裝到電腦 | `PipeTerminal-Premium-Setup-x64-<version>.exe` |
| 免安裝使用 | `PipeTerminal-Premium-x64-<version>.zip`. 解壓縮後執行 `PipeTerminal.exe`. |

GitHub 的 **Source code** 附件是原始碼壓縮檔。兩種套件都可以免費啟動，輸入有效啟用碼後即可解鎖 Plus 功能。

## 快速上手

**連線到伺服器** · 開啟 **主機**，點選 **＋**，填入伺服器位址、SSH 連接埠、使用者名稱和登入憑證。儲存後按兩下主機即可開啟終端機。首次連線時，請向管理員確認 SSH 主機指紋。在終端機點選 **檔案傳輸** 即可上傳或下載。 [SFTP 使用說明（簡體中文）](docs/sftp.md)。

**試跑第一條流程** · 這個範例會在本機執行並輸出一行文字。

1. 開啟 **流程**，點選 **＋**，新建 `本機檢查`。
2. 選擇 **新增流程 → 命令與指令碼 → Win 命令/指令碼**。第一個步驟會接到 **開始**。
3. 在步驟參數中選擇 **指令碼** 和 **PowerShell**，指定本機已存在的工作目錄，再輸入下面這行：

   ```powershell
   Write-Output 'PipeTerminal OK'
   ```

4. 在編輯頁點選 **執行**。PipeTerminal 會開啟執行頁並啟動流程。看到 `PipeTerminal OK` 就表示成功。若輸出區已收合，可點選 **顯示執行輸出**。

## 範例 · 部署 Java 服務

先在本機安裝 JDK 和 Maven，並在 **主機** 加入一台 Linux 測試伺服器。確認 SSH 帳號可以上傳 JAR 和執行部署指令碼，並先單獨驗證指令碼。

新建流程，從 **開始** 依序連接下面四個步驟。

| 步驟 | 模組 | 設定 |
| --- | --- | --- |
| 1. 建置 Java 應用程式 | **建置 → Maven 打包** | 選擇包含 `pom.xml` 的專案目錄，為產物命名，例如 `demo-app`。 |
| 2. 上傳 JAR | **檔案上傳 → JAR 套件** | 選擇產物、測試伺服器與上傳目錄，例如 `/tmp/demo-app`。需要時開啟自動建立目錄。 |
| 3. 執行部署指令碼 | **命令與指令碼 → Linux 命令/指令碼** | 在同一台伺服器設定工作目錄和啟動指令。指令碼需使用第 2 步上傳的 JAR。 |
| 4. 確認服務就緒 | **流程控制 → 健康檢查** | 在同一台伺服器執行檢查指令。結束碼為 0 表示通過，可設定檢查間隔、最長等待時間與連續成功次數。 |

若應用程式已啟用 Spring Boot Actuator，且測試伺服器可以存取健康端點，可執行 `curl -fsS http://127.0.0.1:8080/actuator/health`，將連接埠和路徑換成實際值。健康檢查能確認部署指令碼結束後，服務已可回應請求。

在執行頁點選步驟可查看輸出，也可在編輯頁的 **執行記錄** 回顧。要找回先前儲存的設定，請查看[歷史版本（簡體中文）](docs/history.md)。

## 免費版與 Plus

免費版支援 SSH、SFTP 和單線流程。每條流程最多 **5 個步驟**，**開始** 不占名額。Java 範例只有四個步驟，可在免費模式執行。更多步驟和並行分支需要 Plus 授權。
