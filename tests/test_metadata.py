from pathlib import Path


def test_license_metadata_matches_license_file():
    root = Path(__file__).resolve().parents[1]
    license_text = (root / "LICENSE").read_text(encoding="utf-8")
    pyproject = (root / "pyproject.toml").read_text(encoding="utf-8")

    assert license_text.lstrip().startswith("Apache License")
    assert 'license = {text = "Apache-2.0"}' in pyproject
    assert "License :: OSI Approved :: Apache Software License" in pyproject
    assert "MIT" not in pyproject
