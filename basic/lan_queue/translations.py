ROWS = (
    ("队列", "Queues", "佇列", "キュー", "대기열", "Colas"),
    ("队列 · {0}", "Queue · {0}", "佇列 · {0}", "キュー · {0}", "대기열 · {0}", "Cola · {0}"),
    ("局域网协作", "LAN collaboration", "區域網路協作", "LAN 連携", "LAN 협업", "Colaboración LAN"),
    ("开启局域网协作", "Enable LAN collaboration", "啟用區域網路協作", "LAN 連携を有効化", "LAN 협업 사용", "Activar colaboración LAN"),
    ("共享局域网部署记录，让同一队列中的流程依次执行。", "Share deployment history and run workflows in each LAN queue one at a time.", "分享區域網路部署記錄，讓同一佇列中的流程依序執行。", "LAN でデプロイ履歴を共有し、同じキューのワークフローを順番に実行します。", "LAN 배포 기록을 공유하고 같은 대기열의 워크플로를 순서대로 실행합니다.", "Comparte el historial de despliegue y ejecuta en orden los flujos de cada cola LAN."),
)

MESSAGES = {
    language: {row[0]: row[index] for row in ROWS}
    for index, language in enumerate(("en", "zh_TW", "ja", "ko", "es"), 1)
}
