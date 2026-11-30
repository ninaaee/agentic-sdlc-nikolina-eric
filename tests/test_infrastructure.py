import sys
from importlib.metadata import version
from pathlib import Path


def test_python_version():
    assert sys.version_info[:2] == (3, 12)


def test_pytest_dependency():
    pytest_major = int(version("pytest").split(".")[0])
    assert 8 <= pytest_major < 10


def test_project_manifest_exists():
    project_root = Path(__file__).resolve().parents[1]
    assert (project_root / "pyproject.toml").is_file()
