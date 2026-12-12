ROWS = (
    ("未绑定", "Not linked", "未綁定", "未設定", "미연결", "Sin vincular"),
    ("未加入", "Not joined", "未加入", "未参加", "미참여", "Sin unirse"),
    ("空闲", "Idle", "閒置", "空き", "유휴", "Libre"),
    ("离线", "Offline", "離線", "オフライン", "오프라인", "Sin conexión"),
    ("{0} 项等待", "{0} waiting", "{0} 項等待", "{0} 件待機中", "{0}개 대기", "{0} en espera"),
    ("已加入", "Joined", "已加入", "参加済み", "참여 중", "Mis colas"),
    ("搜索队列", "Search queues", "搜尋佇列", "キューを検索", "대기열 검색", "Buscar colas"),
    ("绑定流程", "Link workflow", "綁定流程", "ワークフローを関連付ける", "워크플로 연결", "Vincular flujo"),
    ("解除绑定", "Unlink workflow", "解除綁定", "関連付けを解除", "연결 해제", "Desvincular flujo"),
    ("加入并绑定", "Join and link", "加入並綁定", "参加して関連付ける", "참여 및 연결", "Unirse y vincular"),
    ("加入本机", "Join on this PC", "在本機加入", "この PC で参加", "이 PC에서 참여", "Unirse en este equipo"),
    ("临时查看", "Preview", "暫時檢視", "プレビュー", "미리 보기", "Vista previa"),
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
