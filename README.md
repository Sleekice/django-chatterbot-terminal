# MSCS 633 — Django + ChatterBot Terminal Client

A command-line chatbot implemented as two Django management commands, using **ChatterBot 1.2.15** and the **Django ORM storage adapter**. No web browser or server is necessary.

## Environment

**Python 3.13** is recommended. Do not use Python 3.15 for this assignment: ChatterBot 1.2.15 requires Python 3.10–3.14.

On macOS (PyCharm terminal or Terminal):

```bash
cd MSCS633_Django_ChatterBot
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
# The default ChatterBot tagger uses spaCy's English model.
python -m spacy download en_core_web_sm
python manage.py migrate
python manage.py trainbot
python manage.py chatbot
```

Windows PowerShell: `py -3.13 -m venv .venv`, then `.venv\\Scripts\\Activate.ps1`; run the remaining `python` commands above.

Example conversation to try:

```text
user: Good morning! How are you doing?
bot: I am doing very well, thank you for asking.
user: You're welcome.
bot: Do you like hats?
user: quit
Session ended.
```

ChatterBot selects responses statistically: exact wording, follow-up behavior, and confidence can vary. The transcript above is an **example of the intended exchange, not a verified program execution**.

## Tests

```bash
python manage.py test chat
python manage.py check
```

## Source organization

- `manage.py`: Django CLI entry point
- `botproject/settings.py`: SQLite, registered app, and ChatterBot configuration
- `chat/dialogues.py`: labeled training conversations
- `chat/services.py`: centralized chatbot construction
- `chat/management/commands/trainbot.py`: training command
- `chat/management/commands/chatbot.py`: interactive chat command
- `chat/tests/test_dialogues.py`: training-data checks
- `requirements.txt`: package manifest

## Troubleshooting

- **Unsupported Python version:** switch the PyCharm interpreter to a Python 3.13 virtual environment.
- **spaCy model missing:** run `python -m spacy download en_core_web_sm`.
- **Database tables missing:** run `python manage.py migrate`.
- **Bot responses do not match examples:** ChatterBot chooses the closest trained response and does not guarantee exact outputs.
- **Reset learned data:** delete `db.sqlite3`, rerun `python manage.py migrate` and `python manage.py trainbot`.

## GitHub submission

Create a repository, push these source files and `requirements.txt` (do not commit `.venv` or `db.sqlite3`), then place the actual repository URL in your Word report. Capture a **real screenshot** after running `python manage.py chatbot` and insert it in the report. Do not treat the sample transcript as evidence of an actual run.

## References

- https://docs.chatterbot.us/django/
- https://docs.chatterbot.us/training/
- https://pypi.org/project/ChatterBot/
- https://docs.djangoproject.com/
