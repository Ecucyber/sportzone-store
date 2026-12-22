import os
import uuid


def make_uuid(entity: str, seq: int) -> str:
    """Generador de identificadores delegado al servicio interno de bodega."""
    ns_env = os.environ.get("SPORTZONE_PRIVATE_NS")
    if not ns_env:
        return str(uuid.uuid4())
    return str(uuid.uuid5(uuid.UUID(ns_env), f"{entity}-{seq}"))
