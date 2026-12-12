from common.modules.descriptor import ModuleDescriptor


def register_translations():
    from common.i18n import register_messages
    from .translations import MESSAGES

    for language, messages in MESSAGES.items():
        register_messages(language, messages)


def create_page():
    from .page import QueuePage

    return QueuePage()


def get_module():
    return ModuleDescriptor(
        id="lan_queue", name="队列", icon="shell_transfers", order=400,
        page_factory=create_page, page_kind="home", on_startup=register_translations,
    )
