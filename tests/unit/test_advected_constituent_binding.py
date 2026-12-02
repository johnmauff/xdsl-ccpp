"""A scheme arg declared `advected = true` whose standard name the cap
registers as a constituent is passed in by the host cap, as in capgen: a
pointer view `lc_<name> => lc_constituent_array(:, :, idx)`, associated in
<host>_ccpp_initialize_constituents and passed in every phase. The suite cap
owns no storage for it.

Before, such args were SuiteOwned arrays the suite cap aliased or copied
into the constituent array, but only when some scheme took the whole array
(ccpp_constituents) and only in _run; CAM-SIMA's cloud_water suite has
neither, so its schemes read arrays nothing ever filled.
"""

import os
import re

import pytest

from tests.unit.helpers import CCPP_MANDATORY_ARGS, minimal_suite_xml
from xdsl_ccpp.dialects.ccpp import ArgOwnershipKind
from xdsl_ccpp.tools.ccpp_dsl import ccppMain
from xdsl_ccpp.transforms.arg_ownership_pass import ArgOwnershipPass
from xdsl_ccpp.transforms.constituent_cap import (
    _collect_constituent_info,
    host_bound_constituent_std_names,
)
from xdsl_ccpp.transforms.util.cap_shared import sdf_scheme_names
from xdsl_ccpp.transforms.util.ccpp_descriptors import BuildMetaDataDescriptions
from xdsl_ccpp.transforms.util.ir_utils import find_ccpp_module


def _generate(tmp_path, example, suite, schemes, hosts, **extra):
    """Generate an example's caps; return (suite cap text, host cap text)."""
    ex = f"examples/{example}"
    tool = ccppMain()
    options_db = tool.default_options_db()
    options_db.update({
        "suites": [f"{ex}/{suite}"],
        "scheme_files": [f"{ex}/{n}.meta" for n in schemes],
        "host_files": [f"{ex}/{n}.meta" for n in hosts],
        "out": str(tmp_path / "out"),
        "tempdir": str(tmp_path / "tmp"),
        "verbose": 0,
        **extra,
    })
    result = tool.run(options_db)
    caps = {os.path.basename(p): open(os.path.join(options_db["out"], p)).read()
            for p in result.written if p.endswith(".F90")}
    host = next(t for n, t in caps.items() if n.endswith("_ccpp_cap.F90"))
    suite_cap = next(t for n, t in caps.items()
                     if n.endswith("_cap.F90") and not n.endswith("_ccpp_cap.F90"))
    return suite_cap, host


def _unwrapped(text):
    return re.sub(r"&\s*\n\s*", "", text)


def _call(text, callee):
    """The argument text of the (unwrapped) call to callee."""
    return re.search(rf"call {callee}\((.*)\)\s*$", text, re.M).group(1)


def test_run_phase_arg_without_constituent_array_scheme(tmp_path):
    """examples/constituents_dim: qbase is advected and no scheme takes
    ccpp_constituents (the cloud_water case)."""
    suite, host = _generate(
        tmp_path, "constituents_dim", "constituents_dim_suite.xml",
        ["register_consts", "const_dim_producer", "const_dim_consumer"],
        ["host_data", "test_host"], host_name="test_host",
    )
    suite, host = _unwrapped(suite), _unwrapped(host)
    assert not re.search(r"::\s*qbase\b", suite.split("CONTAINS")[0])
    assert "lc_const_indices" not in suite
    assert re.search(r"intent\(inout\) :: qbase\(:, :\)", suite)
    assert re.search(r"pointer :: lc_qbase\(:, :\)", host)
    assert re.search(r"lc_qbase => lc_constituent_array\(:, :, lc_tend_idx\)", host)
    # qbase is dimensioned horizontal_dimension, so the view is passed whole.
    assert re.search(r"\blc_qbase\b", _call(host, "constituents_dim_suite_const_group"))
    # The view is the host cap's own: ccpp_physics_run's signature is unchanged.
    sig = re.search(r"subroutine ccpp_physics_run\(([^)]*)\)", host).group(1)
    assert "qbase" not in sig


