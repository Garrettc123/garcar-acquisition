"""Outbound transport is locked pending reviewed compliance controls.

This module intentionally has no network or filesystem side effects.
Existing lead and delivery records must be preserved, not replayed.
"""

HOLD_REASON = "Outbound delivery disabled pending owner and compliance review."


def send_email(ses, to_email, subject, body):
    """Reject even direct calls to the former transport entry point."""
    raise RuntimeError(HOLD_REASON)


def run():
    """Fail closed before reading leads, credentials or constructing a client."""
    raise SystemExit(HOLD_REASON)


if __name__ == "__main__":
    run()
