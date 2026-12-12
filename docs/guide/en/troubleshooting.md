# Troubleshooting

[Getting started](README.md) · [Workflows](workflows.md) · [Node reference](nodes.md) · [Hosts](hosts.md) · [Settings](settings.md)

## Which log to open

Open run history for step output, session logs for SSH, or application errors for a window failure. Version history restores saved settings.

![Which log to open](images/which-log.svg)

## SSH connection fails

For a timeout check network, host and port. If authentication fails, check the account and key. If the host fingerprint changed, verify it with the administrator before continuing.

![SSH connection fails](images/connect-error.svg)

## A step will not run

Select the marked node. Check required fields, host references and local tools. After fixing them, run just that step with the necessary input files.

![A step will not run](images/validation.svg)

## Transfer does not start

Check the clipboard type, destination focus and write permission. Copy the file again from a connected session. Check the transfer list before repeating.

![Transfer does not start](images/paste-error.svg)

## Script finished but service unavailable

A successful launch command can leave a process that exits later. Check the application log, working directory, configuration, process and listening port. Add a health check after launch.

![Script finished but service unavailable](images/startup.svg)

[Track, cancel and resume](hosts.md#track-cancel-and-resume)
