"""The one place the harness reads its own process environment."""
import os
from pathlib import Path

MODEL_URL_ENV = "ARTIFACTORY_MODEL_URL"
ARC_SRC_ENV = "ARC_SRC"
BASELINE_README_ENV = "ARTIFACTORY_BASELINE_README"


def inherited_env(**overrides: str) -> dict[str, str]:
    """A copy of this process's environment for a child process, with overrides applied."""
    return {**os.environ, **overrides}


def required(name: str, what: str) -> str:
    """The value of environment variable `name`, or a RuntimeError saying what to set it to."""
    value = os.environ.get(name, "").strip()
    if not value:
        raise RuntimeError(f"set {name} to {what}")
    return value


def model_url() -> str:
    """Base URL of the OpenAI-compatible model server the trial agent talks to."""
    return required(MODEL_URL_ENV, "the model server's OpenAI-compatible base URL, e.g. http://HOST:8080/v1")


def arc_src() -> Path:
    """Source tree of arc, built for trials that run with arc."""
    return Path(required(ARC_SRC_ENV, "the arc source tree"))


def baseline_readme() -> Path:
    """The kit library README handed to baseline trials as their only index."""
    return Path(required(BASELINE_README_ENV, "the GodotKits README.md used as the baseline index"))


GODOT_ENV = "ARTIFACTORY_GODOT"


def opencode_binary() -> Path:
    """The opencode binary trials run (default ~/.opencode/bin/opencode)."""
    return Path(os.environ.get("ARTIFACTORY_OPENCODE", Path.home() / ".opencode" / "bin" / "opencode"))


def godot_binary() -> Path | None:
    """The Godot .NET binary Godot trials run, or None when ARTIFACTORY_GODOT is unset."""
    value = os.environ.get(GODOT_ENV, "").strip()
    return Path(value) if value else None


def user_name() -> str:
    """The login name passed into trial sandboxes."""
    return os.environ.get("USER", "trial")


def host_path() -> str:
    """This process's PATH, for host-side helper commands."""
    return os.environ["PATH"]
