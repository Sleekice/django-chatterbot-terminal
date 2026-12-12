"""Load the sample conversations into ChatterBot's Django-backed database."""
from django.core.management.base import BaseCommand
from chatterbot.trainers import ListTrainer
from chat.dialogues import CONVERSATIONS
from chat.services import make_bot


class Command(BaseCommand):
    help = 'Train the chatbot on included sample conversations.'

    def handle(self, *args, **options):
        chatbot = make_bot(training=True)
        trainer = ListTrainer(chatbot, show_training_progress=False)
        for conversation in CONVERSATIONS:
            trainer.train(conversation)
        self.stdout.write(self.style.SUCCESS(
            f'Training completed: {len(CONVERSATIONS)} sample conversations.'
        ))