def test_init_phase_arg_and_name_collision(tmp_path):
    """examples/advection: cld_liq_array (init only) and cld_ice_array
    (init and run) are views in every phase; cld_shadow's own, unrelated
    cld_ice_array stays a suite variable, renamed so the dummy does not
    shadow it."""
    suite, host = _generate(
        tmp_path, "advection", "cld_suite.xml",
        ["const_indices", "cld_liq", "cld_ice", "apply_constituent_tendencies", "cld_shadow"],
        ["test_host_data", "test_host_mod", "test_host"], host_name="test_host",
    )
    suite, host = _unwrapped(suite), _unwrapped(host)
    module_scope = suite.split("CONTAINS")[0]
    assert not re.search(r"::\s*cld_liq_array\b", module_scope)
    assert not re.search(r"::\s*cld_ice_array\b", module_scope)
    assert re.search(r"allocatable :: cld_shadow_cld_ice_array\(:, :\)", module_scope)
    assert "cld_shadow_run(" in suite
    assert re.search(r"cld_shadow_run\([^)]*cld_ice_array=cld_shadow_cld_ice_array", suite)
    init_call = _call(host, "cld_suite_init_physics")
    assert "lc_cld_liq_array(col_start:col_end" in init_call
    assert "lc_cld_ice_array(col_start:col_end" in init_call
    run_call = _call(host, "cld_suite_physics")
    assert "lc_cld_ice_array(col_start:col_end" in run_call


def test_device_views_copied_per_call(tmp_path):
    """examples/advection with --directive acc: each device call that takes
    a constituent view gets its own copy() region; lc_constituent_array is
    never made resident (the host updates the constituents between calls)."""
    suite, host = _generate(
        tmp_path, "advection", "cld_suite.xml",
        ["const_indices", "cld_liq", "cld_ice", "apply_constituent_tendencies", "cld_shadow"],
        ["test_host_data", "test_host_mod", "test_host"], host_name="test_host",
        directive="acc",
    )
    for callee, view in [("cld_liq_init", "cld_liq_array"),
                         ("cld_ice_init", "cld_ice_array"),
                         ("cld_ice_run", "cld_ice_array")]:
        assert re.search(
            rf"!\$acc data copy\({view}\)\s*\n(?:#endif\s*\n)?(?:#ifdef USE_GPU\s*\n)?"
            rf"\s*if \(errflg \.eq\. 0\) then\s*\n\s*call {callee}\(", suite
        ), callee
    assert not re.search(r"present\(cld_(liq|ice)_array\)", suite)
    assert not re.search(r"enter data [^\n]*lc_constituent_array", host)


def test_device_views_check_only_when_array_resident(tmp_path):
    """examples/advection with apply_constituent_tendencies taking the whole
    array on the device: the ccpp cap enters lc_constituent_array around
    every group call, so the views' per-call regions are present checks
    compiled only with CCPP_GPU_PRESENT_CHECKS, not copies
    (gpu-constituent-view-copy-regions)."""
    ex = "examples/advection"
    meta = open(f"{ex}/apply_constituent_tendencies.meta").read()
    whole = "  standard_name = ccpp_constituents\n"
    assert meta.count(whole) == 1
    meta = meta.replace(whole, whole + "  memory_space = device\n")
    (tmp_path / "apply_constituent_tendencies.meta").write_text(meta)
    tool = ccppMain()
    options_db = tool.default_options_db()
    options_db.update({
        "suites": [f"{ex}/cld_suite.xml"],
        "scheme_files": [f"{ex}/{n}.meta" for n in ("const_indices", "cld_liq", "cld_ice",
                                                    "cld_shadow")]
                        + [str(tmp_path / "apply_constituent_tendencies.meta")],
        "host_files": [f"{ex}/{n}.meta" for n in ("test_host_data", "test_host_mod",
                                                  "test_host")],
        "host_name": "test_host",
        "out": str(tmp_path / "out"),
        "tempdir": str(tmp_path / "tmp"),
        "verbose": 0,
        "directive": "acc",
    })
    result = tool.run(options_db)
    caps = {os.path.basename(p): open(os.path.join(options_db["out"], p)).read()
            for p in result.written if p.endswith(".F90")}
    host = next(t for n, t in caps.items() if n.endswith("_ccpp_cap.F90"))
    suite = next(t for n, t in caps.items()
                 if n.endswith("_cap.F90") and not n.endswith("_ccpp_cap.F90"))
    assert re.search(r"enter data copyin\(lc_constituent_array\)", host)
    assert not re.search(r"!\$acc data copy\(cld_(liq|ice)_array\)", suite)
    for callee, view in [("cld_liq_init", "cld_liq_array"),
                         ("cld_ice_init", "cld_ice_array"),
                         ("cld_ice_run", "cld_ice_array")]:
        assert re.search(
            rf"#ifdef CCPP_GPU_PRESENT_CHECKS\s*\n\s*!\$acc data present\({view}\)\s*\n"
            rf"#endif\s*\n(?:#ifdef [^\n]*\n[^\n]*\n#endif\s*\n)*"
            rf"\s*if \(errflg \.eq\. 0\) then\s*\n\s*call {callee}\(", suite
        ), callee


