# Node reference

[Getting started](README.md) · [Workflows](workflows.md) · [Hosts](hosts.md) · [Settings](settings.md) · [Troubleshooting](troubleshooting.md)

## Git

### Update, merge and push

Choose the local source checkout and commit your changes there. Leave the source branch blank to use its current branch. Select the receiving checkout and branch as the target. Pull updates the target first. The merge uses committed source changes, then pushes the target.

![Update, merge and push](images/merge.svg)

#### Conflicts and rejected pushes

Choose rollback to stop on conflicts or resolve files manually. Review both versions and the result before continuing. If push fails, check the local commit and remote history before retrying.

![Conflicts and rejected pushes](images/conflicts.svg)

### Update, commit and push

Stage only the intended changes. Check the repository and branch, write a commit message and choose a conflict policy. Unstaged changes stay local. Review the staged differences with

`git diff --cached`

![Update, commit and push](images/commit.svg)

### Pull changes

Select the checkout that will be built. Check its current branch and upstream. If a pull fails, inspect the first Git error before running Maven.

`git status -sb`

![Pull changes](images/pull.svg)

## Build

### Maven package

Select the folder containing pom.xml. Check Java and Maven on this PC. Name the artifact group and set a timeout in seconds. Use the target checkout from the merge step.

`mvn clean package`

![Maven package](images/pipeterminal-node-parameters.svg)

#### Filter multiple modules

Use a unique group per build. Leave the filter empty for all matching packages or separate file patterns with semicolons. If the build succeeds but the group is empty, check filenames in target.

`demo-api-*.jar;demo-worker-*.jar`

![Filter multiple modules](images/maven-filter.svg)

## Commands and scripts

### Windows commands

Choose the local directory and interpreter. Use PowerShell to check the package date before upload. CMD uses different syntax.

`Get-ChildItem .\target\*.jar | Select-Object Name,LastWriteTime`

![Windows commands](images/win.svg)

### Linux commands

Select a saved host, remote working directory and shell. Use Bash for Bash syntax. If a script works only in an interactive terminal, compare these values in both sessions.

`pwd; whoami; echo "$PATH"`

![Linux commands](images/pipeterminal-script.svg)

#### Arguments with spaces

Pass each argument as one JSON array element. Quote its expansion in the script to preserve spaces.

`["order service.jar","test"]` → `test -r "$1"`

![Arguments with spaces](images/args.svg)

### Wake server

Opens an interactive Shell in the selected directory. To watch a log, choose its folder and run the command below. Opening the tab does not confirm service readiness.

`tail -f app.log` → `Ctrl+C`

![Wake server](images/wake.svg)

## Uploads

### Upload JAR files

Select the build group, host and remote folder. The optional filter narrows the group. When running this step alone, verify the existing local JAR and its modification time. Rebuild first if missing or outdated.

![Upload JAR files](images/jar.svg)

### Upload a file

Choose a local file and remote directory. Decide whether to create missing directories and stop or overwrite on collisions. Use a separate Linux step to run an uploaded script.

![Upload a file](images/single-file.svg)

### Upload a folder

The upload includes the source folder. Select its parent as the destination. For a site, confirm the final path of index.html. After an interruption verify the destination before switching traffic.

![Upload a folder](images/folder.svg)

## Flow control

### Wait

Enter seconds. Use short waits to check how branches join. A fixed delay cannot tell you whether a service is ready.

![Wait](images/wait.svg)

### Health check

Select the remote host and a command that returns zero on success. Try a 120 s limit, 3 s interval and two consecutive successes. Check the application endpoint as well as the port.

`curl -fsS --max-time 3 http://127.0.0.1:8080/health`

![Health check](images/health.svg)

#### Consecutive successes

Failure resets the count. With these exit codes the fourth attempt passes.

`0 → 1 → 0 → 0`

![Consecutive successes](images/streak.svg)

[Run a command on connection](hosts.md#run-a-command-on-connection)
