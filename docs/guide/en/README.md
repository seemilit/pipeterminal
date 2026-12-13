# PipeTerminal · Getting started

[Workflows](workflows.md) · [Node reference](nodes.md) · [Hosts](hosts.md) · [Settings](settings.md) · [Troubleshooting](troubleshooting.md)

## Meet PipeTerminal

**Plus** · [LAN deployment queues](workflows.md#lan-deployment-queues) · [Export and import configurations](settings.md#export-and-import-configurations)

#### Choose a workspace

Save a host to open an SSH terminal or move files with SFTP. For a release you repeat, connect build, upload and verification steps in a workflow.

![Choose a workspace](images/start-map.svg)

#### Local and remote

Local commands run on your Windows PC. Linux commands run on the selected host. A test run really executes the command. Check the host before trying it.

## Download and install

#### Windows x64

Open the same release on [GitHub](https://github.com/seemilit/pipeterminal/releases) or [Gitee](https://gitee.com/seemilit/pipeterminal/releases). Choose one of these packages.

Double-click the Setup executable to install. For the portable ZIP, extract everything to a writable folder and launch `PipeTerminal.exe` there. Keep its dependencies alongside it.

![Windows x64](images/download.svg)

#### Prerequisites and updates

No separate Python installation is needed. Install Git for repository steps and a compatible JDK and Maven for builds. Before upgrading, close the old instance and back up its configuration and logs.

## Quick start

#### Your first local run

In Workflows, click **＋** above the list and name your workflow. Drag **Wait** from Flow control. Connect Start to Wait, select the node and set 3 seconds. Click **Run** to open the run tab and start the countdown.

![Your first local run](images/first-run.svg)

#### Checking the result

Select the node to read its output. Try adding a second wait, then right-click it and run just that step. Compare the two runs in execution history.

## Home and session tabs

#### Two ways to use ＋

The list button creates a saved host or workflow. The tab button opens a saved item. In the tree, numbered children are sessions. Closing one keeps its configuration.

Drag list items to reorder them. Hover over icons for names. Narrow lists move extra actions into the overflow menu. The guide next to Settings searches titles and text.

![Two ways to use ＋](images/two-add.svg)

#### Side by side

Drag a terminal tab out of the tab bar and release over the split preview next to a running workflow. Collapse the session tree or toggle focus mode beside Settings for more space.

![Side by side](images/panes.svg)

[Add a host](hosts.md#add-a-host)

[Verify each handoff](workflows.md#verify-each-handoff)

## Local setup assistant

These four panels use built-in local rules and need no API key. Copy the Simplified Chinese requests below as written. Replies follow the interface language.

- **Workflow editor.** Select a step and click **AI** for field hints. Enter `为什么？` for more detail. Only Wait supports filling fields. `生成 5 秒` shows a candidate. `帮我填成 5 秒` fills the selected step with 5 seconds (valid range: 1–86400, whole seconds). `设置节点名称为部署等待` sets a supported step name. You start the workflow yourself.

- **Host form.** Enter `生成 /var/log pwd`, review the path and command, then click **Apply to host form**. You can edit or remove the row marked **Pending manual save**. Autosaving other fields skips this row. Save manually to include it in the host configuration. Running the command on connection is off by default. The assistant cannot read or fill login names, passwords, or private keys. Keep credentials out of the input box.

- **Settings.** Open **AI** in Appearance and enter `切换主题为北境` to preview the built-in Nord application theme. Save on the theme page to keep it. Other ordinary settings sections offer brief help. License and activation details are outside the assistant’s read and write permissions.

- **Shell session.** In the current connected terminal, select exactly `Permission denied`, `No such file or directory`, or `No space left on device`, then click **Attach selection summary**. Only these three errors are recognized. Missing, unknown, multiline, or over-128-cell selections produce no command suggestion. The panel keeps only the error category and displays a suggested command. It never transmits the raw output or types, pastes, or runs commands in the terminal.
