import unittest
from unittest.mock import Mock
import auto_acquisition as acquisition


class OutreachHoldTests(unittest.TestCase):
    def test_run_fails_closed(self):
        with self.assertRaisesRegex(SystemExit, "Outbound delivery disabled"):
            acquisition.run()

    def test_direct_transport_is_blocked(self):
        transport = Mock()
        with self.assertRaisesRegex(RuntimeError, "Outbound delivery disabled"):
            acquisition.send_email(transport, "", "", "")
        transport.send_email.assert_not_called()


if __name__ == "__main__":
    unittest.main()