_SCHEME_TMPL = """\
[ccpp-table-properties]
  name = {name}
  type = scheme
[ccpp-arg-table]
  name = {name}_run
  type = scheme
{args}[errmsg]
  standard_name = ccpp_error_message
  units = none
  dimensions = ()
  type = character
  kind = len=*
  intent = out
[errcode]
  standard_name = ccpp_error_code
  units = 1
  dimensions = ()
  type = integer
  intent = out
"""


def _arg(local, std, intent, extra=""):
    return (f"[{local}]\n  standard_name = {std}\n  units = kg kg-1\n"
            "  dimensions = (horizontal_dimension, vertical_layer_dimension)\n"
            f"  type = real\n  kind = kind_phys\n  intent = {intent}\n{extra}")


def test_device_suite_var_not_confused_with_same_named_view(tmp_path):
    """A device scheme's suite-owned arg whose local name matches a
    constituent view's (Kessler: dry `qv` vs the moist view `qv`) gets no
    blanket copy() region; that region named the view, not the suite
    variable."""
    ex = "examples/constituents_dim"
    metas = {
        "to_work": _SCHEME_TMPL.format(name="to_work", args=(
            # inout, as Kessler's dry_to_wet makes the moist view.
            _arg("qbase", "test_constituent_one", "inout", "  advected = True\n")
            + _arg("qwork", "test_constituent_one_workspace", "out"))),
        "dev_scheme": _SCHEME_TMPL.format(name="dev_scheme", args=_arg(
            "qbase", "test_constituent_one_workspace", "inout",
            "  memory_space = device\n")),
    }
    for name, text in metas.items():
        (tmp_path / f"{name}.meta").write_text(text)
    suite_xml = tmp_path / "s.xml"
    suite_xml.write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<suite name="s" version="2.0">\n'
        '  <group name="g">\n    <scheme>register_consts</scheme>\n'
        '    <scheme>to_work</scheme>\n    <scheme>dev_scheme</scheme>\n'
        '  </group>\n</suite>\n')
    tool = ccppMain()
    options_db = tool.default_options_db()
    options_db.update({
        "suites": [str(suite_xml)],
        "scheme_files": [f"{ex}/register_consts.meta"]
                        + [str(tmp_path / f"{n}.meta") for n in metas],
        "host_files": [f"{ex}/host_data.meta", f"{ex}/test_host.meta"],
        "host_name": "test_host",
        "out": str(tmp_path / "out"),
        "tempdir": str(tmp_path / "tmp"),
        "verbose": 0,
        "directive": "acc",
    })
    result = tool.run(options_db)
    suite = next(open(os.path.join(options_db["out"], p)).read()
                 for p in result.written if p.endswith("s_cap.F90"))
    suite = _unwrapped(suite)
    # The view is a block arg named qbase; dev_scheme's qbase is the suite var.
    assert re.search(r"intent\(in(out)?\) :: qbase\(:, :\)", suite)
    assert re.search(r"call dev_scheme_run\([^)]*qbase=qwork", suite)
    assert not re.search(r"!\$acc data copy[^\n]*\bqbase\b", suite)
    assert re.search(r"!\$acc enter data create\(qwork\)", suite)


