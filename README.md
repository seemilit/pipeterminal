# PipeTerminal

[简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

**Connect to Linux servers from Windows, transfer files, and turn repeatable deployments into visual workflows.**

- **Hosts** · Save SSH connections and common directories, run terminal commands, and transfer files via SFTP.
- **Workflows** · Connect Git operations, builds, uploads, scripts, and health checks. Run the same workflow for each release and inspect output by step.

[Download from GitHub](https://github.com/seemilit/pipeterminal/releases) · [Download from Gitee](https://gitee.com/seemilit/pipeterminal/releases)

![PipeTerminal workflow editor showing a Java build, JAR upload, deployment script, and readiness check.](docs/guide/en/images/pipeterminal-workflow-editor.svg)

*The v0.0.31 workflow editor with a sample Java deployment. Arrows show the execution order.*

## [Illustrated guide](docs/guide/en/README.md) · [Workflows](docs/guide/en/workflows.md) · [Steps](docs/guide/en/nodes.md) · [Hosts](docs/guide/en/hosts.md) · [Settings](docs/guide/en/settings.md) · [Troubleshooting](docs/guide/en/troubleshooting.md)

Click **AI** in the workflow editor, host form, settings, or a Shell session for help with the current screen. [Local setup assistant](docs/guide/en/README.md#local-setup-assistant)

## Download and install

Choose a Windows x64 package from the release assets.

| How to run it | Package |
| --- | --- |
| Install on your PC | `PipeTerminal-Premium-Setup-x64-<version>.exe` |
| Run without installing | `PipeTerminal-Premium-x64-<version>.zip`. Extract the ZIP and run `PipeTerminal.exe`. |

GitHub’s **Source code** archives contain the project source.

## Quick start

**Try a local workflow** · Create a workflow, drag **Wait** onto the canvas and connect **Start → Wait**. Set the delay to 3 seconds and click **Run**. The run tab opens automatically. No server, Git or Maven is needed.

![Try a local workflow](docs/guide/en/images/first-run.svg)

**Connect to a server** · Open **Hosts**, click **＋**, and enter the host, SSH port, username, and credentials. Save the host and double-click it to open a terminal. Verify the SSH host fingerprint with your administrator on the first connection. Use **File transfer** in the terminal to upload or download files. [SFTP guide](docs/guide/en/hosts.md#upload-and-download).

Open the destination folder first. To upload, choose the remote folder on the right. To download, choose a local folder on the left.

![File transfer · local files on the left, remote files on the right](docs/guide/en/images/sftp.svg)

## LAN deployment queues

Sharing a staging environment? Enable **Settings → LAN collaboration**, use **Queues** at the top of each workflow editor to create or join and link the same queue. Only full runs wait. Running selected steps or starting at a step bypasses the queue.

![Illustration · Bind a workflow and queue a run](docs/guide/en/images/lan-queue.svg)

[View instructions · LAN deployment queues](docs/guide/en/workflows.md#lan-deployment-queues)

## Export and import configurations

To move to another PC, open **Export** and select both the workflow and its hosts. On the destination PC, open **Export**, switch to **Import** and enter the transfer password. Name conflicts get a numbered suffix by default.

![Illustration · Select workflows and hosts on the original PC](docs/guide/en/images/transfer-select.svg)

[View instructions · Export and import configurations](docs/guide/en/settings.md#export-and-import-configurations)

Both entries are visible in the free edition. Using them requires Plus.

## Feature walkthrough

<details>
<summary>Add and connect steps</summary>

Create a workflow and drag a module onto the canvas, or use **Add step**. Drag from a node’s connector to the next node to set the execution order. Common steps include Git pull, commit and push, branch merging, Maven builds, JAR, file and folder uploads, Windows and Linux commands and scripts, opening a remote shell, waits, and health checks.

![Interface diagram · Add and connect steps](docs/guide/en/images/pipeterminal-add-step.svg)

Click **＋** on a connection to insert a step. To deploy to two hosts, branch after the build and join the paths when both deployments must finish before the next step.

![Add and connect steps](docs/guide/en/images/join.svg)

</details>

<details>
<summary>Configure a step</summary>

Select a node and open the parameters panel. For Maven, set the project folder containing `pom.xml` and the artifact name. In the JAR upload step, choose the artifact, server, and destination. Give nodes descriptive names to make runs easier to follow.

![Interface diagram · Configure a step](docs/guide/en/images/pipeterminal-node-parameters.svg)

</details>

<details>
<summary>Configure commands and scripts</summary>

Use **Win commands/scripts** for local work and **Linux commands/scripts** for remote work. Choose command or script mode and an interpreter, then set the working directory, arguments, and timeout as needed. Remote steps also need a saved host. The example only prints a message and the current directory.

![Interface diagram · Configure commands and scripts](docs/guide/en/images/pipeterminal-script.svg)

</details>

<details>
<summary>Connect to a host and transfer files</summary>

Add a host with an address, SSH port, username, and authentication method. Save it and double-click the host to open a terminal. The header shows the connection status. You can save frequently used directories, set a default, and use **File transfer** to upload or download files and track progress.

![Interface diagram · Connect to a host and transfer files](docs/guide/en/images/pipeterminal-host-connection.svg)

</details>

<details>
<summary>Follow a workflow run</summary>

Click the run button in the editor to start the workflow. The run view shows progress and individual node states. Select a node or use the output filter to inspect its logs. Stop a run from the run view or revisit completed runs in **Execution history**.

![Interface diagram · Follow a workflow run](docs/guide/en/images/pipeterminal-workflow-run.svg)

Click empty canvas space to see all output again. Drag a terminal tab to the right edge of the run view to watch service logs alongside the workflow.

![Follow a workflow run](docs/guide/en/images/panes.svg)

</details>

<details>
<summary>Choose a theme</summary>

Open **Settings → Appearance** using the gear icon. Choose the interface and Shell themes independently, preview the colors and save.

Queue tables, file lists and transfer lists follow the application theme. Selected rows have a stronger tint than rows under the pointer.

![Choose a theme](docs/guide/en/images/shell-theme.svg)

</details>

## Example · Deploy a Java service

Install a JDK and Maven locally. Add a Linux test server under **Hosts**, check that the SSH account can upload the JAR and run the deployment script, and verify the script before using it in the workflow.

Create a workflow and connect the following four steps in order from **Start**.

| Step | Module | Configuration |
| --- | --- | --- |
| 1. Build the Java app | **Build → Maven package** | Choose the project directory containing `pom.xml` and name the artifact, for example `demo-app`. |
| 2. Upload the JAR | **File upload → JAR package** | Select the artifact, test server, and upload directory, such as `/opt/demo/incoming`. Enable directory creation if needed. |
| 3. Run the deployment script | **Commands and scripts → Linux commands/scripts** | On the same server, set the working directory and enter the command that runs your script. The script uses the JAR from step 2. |
| 4. Check readiness | **Flow control → Health check** | Run a check on the same server. Exit code 0 indicates success. Set the interval, maximum wait, and required consecutive successes as needed. |

If Spring Boot Actuator is enabled and your test server can reach the health endpoint, try `curl -fsS http://127.0.0.1:8080/actuator/health` with your service’s port and path. The health check confirms the service can respond after the deployment script exits.

Select a step in the run view to inspect its output. Open **Execution history** in the editor to revisit past runs. To recover a previous workflow configuration, use [version history](docs/guide/en/workflows.md#version-history).
