# Hosts

[Getting started](README.md) · [Workflows](workflows.md) · [Node reference](nodes.md) · [Settings](settings.md) · [Troubleshooting](troubleshooting.md)

## Host basics

#### Save a connection

In Hosts click ＋. Save separate entries for different accounts. For several folders under the same account, add locations to one entry.

![Save a connection](images/pipeterminal-host-connection.svg)

#### Reuse a host

Double-click for a terminal. Choose the same host in a remote command, upload or health check. Verify each destination before running.

![Reuse a host](images/host-use.svg)

## Connection settings

### Add a host

Enter an IP or hostname, SSH port and username. Verify the first host key fingerprint with the administrator. If Shell works but files do not, check SFTP access separately.

![Add a host](images/host-form.svg)

### Password or private key

Choose password or a local private key. Enter the key passphrase if required. After moving PCs, select the key again. Never paste a private key into a log.

![Password or private key](images/identity.svg)

### Default and direct paths

Add one location per directory. Mark the usual one as default. Use direct connect on another row to open that folder without changing the default.

![Default and direct paths](images/places.svg)

### Run a command on connection

Enable the command on the correct path row. Start with pwd. Once the directory is correct, follow the log. A quiet terminal may be waiting for new lines.

`/opt/demo/logs` → `tail -n 20 -f app.log`

![Run a command on connection](images/auto-cmd.svg)

### Save and restore

Check the saved version in history before restoring. After a rename, review the hosts selected by workflow nodes. Reconnect to verify edits.

![Save and restore](images/host-save.svg)

## Terminal tips

### Switch sessions

Each connection has its own number. Match the tree and tab before sending commands. After reconnecting, verify the current folder again.

![Switch sessions](images/tabs.svg)

#### Copy or interrupt

With text selected, Ctrl+C copies and clears the selection. Release and press again to stop tail even when scrolled up. Ctrl+Shift+C keeps the selection. Use Interrupt to stop directly.

![Copy or interrupt](images/interrupt.svg)

### Search and session logs

Press Ctrl+F and enter a request ID. Enter moves forward, Shift+Enter goes back, Aa matches case and Esc closes search. Open Logs to review the session beyond the visible output.

![Search and session logs](images/find.svg)

#### Read timestamps

The first timestamp records receipt. The next may come from the application. Hide the first to compare server events. Use a log marker to inspect later output while the session retains it.

![Read timestamps](images/two-times.svg)

### Follow terminal paths

Expand the file panel beside the command field. Hold Ctrl and click an underlined path. A folder opens directly. A file is selected in its parent folder. Drag the divider to resize.

![Follow terminal paths](images/jump.svg)

### Page through large directories

Enable directory protection for the exact path. Run ls or ll alone at the prompt. Filter by name, type or time. Add subdirectories separately.

![Page through large directories](images/guard.svg)

## Server status

### Resource usage

Show the status panel and check sample time, CPU, memory, swap and disk usage. Compare the same mount point when checking the disk in detail.

`df -h`

![Resource usage](images/monitor.svg)

### Identify a process

Hover over a process to see its PID and launch command. For Java, compare the JAR path and port before taking action.

![Identify a process](images/process.svg)

## Remote files

### Context menus

Right-click empty space for current-directory actions such as upload. Right-click a file for rename, permissions or download. Check the full path before deleting.

![Context menus](images/context.svg)

### Edit remote text

Open the file editor. If the remote file changed, save a local copy and compare the latest version before overwriting.

![Edit remote text](images/editor.svg)

### Run a script

Choose the script action and supply arguments. If the terminal is busy, check the input field for a prepared command before sending it again.

![Run a script](images/script-menu.svg)

### Inspect a remote log

Right-click an uncompressed log to view the last lines, follow new output or find a literal keyword. Use a request ID to narrow results.

![Inspect a remote log](images/tail.svg)

## File transfer

### Upload and download

Open File transfer. Local files are on the left and remote files on the right. Open the destination first. Select files on the other side and choose the direction.

![Upload and download](images/sftp.svg)

#### Navigate folders

Back follows history. Up opens the parent. Click a path segment to jump directly. Use Layout beside the view selector to move the file panel.

![Navigate folders](images/paths.svg)

### Drag, copy and paste

Drop onto a folder or empty space in the destination. For an internal download, copy remotely and paste into the local list. For Explorer, choose Copy to Windows clipboard. Copy path transfers text only.

![Drag, copy and paste](images/clipboard.svg)

### Track, cancel and resume

Open the transfer list to check progress, cancel or locate the destination. To resume, keep the same source, destination and temporary files. Changed data may require a restart.

![Track, cancel and resume](images/resume.svg)

#### Download an active log

A download covers the size at the start. Later lines need another download or live tracking. If the file rotates, check its name and size again.

![Download an active log](images/growing.svg)

[Health check](nodes.md#health-check)
