# PipeTerminal

[简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

**Connect to Linux servers from Windows, transfer files, and turn repeatable deployments into visual workflows.**

- **Hosts** · Save SSH connections and common directories, run terminal commands, and transfer files via SFTP.
- **Workflows** · Connect Git operations, builds, uploads, scripts, and health checks. Run the same workflow for each release and inspect output by step.

[Download from GitHub](https://github.com/seemilit/pipeterminal/releases) · [Download from Gitee](https://gitee.com/seemilit/pipeterminal/releases)

![PipeTerminal workflow editor showing a Java build, JAR upload, deployment script, and readiness check.](docs/images/pipeterminal-workflow-editor.png)

*The v0.0.31 workflow editor with a sample Java deployment. Arrows show the execution order.*

## Download and install

Choose a Windows x64 package from the release assets.

| How to run it | Package |
| --- | --- |
| Install on your PC | `PipeTerminal-Premium-Setup-x64-<version>.exe` |
| Run without installing | `PipeTerminal-Premium-x64-<version>.zip`. Extract the ZIP and run `PipeTerminal.exe`. |

GitHub’s **Source code** archives contain the project source.

## Quick start

**Connect to a server** · Open **Hosts**, click **＋**, and enter the host, SSH port, username, and credentials. Save the host and double-click it to open a terminal. Verify the SSH host fingerprint with your administrator on the first connection. Use **File transfer** in the terminal to upload or download files. [SFTP guide (Chinese)](docs/sftp.md).

**Run your first workflow** · This example runs locally and prints one line.

1. Open **Workflows**, click **＋**, and create a workflow called `Local check`.
2. Choose **Add step → Commands and scripts → Win commands/scripts**. The first step connects to **Start**.
3. Choose **Script** and **PowerShell**, select an existing local working directory, and enter the following:

   ```powershell
   Write-Output 'PipeTerminal OK'
   ```

4. Click **Run** in the editor to open the run view and start the workflow. Look for `PipeTerminal OK` in the output. If the panel is collapsed, click **Show run output**.

## Feature walkthrough

### Add and connect steps

Create a workflow and drag a module onto the canvas, or use **Add step**. Drag from a node’s connector to the next node to set the execution order. Common steps include Git pull, commit and push, branch merging, Maven builds, JAR, file and folder uploads, Windows and Linux commands and scripts, opening a remote shell, waits, and health checks.

![Interface diagram · Add and connect steps](docs/images/pipeterminal-add-step.svg)

### Configure a step

Select a node and open the parameters panel. For Maven, set the project folder containing `pom.xml` and the artifact name. In the JAR upload step, choose the artifact, server, and destination. Give nodes descriptive names to make runs easier to follow.

![Interface diagram · Configure a step](docs/images/pipeterminal-node-parameters.svg)

### Configure commands and scripts

Use **Win commands/scripts** for local work and **Linux commands/scripts** for remote work. Choose command or script mode and an interpreter, then set the working directory, arguments, and timeout as needed. Remote steps also need a saved host. The example only prints a message and the current directory.

![Interface diagram · Configure commands and scripts](docs/images/pipeterminal-script.svg)

### Connect to a host and transfer files

Add a host with an address, SSH port, username, and authentication method. Save it and double-click the host to open a terminal. The header shows the connection status. You can save frequently used directories, set a default, and use **File transfer** to upload or download files and track progress.

![Interface diagram · Connect to a host and transfer files](docs/images/pipeterminal-host-connection.svg)

### Follow a workflow run

Click the run button in the editor to start the workflow. The run view shows progress and individual node states. Select a node or use the output filter to inspect its logs. Stop a run from the run view or revisit completed runs in **Execution history**.

![Interface diagram · Follow a workflow run](docs/images/pipeterminal-workflow-run.svg)

### Choose a theme

Open the theme settings from the sidebar. Choose the interface and Shell themes separately, check both previews, and save your changes.

![Interface diagram · Choose a theme](docs/images/pipeterminal-themes.svg)

## Example · Deploy a Java service

Install a JDK and Maven locally. Add a Linux test server under **Hosts**, check that the SSH account can upload the JAR and run the deployment script, and verify the script before using it in the workflow.

Create a workflow and connect the following four steps in order from **Start**.

| Step | Module | Configuration |
| --- | --- | --- |
| 1. Build the Java app | **Build → Maven package** | Choose the project directory containing `pom.xml` and name the artifact, for example `demo-app`. |
| 2. Upload the JAR | **File upload → JAR package** | Select the artifact, test server, and upload directory, such as `/tmp/demo-app`. Enable directory creation if needed. |
| 3. Run the deployment script | **Commands and scripts → Linux commands/scripts** | On the same server, set the working directory and enter the command that runs your script. The script uses the JAR from step 2. |
| 4. Check readiness | **Flow control → Health check** | Run a check on the same server. Exit code 0 indicates success. Set the interval, maximum wait, and required consecutive successes as needed. |

If Spring Boot Actuator is enabled and your test server can reach the health endpoint, try `curl -fsS http://127.0.0.1:8080/actuator/health` with your service’s port and path. The health check confirms the service can respond after the deployment script exits.

Select a step in the run view to inspect its output. Open **Execution history** in the editor to revisit past runs. To recover a previous workflow configuration, use [version history (Chinese)](docs/history.md).
