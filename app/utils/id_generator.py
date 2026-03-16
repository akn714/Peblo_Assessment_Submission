import uuid


def generate_id(prefix: str) -> str:
    """Generate a deterministic-ish ID with a prefix and UUID."""
    return f"{prefix}_{uuid.uuid4().hex[:12].upper()}"
