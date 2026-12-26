"""Test the parts that differ on Windows: folders, path separators and text encoding."""

from __future__ import annotations

import sys
from typing import TYPE_CHECKING

import pytest

from direct_deps.cli_beta import main
from direct_deps.distribution_metadata import DistributionMetadata
from direct_deps.virtualenv_utils import get_site_packages

if TYPE_CHECKING:
    from pathlib import Path


@pytest.mark.parametrize("layout", ["lib/python3.11/site-packages", "Lib/site-packages"])
def test_finds_site_packages(tmp_path: Path, layout: str) -> None:
    site_packages = tmp_path / layout
    site_packages.mkdir(parents=True)
    found = get_site_packages(str(tmp_path))
    assert len(found) == 1
    assert site_packages.samefile(found[0])


@pytest.mark.parametrize("separator", ["/", "\\"])
def test_reads_import_names_from_record(tmp_path: Path, separator: str) -> None:
    (tmp_path / "METADATA").write_text("Name: Demo\nAuthor: Zoë 山田\n", encoding="utf-8")
    record = separator.join(["demo", "ünïcode", "__init__.py"]) + ",sha256=aa,1\n"
    (tmp_path / "RECORD").write_text(record, encoding="utf-8")
    assert DistributionMetadata.from_dist_info_dir(str(tmp_path)).top_level == ["demo"]


def test_check_in_the_running_environment(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    module = tmp_path / "module.py"
    module.write_text("import pytest\n", encoding="utf-8")
    assert main(["check", str(module), "--venv", sys.prefix]) == 0
    assert capsys.readouterr().out == "pytest\n"
