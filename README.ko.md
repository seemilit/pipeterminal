# PipeTerminal

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [Español](README.es.md)

**Windows에서 Linux 서버에 연결하고 파일을 전송하며 반복되는 배포 작업을 시각적 워크플로로 구성할 수 있습니다.**

- **호스트** · SSH 연결과 자주 쓰는 디렉터리를 저장하고 터미널 명령과 SFTP 파일 전송을 사용합니다.
- **워크플로** · Git 작업, 빌드, 업로드, 스크립트, 상태 확인을 연결해 반복 실행하고 단계별 출력을 확인합니다.

[GitHub에서 다운로드](https://github.com/seemilit/pipeterminal/releases) · [Gitee에서 다운로드](https://gitee.com/seemilit/pipeterminal/releases)

![Java 빌드, JAR 업로드, 배포 스크립트 실행, 서비스 상태 확인 단계가 있는 PipeTerminal 워크플로 편집기.](docs/guide/ko/images/pipeterminal-workflow-editor.svg)

*v0.0.31의 Java 배포 예제입니다. 화살표는 실행 순서를 나타냅니다.*

## [그림 설명서](docs/guide/ko/README.md) · [워크플로](docs/guide/ko/workflows.md) · [단계](docs/guide/ko/nodes.md) · [호스트](docs/guide/ko/hosts.md) · [설정](docs/guide/ko/settings.md) · [문제 해결](docs/guide/ko/troubleshooting.md)

워크플로 편집기, 호스트 양식, 설정 또는 Shell 세션에서 **AI**를 누르면 현재 화면에 맞는 짧은 안내를 볼 수 있습니다. [로컬 설정 도우미](docs/guide/ko/README.md#로컬-설정-도우미)

## 다운로드 및 설치

릴리스 첨부 파일에서 Windows x64 패키지를 선택하세요.

| 사용 방법 | 패키지 |
| --- | --- |
| PC에 설치 | `PipeTerminal-Premium-Setup-x64-<version>.exe` |
| 설치 없이 실행 | `PipeTerminal-Premium-x64-<version>.zip`. 압축을 풀고 다음 파일 실행 `PipeTerminal.exe`. |

GitHub의 **Source code**는 소스 코드 압축 파일입니다.

## 빠른 시작

**로컬에서 먼저 실행하기** · 워크플로를 만들고 **대기**를 캔버스로 끌어 **시작 → 대기** 순서로 연결합니다. 3초로 설정한 뒤 **실행**을 누르면 실행 탭이 열립니다. 서버나 Git, Maven은 필요하지 않습니다.

![로컬에서 먼저 실행하기](docs/guide/ko/images/first-run.svg)

**서버 연결** · **호스트**에서 **＋**를 클릭하고 서버 주소, SSH 포트, 사용자 이름과 인증 정보를 입력합니다. 저장한 호스트를 두 번 클릭하면 터미널이 열립니다. 첫 연결에서는 관리자에게 SSH 호스트 지문을 확인하세요. 터미널의 **파일 전송**에서 파일을 업로드하거나 다운로드할 수 있습니다. [SFTP 사용 안내](docs/guide/ko/hosts.md#업로드-및-다운로드).

먼저 대상 폴더를 엽니다. 업로드할 때는 오른쪽 원격 폴더를, 다운로드할 때는 왼쪽 로컬 폴더를 선택합니다.

![파일 전송 화면 왼쪽은 로컬, 오른쪽은 원격](docs/guide/ko/images/sftp.svg)

## LAN 배포 대기열

테스트 환경을 공유한다면 **설정 → LAN 협업** 을 켜고 각 워크플로 편집기 상단의 **대기열** 에서 같은 대기열을 만들거나 참여하여 연결하세요. 전체 실행만 대기합니다. 선택한 단계 실행과 특정 단계부터 실행은 즉시 시작됩니다.

![사용 예시 · 워크플로 연결 및 대기](docs/guide/ko/images/lan-queue.svg)

[사용법 보기 · LAN 배포 대기열](docs/guide/ko/workflows.md#lan-배포-대기열)

## 설정 내보내기와 가져오기

PC를 옮길 때는 **내보내기** 에서 워크플로와 사용하는 호스트를 함께 선택하세요. 새 PC에서 같은 화면을 열고 **가져오기** 로 전환한 뒤 이전 암호를 입력하세요. 기본적으로 중복 이름에 번호가 붙습니다.

![사용 예시 · 원래 PC에서 항목 선택하기](docs/guide/ko/images/transfer-select.svg)

[사용법 보기 · 설정 내보내기와 가져오기](docs/guide/ko/settings.md#설정-내보내기와-가져오기)

무료 버전에도 두 메뉴가 표시되며 사용하려면 Plus가 필요합니다.

## 기능 살펴보기

<details>
<summary>단계 추가 및 연결</summary>

모듈을 캔버스로 끌어오거나 **단계 추가**를 사용합니다. 노드의 연결점에서 다음 노드로 끌어 실행 순서를 정합니다. Git 가져오기, 커밋 및 푸시, 브랜치 병합, Maven 빌드, JAR·파일·폴더 업로드, Windows 및 Linux 명령과 스크립트, 원격 셸 열기, 대기, 상태 검사 등을 조합할 수 있습니다.

![화면 예시 · 단계 추가 및 연결](docs/guide/ko/images/pipeterminal-add-step.svg)

연결선의 **＋**를 누르면 단계를 삽입할 수 있습니다. 두 호스트에 배포하려면 빌드 후 경로를 나누고 두 배포가 모두 끝나야 하는 지점에서 다시 연결합니다.

![단계 추가 및 연결](docs/guide/ko/images/join.svg)

</details>

<details>
<summary>단계 매개변수 설정</summary>

노드를 선택하고 매개변수 창을 엽니다. Maven 단계에서는 `pom.xml`이 있는 폴더와 산출물 이름을 지정합니다. JAR 업로드 단계에서는 산출물, 호스트, 대상 디렉터리를 선택합니다. 실행 중 쉽게 구별하도록 노드 이름을 바꿀 수 있습니다.

![화면 예시 · 단계 매개변수 설정](docs/guide/ko/images/pipeterminal-node-parameters.svg)

</details>

<details>
<summary>명령과 스크립트 설정</summary>

로컬 작업에는 Windows 명령/스크립트, 원격 작업에는 Linux 명령/스크립트를 사용합니다. 실행 방식과 인터프리터를 선택하고 필요에 따라 작업 디렉터리, 인자, 제한 시간을 입력합니다. 원격 단계에서는 저장된 호스트도 지정합니다. 예제는 메시지와 현재 디렉터리만 출력합니다.

![화면 예시 · 명령과 스크립트 설정](docs/guide/ko/images/pipeterminal-script.svg)

</details>

<details>
<summary>호스트 연결 및 파일 전송</summary>

서버 주소, SSH 포트, 사용자 이름, 인증 방식을 저장한 뒤 호스트를 두 번 클릭해 접속합니다. 터미널 상단에 접속 상태가 표시됩니다. 자주 쓰는 디렉터리와 기본 경로를 설정할 수 있습니다. 파일 전송 화면에서 업로드, 다운로드 및 진행률 확인을 할 수 있습니다.

![화면 예시 · 호스트 연결 및 파일 전송](docs/guide/ko/images/pipeterminal-host-connection.svg)

</details>

<details>
<summary>워크플로 실행 상태 확인</summary>

편집 화면에서 실행을 누르면 진행률과 각 노드의 상태가 실행 화면에 표시됩니다. 노드를 선택하거나 출력 필터를 사용해 로그를 확인합니다. 실행을 중지할 수 있으며 완료된 작업은 실행 기록에서 확인할 수 있습니다.

![화면 예시 · 워크플로 실행 상태 확인](docs/guide/ko/images/pipeterminal-workflow-run.svg)

캔버스의 빈 곳을 클릭하면 전체 출력으로 돌아갑니다. 터미널 탭을 실행 화면 오른쪽으로 끌면 진행 상황과 서비스 로그를 나란히 볼 수 있습니다.

![워크플로 실행 상태 확인](docs/guide/ko/images/panes.svg)

</details>

<details>
<summary>테마 변경</summary>

톱니바퀴에서 **설정 → 모양**을 엽니다. 메인 화면과 Shell 테마를 따로 선택하고 미리 보기를 확인한 뒤 저장합니다.

대기열 표, 파일 목록, 전송 목록에는 앱 테마가 적용됩니다. 선택한 행은 마우스를 올린 행보다 진하게 표시됩니다.

![테마 변경](docs/guide/ko/images/shell-theme.svg)

</details>

## 예제 · Java 서비스 배포

로컬에 JDK와 Maven을 설치하고 **호스트**에 Linux 테스트 서버를 추가합니다. SSH 계정에 JAR 업로드 및 배포 권한이 있는지 확인하고 배포 스크립트를 먼저 검증합니다.

새 워크플로를 만들고 **시작**에서 아래 네 단계를 순서대로 연결합니다.

| 단계 | 모듈 | 설정 |
| --- | --- | --- |
| 1. Java 앱 빌드 | **빌드 → Maven 패키지 빌드** | `pom.xml`이 있는 프로젝트 디렉터리를 선택하고 산출물 이름을 `demo-app` 등으로 지정합니다. |
| 2. JAR 업로드 | **파일 업로드 → JAR 패키지** | 산출물, 테스트 서버, 업로드 디렉터리(예: `/opt/demo/incoming`)를 선택합니다. 필요하면 디렉터리 자동 생성을 켭니다. |
| 3. 배포 스크립트 실행 | **명령 및 스크립트 → Linux 명령/스크립트** | 같은 서버에서 작업 디렉터리와 실행 명령을 지정합니다. 스크립트는 2단계에서 업로드한 JAR를 사용합니다. |
| 4. 서비스 준비 상태 확인 | **흐름 제어 → 상태 검사** | 같은 서버에서 검사 명령을 실행합니다. 종료 코드 0은 성공을 의미합니다. 검사 간격, 최대 대기 시간, 연속 성공 횟수를 설정할 수 있습니다. |

Spring Boot Actuator가 활성화되어 있고 테스트 서버에서 상태 확인 엔드포인트에 접근할 수 있다면 `curl -fsS http://127.0.0.1:8080/actuator/health`의 포트와 경로를 서비스에 맞게 바꿔 사용하세요. 배포 스크립트가 끝난 뒤 서비스가 실제로 응답하는지 확인할 수 있습니다.

실행 화면에서 단계를 선택하면 해당 출력을 볼 수 있습니다. 이전 실행은 편집 화면의 실행 기록에서 확인하고, 이전 설정을 복원하려면 [버전 기록](docs/guide/ko/workflows.md#버전-기록)을 사용하세요.
