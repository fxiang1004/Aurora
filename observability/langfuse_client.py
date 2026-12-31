
import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def is_langfuse_configured() -> bool:
    """Check whether both Langfuse API keys are present and not placeholders."""
    def _real_value(name: str) -> bool:
        val = os.getenv(name, "").strip().strip("\"'")
        if not val:
            return False
        upper = val.upper()
        return not (
            upper.startswith(("PASTE_YOUR", "YOUR_", "REPLACE_"))
            or "KEY_HERE" in upper
        )

    return _real_value("LANGFUSE_PUBLIC_KEY") and _real_value("LANGFUSE_SECRET_KEY")


def get_langfuse_client():
    """
    Return a Langfuse client when credentials are configured.
    Return None when running in local/offline mode.
    """
    if not is_langfuse_configured():
        return None

    try:
        from langfuse import get_client
        return get_client()
    except Exception as exc:
        raise RuntimeError(
            f"Could not initialize Langfuse: {exc}"
        ) from exc


def check_langfuse_connection() -> tuple[bool, str]:
    """Check whether the configured Langfuse credentials work."""
    if not is_langfuse_configured():
        return False, "Langfuse keys are not configured."

    try:
        client = get_langfuse_client()
        client.auth_check()
        return True, "Langfuse connection successful."
    except Exception as exc:
        return False, f"Langfuse connection failed: {exc}"


def flush_langfuse() -> None:
    """Send buffered observations to Langfuse."""
    client = get_langfuse_client()
    if client is not None:
        client.flush()
