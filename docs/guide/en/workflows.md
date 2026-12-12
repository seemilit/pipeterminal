# Workflows

[Getting started](README.md) · [Node reference](nodes.md) · [Hosts](hosts.md) · [Settings](settings.md) · [Troubleshooting](troubleshooting.md)

## Workflow basics

#### Reading the canvas

Follow arrows from Start. Each card performs one step. Select a card to edit its parameters or click empty space to review the whole workflow.

![Reading the canvas](images/pipeterminal-workflow-editor.svg)

## Editing

### Create and save

#### Automatic saves

Click ＋ or drop a module onto an empty canvas. Name the new item. Edits are saved after about one second of inactivity or when you switch items. Check the save status before closing.

When copying a workflow, review every host, path, branch and script before running the copy.

![Automatic saves](images/create.svg)

### Add steps

#### Drag or use the menu

Search the module library and drag a result onto the canvas. Alternatively, use Add step. Hover over a node and click an edge arrow to add a connected step.

![Drag or use the menu](images/pipeterminal-add-step.svg)

#### Insert between two steps

Click ＋ on the line from upload to restart to insert a check. Ctrl+C on a selected node immediately creates a copy. Check its links before running.

![Insert between two steps](images/insert.svg)

### Connections and layout

#### Move around the canvas

Drag between circular ports. Esc cancels a new line. Select a line and press Delete to disconnect it. Drag empty space to pan and use Ctrl + wheel to zoom. Auto arrange moves cards without changing the links.

![Move around the canvas](images/canvas.svg)

#### Branches and joins

For parallel releases, connect one build to uploads A and B. Connect both to the check so it waits for both. Avoid concurrent writes to the same folder. Use health checks for retries instead of cycles.

![Branches and joins](images/join.svg)

### Node parameters

#### Three different names

The optional node name labels the card. The artifact name links a build to an upload. The filename is the actual file on disk. Verify the working directory with `pwd` before testing a remote script.

![Three different names](images/names.svg)

## [Node reference](nodes.md)

## Runs and records

### Run a workflow

#### Validate and run

Click Run. Correct highlighted fields in the editor if validation fails. The run tab shows progress and read-only parameters. Switching tabs keeps it running. Check the tab number before stopping a run.

![Validate and run](images/pipeterminal-workflow-run.svg)

### Partial runs

#### Choose the scope

Right-click to run one step or start there and continue downstream. Ctrl-click several steps to run only those selected. Skipped builds do not refresh existing JARs.

![Choose the scope](images/scope.svg)

### Output and history

#### Find a failed step

Select a node to filter its output. Click empty space to restore all steps. Open execution history to inspect an earlier run. After stopping, verify uploads and running processes before retrying.

![Find a failed step](images/output.svg)

### Version history

#### Restore configuration

Use Undo for a recent edit. To recover a saved configuration, compare timestamps and contents in version history. Restoring a version cannot undo a push or replace remote files.

![Restore configuration](images/restore.svg)

### Deploy to a test host

#### Verify each handoff

Build with Maven, upload the JAR, run the Linux script, check readiness and optionally open a shell. If the old version still responds, compare the Git commit, JAR timestamp, destination and running process path.

![Verify each handoff](images/release.svg)

[Maven package](nodes.md#maven-package)
