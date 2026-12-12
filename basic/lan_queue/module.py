from common.modules.descriptor import ModuleDescriptor


def register_translations():
    from common.i18n import register_messages
    from .translations import MESSAGES

    for language, messages in MESSAGES.items():
        register_messages(language, messages)


def get_module():
    return ModuleDescriptor(
        id="lan_queue", name="队列", sidebar=False, order=400,
        on_startup=register_translations,
    )
