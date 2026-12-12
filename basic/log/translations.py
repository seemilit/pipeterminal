"""Log viewer interface text; stored output remains unchanged."""

MESSAGES = {
    "en": {"日志": "Logs", "刷新": "Refresh", "仅预览最后 4 MB，日志文件完整保留": "Preview shows the last 4 MB; the complete log file is retained", "确定删除日志“{0}”吗？": "Delete log \"{0}\"?"},
    "zh_TW": {"日志": "日誌", "刷新": "重新整理", "仅预览最后 4 MB，日志文件完整保留": "僅預覽最後 4 MB，日誌檔完整保留", "确定删除日志“{0}”吗？": "確定刪除日誌「{0}」嗎？"},
    "ja": {"日志": "ログ", "刷新": "更新", "仅预览最后 4 MB，日志文件完整保留": "末尾 4 MB のプレビューです。ログ全体は保存されています", "确定删除日志“{0}”吗？": "ログ「{0}」を削除しますか？"},
    "ko": {"日志": "로그", "刷新": "새로 고침", "仅预览最后 4 MB，日志文件完整保留": "마지막 4 MB만 표시하며 전체 로그 파일은 보존됩니다", "确定删除日志“{0}”吗？": "로그 \"{0}\"을 삭제할까요?"},
    "es": {"日志": "Registros", "刷新": "Actualizar", "仅预览最后 4 MB，日志文件完整保留": "La vista previa muestra los últimos 4 MB; se conserva el registro completo", "确定删除日志“{0}”吗？": "¿Eliminar el registro «{0}»?"},
}

for language, hide, show in (
    ("en", "Hide timestamps", "Show timestamps"),
    ("zh_TW", "隱藏時間", "顯示時間"),
    ("ja", "時刻を非表示", "時刻を表示"),
    ("ko", "시간 숨기기", "시간 표시"),
    ("es", "Ocultar marcas de tiempo", "Mostrar marcas de tiempo"),
):
    MESSAGES[language]["隐藏时间"] = hide
    MESSAGES[language]["显示时间"] = show

for language, title in (
    ("en", "Session log: {0}"), ("zh_TW", "工作階段日誌：{0}"),
    ("ja", "セッションログ：{0}"), ("ko", "세션 로그: {0}"), ("es", "Registro de sesión: {0}"),
):
    MESSAGES[language]["会话日志：{0}"] = title

for language, message in (
    ("en", "Log writing failed: {0}"), ("zh_TW", "日誌寫入失敗：{0}"),
    ("ja", "ログの書き込みに失敗しました：{0}"), ("ko", "로그 기록 실패: {0}"),
    ("es", "No se pudo escribir el registro: {0}"),
):
    MESSAGES[language]["日志写入失败：{0}"] = message

for language, label, error in (
    ("en", "Logs (error)", "Configuration log writing failed: {0}"),
    ("zh_TW", "日誌（異常）", "設定日誌寫入失敗：{0}"),
    ("ja", "ログ（エラー）", "設定ログの書き込みに失敗しました：{0}"),
    ("ko", "로그 (오류)", "구성 로그 기록 실패: {0}"),
    ("es", "Registros (error)", "No se pudo escribir el registro de configuración: {0}"),
):
    MESSAGES[language]["日志（异常）"] = label
    MESSAGES[language]["配置日志写入失败：{0}"] = error

for language, placeholder, shortcut, no_match in (
    ("en", "Find in log", "Find in log (Ctrl+F)", "No matches"),
    ("zh_TW", "尋找日誌內容", "尋找日誌內容（Ctrl+F）", "沒有符合項目"),
    ("ja", "ログ内を検索", "ログ内を検索（Ctrl+F）", "一致する項目がありません"),
    ("ko", "로그에서 찾기", "로그에서 찾기 (Ctrl+F)", "일치하는 결과 없음"),
    ("es", "Buscar en el registro", "Buscar en el registro (Ctrl+F)", "Sin coincidencias"),
):
    MESSAGES[language].update({"查找日志内容": placeholder, "查找日志内容（Ctrl+F）": shortcut, "未找到匹配": no_match})


