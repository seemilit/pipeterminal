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

#### Alternating, hovered and selected rows

A subtle change in background helps you read across alternating rows. Hovering adds a light tint of the accent color. Clicking a row gives it a stronger tint that stays when you move the pointer away.

To compare the two states, select a row in deployment history and hover over the next one. Custom themes derive these colors from the panel background, text and accent colors.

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

## Export and import configurations

The free edition shows this option. Using it requires Plus.

#### Select workflows and hosts on the original PC

Open **Export** in the sidebar. Nothing is selected initially. Expand Workflows and Hosts to select entries, check a group to select its contents or use **Select all** for both. Selecting a workflow does not select its hosts. For example, select both Orders and Staging if Orders uploads to and restarts a service on Staging.

![Illustration · Select workflows and hosts on the original PC](images/transfer-select.svg)

#### Choose a transfer password

Create a **Transfer password** for the file and repeat it in **Confirm password**. Click **Export** to save a `.pthosts` file. Import requires the same password. Keep it separately. If lost, export again on the original PC.

Login passwords and key passphrases are excluded unless you check the option. Only private key paths are saved. Transfer key files securely yourself. Scripts and commands are copied as written, so check for embedded secrets before sharing.

#### Import on the new PC and resolve name conflicts

Open **Export** and switch to **Import** at the top. Choose a conflict policy, enter the transfer password and click **Import** to select a trusted file. Expand the details to check names before confirming. The new PC encrypts the imported configurations locally.

**Rename automatically** uses the next available suffix, such as Staging (1). Workflows imported with that host follow the new name. **Skip existing items** preserves local entries. **Overwrite existing items** asks again and clears saved passwords omitted from the archive.

![Illustration · Import on the new PC and resolve name conflicts](images/transfer-rename.svg)

Before running, check host references, scripts, project directories, private key paths and startup commands. If the workflow uses a queue, join that same queue on the new PC.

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
