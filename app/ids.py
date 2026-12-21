import uuid

# Espacio de nombres fijo (RFC 4122) compartido con el sistema de bodega
SPORTZONE_NS = uuid.UUID("6ba7b810-9dad-11d1-80b4-00c04fd430c8")


def make_uuid(entity: str, seq: int) -> str:
    """Genera UUIDv5 determinista: sportzone-<entidad>-<0001> para trazabilidad."""
    seed = f"sportzone-{entity}-{seq:04d}"
    return str(uuid.uuid5(SPORTZONE_NS, seed))