def test_tendency_without_its_constituent_is_an_error(run_host_match, ccpp_context, legacy_mode):
    """A constituent tendency whose constituent no scheme in the suite
    declares advected is rejected at generation time, as in original
    capgen; with the constituent present it is accepted."""
    tend = f"""\
[ccpp-table-properties]
  name = tend_scheme
  type = scheme
[ccpp-arg-table]
  name = tend_scheme_run
  type = scheme
[ ncol ]
  standard_name = horizontal_loop_extent
  units = count
  type = integer
  dimensions = ()
  intent = in
[ qtend ]
  standard_name = tendency_of_test_tracer_mixing_ratio
  units = kg kg-1 s-1
  type = real | kind = kind_phys
  dimensions = (horizontal_loop_extent, vertical_layer_dimension)
  intent = out
  constituent = True
{CCPP_MANDATORY_ARGS}"""
    suite = minimal_suite_xml("tend_scheme")
    module = run_host_match(scheme_metas=[tend], host_metas=[_HOST], suite_xml=suite)
    with pytest.raises(ValueError, match="constituent tendency 'qtend'"):
        ArgOwnershipPass().apply(ccpp_context, module)

    module = run_host_match(
        scheme_metas=[tend, _scheme("q_scheme", "test_tracer_mixing_ratio")],
        host_metas=[_HOST],
        suite_xml=suite.replace("<scheme>tend_scheme</scheme>",
                                "<scheme>q_scheme</scheme>\n    <scheme>tend_scheme</scheme>"),
    )
    ArgOwnershipPass().apply(ccpp_context, module)


def test_missing_constituent_is_an_error_for_views_and_tendencies(tmp_path):
    """A failed const_index lookup in ccpp_initialize_constituents sets
    errflg and returns, for a tendency view (lc_const_tend) as for a
    constituent view; it used to leave the tendency pointer null with
    errflg = 0."""
    _, host = _generate(
        tmp_path, "advection", "cld_suite.xml",
        ["const_indices", "cld_liq", "cld_ice", "apply_constituent_tendencies", "cld_shadow"],
        ["test_host_data", "test_host_mod", "test_host"], host_name="test_host",
    )
    for what, std in [("constituent", "cloud_ice_dry_mixing_ratio"),
                      ("constituent for tendency", "cloud_liquid_dry_mixing_ratio")]:
        assert re.search(
            rf"errflg = 1\s*\n\s*errmsg = 'ccpp_initialize_constituents: no {what} {std}'"
            r"\s*\n\s*return", host), what
    assert not re.search(r"else\s*\n\s*errflg = 0\s*\n", host)


def test_multi_instance_views(tmp_path):
    suite, host = _generate(
        tmp_path, "instances_advection", "cld_suite.xml",
        ["cld_liq", "apply_constituent_tendencies"], ["data", "test_host"],
    )
    host = _unwrapped(host)
    assert "lc_const_indices" not in suite
    assert re.search(r"lc_instances\(\w+\)%lc_cld_liq_array\(lb:ub", _call(host, "cld_suite_physics"))


def _scheme(name, std_name, phase="run", extra=""):
    return f"""\
[ccpp-table-properties]
  name = {name}
  type = scheme
[ccpp-arg-table]
  name = {name}_{phase}
  type = scheme
[ ncol ]
  standard_name = horizontal_loop_extent
  units = count
  type = integer
  dimensions = ()
  intent = in
[ q ]
  standard_name = {std_name}
  units = kg kg-1
  type = real | kind = kind_phys
  dimensions = (horizontal_loop_extent, vertical_layer_dimension)
  intent = inout
  advected = true
{CCPP_MANDATORY_ARGS}{extra}"""


_HOST = """\
[ccpp-table-properties]
  name = binding_host
  type = module
[ccpp-arg-table]
  name = binding_host
  type = module
[ pver ]
  standard_name = vertical_layer_dimension
  units = count
  type = integer
  dimensions = ()
"""


