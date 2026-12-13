# PipeTerminal

**在 Windows 上连接 Linux 主机，把重复的发布操作画成流程。**

临时排查问题时，双击已保存的主机即可打开 SSH 终端，收发文件可以直接用 SFTP。需要反复发版时，把构建、上传、部署和健康检查连在同一张画布上；运行后，点选节点就能查看那一步的输出。

[下载 Windows x64 版](https://github.com/seemilit/pipeterminal/releases) · [Gitee 下载](https://gitee.com/seemilit/pipeterminal/releases) · [快速上手](#quick-start) · [中文使用手册](docs/guide/README.md)

![PipeTerminal 的流程编辑器。画布上的四个节点依次构建 Java 应用、上传 JAR、执行部署脚本和确认服务就绪。](docs/images/pipeterminal-workflow-editor.png)

*图中是 v0.0.31 的流程编辑界面。「发布 Java 服务」示例使用演示配置，箭头表示执行顺序。*

**按用途查手册**　[编辑流程](docs/guide/workflows.md) · [节点参数](docs/guide/nodes.md) · [主机与终端](docs/guide/hosts.md) · [设置](docs/guide/settings.md) · [排查问题](docs/guide/troubleshooting.md)

在软件里，点右上角齿轮左边的 **使用手册**，可以直接搜索功能名或报错信息。

在流程、主机配置、设置或 Shell 执行页点击 **AI**，即可查看当前场景的简短说明。 [本地配置助手](docs/guide/README.md#本地配置助手)

## 下载与安装

打开发行页，在同一版本的附件中按使用方式选包。

| 想怎么用 | 下载哪个文件 |
| --- | --- |
| 安装到电脑 | `PipeTerminal-Premium-Setup-x64-<版本>.exe` |
| 解压后直接用 | `PipeTerminal-Premium-x64-<版本>.zip`，解压后运行 `PipeTerminal.exe` |

发行包已包含运行环境，无需另装 Python。使用便携版时请保留整个解压目录。GitHub 的 **Source code** 附件是源码压缩包。

<a id="quick-start" name="quick-start"></a>

## 快速上手

### 在本机跑通第一个流程

这个例子只用一个「等待」节点，在 Windows 本机即可完成。

1. 打开 **流程**，点击列表上方的 **＋**，新建一个名为「第一次运行」的流程。
2. 从模块库的 **流程控制** 拖一个 **等待** 节点到画布，把 **开始** 的输出端口连到它。
3. 选中等待节点，把右侧的 **等待时间（秒）** 设为 `3`。点 **执行**，软件会打开执行页并开始计时。
4. 点选等待节点查看输出。看到「等待结束，继续执行」，就说明这个节点已跑完。

![在本机创建并执行一个等待 3 秒的流程](docs/images/guide/first-run.svg)

### 连接主机并传文件

1. 打开 **主机**，点击 **＋**，填写服务器地址、SSH 端口、用户名和登录凭据。
2. 保存后双击主机。首次连接时，向管理员核对 SSH 主机指纹，再进入终端。
3. 点击终端右上角的 **文件传输**，在本地与远程目录之间上传或下载文件。上传前先在右侧打开远端目标目录，下载前先在左侧打开本地保存目录。

![SFTP 双栏操作示意，左侧为本机，右侧为测试机](docs/images/guide/sftp.svg)

<details>
<summary>每天都要看同一份日志？把目录和命令存到主机里</summary>

在主机的 **默认访问位置** 添加日志目录，例如 `/opt/demo/logs`。勾选这一行的 **执行命令**，先填 `pwd`，点 **直接连接** 核对路径。确认后改为 `tail -n 50 -f app.log`，下次从该位置连接就能看到最近 50 行和后续输出。

![设置日志目录、勾选执行命令并直接连接](docs/images/guide/auto-cmd.svg)

[更多终端技巧](docs/guide/hosts.md#终端技巧) · [下载仍在写入的日志](docs/images/guide/growing.svg)

</details>

## 示例 · 发布 Java 服务

以截图里的流程为例，先准备本机 **JDK 和 Maven**、一台已添加到 **主机** 的 Linux 测试服务器，以及验证过的部署脚本。确认 SSH 账号有权限上传 JAR 和执行部署。

在 **流程** 里新建一个发布流程，从 **开始** 按下表顺序连接四个节点。

| 节点 | 模块 | 配置 |
| --- | --- | --- |
| 1. 构建 Java 应用 | **构建 → Maven 打包** | 选择包含 `pom.xml` 的项目目录，填写产物名称，例如 `demo-app`。 |
| 2. 上传 JAR 到测试机 | **文件上传 → JAR 包** | 选用产物 `demo-app`，选择测试服务器和上传目录，例如 `/opt/demo/incoming`。如需自动建目录，勾选 **目录不存在时创建**。 |
| 3. 执行部署脚本 | **命令与脚本 → Linux 命令/脚本** | 选择同一台服务器，填写部署脚本的工作目录和启动命令。脚本从第 2 步的上传目录读取 JAR。 |
| 4. 确认服务就绪 | **流程控制 → 健康检查** | 在同一台服务器运行检查命令。退出码为 0 表示通过，可设置检查间隔、最长等待和连续成功次数。 |

![发布前核对产物、上传目录、部署命令和健康检查，最后可选打开终端](docs/images/guide/release.svg)

图中第 5 步 **唤醒服务器** 可选。想在发布后继续观察日志时，可以加上这一步，打开终端跟踪应用日志。

如果应用启用了 Spring Boot Actuator，且测试服务器能访问健康接口，可以用 `curl -fsS http://127.0.0.1:8080/actuator/health` 检查。将端口和路径换成实际值。部署脚本退出后，服务可能仍在启动，健康检查可以确认它已经能响应请求。

## 查看执行结果

在执行页点一个节点，**执行输出** 只显示这一步的日志。点画布空白处，或选择 **全部步骤**，就能回到完整输出。想同时看服务日志，把终端页签拖到执行页右侧，出现分栏提示后松开。

![左边查看流程进度，右边观察服务日志](docs/images/guide/panes.svg)

| 接下来想做什么 | 操作 |
| --- | --- |
| 只复查服务是否就绪 | 右键健康检查，选 **仅执行此节点**。 |
| 从上传继续 | 确认本机 JAR 是本次构建的文件，再右键上传节点，选 **从此节点开始执行**。 |
| 找上次失败的原因 | 回到编辑页打开 **执行记录**，按运行时间找日志。 |
| 找回改动前的配置 | 打开 **历史版本**，核对保存时间和内容后恢复。 |

## 局域网部署队列

多人共用测试环境时，在 **设置 → 局域网协作** 开启广播，从流程编辑页顶部的 **队列** 创建或加入并绑定同一个队列。只有完整执行会排队。单节点、多选和从此处执行都会直接运行。

![教学示意图 · 绑定流程并加入排队](docs/images/guide/lan-queue.svg)

[查看操作步骤 · 局域网部署队列](docs/guide/workflows.md#局域网部署队列)

## 导出与导入配置

换电脑时，从左侧 **导出** 同时勾选流程和它用到的主机。到新电脑打开同一入口，切换到 **导入**，输入迁移密码。默认会给重名配置加序号，保留已有配置。

![教学示意图 · 在原电脑选择流程和主机](docs/images/guide/transfer-select.svg)

[查看操作步骤 · 导出与导入配置](docs/guide/settings.md#导出与导入配置)

免费版可查看入口，使用这两项功能需要 Plus 授权。

## 更多操作图解

<details>
<summary>添加节点、插入步骤和连接分支</summary>

从模块库拖入节点，或用 **添加流程** 菜单。拖动节点端口连线，箭头决定执行顺序。要在上传和重启之间加一道检查，可以从原连线上插入步骤。

![在上传和重启之间插入检查](docs/images/guide/insert.svg)

同一个构建结果可以上传到两台主机。把两条分支接到同一个后续节点，等两边都完成后再继续。

![两台主机分别发布后汇合](docs/images/guide/join.svg)

[画布操作与快捷键](docs/guide/workflows.md#编辑流程)

</details>

<details>
<summary>配置 Git、Maven 和 JAR 上传</summary>

合并前先确认方向。源分支提供代码，目标分支接收代码。下图把 `feature-login` 合入 `test`，后面的 Maven 节点应当在目标工作区打包。

![确认分支合并方向](docs/images/guide/merge.svg)

选中节点，在右侧 **参数窗** 填写项目目录和产物名称。给节点改名只影响显示，上传步骤仍要按 **产物名称** 找打包结果。

![Maven 产物名称与上传 JAR 的对应关系](docs/images/guide/jar.svg)

[Git 节点](docs/guide/nodes.md#git) · [构建](docs/guide/nodes.md#构建) · [上传文件和文件夹](docs/guide/nodes.md#文件上传)

</details>

<details>
<summary>配置本机命令和远程脚本</summary>

Windows 本机选 **Win 命令/脚本**，远程主机选 **Linux 命令/脚本**。先选解释器和工作目录，再填写命令或脚本。远程节点还要选择主机。**试运行会真实执行命令**，第一次可以用 `pwd` 核对远程目录。

![Linux 脚本的主机、工作目录、解释器和脚本内容](docs/images/pipeterminal-script.svg)

[命令与脚本参数](docs/guide/nodes.md#命令与脚本)

</details>

<details>
<summary>切换主界面和 Shell 配色</summary>

打开右上角 **设置 → 外观**。主界面和 Shell 可以分别选主题，比如主界面用「银霜」，终端用「经典深色」。两处都选「银霜」就能统一为浅色。确认预览后保存。

队列表格、文件列表和传输列表跟随主界面主题。鼠标移过时颜色较浅，选中后颜色更明显。

![主界面用浅色，终端单独使用深色](docs/images/guide/shell-theme.svg)

[自定义主题和终端颜色](docs/guide/settings.md#外观)

</details>

---

[English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)
