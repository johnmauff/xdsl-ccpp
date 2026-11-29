"""py_api queries for a host's build scripts (capgen-free-build steps C, D):
metadata_table_names (scheme discovery: every table's name, as capgen's
find_scheme_names) and datatable_report (utility_files and dependencies of
the datatable --emit-datatable writes, as capgen's datatable_report)."""

import pytest

from xdsl_ccpp.frontend.py_api import datatable_report, metadata_table_names
from xdsl_ccpp.tools.ccpp_datatable import write_datatable
from xdsl_ccpp.util.errors import CcppInputError

from xml.etree import ElementTree as ET

META = """\
[ccpp-table-properties]
  name = my_ddt
  type = ddt
[ccpp-arg-table]
  name = my_ddt
  type = ddt
[ x ]
  standard_name = x
  type = real
  units = 1
  dimensions = ()

[ccpp-table-properties]
  name = my_scheme
  type = scheme
[ccpp-arg-table]
  name = my_scheme_run
  type = scheme
"""


def test_table_names_every_type_in_file_order(tmp_path):
    path = tmp_path / "my_scheme.meta"
    path.write_text(META)
    assert metadata_table_names(str(path)) == ["my_ddt", "my_scheme"]


def test_table_names_errors_carry_file_and_line(tmp_path):
    path = tmp_path / "bad.meta"
    path.write_text("[ccpp-table-properties]\n  type = scheme\n")
    with pytest.raises(CcppInputError, match=r"bad\.meta:1: .*has no 'name'"):
        metadata_table_names(str(path))


def _datatable(tmp_path, utilities, dependencies):
    """A datatable in write_datatable's layout (the parts the report reads)."""
    root = ET.Element("datatable")
    files = ET.SubElement(root, "ccpp_files")
    ET.SubElement(files, "file").set("path", "/caps/cam_ccpp_cap.F90")
    util = ET.SubElement(files, "utilities")
    for u in utilities:
        ET.SubElement(util, "file").text = u
    deps = ET.SubElement(root, "dependencies")
    for d in dependencies:
        ET.SubElement(deps, "dependency").text = d
    path = tmp_path / "ccpp_datatable.xml"
    write_datatable(root, str(path))
    return str(path)


def test_datatable_report_items(tmp_path):
    path = _datatable(tmp_path, ["/fw/ccpp_types.F90", "/fw/ccpp_hash_table.F90"],
                      ["/s/b.F90", "/s/a.F90", "/s/b.F90"])
    # utility files in file order; dependencies sorted, each once (as capgen's report)
    assert datatable_report(path, "utility_files") == [
        "/fw/ccpp_types.F90", "/fw/ccpp_hash_table.F90"]
    assert datatable_report(path, "dependencies") == ["/s/a.F90", "/s/b.F90"]


def test_datatable_report_empty_dependencies(tmp_path):
    path = _datatable(tmp_path, ["/fw/ccpp_types.F90"], [])
    assert datatable_report(path, "dependencies") == []


def test_datatable_report_errors(tmp_path):
    path = _datatable(tmp_path, [], [])
    with pytest.raises(CcppInputError, match="unknown item 'module_list'"):
        datatable_report(path, "module_list")
    with pytest.raises(CcppInputError, match="cannot read datatable"):
        datatable_report(str(tmp_path / "missing.xml"), "dependencies")
    bare = tmp_path / "bare.xml"
    bare.write_text("<datatable/>")
    with pytest.raises(CcppInputError, match=r"no <dependencies> element"):
        datatable_report(str(bare), "dependencies")