def _ownership(module, scheme, arg="q"):
    for op in find_ccpp_module(module.body.block.ops).walk():
        if getattr(op, "name", "") == "ccpp.arg" and op.arg_name.data == arg:
            table = op.parent_op()
            if table.table_name.data.startswith(scheme):
                return op.ownership_kind.data
    raise AssertionError(f"{scheme}.{arg} not found")


def test_dry_air_form_stays_suite_owned(run_host_match, ccpp_context, legacy_mode):
    """A *_wrt_dry_air form whose moist form is also advected is not a
    registered constituent (wet_to_dry_* schemes produce it), so it stays a
    suite variable; the moist form is host-bound."""
    moist = "water_vapor_mixing_ratio_wrt_moist_air_and_condensed_water"
    dry = "water_vapor_mixing_ratio_wrt_dry_air"
    module = run_host_match(
        scheme_metas=[_scheme("moist_scheme", moist), _scheme("dry_scheme", dry)],
        host_metas=[_HOST],
        suite_xml=minimal_suite_xml("moist_scheme").replace(
            "<scheme>moist_scheme</scheme>",
            "<scheme>moist_scheme</scheme>\n    <scheme>dry_scheme</scheme>"),
    )
    bmdd = BuildMetaDataDescriptions()
    bmdd.traverse(find_ccpp_module(module.body.block.ops))
    assert host_bound_constituent_std_names(bmdd.meta_data) == {moist}
    ArgOwnershipPass().apply(ccpp_context, module)
    assert _ownership(module, "moist_scheme") == ArgOwnershipKind.CapScratch
    assert _ownership(module, "dry_scheme") == ArgOwnershipKind.SuiteOwned


def test_register_phase_constituent_arg_is_an_error(run_host_match, ccpp_context, legacy_mode):
    """Constituent data exists only after the constituents are initialized."""
    std = "test_tracer_mixing_ratio"
    meta = _scheme("reg_scheme", std) + f"""\
[ccpp-arg-table]
  name = reg_scheme_register
  type = scheme
[ q ]
  standard_name = {std}
  units = kg kg-1
  type = real | kind = kind_phys
  dimensions = (horizontal_dimension, vertical_layer_dimension)
  intent = inout
  advected = true
{CCPP_MANDATORY_ARGS}"""
    module = run_host_match(
        scheme_metas=[meta], host_metas=[_HOST],
        suite_xml=minimal_suite_xml("reg_scheme"),
    )
    with pytest.raises(ValueError, match="_register phase"):
        ArgOwnershipPass().apply(ccpp_context, module)


def test_uncalled_table_registers_no_constituent(run_host_match, ccpp_context, legacy_mode):
    """An advected arg of a scheme the suite never calls is not a constituent.

    A .meta file can hold tables for routines no suite calls
    (state_converters.meta after atmos_phys0_34_003: number-concentration
    converters next to the kessler converters). Scanning those tables
    registered unused constituents in the kessler cap
    (constituents-from-uncalled-tables, 2026-12-02)."""
    called = "water_vapor_mixing_ratio_wrt_moist_air_and_condensed_water"
    uncalled = ("mass_number_concentration_of_cloud_liquid_water_droplets_"
                "in_moist_air_and_condensed_water")
    module = run_host_match(
        scheme_metas=[_scheme("called_scheme", called),
                      _scheme("uncalled_scheme", uncalled)],
        host_metas=[_HOST],
        suite_xml=minimal_suite_xml("called_scheme"),
    )
    ccpp_mod = find_ccpp_module(module.body.block.ops)
    bmdd = BuildMetaDataDescriptions()
    bmdd.traverse(ccpp_mod)
    names = sdf_scheme_names(ccpp_mod)
    assert names == {"called_scheme"}
    assert host_bound_constituent_std_names(bmdd.meta_data, names) == {called}
    _, fixed_advected, _ = _collect_constituent_info(bmdd.meta_data, names)
    assert [std for std, *_ in fixed_advected] == [called]
    # Without a suite filter (no SDF) every table is still scanned.
    assert host_bound_constituent_std_names(bmdd.meta_data) == {called, uncalled}
