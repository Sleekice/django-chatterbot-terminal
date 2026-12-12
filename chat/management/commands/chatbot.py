"""Interactive command-line chat session using ChatterBot responses."""
from django.core.management.base import BaseCommand
from chat.services import make_bot


class Command(BaseCommand):
    help = 'Start a terminal chat. Enter quit or exit to finish.'

    def handle(self, *args, **options):
        bot = make_bot()
        self.stdout.write('Cumberlands Terminal Bot | Type quit or exit to stop.')
        while True:
            try:
                message = input('user: ').strip()
            except (EOFError, KeyboardInterrupt):
                self.stdout.write('\nSession ended.')
                break
            if message.lower() in {'quit', 'exit'}:
                self.stdout.write('Session ended.')
                break
            if not message:
                self.stdout.write('Please enter a message.')
                continue
            try:
                reply = bot.get_response(message)
            except Exception as error:
                # Avoid an infinite loop when the database or NLP model fails.
                raise RuntimeError('The chatbot could not generate a response.') from error
            self.stdout.write(f'bot: {reply}')
