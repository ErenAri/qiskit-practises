import os
from pathlib import Path
from typing import Literal, cast

from qiskit_ibm_runtime import QiskitRuntimeService


def _load_env_file(env_path: str = ".env") -> None:
    """Populate os.environ with entries from a simple KEY=VALUE .env file."""
    path = Path(env_path)
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        cleaned = value.strip().strip('"').strip("'")
        os.environ.setdefault(key.strip(), cleaned)


def _get_required_env(key: str) -> str:
    value = os.getenv(key)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {key}")
    return value

def _get_bool_env(key: str, default: bool) -> bool:
    value = os.getenv(key)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


ChannelLiteral = Literal["ibm_quantum_platform", "ibm_cloud", "ibm_quantum", "local"]


def _get_channel_env(key: str, default: ChannelLiteral) -> ChannelLiteral:
    value = os.getenv(key, default).strip()
    options = {"ibm_quantum_platform", "ibm_cloud", "ibm_quantum", "local"}
    if value not in options:
        raise ValueError(f"Invalid channel '{value}'. Must be one of {sorted(options)}.")
    return cast(ChannelLiteral, value)


_load_env_file()

QiskitRuntimeService.save_account(
    channel=_get_channel_env("IBM_QUANTUM_CHANNEL", "ibm_quantum_platform"),
    token=_get_required_env("IBM_QUANTUM_TOKEN"),
    instance=_get_required_env("IBM_QUANTUM_INSTANCE"),
    set_as_default=_get_bool_env("IBM_QUANTUM_SET_AS_DEFAULT", True),
    overwrite=_get_bool_env("IBM_QUANTUM_OVERWRITE", True),
)
