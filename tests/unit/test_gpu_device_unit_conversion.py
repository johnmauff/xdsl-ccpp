"""A device-resident scheme argument whose units differ from the host's is
converted on the device, at the call (gpu-conversion-residency).

host_p (Pa) is device-resident. dev_in reads it in hPa, dev_io updates it in
hPa, both on the device; cpu_in reads it in hPa on the host; pa_in reads it
in Pa, so the schemes disagree and each call is marshaled on its own (as
cam4's dpdry for zm_conv_convtran). The suite cap must give dev_in and
dev_io a temporary created on the device, filled by a device compute region
(acc kernels / omp target) and, for dev_io, written back by one after the
call; cpu_in keeps the host conversion.

Not covered: a conversion all schemes share is done once at the suite
function boundary, on the host (BACKLOG gpu-conversion-residency).
"""

import os
import re

import pytest

from tests.unit.helpers import CCPP_MANDATORY_ARGS
from xdsl_ccpp.tools.ccpp_dsl import ccppMain


def _scheme(name, intent, device, units):
    return f"""\
[ccpp-table-properties]
  name = {name}
  type = scheme
[ccpp-arg-table]
  name = {name}_run
  type = scheme
[ ncol ]
  standard_name = horizontal_dimension
  units = count
  type = integer
  dimensions = ()
  intent = in
[ p ]
  standard_name = air_pressure_thickness
  units = {units}
  type = real | kind = kind_phys
  dimensions = (horizontal_dimension)
  intent = {intent}
{"  memory_space = device" + chr(10) if device else ""}{CCPP_MANDATORY_ARGS}"""


_HOST = """\
[ccpp-table-properties]
  name = uc_host_mod
  type = module
[ccpp-arg-table]
  name = uc_host_mod
  type = module
[ ncols ]
  standard_name = horizontal_dimension
  units = count
  type = integer
  dimensions = ()
[ host_p ]
  standard_name = air_pressure_thickness
  units = Pa
  type = real | kind = kind_phys
  dimensions = (horizontal_dimension)
  memory_space = device
"""

_SCHEMES = [
    ("dev_in", "in", True, "hPa"),
    ("dev_io", "inout", True, "hPa"),
    ("cpu_in", "in", False, "hPa"),
    ("pa_in", "in", False, "Pa"),
]


def _suite_cap(tmp_path, directive):
    for name, intent, device, units in _SCHEMES:
        (tmp_path / f"{name}.meta").write_text(_scheme(name, intent, device, units))
    (tmp_path / "uc_host_mod.meta").write_text(_HOST)
    (tmp_path / "s.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<suite name="s" version="2.0">\n  <group name="g">\n'
        + "".join(f"    <scheme>{n}</scheme>\n" for n, *_ in _SCHEMES)
        + "  </group>\n</suite>\n"
    )
    tool = ccppMain()
    options_db = tool.default_options_db()
    options_db.update({
        "suites": [str(tmp_path / "s.xml")],
        "scheme_files": [str(tmp_path / f"{n}.meta") for n, *_ in _SCHEMES],
        "host_files": [str(tmp_path / "uc_host_mod.meta")],
        "host_name": "uc_host",
        "out": str(tmp_path / "out"),
        "tempdir": str(tmp_path / "tmp"),
        "verbose": 0,
        "directive": directive,
    })
    result = tool.run(options_db)
    text = next(
        open(os.path.join(options_db["out"], p)).read()
        for p in result.written
        if p.endswith("s_cap.F90")
    )
    return re.sub(r"&\s*\n\s*", "", text)


def _call_block(lines, scheme):
    """The lines of scheme's error-guarded call block (if errflg ... end if)."""
    idx = next(i for i, line in enumerate(lines) if f"call {scheme}_run" in line)
    start = max(i for i in range(idx) if lines[i].startswith("if (errflg"))
    end = next(i for i in range(idx, len(lines)) if lines[i] == "end if")
    return lines[start:end + 1]


_ACC = {
    "create": r"^!\$acc enter data create\((\w+)\)$",
    "region": r"^!\$acc kernels present\(",
    "region_end": r"^!\$acc end kernels$",
    "delete": r"^!\$acc exit data delete\((\w+)\)$",
}
_OMP = {
    "create": r"^!\$omp target enter data map\(alloc: *(\w+)\)$",
    "region": r"^!\$omp target$",
    "region_end": r"^!\$omp end target$",
    "delete": r"^!\$omp target exit data map\(release: *(\w+)\)$",
}


def _index(block, pattern):
    return next(i for i, line in enumerate(block) if re.search(pattern, line))


@pytest.mark.parametrize("directive, pat", [("acc", _ACC), ("omp", _OMP)])
def test_intent_in_converted_on_device(tmp_path, directive, pat):
    lines = [l.strip() for l in _suite_cap(tmp_path, directive).splitlines()]
    block = _call_block(lines, "dev_in")
    tmp = re.search(pat["create"], block[_index(block, pat["create"])]).group(1)
    i_alloc = _index(block, rf"^allocate\({tmp}\(")
    i_create = _index(block, pat["create"])
    i_region = _index(block, pat["region"])
    i_assign = _index(block, rf"^{tmp} = \w+ \* 0\.01_kind_phys$")
    i_call = _index(block, r"call dev_in_run")
    i_delete = _index(block, pat["delete"])
    assert i_alloc < i_create < i_region < i_assign < i_call < i_delete, block
    assert any(re.search(pat["region_end"], l) for l in block[i_assign:i_call]), block
    assert re.search(pat["delete"], block[i_delete]).group(1) == tmp
    if directive == "acc":
        assert re.search(rf"\b{tmp}\b", block[i_region]), block[i_region]
    # one conversion, the device one: no host assignment of tmp elsewhere
    assigns = [l for l in block if l.startswith(f"{tmp} = ")]
    assert len(assigns) == 1, block
    # intent(in): nothing written back (the suite cap merges intents into
    # the first scheme's argument; marshaling must read the declared one)
    assert not any(re.search(rf"^\w+ = {tmp}\b", l) for l in block), block
    assert not any(re.search(rf"deallocate\({tmp}\)$", l) and "allocated" not in l
                   for l in block[i_call:]), block


@pytest.mark.parametrize("directive, pat", [("acc", _ACC), ("omp", _OMP)])
def test_intent_inout_written_back_on_device(tmp_path, directive, pat):
    lines = [l.strip() for l in _suite_cap(tmp_path, directive).splitlines()]
    block = _call_block(lines, "dev_io")
    tmp = re.search(pat["create"], block[_index(block, pat["create"])]).group(1)
    i_call = _index(block, r"call dev_io_run")
    after = block[i_call:]
    i_region = _index(after, pat["region"])
    i_back = _index(after, rf"^\w+ = {tmp} \* 100\.0?_kind_phys$|^\w+ = {tmp} / 0\.01_kind_phys$")
    i_delete = _index(after, pat["delete"])
    i_dealloc = _index(after, rf"deallocate\({tmp}\)")
    assert i_region < i_back < i_delete < i_dealloc, block


@pytest.mark.parametrize("directive", ["acc", "omp"])
def test_host_scheme_keeps_host_conversion(tmp_path, directive):
    lines = [l.strip() for l in _suite_cap(tmp_path, directive).splitlines()]
    block = _call_block(lines, "cpu_in")
    assert not any(re.search(r"kernels|omp target$|enter data", l) for l in block), block
    assert any(re.search(r"^\w+ = \w+ \* 0\.01_kind_phys$", l) for l in block), block
