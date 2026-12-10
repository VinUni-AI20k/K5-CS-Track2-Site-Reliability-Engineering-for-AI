"""Configuration safety regression checks for the SRE demos."""
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def run_python(cwd: Path, code: str, env_overrides: dict[str, str]) -> subprocess.CompletedProcess:
    env = os.environ.copy()
    env.update(env_overrides)
    return subprocess.run(
        [PYTHON, "-c", code],
        cwd=cwd,
        env=env,
        text=True,
        capture_output=True,
        timeout=8,
        check=False,
    )


class ProductionConfigurationTests(unittest.TestCase):
    def test_missing_agent_key_fails_fast_in_production(self):
        result = run_python(
            ROOT / "localhost-vs-production" / "production",
            "import config",
            {"ENVIRONMENT": "production", "AGENT_API_KEY": "", "ALLOWED_ORIGINS": "https://class.example"},
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("AGENT_API_KEY must be set", result.stderr)

    def test_wildcard_cors_fails_fast_in_production(self):
        result = run_python(
            ROOT / "localhost-vs-production" / "production",
            "import config",
            {"ENVIRONMENT": "production", "AGENT_API_KEY": "test-only-key", "ALLOWED_ORIGINS": "*"},
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ALLOWED_ORIGINS must list explicit origins", result.stderr)

    def test_default_jwt_secret_fails_fast_in_production(self):
        result = run_python(
            ROOT / "api-gateway" / "production",
            "import auth",
            {"ENVIRONMENT": "production", "JWT_SECRET": ""},
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("JWT_SECRET must be set", result.stderr)

    def test_required_redis_does_not_fall_back_to_memory(self):
        result = run_python(
            ROOT / "scaling-reliability" / "production",
            "import app",
            {
                "REDIS_REQUIRED": "true",
                "REDIS_URL": "redis://127.0.0.1:1/0",
                "PYTHONPATH": str(ROOT / "scaling-reliability" / "production"),
            },
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("refusing in-memory fallback", result.stderr)


if __name__ == "__main__":
    unittest.main()