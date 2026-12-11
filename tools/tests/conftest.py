"""Settings every test needs.

The trial harness requires ARTIFACTORY_MODEL_URL. Tests that only build a
trial's config get a documentation address (TEST-NET-1, never routed);
tests that must reach the model server skip unless the real URL is set.
"""
import os

os.environ.setdefault("ARTIFACTORY_MODEL_URL", "http://192.0.2.1:8080/v1")
