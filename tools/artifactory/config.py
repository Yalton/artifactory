"""The one place the harness reads its own process environment."""
import os


def inherited_env(**overrides: str) -> dict[str, str]:
    """A copy of this process's environment for a child process, with overrides applied."""
    return {**os.environ, **overrides}
