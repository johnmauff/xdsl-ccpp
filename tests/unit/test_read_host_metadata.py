"""read_host_metadata: host .meta files as plain records, for a host's own
build scripts (CAM-SIMA's registry generator, capgen-free-build step B).
It must give what ccpp_framework's parse_metadata_file gives gen_registry
(module defaults to the file stem; loop variables and constants left out),
accept every property the cap generator accepts (memory_space), and report
malformed files as CcppInputError with file:line."""

import pytest

from xdsl_ccpp.frontend.py_api import read_host_metadata
from xdsl_ccpp.util.errors import CcppInputError

GRID = """\
[ccpp-table-properties]
  name = physics_grid
  type = module
[ccpp-arg-table]
  name = physics_grid
  type = module
[ col_start ]
  standard_name = horizontal_loop_begin
  units = count
  type = integer
  dimensions = ()
[ one ]
  standard_name = ccpp_constant_one
  units = 1
  type = integer
  dimensions = ()
[ lat_DEG ]
  standard_name = Latitude_degrees_north
  units = degrees_north
  type = real | kind = kind_phys
  dimensions = (ccpp_constant_one:horizontal_dimension)
  protected = True
  memory_space = device
[ ncol ]
  standard_name = horizontal_dimension
  units = count
  type = integer
  dimensions = ()
"""

FLUX = """\
[ccpp-table-properties]
  name = ty_fluxes_ccpp
  type = ddt
[ccpp-arg-table]
  name = ty_fluxes_ccpp
  type = ddt
[ flux ]
  standard_name = flux
  units = W m-2
  type = real | kind = kind_phys
  dimensions = (horizontal_dimension, vertical_interface_dimension)

[ccpp-table-properties]
  name = fluxes_mod
  type = module
  module_name = my_fluxes
[ccpp-arg-table]
  name = fluxes_mod
  type = module
[ fluxes ]
  standard_name = fluxes
  units = none
  type = ty_fluxes_ccpp
  dimensions = ()
"""


def _write(tmp_path, text, name="physics_grid.meta"):
    path = tmp_path / name
    path.write_text(text)
    return str(path)


def test_variables_loop_vars_and_constants_dropped(tmp_path):
    (table,) = read_host_metadata(_write(tmp_path, GRID))
    assert (table.name, table.type, table.module) == ("physics_grid", "module", "physics_grid")
    assert [v.local_name for v in table.variables] == ["lat_DEG", "ncol"]
    lat = table.variables[0]
    assert lat.standard_name == "Latitude_degrees_north"   # case kept
    assert (lat.units, lat.type, lat.kind, lat.protected) == (
        "degrees_north", "real", "kind_phys", True)
    assert lat.dimensions == ["ccpp_constant_one:horizontal_dimension"]
    assert lat.properties["memory_space"] == "device"
    assert lat.line == 17
    ncol = table.variables[1]
    assert (ncol.kind, ncol.protected, ncol.dimensions) == (None, False, [])


def test_module_from_stem_or_module_name(tmp_path):
    ddt, mod = read_host_metadata(_write(tmp_path, FLUX, "ccpp_fluxes.meta"))
    assert (ddt.name, ddt.type, ddt.module) == ("ty_fluxes_ccpp", "ddt", "ccpp_fluxes")
    assert (mod.name, mod.type, mod.module) == ("fluxes_mod", "module", "my_fluxes")
    assert ddt.variables[0].dimensions == [
        "horizontal_dimension", "vertical_interface_dimension"]
    assert mod.line == 13


@pytest.mark.parametrize("text, match", [
    # CAM-SIMA's phys_types_no_table.meta
    ("[ccpp-table-properties]\n  name = t\n  type = module\n",
     r":1: table 't' has no \[ccpp-arg-table\]"),
    # CAM-SIMA's phys_types_dup_section.meta
    ("[ccpp-table-properties]\n  name = t\n  type = module\n"
     "[ccpp-arg-table]\n  name = t\n  type = module\n"
     "[ccpp-arg-table]\n  name = t\n  type = module\n",
     r":7: table 't' already has a \[ccpp-arg-table\] 't' \(at line 4\)"),
    ("[ccpp-table-properties]\n  name = t\n  type = module\n"
     "[ccpp-arg-table]\n  name = t\n  type = module\n"
     "[ x ]\n  units = 1\n  type = real\n",
     r":7: variable 'x' has no 'standard_name'"),
    ("[ccpp-table-properties]\n  name = t\n  type = module\n"
     "[ccpp-arg-table]\n  name = t\n  type = module\n"
     "[ x ]\n  standard_name = a\n  units = 1\n",
     r":7: variable 'x' has no 'type'"),
    ("[ccpp-table-properties]\n  name = t\n  type = module\n"
     "[ccpp-arg-table]\n  name = t\n  type = module\n"
     "[ x ]\n  standard_name = a\n  type = real\n[ X ]\n  standard_name = b\n",
     r":10: argument 'X' declared twice"),
    ("[ccpp-table-properties]\n  type = module\n"
     "[ccpp-arg-table]\n  name = t\n  type = module\n",
     r":1: \[ccpp-table-properties\] has no 'name'"),
    ("[ccpp-table-properties]\n  name = t\n  type = modul\n",
     r":3: unknown table type 'modul'"),
    ("[ccpp-table-properties]\n  name = t\n  colour = red\n",
     r":3: unknown \[ccpp-table-properties\] property 'colour'"),
    ("[ccpp-table-properties]\n  name = t\n  type module\n",
     r":3: expected 'key = value', got 'type module'"),
    ("  name = t\n", r":1: 'name = t' outside any"),
    ("[ccpp-arg-table]\n  name = t\n  type = module\n"
     "[ccpp-table-properties]\n  name = t\n  type = module\n",
     r":1: \[ccpp-arg-table\] before any \[ccpp-table-properties\]"),
    ("# only a comment\n", r": no \[ccpp-table-properties\] table"),
])
def test_input_errors_carry_file_and_line(tmp_path, text, match):
    path = _write(tmp_path, text, "bad.meta")
    with pytest.raises(CcppInputError, match=r"bad\.meta" + match):
        read_host_metadata(path)
