"""SeedPay, Burrow's pretend payment provider. Nothing is ever sent anywhere."""

import secrets


def charge(api_key: str, seeds: int) -> str:
    """Pretend to take `seeds` from the guest and return a receipt number."""
    prefix = "SP" if api_key else "SP-TEST"
    return f"{prefix}-{secrets.token_hex(3).upper()}"
