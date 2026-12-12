# PipeTerminal

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [한국어](README.ko.md) · [Español](README.es.md)

**Windows から Linux サーバーに接続し、ファイルを転送し、繰り返しのデプロイを視覚的なワークフローにまとめます。**

- **ホスト** · SSH 接続先とよく使うディレクトリを保存し、ターミナル操作や SFTP 転送を行えます。
- **ワークフロー** · Git 操作、ビルド、アップロード、スクリプト、ヘルスチェックをつなげて実行し、ステップごとの出力を確認できます。

[GitHub からダウンロード](https://github.com/seemilit/pipeterminal/releases) · [Gitee からダウンロード](https://gitee.com/seemilit/pipeterminal/releases)

![Java のビルド、JAR のアップロード、デプロイスクリプト、ヘルスチェックを並べた PipeTerminal の編集画面。](docs/guide/ja/images/pipeterminal-workflow-editor.svg)

*v0.0.31 のワークフローエディターで表示した Java デプロイのサンプルです。矢印は実行順を示します。*

## [図解ガイド](docs/guide/ja/README.md) · [ワークフロー](docs/guide/ja/workflows.md) · [ステップ](docs/guide/ja/nodes.md) · [ホスト](docs/guide/ja/hosts.md) · [設定](docs/guide/ja/settings.md) · [トラブルシューティング](docs/guide/ja/troubleshooting.md)

## ダウンロードとインストール

リリースページの添付ファイルから Windows x64 用のパッケージを選びます。

| 使い方 | パッケージ |
| --- | --- |
| PC にインストールする | `PipeTerminal-Premium-Setup-x64-<version>.exe` |
| インストールせずに使う | `PipeTerminal-Premium-x64-<version>.zip`. ZIP を展開して次のファイルを起動 `PipeTerminal.exe`. |

GitHub の **Source code** はソースコードのアーカイブです。

## クイックスタート

**ローカルで試す** · ワークフローを作成し、「待機」をキャンバスにドラッグして **開始 → 待機** とつなぎます。3 秒に設定して **実行** を押すと実行タブが開きます。サーバー、Git、Maven は不要です。

![ローカルで試す](docs/guide/ja/images/first-run.svg)

**サーバーに接続する** · **ホスト** を開いて **＋** をクリックし、サーバーアドレス、SSH ポート、ユーザー名、認証情報を入力します。保存したホストをダブルクリックするとターミナルが開きます。初回接続時は管理者と SSH ホストのフィンガープリントを確認してください。ターミナルの **ファイル転送** からアップロードやダウンロードができます。 [SFTP ガイド](docs/guide/ja/hosts.md#アップロードとダウンロード)。

先に転送先を開きます。アップロードなら右側のリモートフォルダー、ダウンロードなら左側のローカルフォルダーを選びます。

![ファイル転送（左がローカル、右がリモート）](docs/guide/ja/images/sftp.svg)

## 機能ガイド

<details>
<summary>ステップを追加して接続する</summary>

モジュールをキャンバスへドラッグするか、「ステップを追加」を使います。ノードの接続点から次のノードへドラッグして実行順を決めます。Git の取得、コミットとプッシュ、ブランチのマージ、Maven、JAR・ファイル・フォルダーの転送、Windows や Linux のコマンド、リモートシェル、待機、ヘルスチェックなどを組み合わせられます。

![画面イメージ · ステップを追加して接続する](docs/guide/ja/images/pipeterminal-add-step.svg)

接続線の **＋** でステップを挿入できます。2 台にデプロイする場合はビルド後に分岐し、両方の完了を待つ位置で合流させます。

![ステップを追加して接続する](docs/guide/ja/images/join.svg)

</details>

<details>
<summary>ステップの設定を編集する</summary>

ノードを選んでパラメーターを開きます。Maven では `pom.xml` があるフォルダーと成果物名を設定します。JAR のアップロードでは成果物、ホスト、転送先を指定します。見分けやすい名前を各ノードに付けられます。

![画面イメージ · ステップの設定を編集する](docs/guide/ja/images/pipeterminal-node-parameters.svg)

</details>

<details>
<summary>コマンドとスクリプトを設定する</summary>

ローカルでは Windows 用、リモートでは Linux 用のコマンド／スクリプトを使います。実行方式とインタープリターを選び、必要に応じて作業ディレクトリ、引数、タイムアウトを指定します。リモートの場合は保存済みホストも選びます。図の例はメッセージと現在のディレクトリを表示します。

![画面イメージ · コマンドとスクリプトを設定する](docs/guide/ja/images/pipeterminal-script.svg)

</details>

<details>
<summary>ホストに接続してファイルを転送する</summary>

アドレス、SSH ポート、ユーザー名、認証方式を登録し、保存したホストをダブルクリックして接続します。ターミナル上部に接続状態が表示されます。よく使うディレクトリや既定の場所を保存できます。ファイル転送画面ではアップロード、ダウンロード、進捗確認ができます。

![画面イメージ · ホストに接続してファイルを転送する](docs/guide/ja/images/pipeterminal-host-connection.svg)

</details>

<details>
<summary>実行状況を確認する</summary>

編集画面で実行すると、実行画面に進捗と各ステップの状態が表示されます。ノードや出力フィルターでログを絞り込めます。実行中は停止でき、終了後は実行履歴で確認できます。

![画面イメージ · 実行状況を確認する](docs/guide/ja/images/pipeterminal-workflow-run.svg)

キャンバスの余白をクリックすると出力全体に戻ります。ターミナルのタブを実行画面の右端にドラッグすると、進捗とサービスのログを並べて確認できます。

![実行状況を確認する](docs/guide/ja/images/panes.svg)

</details>

<details>
<summary>テーマを切り替える</summary>

歯車から **設定 → 外観** を開きます。メイン画面と Shell のテーマを個別に選び、プレビューを確認して保存します。

![テーマを切り替える](docs/guide/ja/images/shell-theme.svg)

</details>

## 例 · Java サービスをデプロイする

PC に JDK と Maven を用意し、**ホスト** に Linux のテストサーバーを追加します。SSH アカウントで JAR をアップロードできることを確認し、デプロイスクリプトも事前に動作確認します。

新しいワークフローを作成し、**開始** から次の 4 ステップを順番につなぎます。

| ステップ | モジュール | 設定 |
| --- | --- | --- |
| 1. Java アプリをビルド | **ビルド → Maven パッケージ作成** | `pom.xml` があるプロジェクトディレクトリを選び、成果物に `demo-app` などの名前を付けます。 |
| 2. JAR をアップロード | **ファイルアップロード → JAR パッケージ** | 成果物、テストサーバー、転送先（例 `/opt/demo/incoming`）を指定します。必要に応じてディレクトリの自動作成を有効にします。 |
| 3. デプロイスクリプトを実行 | **コマンドとスクリプト → Linux コマンド/スクリプト** | 同じサーバーで作業ディレクトリとスクリプトの起動コマンドを指定します。スクリプトは手順 2 で転送した JAR を使います。 |
| 4. サービスの準備完了を確認 | **フロー制御 → ヘルスチェック** | 同じサーバーで確認コマンドを実行します。終了コード 0 が成功を表します。間隔、最大待機時間、連続成功回数を設定できます。 |

Spring Boot Actuator が有効で、テストサーバーからヘルスエンドポイントにアクセスできる場合は、`curl -fsS http://127.0.0.1:8080/actuator/health` のポートとパスを実環境に合わせて使えます。ヘルスチェックで、スクリプトの終了後にサービスが応答できることを確認します。

実行画面でステップを選ぶと、その出力を確認できます。過去の実行は編集画面の実行履歴から参照できます。以前の設定を復元するには [バージョン履歴](docs/guide/ja/workflows.md#バージョン履歴) を使います。