for row in (
    ("日志字号", "Log font size", "日誌字型大小", "ログの文字サイズ", "로그 글꼴 크기", "Tamaño de letra del registro"),
    ("上一个错误", "Previous error", "上一個錯誤", "前のエラー", "이전 오류", "Error anterior"),
    ("下一个错误", "Next error", "下一個錯誤", "次のエラー", "다음 오류", "Error siguiente"),
    ("没有更多错误", "No more errors", "沒有更多錯誤", "これ以上エラーはありません", "더 이상 오류가 없습니다", "No hay más errores"),
    ("自动换行", "Word wrap", "自動換行", "折り返し", "자동 줄 바꿈", "Ajustar líneas"),
    ("全屏", "Full screen", "全螢幕", "全画面", "전체 화면", "Pantalla completa"),
    ("退出全屏", "Exit full screen", "退出全螢幕", "全画面を終了", "전체 화면 종료", "Salir de pantalla completa"),
    ("搜索日志列表", "Search log list", "搜尋日誌清單", "ログ一覧を検索", "로그 목록 검색", "Buscar en la lista de registros"),
    ("服务器日志", "Server logs", "伺服器日誌", "サーバーログ", "서버 로그", "Registros del servidor"),
    ("全部日志", "All logs", "全部日誌", "すべてのログ", "모든 로그", "Todos los registros"),
    ("打点", "Mark", "打點", "マーク", "시점 표시", "Marcar"),
    ("打点日志", "Marked logs", "打點日誌", "マークしたログ", "표시한 로그", "Registros marcados"),
    ("请选择打点", "Choose a marker", "請選擇打點", "マークを選択", "시점 선택", "Selecciona una marca"),
    ("打点已超出最近 4 MB 的日志范围。", "This marker is outside the latest 4 MB of logs.",
     "打點已超出最近 4 MB 的日誌範圍。", "このマークは最新 4 MB のログ範囲外です。",
     "이 시점은 최근 4 MB의 로그 범위를 벗어났습니다.", "Esta marca queda fuera de los últimos 4 MB del registro."),
    ("无法打点，请检查日志写入状态后重试。", "Cannot mark this position. Check log writing and try again.",
     "無法打點，請檢查日誌寫入狀態後重試。", "ログの書き込み状態を確認してから、再度マークしてください。",
     "로그 기록 상태를 확인한 후 다시 시도하세요.", "Comprueba la escritura del registro y vuelve a intentar marcar la posición."),
    ("连接记录", "Connections", "連線記錄", "接続履歴", "연결 기록", "Conexiones"),
    ("文件传输", "File transfers", "檔案傳輸", "ファイル転送", "파일 전송", "Transferencias de archivos"),
    ("配置操作", "Configuration changes", "設定操作", "設定操作", "구성 변경", "Cambios de configuración"),
    ("诊断", "Diagnostics", "診斷", "診断", "진단", "Diagnóstico"),
    ("查看诊断日志", "View diagnostic logs", "檢視診斷日誌", "診断ログを表示", "진단 로그 보기", "Ver registros de diagnóstico"),
    ("应用报错", "Application errors", "應用程式錯誤", "アプリケーションエラー", "앱 오류", "Errores de la aplicación"),
    ("日志归档", "Log archive", "日誌封存", "ログアーカイブ", "로그 보관함", "Archivo de registros"),
    ("日志正在写入，暂时无法删除", "This log is still being written and cannot be deleted yet", "日誌仍在寫入，暫時無法刪除", "書き込み中のため、このログはまだ削除できません", "기록 중인 로그는 아직 삭제할 수 없습니다", "El registro se está escribiendo y aún no puede eliminarse"),
    ("旧任务日志", "Legacy task logs", "舊任務日誌", "旧タスクログ", "이전 작업 로그", "Registros antiguos de tareas"),
    ("正在读取日志列表…", "Loading logs…", "正在讀取日誌清單…", "ログ一覧を読み込み中…", "로그 목록 불러오는 중…", "Cargando registros…"),
    ("暂无日志", "No logs yet", "尚無日誌", "ログはまだありません", "로그가 아직 없습니다", "Todavía no hay registros"),
    ("打开日志目录", "Open log folder", "開啟日誌資料夾", "ログフォルダーを開く", "로그 폴더 열기", "Abrir carpeta de registros"),
    ("无法打开日志目录", "Could not open the log folder", "無法開啟日誌資料夾", "ログフォルダーを開けませんでした", "로그 폴더를 열 수 없습니다", "No se pudo abrir la carpeta de registros"),
    ("此节点没有可单独查看的日志", "No separate log is available for this step", "此節點沒有可單獨檢視的日誌", "このステップ個別のログはありません", "이 단계의 개별 로그가 없습니다", "No hay un registro separado para este paso"),
):
    source, *translations = row
    for language, translation in zip(("en", "zh_TW", "ja", "ko", "es"), translations):
        MESSAGES[language][source] = translation

MESSAGES["en"].update({
    "日志颜色": "Log colors",
    "浅色背景": "Light background",
    "深色背景": "Dark background",
    "时间戳": "Timestamp",
    "来源标签": "Source tag",
    "调用栈": "Stack frame",
    "恢复当前配色默认值": "Restore defaults for this background",
})

MESSAGES["zh_TW"].update({
    "日志颜色": "日誌顏色",
    "浅色背景": "淺色背景",
    "深色背景": "深色背景",
    "时间戳": "時間戳記",
    "来源标签": "來源標籤",
    "调用栈": "呼叫堆疊",
    "恢复当前配色默认值": "還原目前配色預設值",
})

MESSAGES["ja"].update({
    "日志颜色": "ログの色",
    "浅色背景": "明るい背景",
    "深色背景": "暗い背景",
    "时间戳": "タイムスタンプ",
    "来源标签": "ソースタグ",
    "调用栈": "スタックフレーム",
    "恢复当前配色默认值": "この背景の既定色に戻す",
})

MESSAGES["ko"].update({
    "日志颜色": "로그 색상",
    "浅色背景": "밝은 배경",
    "深色背景": "어두운 배경",
    "时间戳": "타임스탬프",
    "来源标签": "출처 태그",
    "调用栈": "스택 프레임",
    "恢复当前配色默认值": "이 배경의 기본 색상 복원",
})

MESSAGES["es"].update({
    "日志颜色": "Colores del registro",
    "浅色背景": "Fondo claro",
    "深色背景": "Fondo oscuro",
    "时间戳": "Marca de tiempo",
    "来源标签": "Etiqueta de origen",
    "调用栈": "Marco de pila",
    "恢复当前配色默认值": "Restaurar los colores de este fondo",
})
