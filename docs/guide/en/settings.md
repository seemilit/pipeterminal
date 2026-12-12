# Settings

[Getting started](README.md) · [Workflows](workflows.md) · [Node reference](nodes.md) · [Hosts](hosts.md) · [Troubleshooting](troubleshooting.md)

## Open settings

#### Find a preference

Click the gear at the top right. Select a category on the left. Some options depend on the installed edition and current license.

![Find a preference](images/settings-map.svg)

## General

### Change language

Select a language and reopen the guide. Commands and remote output keep their original language. For garbled output, check the program’s encoding.

![Change language](images/language.svg)

## Appearance

### Application theme

Preview a theme. Check selected rows, disabled buttons and workflow connections before saving. Cancel to discard the preview.

![Application theme](images/pipeterminal-themes.svg)

### Shell theme

Choose the terminal palette separately. Compare command text, errors and selected text against the background, then save.

![Shell theme](images/shell-theme.svg)

### Custom colors

Start from the closest theme, select Custom and give it a name. Use the picker or enter a hex or RGB value. Each component ranges from 0 to 255.

`#172033` = `rgb(23, 32, 51)`

![Custom colors](images/custom.svg)

#### ANSI palette

Base colors control ordinary text and background. ANSI entries control indexed colors requested by programs. Compare normal and bright variants.

![ANSI palette](images/ansi.svg)

### Pictures and patterns

Choose a local image or a pattern and color. Clear the image and disable decoration for a plain background. After moving the file, select it again.

![Pictures and patterns](images/background.svg)

## Privacy

### Hide usernames

Mask the login name separately. The password field has its own visibility control. Hide it again before sharing your screen.

![Hide usernames](images/username.svg)

### Mask IP and port

Masking affects display only. The original address is used for SSH. Inspect terminal output, scripts and logs separately before sharing.

![Mask IP and port](images/privacy.svg)

## License

### Manage activation

Check the status. Paste the complete code to activate. After activation or removal, save your work, finish transfers and restart when prompted.

![Manage activation](images/license.svg)

## Help and diagnostics

### Application version

Open About. When reporting a problem, include this version, the steps, the expected result and what happened.

![Application version](images/about.svg)

### Diagnostic logs

For application exceptions, match the event time in the error log under the program folder. Remove credentials before sharing excerpts.

`logs/error.log`

![Diagnostic logs](images/diag.svg)

[SSH connection fails](troubleshooting.md#ssh-connection-fails)

### [Troubleshooting](troubleshooting.md)
