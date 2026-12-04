import unittest
from core import sign_webhook, verify_webhook

class TestWebhookHmac(unittest.TestCase):
    def test_verify_and_replay_block(self):
        hdr = sign_webhook('{"ok":1}', "sec123", timestamp=1000)
        self.assertTrue(verify_webhook('{"ok":1}', hdr, "sec123", tolerance_sec=300, now=1100)["valid"])
        self.assertFalse(verify_webhook('{"ok":1}', hdr, "sec123", tolerance_sec=300, now=2000)["valid"])

if __name__ == "__main__":
    unittest.main()
