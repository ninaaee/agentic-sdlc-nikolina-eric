import ast
import os
import sys
from importlib.metadata import version
from pathlib import Path


def _package_modules():
    package_dir = Path(__file__).resolve().parents[1] / "src" / "bank_ocr"
    return [
        (path, ast.parse(path.read_text(encoding="utf-8")))
        for path in sorted(package_dir.glob("*.py"))
    ]


def _is_file_read(node):
    if not isinstance(node, ast.Call):
        return False
    func = node.func
    if isinstance(func, ast.Name):
        return func.id == "open"
    return isinstance(func, ast.Attribute) and func.attr in {
        "read_text",
        "read_bytes",
    }


def _imported_roots(tree):
    roots = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            roots.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            roots.add(node.module.split(".")[0])
    return roots


def test_python_version():
    assert sys.version_info[:2] == (3, 12)


def test_pytest_dependency():
    pytest_major = int(version("pytest").split(".")[0])
    assert 8 <= pytest_major < 10


def test_project_manifest_exists():
    project_root = Path(__file__).resolve().parents[1]
    assert (project_root / "pyproject.toml").is_file()


def test_input_infra_001_1_s4_asserts_pythonpath_points_to_src():
    # GIVEN
    project_root = Path(__file__).resolve().parents[1]
    src_dir = project_root / "src"

    # WHEN
    pythonpath = os.environ.get("PYTHONPATH")

    # THEN
    assert pythonpath == str(src_dir)


def test_input_infra_001_1_s4_asserts_tests_directory_present():
    # GIVEN
    project_root = Path(__file__).resolve().parents[1]

    # WHEN
    tests_dir = project_root / "tests"

    # THEN
    assert tests_dir.is_dir()


def test_input_infra_001_3_s1_input_parser_is_only_file_reader():
    # GIVEN
    modules = _package_modules()

    # WHEN
    readers = {
        path.name
        for path, tree in modules
        if any(_is_file_read(node) for node in ast.walk(tree))
    }

    # THEN
    assert readers == {"input_parser.py"}


def test_input_infra_001_3_s1_pipeline_uses_no_external_messaging_or_network():
    # GIVEN
    forbidden = {
        "aiohttp",
        "asyncio",
        "boto3",
        "ftplib",
        "grpc",
        "http",
        "httpx",
        "kafka",
        "multiprocessing",
        "pika",
        "queue",
        "redis",
        "requests",
        "socket",
        "smtplib",
        "ssl",
        "subprocess",
        "telnetlib",
        "threading",
        "urllib",
        "xmlrpc",
        "zmq",
    }

    # WHEN
    imported = set()
    for _, tree in _package_modules():
        imported |= _imported_roots(tree)

    # THEN
    assert imported.isdisjoint(forbidden)
