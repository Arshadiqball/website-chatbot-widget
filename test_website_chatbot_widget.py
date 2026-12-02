import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import website_chatbot_widget as m
class T(unittest.TestCase):
    def test_faq(self):
        widget = m.Widget("Acme", "Hi")
        widget.add("pricing", "Plans start at 20.")
        self.assertEqual(widget.reply("pricing"), "Plans start at 20.")
    def test_fallback(self):
        self.assertIn("published FAQ", m.Widget("Acme", "Hi").reply("secret"))
    def test_embed(self):
        self.assertIn("site-bot", m.Widget("Acme", "Hi").embed())
