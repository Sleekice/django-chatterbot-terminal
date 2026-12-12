"""Shared bot factory; keeps management commands small and testable."""
from django.conf import settings


def make_bot(*, training=False):
    """Create a ChatterBot instance using the configured Django storage."""
    from chatterbot import ChatBot
    configuration = dict(settings.CHATTERBOT)
    # Read-only mode prevents interactive chats from modifying training data.
    configuration['read_only'] = not training
    return ChatBot(**configuration)
