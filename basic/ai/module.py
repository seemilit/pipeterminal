from common.modules.descriptor import ModuleDescriptor


def create_page():
    from .page import AIPage
    return AIPage()


def register_translations():
    from common.i18n import register_messages
    from .translations import ROWS

    for index, language in enumerate(("en", "zh_TW", "ja", "ko", "es"), 1):
        register_messages(language, {row[0]: row[index] for row in ROWS})


def get_module():
    return ModuleDescriptor(
        id="ai", name="AI", icon="ai", order=350, page_kind="home",
        page_factory=create_page, on_startup=register_translations,
    )
