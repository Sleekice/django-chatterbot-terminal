"""Tests that do not depend on the NLP model's response ranking."""
from django.test import SimpleTestCase
from chat.dialogues import CONVERSATIONS


class TrainingDataTests(SimpleTestCase):
    def test_conversations_have_at_least_one_input_response_pair(self):
        self.assertTrue(CONVERSATIONS)
        for conversation in CONVERSATIONS:
            self.assertGreaterEqual(len(conversation), 2)
            self.assertTrue(all(item.strip() for item in conversation))

    def test_assignment_example_is_available(self):
        self.assertIn('Good morning! How are you doing?', CONVERSATIONS[0])
