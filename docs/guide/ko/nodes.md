# 노드 참조

[시작하기](README.md) · [워크플로](workflows.md) · [호스트](hosts.md) · [설정](settings.md) · [문제 해결](troubleshooting.md)

## Git

### 업데이트, 병합 및 푸시

변경 사항을 커밋한 작업 폴더를 원본으로 지정하세요. 브랜치를 비우면 현재 브랜치를 사용합니다. 대상 폴더와 브랜치를 선택하면 대상을 먼저 pull한 뒤 원본 커밋을 병합하고 대상을 push합니다.

![업데이트, 병합 및 푸시](images/merge.svg)

#### 충돌과 푸시 거부

충돌 시 되돌리거나 파일별로 직접 해결하세요. 양쪽 내용과 결과를 확인하세요. 푸시 거부 시 로컬 커밋과 원격 기록을 먼저 비교하세요.

![충돌과 푸시 거부](images/conflicts.svg)

### 업데이트, 커밋 및 푸시

원하는 변경만 스테이징하고 저장소와 브랜치를 확인하세요. 커밋 메시지와 충돌 정책을 지정하세요. 스테이징하지 않은 변경은 로컬에 남습니다. 다음 명령으로 확인하세요.

`git diff --cached`

![업데이트, 커밋 및 푸시](images/commit.svg)

### 가져오기

빌드할 폴더를 선택하고 현재 브랜치와 추적 브랜치를 확인하세요. 실패하면 Maven 실행 전에 첫 Git 오류를 확인하세요.

`git status -sb`

![가져오기](images/pull.svg)

## 빌드

### Maven 패키징

pom.xml이 있는 병합 대상 폴더를 선택하세요. PC의 Java와 Maven을 확인하고 결과물 그룹 이름과 제한 시간(초)을 설정하세요.

`mvn clean package`

![Maven 패키징](images/pipeterminal-node-parameters.svg)

#### 여러 모듈 필터링

빌드별로 다른 그룹 이름을 사용하세요. 전체는 필터를 비우고 여러 패턴은 세미콜론으로 나눕니다. 빌드 후 비어 있다면 target의 파일명을 확인하세요.

`demo-api-*.jar;demo-worker-*.jar`

![여러 모듈 필터링](images/maven-filter.svg)

## 명령 및 스크립트

### Windows 명령

로컬 폴더와 인터프리터를 선택하세요. 업로드 전 PowerShell에서 수정 시간을 확인하세요. CMD는 문법이 다릅니다.

`Get-ChildItem .\target\*.jar | Select-Object Name,LastWriteTime`

![Windows 명령](images/win.svg)

### Linux 명령

저장한 호스트, 원격 작업 폴더와 셸을 선택하세요. Bash 문법에는 Bash를 사용하세요. 터미널에서만 작동하면 두 환경에서 다음 값을 비교하세요.

`pwd; whoami; echo "$PATH"`

![Linux 명령](images/pipeterminal-script.svg)

#### 공백이 포함된 인수

인수마다 JSON 배열 요소를 하나씩 사용하고 스크립트에서 따옴표로 감싸세요.

`["order service.jar","test"]` → `test -r "$1"`

![공백이 포함된 인수](images/args.svg)

### 서버 깨우기

지정 폴더에서 대화형 셸을 엽니다. 로그 폴더에서 다음 명령을 실행하세요. 서비스 준비 상태는 따로 확인하세요.

`tail -f app.log` → `Ctrl+C`

![서버 깨우기](images/wake.svg)

## 업로드

### JAR 업로드

빌드 그룹, 호스트와 원격 폴더를 선택하고 필요하면 그룹을 필터링하세요. 단독 실행 시 로컬 JAR의 수정 시간을 확인하고 오래되었거나 없으면 다시 빌드하세요.

![JAR 업로드](images/jar.svg)

### 파일 업로드

로컬 파일과 원격 폴더를 선택한 뒤 폴더 생성과 중복 시 중단 또는 덮어쓰기를 설정하세요. 스크립트 실행은 별도 Linux 단계에서 합니다.

![파일 업로드](images/single-file.svg)

### 폴더 업로드

원본 폴더도 포함됩니다. 대상은 상위 폴더로 지정하고 index.html의 최종 위치를 확인하세요. 전송이 중단되면 전환 전에 대상 파일을 확인하세요.

![폴더 업로드](images/folder.svg)

## 흐름 제어

### 대기

초 단위로 입력합니다. 짧은 대기로 분기 합류를 확인하세요. 고정 대기만으로는 준비 상태를 판단할 수 없습니다.

![대기](images/wait.svg)

### 상태 확인

원격 호스트와 성공 시 0을 반환하는 명령을 선택하세요. 예를 들어 최대 120초, 간격 3초, 연속 성공 2회로 설정합니다. 포트와 API를 함께 확인하세요.

`curl -fsS --max-time 3 http://127.0.0.1:8080/health`

![상태 확인](images/health.svg)

#### 연속 성공 계산

실패하면 횟수가 초기화됩니다. 아래 종료 코드에서는 네 번째에 통과합니다.

`0 → 1 → 0 → 0`

![연속 성공 계산](images/streak.svg)

[연결 시 명령 실행](hosts.md#연결-시-명령-실행)
