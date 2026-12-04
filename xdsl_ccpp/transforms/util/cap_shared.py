"""Shared helpers used across ccpp_cap.py, cpp_interop.py, lifecycle_cap.py,
constituent_cap.py, run_dispatch.py, and suite_cap.py.

A neutral leaf module with no dependency on any of the cap-generation files,
so those files can freely import from here without creating an import cycle
(ccpp_cap.py calls into lifecycle_cap.py/constituent_cap.py/run_dispatch.py
directly, and all of them need these same helpers, which previously lived in
ccpp_cap.py itself).
"""

from dataclasses import dataclass
from typing import NamedTuple

from xdsl.dialects import arith, builtin, func, llvm, memref, scf
from xdsl.dialects.builtin import IntegerAttr, StringAttr, i1, i8, i32
from xdsl.ir import Block, BlockArgument, Region
from xdsl.rewriter import InsertPoint, Rewriter
from xdsl.utils.hints import isa

from xdsl_ccpp.dialects import ccpp
from xdsl_ccpp.dialects.ccpp import ArgOwnershipKind, ArgOwnershipOp
from xdsl_ccpp.dialects.ccpp_utils import (
    AccUpdateDeviceOp,
    AccUpdateSelfOp,
    AssignOp,
    CallExprOp,
    CapVarRefOp,
    HostVarRefOp,
    IndexExprOp,
    KeywordCallOp,
    MemberAccessExprOp,
    OmpTargetUpdateFromOp,
    OmpTargetUpdateToOp,
    RankReducingSliceOp,
    SliceExprOp,
    SubcycleLoopOp,
    VarRefExprOp,
    WriteErrMsgOp,
)
from xdsl_ccpp.frontend.meta_expr import FullSlice, IntLiteral, Name, parse_local_name
from xdsl_ccpp.transforms.util.ccpp_descriptors import CCPPType, XMLSubcycle
from xdsl_ccpp.transforms.util.typing import TypeConversions
# The arg_attrs keys and helpers are re-exported for the passes that
# import them from here.
from xdsl_ccpp.util.ccpp_conventions import (  # noqa: F401
    SUITE_ARG_ALLOCATABLE,
    SUITE_ARG_DECLARED_INTENT,
    SUITE_ARG_DIM_NAMES,
    SUITE_ARG_INTENT,
    SUITE_ARG_NAME,
    SUITE_ARG_OPTIONAL,
    SUITE_ARG_POINTER,
    SUITE_ARG_STD_NAME,
    SUITE_ARG_TARGET,
    FN_FIXED_INTERFACE,
    FN_RESULT,
    FN_USES,
    arg_attr_dict,
    arg_attr_values,
    local_name,
    CCPP_ERROR_STD_NAMES,
    CCPP_FRAMEWORK_STD_NAMES,
    CCPP_HORIZ_DIM_STD_NAME,
    CCPP_INSTANCE_NUMBER_STD_NAME,
    CCPP_LOOP_BEGIN_STD_NAME,
    CCPP_LOOP_END_STD_NAME,
    CCPP_LOOP_EXTENT_STD_NAME,
    CCPP_NUMBER_OF_INSTANCES_STD_NAME,
    is_dispatch_scalar_std_name,
)


# ── lang-neutral-expr-ir Stage 3a / ifthenop-scf-unify: small condition
# builders shared by constituent_cap.py and cpp_interop.py. Every result
# here feeds an scf.IfOp's `cond` operand directly, so each one must carry
# a real result_type=i1 (constituent_cap.py's own locals have no SSA
# values at all -- every name here is an identifier in a VarRefExprOp leaf; result_type
# is set purely so the whole expression composes as a typed i1 operand).

def _allocated_cond(name_expr: str) -> CallExprOp:
    """allocated(name_expr), for direct use as an scf.IfOp cond."""
    return CallExprOp("allocated", [VarRefExprOp(name_expr)], result_type=i1)


def _not_allocated_cond(name_expr: str) -> arith.XOrIOp:
    """.not. allocated(name_expr), via the established XOrIOp-as-NOT
    idiom (print_expr/expr_to_cpp_str both already special-case an
    arith.XOrIOp whose other operand is a boolean-true constant)."""
    call = CallExprOp("allocated", [VarRefExprOp(name_expr)], result_type=i1)
    true_const = arith.ConstantOp(IntegerAttr.from_int_and_width(1, 1))
    return arith.XOrIOp(call, true_const)


def _int_var_cmp_zero(name_expr: str, predicate: str) -> arith.CmpiOp:
    """{name_expr} <predicate> 0, e.g. _int_var_cmp_zero("errcode", "ne")
    for "errcode /= 0"."""
    var = VarRefExprOp(name_expr, result_type=i32)
    zero = arith.ConstantOp(IntegerAttr.from_int_and_width(0, 32))
    return arith.CmpiOp(var, zero, predicate)


def _int_var_cmp(lhs_name: str, rhs_name: str, predicate: str) -> arith.CmpiOp:
    """{lhs_name} <predicate> {rhs_name}, both i32, e.g.
    _int_var_cmp("_chost_idx", "n", "sgt") for "_chost_idx > n"."""
    lhs = VarRefExprOp(lhs_name, result_type=i32)
    rhs = VarRefExprOp(rhs_name, result_type=i32)
    return arith.CmpiOp(lhs, rhs, predicate)


def _trim_eq_cond(lhs_name: str, rhs_name: str) -> arith.CmpiOp:
    """trim(lhs_name) == trim(rhs_name)."""
    lhs = CallExprOp("trim", [VarRefExprOp(lhs_name)], result_type=i32)
    rhs = CallExprOp("trim", [VarRefExprOp(rhs_name)], result_type=i32)
    return arith.CmpiOp(lhs, rhs, "eq")


def fixed_interface_fn(
    name: str, args: list, body, *,
    locals_: list = (), result=None, uses: "dict | None" = None,
) -> func.FuncOp:
    """A public func.FuncOp with a fixed Fortran interface -- argument
    names, order, intents and attributes given rather than inferred
    (SUITE_ARG_DECLARED_INTENT) -- for generated API routines such as
    ccpp_physics_suite_variables and the constituent API.

    args    -- [(name, type, intent, flags)]; flags from {"optional",
               "pointer", "target"}.
    body    -- the statement ops, or a callable taking the block arguments
               and returning them.
    locals_ -- named allocas (name_local, mark_pointer_local, ...): the
               function's local variables. Attached before the body is
               built, so a body may use them as operands.
    result  -- a named alloca: the function is a Fortran FUNCTION with this
               result variable (FN_RESULT).
    uses    -- {module: [names]} the function USEs itself (FN_USES).
    """
    types = [t for _, t, _, _ in args]
    block = Block(arg_types=types)
    for arg, (arg_name, *_) in zip(block.args, args):
        arg.name_hint = arg_name
    block.add_ops([*locals_, *([result] if result is not None else [])])
    body_ops = body(block.args) if callable(body) else body
    block.add_ops([*body_ops,
                   func.ReturnOp(*([result.memref] if result is not None else []))])

    arg_attrs = []
    for arg_name, _type, intent, flags in args:
        attrs = {SUITE_ARG_NAME: arg_name, SUITE_ARG_DECLARED_INTENT: intent}
        for flag, key in (("optional", SUITE_ARG_OPTIONAL),
                          ("pointer", SUITE_ARG_POINTER),
                          ("target", SUITE_ARG_TARGET)):
            if flag in flags:
                attrs[key] = True
        arg_attrs.append(arg_attr_dict(attrs))
    fn = func.FuncOp(
        name,
        builtin.FunctionType.from_lists(
            types, [result.memref.type] if result is not None else []),
        Region(block),
        visibility="public",
        arg_attrs=builtin.ArrayAttr(arg_attrs),
    )
    fn.attributes[FN_FIXED_INTERFACE] = builtin.UnitAttr()
    if result is not None:
        fn.attributes[FN_RESULT] = builtin.UnitAttr()
    if uses:
        fn.attributes[FN_USES] = builtin.DictionaryAttr({
            module: builtin.ArrayAttr([StringAttr(n) for n in names])
            for module, names in uses.items()
        })
    return fn


def _assign_const(var_name: str, value: "bool | int") -> AssignOp:
    """var_name = <constant>: a logical for a bool, else a default integer;
    the printer spells the constant."""
    width = 1 if isinstance(value, bool) else 32
    return AssignOp(
        lhs_op=VarRefExprOp(var_name),
        rhs_op=arith.ConstantOp(IntegerAttr.from_int_and_width(int(value), width)),
    )


def _scf_if(condition_op, body_ops: list, else_ops: "list | None" = None) -> list:
    """Convert an (condition_op, body_ops) pair -- the exact call shape
    the retired IfThenOp took -- into the flat list of explicit sibling
    ops a real scf.IfOp needs: [*condition_op's floating dependencies,
    scf.IfOp(cond, [], [*body_ops, scf.YieldOp()])].

    scf.IfOp's `cond` is a real typed i1 SSA operand (unlike IfThenOp's
    condition, which was only ever rendered as text), so every op
    condition_op transitively depends on via a real (not region-wrapped)
    operand must be an explicit block sibling for xDSL's IsolatedFromAbove
    verifier -- exactly what _flatten_floating_deps already computes (see
    its own docstring in ccpp_utils.py). The caller splices this
    function's returned list into whatever block previously held the
    single IfThenOp(...) call (e.g. via list unpacking: `*_scf_if(...)`),
    since condition_op's own dependency ops must land in that same block,
    not be hidden inside a sub-region the way IfThenOp's condition region
    used to hide them.

    else_ops, when given, become the scf.IfOp's else region.
    """
    from xdsl_ccpp.dialects.ccpp_utils import _flatten_floating_deps

    cond_ops = _flatten_floating_deps(condition_op)
    false_region = [*else_ops, scf.YieldOp()] if else_ops is not None else None
    return [*cond_ops, scf.IfOp(
        cond_ops[-1].results[0], [], [*body_ops, scf.YieldOp()], false_region,
    )]


def sdf_scheme_names(ccpp_mod) -> set:
    """Names of the schemes the suites in ccpp_mod actually call.

    Every SchemeOp in every SuiteOp (through GroupOp/SubcycleOp bodies),
    plus each SuiteOp's init/final lifecycle schemes. A .meta file can hold
    tables for routines no suite calls (e.g. state_converters.meta); passes
    that derive suite-wide facts from scheme metadata (constituents,
    host-variable matching) must look only at the tables named here.
    """
    names: set = set()

    def _from_block(ops):
        for op in ops:
            if isa(op, ccpp.SchemeOp):
                names.add(op.scheme_name.data)
            elif hasattr(op, "body"):
                _from_block(op.body.ops)

    for op in ccpp_mod.body.ops:
        if isa(op, ccpp.SuiteOp):
            _from_block(op.body.ops)
            if op.init_scheme is not None:
                names.add(op.init_scheme.data)
            if op.final_scheme is not None:
                names.add(op.final_scheme.data)
    return names


def iter_arg_tables(ccpp_mod, table_type=None, table_name_in=None):
    """Yield (table_prop_op, arg_table_op) pairs from ccpp_mod's own
    TablePropertiesOp -> ArgumentTableOp 2-level IR walk.

    table_type: an optional single TableTypeKind/raw-string value, or a
        collection of them -- a table_prop_op is yielded from only if its
        own table_type.data is (a member of) this.
    table_name_in: an optional collection of table names -- a table_prop_op
        is yielded from only if its own table_name.data is a member.

    Extracted after this exact
    2-level "isa(TablePropertiesOp) -> isa(ArgumentTableOp)" nesting was
    found reimplemented at ~10 sites across arg_ownership_pass.py,
    ccpp_cap.py, suite_kinds.py, and host_var_match_pass.py -- each site
    differs only in *which* table_type/table_name it filters for, never in
    the nesting/isa boilerplate itself. Deliberately stops one level short
    of ArgumentOp: every site's own per-arg filter (standard_name presence,
    entry-point-name suffix, intent, etc.) varies too much to fold into one
    shared iterator without hiding real differences between call sites --
    callers still walk `arg_table_op.body.ops` and filter ArgumentOps
    themselves.

    Not used for `ccpp_descriptors.py`'s own canonical descriptor-builder
    traversal (the thing every *other* pass's `meta_data` dict is built
    from in the first place) or `util/ir_utils.py`'s `build_host_var_index`
    (already its own small, established shared helper) -- both deliberately
    left alone.
    """
    if table_type is not None and not isinstance(table_type, (list, tuple, set, frozenset)):
        table_type = (table_type,)
    for table_prop_op in ccpp_mod.body.ops:
        if not isa(table_prop_op, ccpp.TablePropertiesOp):
            continue
        if table_type is not None and table_prop_op.table_type.data not in table_type:
            continue
        if table_name_in is not None and table_prop_op.table_name.data not in table_name_in:
            continue
        for arg_table_op in table_prop_op.body.ops:
            if not isa(arg_table_op, ccpp.ArgumentTableOp):
                continue
            yield table_prop_op, arg_table_op

# Known framework standard names promoted to a fixed cap-owned module-scope
# variable, rather than a freshly-allocated scratch var. Used directly by both
# ccpp_cap.py's _build_cap_var_map and classify_arg_ownership below -- a
# single definition, not two independently-maintained copies, so the two
# heuristics can't silently diverge on this list.
FRAMEWORK_STD_NAME_TO_CAP_VAR: dict = {
    "ccpp_constituents": "lc_constituent_array",
    "ccpp_constituent_tendencies": "lc_const_tend",
    "number_of_ccpp_constituents": "lc_all_constituents",
}

# The framework standard names above that denote the element count of their
# cap variable (size(lc_all_constituents)), not the variable itself. Every
# real .meta declaration of one is intent(in): a count is read, never
# written back, so it never needs to be an assignable lvalue.
FRAMEWORK_COUNT_STD_NAMES = frozenset({"number_of_ccpp_constituents"})


@dataclass(frozen=True)
class CapVarRef:
    """How a cap function refers to a cap-module variable: ``name`` itself;
    with ``instance``, the component of the multi-instance bundle
    (``lc_instances(instance)%name``); with ``count``, its element count
    (``size(...)``)."""

    name: str
    instance: "str | None" = None
    count: bool = False

    def expr_op(self, section_rank: int = 0):
        """The reference as an expression op; ``section_rank`` > 0 takes the
        whole-array section ``(:, ..., :)`` of that rank."""
        if self.instance is None:
            op = VarRefExprOp(self.name)
        else:
            op = MemberAccessExprOp(
                IndexExprOp(VarRefExprOp("lc_instances"), [VarRefExprOp(self.instance)]),
                self.name,
            )
        if section_rank:
            op = IndexExprOp(op, [SliceExprOp() for _ in range(section_rank)])
        if self.count:
            op = CallExprOp("size", [op], result_type=i32)
        return op

    def ref_op(self, result_type, section_rank: int = 0) -> CapVarRefOp:
        """A CapVarRefOp giving the reference an SSA value of ``result_type``."""
        if self.instance is None and not self.count and not section_rank:
            return CapVarRefOp(self.name, result_type)
        return CapVarRefOp(None, result_type, target_op=self.expr_op(section_rank))


def framework_cap_var_ref(std_name: str, instance: "str | None" = None) -> CapVarRef:
    """The CapVarRef for a FRAMEWORK_STD_NAME_TO_CAP_VAR standard name."""
    std_name = std_name.lower()
    return CapVarRef(
        FRAMEWORK_STD_NAME_TO_CAP_VAR[std_name], instance,
        count=std_name in FRAMEWORK_COUNT_STD_NAMES,
    )

_CCPP_CONSTITUENT_MOD = "ccpp_constituent_prop_mod"

_CONSTITUENT_DDT_NAME = "ccpp_constituent_properties_t"

# Longest Fortran name, less the "lc_" the host cap prefixes to a dynamic
# constituent array (lc_<name>).
_DYN_CONST_NAME_MAX = 63 - len("lc_")


def is_dynamic_constituent_arg(fn_arg, table_name: str) -> bool:
    """A register-phase allocatable ccpp_constituent_properties_t argument:
    the run-time (dynamic) constituents a scheme defines for the framework."""
    return (
        table_name.endswith("_register")
        and fn_arg.hasAttr("allocatable")
        and fn_arg.hasAttr("type")
        and fn_arg.getAttr("type").lower() == _CONSTITUENT_DDT_NAME
    )


def _std_derived_name(std_name: str) -> str:
    """A Fortran name for *std_name* that fits lc_<name>: the standard name
    itself, or a truncation plus a stable hash when it is too long."""
    if len(std_name) <= _DYN_CONST_NAME_MAX:
        return std_name
    import hashlib

    digest = hashlib.sha1(std_name.encode()).hexdigest()[:7]
    return f"{std_name[:_DYN_CONST_NAME_MAX - 8]}_{digest}"


def dynamic_constituent_names(meta_data) -> dict:
    """standard_name (lowercase) -> the name of each dynamic constituent
    array: its own `lc_<name>` cap variable, and the suite register
    subroutine's dummy argument. These are cap-owned (never host-matched),
    and their identity is the standard name: each scheme's local name is
    kept unless another dynamic array with a different standard name uses
    it too (suite_rrtmgp: cfc_constituent_stub, ozone_constituent_stub and
    initialize_constituents all call theirs `constituents`), in which case
    every such array takes a name derived from its standard name -- as
    capgen keeps them as distinct host-cap locals. One rule for the whole
    module, so constituent_cap and the suite caps agree."""
    found: dict = {}  # std -> local, first seen
    for _scheme, props in meta_data.items():
        if props.getAttr("type") != CCPPType.SCHEME:
            continue
        for table_name, arg_table in props.arg_tables.items():
            for fn_arg in arg_table.getFunctionArguments():
                if not is_dynamic_constituent_arg(fn_arg, table_name):
                    continue
                std = (
                    fn_arg.getAttr("standard_name").lower()
                    if fn_arg.hasAttr("standard_name") else fn_arg.name.lower()
                )
                found.setdefault(std, fn_arg.name)
    by_local: dict = {}
    for std, local in found.items():
        by_local.setdefault(local.lower(), set()).add(std)
    return {
        std: (local if len(by_local[local.lower()]) == 1 else _std_derived_name(std))
        for std, local in found.items()
    }

# Maps DDT type names to the Fortran module that defines them.
# Used by lifecycle_cap.py to emit USE stubs for DDT types found in allocations.
_CCPP_DDT_MODS: dict[str, str] = {
    "ccpp_constituent_properties_t": _CCPP_CONSTITUENT_MOD,
}

_DDT_PRIMITIVE_TYPES = frozenset({"real", "integer", "character", "logical", "complex"})


def _collect_ddt_use_stubs(arg_tables_iterable, ddt_source_module: dict, seen: "set | None" = None) -> list:
    """Return llvm.GlobalOp USE-association stubs for each DDT type referenced
    by args in the given arg tables.

    arg_tables_iterable yields CCPPArgumentTable objects already flattened to
    whatever scope the caller needs (every scheme across every suite, or just
    one suite's schemes). seen, if given, is mutated in place so a caller can
    dedupe across multiple calls; a fresh set is used per call otherwise,
    matching both existing call sites' behavior.

    Shared by ccpp_cap.py (`_generate_ccpp_cap_module`, scans all of
    `meta_data`) and suite_cap.py (`GenerateSuiteSubroutine._build_ddt_use_stubs`,
    scans one suite's `scheme_entries`) -- previously two independent, byte-
    identical implementations of this logic.
    """
    if seen is None:
        seen = set()
    stubs = []
    for arg_table in arg_tables_iterable:
        for arg in arg_table.getFunctionArguments():
            if not arg.hasAttr("type"):
                continue
            arg_type = arg.getAttr("type")
            if arg_type in _DDT_PRIMITIVE_TYPES or arg_type in seen:
                continue
            mod = ddt_source_module.get(arg_type)
            if mod is None:
                continue
            seen.add(arg_type)
            stub = llvm.GlobalOp(
                llvm.LLVMArrayType.from_size_and_type(0, i8),
                arg_type,
                "internal",
            )
            stub.attributes["module"] = StringAttr(mod)
            stubs.append(stub)
    return stubs


def _rank_of(mlir_type) -> int:
    """Return the rank (number of dimensions) of an xDSL type, 0 if it has no shape.

    Shared by ccpp_cap.py (`_build_cap_var_map`, computing a scratch var's
    allocation rank) and run_dispatch.py (`_build_run_dispatch_chain`,
    computing a cap-var array-section's colon count) -- previously two
    independent copies of the same `len(list(t.shape.data)) if hasattr(t,
    "shape") else 0` expression, used at two adjacent stages of the same
    cap-var pipeline (allocating the scratch var vs. referencing it at a
    call site).
    """
    return len(list(mlir_type.shape.data)) if hasattr(mlir_type, "shape") else 0


def _assert_call_arg_count_matches_signature(
    suite_callee: str, call_args: list, callee_input_names: list, callee_input_types: list
) -> None:
    """Raise ValueError if the generated call-arg count doesn't match the
    callee's declared input signature.

    Shared by lifecycle_cap.py and run_dispatch.py -- previously two
    independent copies of the same check-and-raise, with wording that had
    already started to diverge (run_dispatch.py's copy included a
    "Generated args:" debug line lifecycle_cap.py's didn't -- both now get
    it, since it's strictly more useful for debugging a mismatch and no test
    checks this exact string).
    """
    if len(call_args) != len(callee_input_types):
        raise ValueError(
            f"Signature mismatch for '{suite_callee}': "
            f"generated {len(call_args)} input arg(s) but callee expects "
            f"{len(callee_input_types)}.\n"
            f"  Callee inputs:   {callee_input_names}\n"
            f"  Generated args:  {[str(a) for a in call_args]}"
        )


def _iter_schemes(group):
    """Yield all XMLScheme leaves from a group, descending recursively into
    (possibly nested) XMLSubcycle nodes.

    Shared by ccpp_cap.py and suite_cap.py's getSchemeNames -- previously two
    independent copies of the same flattening logic. Nested subcycles are a
    real pattern -- see examples/var_compat/var_compatibility_suite.xml
    (ported from NCAR ccpp-framework's feature/capgen-v1), which nests three
    levels deep in one branch.

    suite_variable_model.py has a third, deliberately separate copy (duck-typed
    via "loop_count" in child.attributes rather than this isinstance check) --
    not unified here because that module's own docstring commits to zero
    xDSL/MLIR imports, and importing this function would pull in this module's
    xDSL-dependent imports transitively. See the comment at its call site.
    """
    for child in group:
        if isinstance(child, XMLSubcycle):
            yield from _iter_schemes(child)
        else:
            yield child


def _build_no_suite_matched_false_ops(errmsg_dest, trim_suite_name_res, errflg_dest) -> list:
    """Build the innermost false-branch ops for the "no suite matched" fallback.

    Sets errmsg to "No suite named <name> found" and errflg to 1. Shared by
    run_dispatch.py (two call sites: _build_run_chain_preamble and
    _generate_suite_name_list_fn) and lifecycle_cap.py (one call site) --
    previously three independent copies of the same error sequence, which is
    exactly the failure shape that let an earlier fix land on two
    copies and miss the third (a one-word text fix applied to run_dispatch.py's
    two copies, initially missing lifecycle_cap.py's).
    """
    write_err = WriteErrMsgOp(
        errmsg_dest, trim_suite_name_res, "No suite named ", " found"
    )
    one_err = arith.ConstantOp.from_int_and_width(1, 32)
    store_errflg_err = memref.StoreOp.get(one_err, errflg_dest, [])
    return [write_err, one_err, store_errflg_err, scf.YieldOp()]


def build_ncol_compute_ops(col_start_ref, col_end_ref, name_hint: str = "ncol") -> tuple:
    """Build ops computing ncol = col_end - col_start + 1 from two
    already-resolved scalar-integer memref/SSA values. Returns
    (ops, ncol_alloc) -- caller inserts ops and stores ncol_alloc (or its
    own `.memref` accessor, if that's what its own bookkeeping expects)
    wherever it needs the result.

    Shared by suite_cap.py's `_build_ncol_compute_ops` (keyed off its own
    `data_ops` dict) and run_dispatch.py's `_build_host_var_refs` (keyed off
    `ctx.block_arg_map`) -- previously two independent, op-for-op-identical
    copies of the same alloc/load/load/sub/const/add/store sequence (each
    module's own docstring/comment already pointed at the other as the
    source of the duplication). Deliberately takes plain SSA-value refs
    rather than a dict + key, since the two callers' lookup dicts are the
    one place they genuinely differ -- pushing that lookup to each caller
    avoids re-implementing it as a lambda inside this helper.
    """
    ncol_alloc = memref.AllocaOp.get(TypeConversions.getBaseType("integer"), shape=[])
    ncol_alloc.memref.name_hint = name_hint
    load_col_start = memref.LoadOp.get(col_start_ref, [])
    load_col_end = memref.LoadOp.get(col_end_ref, [])
    sub_op = arith.SubiOp(load_col_end, load_col_start)
    one_const = arith.ConstantOp.from_int_and_width(1, 32)
    add_op = arith.AddiOp(sub_op, one_const)
    store_ncol = memref.StoreOp.get(add_op, ncol_alloc, [])
    return (
        [ncol_alloc, load_col_start, load_col_end, sub_op, one_const, add_op, store_ncol],
        ncol_alloc,
    )


def resolve_dim_extents(
    dim_std_names: "list", non_host_std_to_canonical: dict,
) -> "list[tuple] | None":
    """Resolve a rank-N array's own per-dimension standard_names to the
    extents of an EXPLICIT-SHAPE dimension list in a BIND(C) dummy-argument
    declaration, each one a bind_c_extents entry (see bind_c_extents_attr):
    e.g. [("col_start", "col_end"), ("nz",)] -- col_end - col_start + 1 by
    nz -- for a (horizontal_dimension, vertical_layer_dimension) array.

    For each dimension, in order:
      1. A direct sibling lookup: non_host_std_to_canonical.get(std_name) --
         another scalar dummy argument already present in the SAME
         subroutine's own signature (e.g. a scheme's own "nz" arg, or a
         literal "ncol" arg that survived the col-chunking replacement
         untouched). Generalizes the dim-resolution logic
         run_dispatch.py's own _build_row_major_convert_ops already has
         for a different purpose (row-major transpose).
      2. ONLY if that fails AND this is one of the two horizontal
         standard names (CCPP_HORIZ_DIM_STD_NAME/CCPP_LOOP_EXTENT_STD_NAME):
         synthesize the extent col_end - col_start + 1 from col_start/col_end's
         own canonical sibling names -- the BIND(C) boundary's own loop-
         chunking convention never carries a bare "ncol" identifier once a
         scheme's ncol-replacement has fired, so this is the only way to
         express a chunk-sized horizontal extent at this layer.

    Deliberately tries the general lookup BEFORE the horizontal-specific
    synthesis (opposite order from _build_row_major_convert_ops's own,
    narrower-purpose copy): a scheme that still declares its own literal
    ncol-equivalent scalar (e.g. a --legacy-mode fixture) should use that
    directly rather than recomputing an equivalent but less direct
    expression -- matches the chost path's own ncol_var resolution, which
    never recomputes col_end - col_start + 1 at all.

    Deliberately does NOT fall back to a MODULE-type host variable's own
    bare name (Copilot PR #112 review): resolving a dimension that way
    doesn't guarantee that variable is actually visible in the generated
    cap module -- _build_per_suite_run_info only emits a `use ..., only:`
    stub for a host variable that is ITSELF a resolved callee argument;
    a variable appearing only inside another array's own dimensions
    metadata (never itself a callee arg) gets no such stub, so the
    resulting explicit-shape declaration would reference an unimported
    identifier and fail to compile under `implicit none`. Safer to leave
    this case unresolved (falls back to today's assumed-size (*)) than to
    silently emit an invalid declaration -- revisit only alongside a real
    plan for threading the needed USE stub through to this call site.

    Returns None if ANY one dimension is unresolvable -- callers should
    treat this as "fall back to assumed-size (*) for the whole array":
    Fortran's explicit-shape declarator has no partial form (every
    dimension must be given, or none).
    """
    extents: list = []
    for dim_sn in dim_std_names:
        sn_lower = dim_sn.strip().lower()
        canonical = non_host_std_to_canonical.get(sn_lower)
        if canonical:
            extents.append((canonical,))
            continue
        if sn_lower in (CCPP_HORIZ_DIM_STD_NAME, CCPP_LOOP_EXTENT_STD_NAME):
            col_begin = non_host_std_to_canonical.get(CCPP_LOOP_BEGIN_STD_NAME)
            col_end = non_host_std_to_canonical.get(CCPP_LOOP_END_STD_NAME)
            if col_begin and col_end:
                extents.append((col_begin, col_end))
                continue
        return None
    return extents


def bind_c_extents_attr(per_arg: list) -> builtin.ArrayAttr:
    """A BIND(C) routine's ``bind_c_extents`` attribute: for each dummy
    argument in order, its explicit-shape extents, or None to keep the
    printer's default declaration. Each extent is a tuple of identifiers:
    ``(n,)`` is n; ``(lo, hi)`` is hi - lo + 1; ``()`` is assumed size."""
    return builtin.ArrayAttr([
        builtin.ArrayAttr([
            builtin.ArrayAttr([StringAttr(n) for n in extent]) for extent in extents or ()
        ])
        for extents in per_arg
    ])


def constituents_obj_name(host: str) -> str:
    """The cap's ccpp_model_constituents_t module variable, named after the
    host as capgen names it (<host>_constituents_obj)."""
    return f"{host}_constituents_obj"


def derive_camel_case_name(suite_name: str) -> str:
    """Convert a snake_case suite name to CamelCase, stripping any '_suite'
    suffix.

    Extracted from ccpp_cap.py's own CCPPCAP._derive_camel_case_name (a
    pure string transform with no dependency on pass state) so a second
    caller -- ccpp_dsl.py's --list-outputs mode, which predicts a host
    cap's filename without running the full generation pipeline -- can
    reuse the identical logic instead of re-deriving its own copy, which
    would be exactly the kind of informal duplication this mode exists to
    eliminate.
    """
    name = suite_name
    if name.endswith("_suite"):
        name = name[:-6]
    return "".join(word.capitalize() for word in name.split("_"))


# Alternate short-form spellings accepted alongside each canonical lifecycle
# postfix, for schemes following the atmospheric_physics/kessler_update
# convention (e.g. cld_ice.meta's bare "cld_ice_final" table). Single
# definition shared by lifecycle_cap.py's dispatch-lookup and suite_cap.py's
# arg-table lookup, so the two can't silently diverge on which alias forms
# they accept.
LIFECYCLE_POSTFIX_ALIASES: dict[str, str] = {
    "_timestep_initialize": "_timestep_init",
    "_timestep_finalize": "_timestep_final",
    "_finalize": "_final",
}


# The literal infix this codebase's own generator used to insert between a
# suite's own name and its generated dispatch-function phase suffix -- e.g.
# it used to emit "kessler_suite_suite_register" for a suite named
# "kessler_suite". Real capgen-v1 never inserts this infix at all: it builds
# dispatch names as plain suite_name + phase, e.g. "kessler_suite_register"
# (confirmed against ccpp-framework-fresh/capgen/generator/suite_cap.py:
# 1284-1290). First centralized what were ~15-20
# independent, hand-maintained copies of this exact literal string (across
# suite_cap.py, ccpp_cap.py, gpu_data_pass.py, and gpu_ccpp_cap_pass.py) into
# this single constant with zero behavior change; then set
# it to "" here, the one place needed, to match real capgen-v1's convention
# exactly. Kept as a named constant rather than deleted outright: every call
# site below still reads cleanly as "suite_name + SUITE_FN_INFIX + phase",
# documenting exactly where capgen-v1's own convention plugs in even though
# the value itself is now empty.
SUITE_FN_INFIX = ""

# Generated suite-cap functions record their lifecycle phase in this
# attribute (set in suitecap/phase_functions.py), and the suite-cap module its
# suite's name in SUITE_CAP_ATTR, so later code finds them by role, not by
# name.
FN_PHASE_ATTR = "ccpp_phase"
SUITE_PHASES = ("suite_register", "suite_initialize", "suite_finalize")
GROUP_PHASES = ("group_init", "run", "timestep_init", "timestep_final", "group_final")
SUITE_CAP_ATTR = "ccpp_suite_cap"


def fn_phase(fn) -> "str | None":
    """The phase a generated suite-cap function was tagged with, or None."""
    attr = fn.attributes.get(FN_PHASE_ATTR)
    return attr.data if attr is not None else None


def suite_cap_suite_name(module_op) -> "str | None":
    """The suite a suite-cap ModuleOp was generated for, or None for any
    other module."""
    attr = module_op.attributes.get(SUITE_CAP_ATTR)
    return attr.data if attr is not None else None


# Other generated cap modules (the ccpp cap) have fixed API function names,
# e.g. ccpp_physics_run; these markers pick out the ones holding data regions.
_CAP_FN_MARKERS = ("_physics", "_timestep_init_", "_timestep_final_", "_init_", "_final_")


def is_gpu_call_bearing_fn(module_op, fn) -> bool:
    """True for a function worth walking for scheme calls or GPU data
    regions: a group-phase function of a suite cap, or a physics function of
    another generated cap module (the ccpp cap)."""
    if suite_cap_suite_name(module_op):
        return fn_phase(fn) in GROUP_PHASES
    name = module_op.sym_name.data if module_op.sym_name is not None else ""
    return name.endswith("_cap") and any(m in fn.sym_name.data for m in _CAP_FN_MARKERS)


def _resolve_lifecycle_table_name(scheme_name: str, meta_data, postfix: str) -> "str | None":
    """Return scheme_name's own arg-table name at lifecycle phase `postfix`
    (trying the canonical form, then LIFECYCLE_POSTFIX_ALIASES' short form),
    or None if scheme_name isn't in meta_data or declares neither.

    Single shared postfix-then-alias lookup for the several call sites that
    used to either hardcode a bare "_run" (never needing an alias, since
    "_run" has none) or build the table name directly without trying the
    alias form at all -- both wrong once a caller needs a postfix that DOES
    have a short-form alias (true once run_dispatch.py's own per-suite
    scheme-table scans and
    _get_suite_lifecycle_ret_info/_get_suite_leading_inout_ret_info below
    were parameterized by phase rather than hardcoded to "_run").
    suite_cap.py's own _build_arg_tables inlines the identical candidate-list
    idea for its own arg-table resolution; this is the same idea, shared,
    for run_dispatch.py's and cap_shared.py's own table-name-only lookups.
    """
    if scheme_name not in meta_data:
        return None
    candidates = [postfix]
    if postfix in LIFECYCLE_POSTFIX_ALIASES:
        candidates.append(LIFECYCLE_POSTFIX_ALIASES[postfix])
    for candidate in candidates:
        table_name = scheme_name + candidate
        if table_name in meta_data[scheme_name].arg_tables:
            return table_name
    return None

# Ordered (longest/most-specific first) so a longer suffix is never shadowed
# by a shorter one it contains as a trailing substring:
#   - '_timestep_finalize' before '_finalize' ('foo_timestep_finalize' ends
#     with both).
#   - '_timestep_init'/'_timestep_final' before '_init'/'_finalize'/'_final'
#     ('foo_timestep_init' ends with both '_timestep_init' and '_init';
#     'foo_timestep_final' ends with both '_timestep_final' and '_final').
# Canonical spellings ('_timestep_initialize'/'_timestep_finalize') come from
# ccpp_cap.py's lifecycle_specs; the short-form aliases ('_timestep_init'/
# '_timestep_final'/'_final') come from LIFECYCLE_POSTFIX_ALIASES above, for
# schemes following the atmospheric_physics/kessler_update convention.
_PHASE_SUFFIXES = (
    ("_timestep_initialize", "timestep_initial"),
    ("_timestep_finalize",   "timestep_final"),
    ("_timestep_init",       "timestep_initial"),
    ("_timestep_final",      "timestep_final"),
    ("_run",                 "run"),
    ("_init",                "initialize"),
    ("_finalize",            "finalize"),
    ("_final",               "finalize"),
    ("_register",            "register"),
)


def split_scheme_table_name(table_name: str) -> "tuple[str, str] | None":
    """Split a scheme argument-table name into (scheme_base_name, phase).

    e.g. 'kessler_update_timestep_final' -> ('kessler_update', 'timestep_final')
         'hello_scheme_run'              -> ('hello_scheme', 'run')

    phase is one of 'register'/'initialize'/'finalize'/'timestep_initial'/
    'run'/'timestep_final' -- the same six lifecycle phases ccpp_cap.py's
    lifecycle_specs generates a dispatcher for. Returns None if table_name
    doesn't end with any known lifecycle suffix.
    """
    for suffix, phase in _PHASE_SUFFIXES:
        if table_name.endswith(suffix):
            return table_name[: -len(suffix)], phase
    return None


# ── Scheme call-site discovery (scheme-io-capture, extracted from
# gpu_debug_print_pass.py 2026-10-17) ───────────────────────────────────────
#
# gpu_debug_print_pass.py originally kept all of this as local copies
# (deliberately not imported from here) specifically to avoid creating a
# hard dependency for what was "purely an optional debug aid". That
# reasoning no longer holds once a second real consumer exists
# (scheme_io_capture_pass.py, same call-site-discovery need) -- this file
# is already a neutral leaf module with no dependency on any
# cap-generation file (see the module docstring), so centralizing here
# doesn't introduce the coupling the original comment was guarding
# against. gpu_debug_print_pass.py now imports these instead of defining
# its own copies.



def _expr_text(value) -> "str | None":
    """Return the literal Fortran expression a value resolves to, or None
    if it can't be determined confidently -- callers must skip
    instrumenting anything this returns None for, since emitting a
    guessed/synthetic name as literal source text would produce an
    undefined-identifier compile error, not a diagnostic.

    Handles the specific shapes callers actually encounter:
    - HostVarRefOp results (gpu_ccpp_cap_pass.py's whole-suite hoisting and
      suite_cap.py's SuiteOwned residency injection both construct
      references this way -- the real name lives in the defining op's own
      var_name property, not on the SSA value's name_hint, which
      HostVarRefOp's constructor never sets). A DDT member's text is its
      identity key (host_ref_key), with index_expr subscripting the
      instance for multi-instance host arrays.
    - Plain block arguments (dummy args of the enclosing FuncOp), which do
      carry a real name_hint (same convention gpu_data_pass.py's
      arg_by_name already relies on).
    - arith.ConstantOp results (a literal bound like the "1" in "1:nz"),
      rendered as the literal integer text.
    - RankReducingSliceOp results (a slice, e.g. "exner(col_start:col_end,
      1:nz)"), rendered recursively from its own source/dim_pattern/
      range_lowers/range_uppers/scalar_indices.
    """
    owner = value.owner
    if isa(owner, HostVarRefOp):
        index_expr = owner.attributes.get("index_expr")
        base_name = (
            f"{owner.var_name.data}({index_expr.data})"
            if index_expr is not None
            else owner.var_name.data
        )
        return host_ref_key(base_name, member_ref_of(owner))
    if isa(owner, arith.ConstantOp):
        return str(owner.value.value.data)
    if isa(owner, RankReducingSliceOp):
        source_text = _expr_text(owner.source)
        if source_text is None:
            return None
        subscripts = _rank_reducing_slice_subscripts(owner, _expr_text)
        if subscripts is None:
            return None
        return f"{source_text}({', '.join(subscripts)})"
    return value_name(value)


def has_definite_name(value) -> bool:
    """Whether a value is a definite reference the printers can spell: what
    _expr_text renders, plus a CapVarRefOp -- a cap-module variable, or an
    expression on names and literals such as the size() extent suite_owned
    gives a suite-owned array section whose extent no scheme argument
    carries (capture-size-bounds). Decided from the ops; no text is built."""
    owner = value.owner
    if isa(owner, CapVarRefOp):
        return owner.var_name is not None or _is_definite_expr(owner.target.block.first_op)
    if isa(owner, RankReducingSliceOp):
        return has_definite_name(owner.source) and all(
            has_definite_name(bound)
            for bound in (
                list(owner.range_lowers) + list(owner.range_uppers)
                + list(owner.scalar_indices)
            )
        )
    return _expr_text(value) is not None


def _is_definite_expr(op) -> bool:
    """A CapVarRefOp target built only from variable references, integer
    literals and keyword-free calls on those."""
    if isa(op, VarRefExprOp) or isa(op, arith.ConstantOp):
        return True
    if isa(op, CallExprOp) and not op.kwargs:
        return all(_is_definite_expr(region.block.first_op) for region in op.args)
    return False


def value_name(value) -> "str | None":
    """The Fortran name of an SSA value: for a function's block argument,
    the dummy-argument name its function records (SUITE_ARG_NAME in
    arg_attrs); for an allocatable local, the name recorded on its alloca
    (mark_allocatable_local) -- the name hint can differ, since xDSL drops
    a trailing "_<digits>" from it -- else its name hint."""
    if isa(value.owner, memref.AllocaOp):
        name = local_name(value.owner)
        if name is not None:
            return name
    if isinstance(value, BlockArgument):
        fn_op = value.block.parent_op()
        if isa(fn_op, func.FuncOp) and fn_op.arg_attrs is not None:
            attrs = fn_op.arg_attrs.data[value.index].data
            if SUITE_ARG_NAME in attrs:
                return attrs[SUITE_ARG_NAME].data
    return value.name_hint


def _rank_reducing_slice_subscripts(owner, render) -> "list[str] | None":
    """Scan owner.dim_pattern left-to-right, consuming range pairs and
    scalar indices (mirroring print_ftn.py's own CCPPRankReducingSliceOp
    scan exactly) to build one subscript string per dimension, rendering
    each bound/index via render (an _expr_text-shaped callback). Returns
    None if any bound/index can't be rendered.
    """
    r_lowers = list(owner.range_lowers)
    r_uppers = list(owner.range_uppers)
    scalars = list(owner.scalar_indices)
    r_idx = s_idx = 0
    subscripts = []
    for ch in owner.dim_pattern.data:
        if ch == "R":
            lower_text = render(r_lowers[r_idx])
            upper_text = render(r_uppers[r_idx])
            if lower_text is None or upper_text is None:
                return None
            subscripts.append(f"{lower_text}:{upper_text}")
            r_idx += 1
        else:  # 'S'
            scalar_text = render(scalars[s_idx])
            if scalar_text is None:
                return None
            subscripts.append(scalar_text)
            s_idx += 1
    return subscripts


def _array_rank(ref) -> int:
    return len(ref.type.shape.data)


def _find_call_in_if(if_op):
    """Return the scheme call inside an error-guarded scf.IfOp, or None --
    mirrors gpu_data_pass.py's own _find_call_in_if exactly (that file
    keeps its own copy; it's a cap-generation file, not a leaf module, so
    importing it from here would create the cycle this file exists to
    avoid)."""
    if not if_op.true_region.blocks:
        return None
    for op in if_op.true_region.blocks[0].ops:
        if isa(op, func.CallOp) or isa(op, KeywordCallOp):
            return op
    return None


def _call_args(call_op):
    if isa(call_op, KeywordCallOp):
        return list(call_op.args)
    return list(call_op.arguments)


def _callee_name(call_op) -> str:
    if isa(call_op, KeywordCallOp):
        return call_op.callee.data
    return call_op.callee.root_reference.data


def _call_param_names(call_op, scheme_name, table_name, meta_data) -> "list[str] | None":
    """Return this call's own parameter names, one per operand in
    _call_args' order, or None if they can't be determined.

    KeywordCallOp already stores them (operand_names, positionally paired
    with .args). A plain func.CallOp has no such record, so fall back to
    the callee's own .meta table order -- valid only because Fortran
    positional call arguments must match the callee's declared parameter
    order exactly.
    """
    if isa(call_op, KeywordCallOp):
        return [n.data for n in call_op.operand_names]
    if scheme_name not in meta_data or table_name not in meta_data[scheme_name].arg_tables:
        return None
    return [
        arg.name
        for arg in meta_data[scheme_name].arg_tables[table_name].getFunctionArguments()
    ]


def _device_arg_names(scheme_name, table_name, meta_data) -> set:
    """Return the set of this scheme's own parameter names (as declared in
    its own .meta table) that are memory_space=device. Critical for
    correctness, not just precision: instrumenting an array-section
    argument regardless of whether it was ever supposed to be
    device-resident -- including genuinely host-only/HostMatched variables
    whose real residency is scoped to GPUCcppCapPass's own
    narrower-scoped structured `!$acc data` region elsewhere -- produces
    guaranteed false-positive crashes, confirmed the hard way against a
    real CAM-SIMA build (gpu_debug_print_pass.py's original motivating
    case).
    """
    if scheme_name not in meta_data or table_name not in meta_data[scheme_name].arg_tables:
        return set()
    return {
        arg.name
        for arg in meta_data[scheme_name].arg_tables[table_name].getFunctionArguments()
        if arg.hasAttr("memory_space") and arg.getAttr("memory_space") == "device"
    }


def iter_gpu_call_bearing_functions(op):
    """Yield (module_op, fn, block) for every function with a body that
    is_gpu_call_bearing_fn selects."""
    for module_op in op.body.block.ops:
        if not (
            isa(module_op, builtin.ModuleOp)
            and module_op.sym_name is not None
            and module_op.sym_name.data.endswith("_cap")
        ):
            continue
        for fn in module_op.body.block.ops:
            if not (isa(fn, func.FuncOp) and not fn.is_declaration):
                continue
            if not fn.body.blocks:
                continue
            if not is_gpu_call_bearing_fn(module_op, fn):
                continue
            yield module_op, fn, fn.body.blocks[0]


def iter_scheme_call_sites(op):
    """Yield (if_op, call_op, scheme_name, phase, table_name) for every
    scheme call site found across every GPU-call-bearing function in `op`.

    Every scheme call is wrapped in its own error-guarding scf.IfOp
    (suite_cap.py convention) -- block.walk() finds them regardless of
    nesting. `phase` is one of split_scheme_table_name's own canonical
    lifecycle phase names ('register'/'initialize'/'run'/
    'timestep_initial'/'timestep_final'/'finalize'); a call whose callee
    name doesn't end in a known lifecycle suffix is skipped (table_name
    split failed), not yielded with a guessed phase.
    """
    for _module_op, _fn, block in iter_gpu_call_bearing_functions(op):
        for if_op in list(block.walk()):
            if not isa(if_op, scf.IfOp):
                continue
            call_op = _find_call_in_if(if_op)
            if call_op is None:
                continue
            table_name = _callee_name(call_op)
            split = split_scheme_table_name(table_name)
            if split is None:
                continue
            scheme_name, phase = split
            yield if_op, call_op, scheme_name, phase, table_name


def find_diverged_suite_vars(scheme_names, meta_data) -> frozenset:
    """Return the set of host-var names (model_var_name values) for which
    different schemes in `scheme_names` genuinely disagree about GPU
    residency treatment -- one wants `present` (scheme declares
    memory_space=device for its own occurrence), another wants `update`
    (scheme leaves memory_space unset for its own occurrence of that same
    host var).

    Deliberately does NOT gate on the host's own static
    model_var_memory_space declaration first (unlike this function's
    earlier version): whether two schemes disagree is a fact about their
    own declarations, independent of what the host separately says. This
    matters for the exact real-world bug that motivated the change: one
    scheme in a suite can correctly declare memory_space=device for a host
    var (e.g. kessler_update, for air_temperature) while a sibling scheme
    in the *same* suite writes the same var as plain host Fortran with no
    memory_space of its own (e.g. potential_temp_to_temp) -- a genuine
    disagreement -- even though the host's own registry declaration never
    marks that var device-resident at all (a separate, easy-to-forget file
    nothing connects to either scheme's own annotation). Gating on the
    host's static declaration first made that disagreement invisible,
    silently dropping the host-only scheme's write from residency tracking
    entirely.

    `present`/`update` are still mutually exclusive with the copy-family
    (`copyin`/`copy`/`copyout`, handled by _analyze_one_suite elsewhere):
    a var only ever lands here if *some* scheme's own occurrence declares
    device (giving at least one "present"-category touch) -- a var no
    scheme ever declares device for never enters `by_host_var` at all, so
    it can never spuriously "diverge" into this set.

    Shared by GPUCcppCapPass (which excludes diverged vars from its
    whole-suite, cross-phase hoisting entirely -- see
    gpu_ccpp_cap_pass.py's _analyze_one_suite -- and separately establishes
    their entry/exit residency in _analyze_one_suite_residency, since
    exclusion from copy-family would otherwise leave them with no
    entry/exit anchoring at all) and GPUDataPass (which routes their
    per-call present/update clauses instead -- see gpu_data_pass.py), so
    the two passes can never disagree about which vars are diverged.
    """
    by_host_var: dict = {}  # host_var -> category ("present" | "update") -> set[scheme_name]

    for scheme_name in scheme_names:
        props = meta_data.get(scheme_name)
        if props is None:
            continue
        for table_name, table in props.arg_tables.items():
            if split_scheme_table_name(table_name) is None:
                continue
            for arg in table.getFunctionArguments():
                if not arg.hasAttr("model_var_name"):
                    continue
                host_var = arg.getAttr("model_var_name")
                scheme_space = (
                    arg.getAttr("memory_space") if arg.hasAttr("memory_space") else "host"
                )
                category = "present" if scheme_space == "device" else "update"
                by_host_var.setdefault(host_var, {}).setdefault(category, set()).add(scheme_name)
                # The host's own memory_space = device declaration is a device
                # use too (resident-physics-state): such a variable is present
                # for the whole run, so a scheme using it on the host disagrees
                # with the host even when no scheme uses it on the device. Its
                # host touches are then synced per call inside the suite, where
                # the device copy is kept current at every host call
                # (host-scheme-present-coherence) -- a host scheme may hand it
                # to a routine that reads the device copy when present
                # (CAM-SIMA's history_out_field). One sync pair around the
                # whole suite part left it stale between host schemes
                # (xdsl139gpu: uw_vdiff UW_tpert/UW_qpert/UW_tke).
                if arg.hasAttr("model_var_memory_space") and \
                        arg.getAttr("model_var_memory_space") == "device":
                    by_host_var[host_var].setdefault("present", set()).add("<host>")

    return frozenset(
        host_var for host_var, categories in by_host_var.items() if len(categories) > 1
    )


def find_device_readonly_host_vars(scheme_names, meta_data) -> frozenset:
    """Return the host-var names (model_var_name values) that schemes in
    `scheme_names` use on the device (memory_space=device) but never write
    there: every device occurrence, in every phase, has intent in.

    The device copy of such a variable is never newer than the host copy:
    it changes only when the cap pushes the host's values (update device
    after a CPU writer, entry copyin). So a CPU reader needs no update self
    pull, in any phase (emit_coalesced_updates' host_current_at_entry);
    without this the cap pulls once per cap function, e.g. cam4's latitude
    before each CPU scheme that reads it, and the state inputs (pmid, pdel,
    pint, ...) before the CPU diagnostics schemes.

    `scheme_names` must cover every scheme that could run on the device
    (gpu_data_pass passes every scheme with metadata): a device writer
    anywhere makes the device copy newer. A scheme arg with no declared
    intent counts as a writer (arg_writes).

    Also a variable the host declares device (model_var_memory_space) that
    no scheme writes on the device, even when no scheme uses it there at all
    (resident-physics-state): it is resident for the whole run, only host
    code and CPU schemes change it, and each of those pushes its changes, so
    the device copy is never newer than the host copy."""
    device_vars: set = set()
    written: set = set()
    for scheme_name in scheme_names:
        props = meta_data.get(scheme_name)
        if props is None:
            continue
        for table_name, table in props.arg_tables.items():
            if split_scheme_table_name(table_name) is None:
                continue
            for arg in table.getFunctionArguments():
                if not arg.hasAttr("model_var_name"):
                    continue
                host_var = arg.getAttr("model_var_name")
                if arg.hasAttr("model_var_memory_space") and \
                        arg.getAttr("model_var_memory_space") == "device":
                    device_vars.add(host_var)
                if not (arg.hasAttr("memory_space") and arg.getAttr("memory_space") == "device"):
                    continue
                device_vars.add(host_var)
                if arg_writes(arg):
                    written.add(host_var)
    return frozenset(device_vars - written)


def resolve_capscratch_cap_var_name(
    std_name: str, is_constituent: bool, is_advected: bool = False,
) -> "str | None":
    """Resolve a CapScratch-classified arg's standard_name to the shared
    cap-module-scope array it's backed by, or None if it isn't backed by one
    of the two known shared constituent arrays.

    Three cases: a direct match to FRAMEWORK_STD_NAME_TO_CAP_VAR (const/
    const_tend's own standard names, ccpp_constituents/
    ccpp_constituent_tendencies, mapping directly to
    lc_constituent_array/lc_const_tend); a host-bound advected arg (CapScratch
    only when classify_arg_ownership found it a registered constituent, e.g.
    cld_liq_array) -- a pointer slice into lc_constituent_array; or a
    constituent-tendency scratch var (constituent=True, standard_name
    starting with tendency_of_, e.g. cld_liq_tend) -- a pointer slice into
    lc_const_tend. The slices are not separately allocated, but are backed
    by the shared array for residency purposes.

    Single source of truth for this resolution, shared by ccpp_cap.py's
    _build_cap_var_map (building the array/allocate mechanics) and this
    module's find_diverged_capscratch_vars (detecting per-scheme residency
    disagreement for the same shared array) -- so the two can never
    disagree about which cap var a given arg resolves to.
    """
    std_name = std_name.lower()
    if std_name in FRAMEWORK_COUNT_STD_NAMES:
        return None   # a count, not backed by the array it counts
    if std_name in FRAMEWORK_STD_NAME_TO_CAP_VAR:
        return FRAMEWORK_STD_NAME_TO_CAP_VAR[std_name]
    if is_advected:
        return "lc_constituent_array"
    if is_constituent and std_name.startswith("tendency_of_"):
        return "lc_const_tend"
    return None




def block_args_by_std(fn_op) -> dict:
    """{standard name: block argument} for a suite subroutine (or package
    segment), from the standard names the suite cap records on it
    (suite_arg_attrs). Arguments are identified by standard name; local
    names are not unique across schemes."""
    if fn_op.arg_attrs is None or not fn_op.body.blocks:
        return {}
    out = {}
    for arg, attrs in zip(fn_op.body.blocks[0].args, fn_op.arg_attrs.data):
        std = attrs.data.get(SUITE_ARG_STD_NAME)
        if std is not None:
            out[std.data] = arg
    return out


class SchemeArgsByStd:
    """What the scheme args of one phase say about each standard name.
    Host matching is per standard name, so every scheme arg with a given
    standard name carries the same host match and layout.

    host:    std -> (model_var_name, model_module_name, is_ddt)
    layout:  std -> (dim_names, intent) for rank>=2 row_major host arrays
    names:   the standard names the phase's scheme args declare
    """

    def __init__(self, scheme_names, meta_data, postfix):
        self.host: dict = {}
        self.layout: dict = {}
        self.names: set = set()
        if postfix is None:
            return
        for scheme_name in scheme_names:
            table_name = _resolve_lifecycle_table_name(scheme_name, meta_data, postfix)
            if table_name is None:
                continue
            for fn_arg in meta_data[scheme_name].getArgTable(table_name).getFunctionArguments():
                if not fn_arg.hasAttr("standard_name"):
                    continue
                std = fn_arg.getAttr("standard_name").lower()
                self.names.add(std)
                if fn_arg.hasAttr("model_var_name"):
                    self.host.setdefault(std, (
                        fn_arg.getAttr("model_var_name"),
                        fn_arg.getAttr("model_module_name"),
                        fn_arg.hasAttr("model_var_is_ddt"),
                    ))
                if (
                    fn_arg.hasAttr("model_var_array_layout")
                    and fn_arg.getAttr("model_var_array_layout") == "row_major"
                    and fn_arg.hasAttr("dim_names")
                    and fn_arg.hasAttr("dimensions")
                    and fn_arg.getAttr("dimensions") >= 2
                ):
                    self.layout.setdefault(std, (
                        fn_arg.getAttr("dim_names"),
                        fn_arg.getAttr("intent") if fn_arg.hasAttr("intent") else "in",
                    ))


def is_constituent_view_arg(arg) -> bool:
    """True for a host-bound advected arg: a CapScratch pointer view into
    lc_constituent_array (see classify_arg_ownership).

    A view never makes lc_constituent_array resident by itself, and
    gpu_data_pass wraps each device scheme call that takes a view in its
    own copy() region (_emit_constituent_view_copies). When the whole array
    is resident (a device user of it, resolve-constituent-residency), those
    regions find the view present, and the divergence machinery counts the
    view as lc_constituent_array (find_diverged_capscratch_vars), so CPU
    users of a view are synced through the whole array. The residency and
    debug-sync machinery otherwise skips views.
    """
    return (
        arg.hasAttr("advected")
        and arg.hasAttr("ownership_kind")
        and arg.getAttr("ownership_kind") == ArgOwnershipKind.CapScratch
    )


def constituent_array_resident(scheme_names, meta_data) -> bool:
    """True when lc_constituent_array is device-resident: some scheme in
    scheme_names declares memory_space = device on a whole-array argument
    (not a view) resolving to it -- the same condition under which
    ccpp_cap.py's framework_var_residency enters it
    (constituent-device-residency)."""
    for scheme_name in scheme_names:
        props = meta_data.get(scheme_name)
        if props is None:
            continue
        for table_name, table in props.arg_tables.items():
            if split_scheme_table_name(table_name) is None:
                continue
            for arg in table.getFunctionArguments():
                if (
                    arg.hasAttr("ownership_kind")
                    and arg.getAttr("ownership_kind") == ArgOwnershipKind.CapScratch
                    and arg.hasAttr("standard_name")
                    and not is_constituent_view_arg(arg)
                    and arg.hasAttr("memory_space")
                    and arg.getAttr("memory_space") == "device"
                    and resolve_capscratch_cap_var_name(
                        arg.getAttr("standard_name"), arg.hasAttr("constituent"),
                        arg.hasAttr("advected"),
                    ) == "lc_constituent_array"
                ):
                    return True
    return False


def constituent_array_entered_per_group(scheme_names, meta_data) -> bool:
    """True when the ccpp cap enters lc_constituent_array around every
    suite-group call that passes it or one of its views
    (ccpp_cap._inject_constituent_step_syncs): some scheme in scheme_names
    -- every suite's schemes, since the decision is the cap's, not a
    suite's -- takes the whole array (not a view) with memory_space =
    device in its _run table. The same condition as ccpp_cap's
    _build_cap_var_map setting framework_var_residency, which looks at the
    whole array only in the _run phase. Then a device scheme's constituent
    views are always present (gpu_data_pass._emit_constituent_view_copies)."""
    for scheme_name in scheme_names:
        table_name = _resolve_lifecycle_table_name(scheme_name, meta_data, "_run")
        if table_name is None:
            continue
        for arg in meta_data[scheme_name].getArgTable(table_name).getFunctionArguments():
            if (
                arg.hasAttr("ownership_kind")
                and arg.getAttr("ownership_kind") == ArgOwnershipKind.CapScratch
                and arg.hasAttr("standard_name")
                and not arg.hasAttr("advected")
                and arg.hasAttr("memory_space")
                and arg.getAttr("memory_space") == "device"
                and resolve_capscratch_cap_var_name(
                    arg.getAttr("standard_name"), arg.hasAttr("constituent"),
                ) == "lc_constituent_array"
            ):
                return True
    return False


def find_diverged_capscratch_vars(scheme_names, meta_data) -> frozenset:
    """Return the set of cap var names (e.g. lc_const_tend,
    lc_constituent_array) for which different schemes in scheme_names
    genuinely disagree about GPU residency treatment -- one scheme declares
    memory_space=device on its own CapScratch-classified occurrence
    (wants present), another does not (wants update), for an arg resolving
    to the same shared cap var via resolve_capscratch_cap_var_name.

    Mirrors find_diverged_suite_vars exactly, substituting the CapScratch
    cap-var identity in place of a host-matched model_var_name/
    model_var_memory_space pair: since CapScratch args have no host match at
    all, there's no host-declared "model_var_memory_space" to consult --
    whether the shared array is device-resident at all is instead the OR
    across every contributing scheme's own memory_space declaration (the
    same computation ccpp_cap.py's _build_cap_var_map already performs for
    residency establishment). A cap var only shows up here when that OR is
    true (at least one scheme wants device) AND at least one other
    contributing scheme does not -- a genuine disagreement, not just "no
    one asked for residency".

    Consumed by gpu_data_pass.py, which routes these to per-scheme-call
    update self/update device handling instead of the blanket
    enter-once/exit-once whole-suite residency treatment every occurrence
    would otherwise get lumped into.

    Constituent views (lc_qv, ...) count as occurrences of
    lc_constituent_array only while that array is device-resident
    (constituent_array_resident): a CPU scheme reading a view then needs an
    update self after a device write, like a CPU reader of the whole array.
    Otherwise each device call copies its own views (generate-gpu-data) and
    the host copy is always current.
    """
    by_cap_var: dict = {}  # cap_var_name -> category ("present" | "update") -> set[scheme_name]
    views_count = constituent_array_resident(scheme_names, meta_data)

    for scheme_name in scheme_names:
        props = meta_data.get(scheme_name)
        if props is None:
            continue
        for table_name, table in props.arg_tables.items():
            if split_scheme_table_name(table_name) is None:
                continue
            for arg in table.getFunctionArguments():
                if (
                    not arg.hasAttr("ownership_kind")
                    or arg.getAttr("ownership_kind") != ArgOwnershipKind.CapScratch
                ):
                    continue
                if not arg.hasAttr("standard_name"):
                    continue
                if is_constituent_view_arg(arg) and not views_count:
                    continue
                cap_var = resolve_capscratch_cap_var_name(
                    arg.getAttr("standard_name"), arg.hasAttr("constituent"),
                    arg.hasAttr("advected"),
                )
                if cap_var is None:
                    continue
                scheme_space = (
                    arg.getAttr("memory_space") if arg.hasAttr("memory_space") else "host"
                )
                category = "present" if scheme_space == "device" else "update"
                by_cap_var.setdefault(cap_var, {}).setdefault(category, set()).add(scheme_name)

    return frozenset(
        cap_var for cap_var, categories in by_cap_var.items() if len(categories) > 1
    )


def find_diverged_suite_owned_vars(suite_model) -> frozenset:
    """Return the set of SuiteOwned standard_names for which different
    occurrences (across the suite's own call sequence) genuinely disagree
    about GPU residency treatment -- one occurrence's own scheme declares
    memory_space=device (wants present -- data already resident), another
    leaves it unset (wants update -- a plain host read/write), for the same
    suite-owned variable.

    Mirrors find_diverged_suite_vars/find_diverged_capscratch_vars, but
    takes the already-built SuiteVariableModel and reads its per-entry
    `occurrences` list (see suite_variable_model.py's SuiteVarOccurrence)
    instead of re-scanning raw scheme metadata directly -- unlike the other
    two ownership kinds, "is this std_name suite-owned at all" is a property
    of the whole suite's four-case classification (SuiteVariableModel's own
    job), not something visible from a single scheme's arg table in
    isolation, so re-scanning meta_data here would just reimplement that
    classification a second time.

    Only entries with needs_device_residency=True are even considered (an
    always-host var needs no GPU treatment at all), and among those, only
    ones whose occurrences actually mix "host" and "device" categories --
    an always-device var is already fully covered by the existing one-time
    `!$acc enter data create(...)` (see LazyAllocOp/print_ftn.py): every
    occurrence assumes the data is already on the device, so there's never
    a host-side write to sync from.
    """
    diverged = set()
    for entry in suite_model.suite_owned_vars():
        if not entry.needs_device_residency:
            continue
        categories = {occ.memory_space for occ in entry.occurrences}
        if len(categories) > 1:
            diverged.add(entry.standard_name)
    return frozenset(diverged)


def _build_host_var_map(meta_data, include_host: bool = True) -> dict:
    """Build a standard_name → (var_name, table_name) map from host metadata.

    Args:
        meta_data:    descriptor dict from BuildMetaDataDescriptions.
        include_host: when True (default) includes MODULE, HOST, and
                      CONTROL type tables.  When False, only MODULE type
                      tables are scanned. HOST/CONTROL-type variables are
                      ephemeral values passed directly by the host caller;
                      MODULE-type variables are accessible via USE
                      statements.

    Returns:
        dict mapping lowercase standard_name → (local_var_name, table_name).
    """
    table_types = (
        (CCPPType.MODULE, CCPPType.HOST, CCPPType.CONTROL) if include_host
        else (CCPPType.MODULE,)
    )
    result: dict = {}
    for tbl_name, props in meta_data.items():
        if props.getAttr("type") not in table_types:
            continue
        if tbl_name not in props.arg_tables:
            continue
        for var in props.getArgTable(tbl_name).getFunctionArguments():
            if var.hasAttr("standard_name"):
                result[var.getAttr("standard_name").lower()] = (var.name, tbl_name)
    return result


@dataclass(frozen=True)
class InstancePair:
    """A multi-instance host's two local names: the instance number and the
    number of instances, which sizes the cap's lc_instances bundle."""

    instance: str
    count: str


def host_instance_pair(meta_data) -> "InstancePair | None":
    """The host's (instance_number, number_of_instances) pair, or None.

    Real capgen-v1's multi-instance model needs both: the instance indexes
    lc_instances and the count allocates it. A host declaring only one of
    the two (nothing stops a .meta file from doing it) stays single-instance
    rather than emitting allocate(lc_instances(None)) -- caught by Copilot
    review on PR #77. Every cap that handles instances takes this one value,
    so the both-or-neither rule is checked here only.
    """
    host_vars = _build_host_var_map(meta_data, include_host=True)
    instance = host_vars.get(CCPP_INSTANCE_NUMBER_STD_NAME)
    count = host_vars.get(CCPP_NUMBER_OF_INSTANCES_STD_NAME)
    if instance is None or count is None:
        return None
    return InstancePair(instance[0], count[0])


def classify_host_table_vars(meta_data) -> dict:
    """Return std_name.lower() -> 'state'|'dispatch_scalar' for every
    variable declared in a HOST-type table in meta_data.

    'dispatch_scalar' means
    the standard_name is
    one of the fixed CCPP-protocol dispatch parameters
    (is_dispatch_scalar_std_name -- loop bounds, error handling) that both
    this codebase and real capgen-v1 legitimately thread as a plain
    argument; every other HOST-type var is 'state' -- real host-owned data
    that real capgen-v1 resolves via use-association (like this codebase's
    own MODULE-type vars already are).

    Originally a method on suite_cap.py's GenerateSuiteSubroutine;
    promoted to a free function here so run_dispatch.py's own write-back
    resolution can reuse the same classification (see that module's own
    host_var_map/state_host_var_map split) rather than duplicating it.
    """
    result: dict = {}
    for tbl_name, props in meta_data.items():
        if props.getAttr("type") != CCPPType.HOST:
            continue
        if tbl_name not in props.arg_tables:
            continue
        for var in props.getArgTable(tbl_name).getFunctionArguments():
            if not var.hasAttr("standard_name"):
                continue
            std_name = var.getAttr("standard_name").lower()
            result[std_name] = (
                "dispatch_scalar" if is_dispatch_scalar_std_name(std_name)
                else "state"
            )
    return result


def _build_ddt_resolution_maps(meta_data) -> "tuple[dict, dict]":
    """Build (ddt_instance_map, ddt_parent_map) from host/module/DDT metadata.

    ddt_instance_map: DDT type/table name -> (instance_var_name, table_name,
        instance_array_dim_std_name) for the module-level variable of that
        DDT type (e.g. "physics_state" -> ("phys_state", "physics_module",
        None)). instance_array_dim_std_name is the variable's own first
        dimension standard name (e.g. "number_of_instances") when it's
        array-dimensioned (real capgen-v1's multi-instance model: a
        HOST-owned array of DDT, one entry per model instance), or None for
        the ordinary scalar-instance case every ported example uses today.
        Only the top-level instance var's own array-ness is tracked here --
        a DDT member that is itself an array of a nested DDT type (as
        opposed to the module/host-level instance itself) is not covered;
        no real capgen-v1 example needs that shape.
    ddt_parent_map: DDT type/table name -> [(member_var_name, parent_ddt_type), ...]
        for nested DDTs (a DDT type that is itself a member of another DDT).

    Pure read of meta_data -- no IR ops created, no side effects. Shared by
    run_dispatch.py (resolving a DDT member's actual Fortran instance
    variable when building its HostVarRefOp) and gpu_ccpp_cap_pass.py
    (resolving the same instance variable so its lifetime-tracking dicts key
    on the same identity a HostVarRefOp actually carries -- see
    _resolve_host_var_key below).
    """
    ddt_type_names = {
        tbl_name
        for tbl_name, props in meta_data.items()
        if props.getAttr("type") == CCPPType.DDT
    }
    ddt_instance_map: dict = {}
    for tbl_name, props in meta_data.items():
        # CONTROL included: a CONTROL-type table can hold the bundling
        # instance variable of a DDT like ccpp_info_t (see ddthost/capgen's
        # host_standard_ccpp_type pattern) -- without this, DDT-chain
        # resolution for its members silently breaks the moment its
        # containing table migrates from HOST to CONTROL.
        if props.getAttr("type") not in (CCPPType.MODULE, CCPPType.HOST, CCPPType.CONTROL):
            continue
        if tbl_name not in props.arg_tables:
            continue
        for var in props.getArgTable(tbl_name).getFunctionArguments():
            if var.hasAttr("type"):
                var_type = var.getAttr("type")
                if var_type in ddt_type_names:
                    instance_array_dim = None
                    if (
                        var.hasAttr("dimensions")
                        and var.getAttr("dimensions") > 0
                        and var.hasAttr("dim_names")
                    ):
                        instance_array_dim = var.getAttr("dim_names")[0].strip()
                    ddt_instance_map[var_type] = (var.name, tbl_name, instance_array_dim)

    ddt_parent_map: dict = {}
    for tbl_name, props in meta_data.items():
        if props.getAttr("type") != CCPPType.DDT:
            continue
        if tbl_name not in props.arg_tables:
            continue
        for var in props.getArgTable(tbl_name).getFunctionArguments():
            if var.hasAttr("type"):
                child_type = var.getAttr("type")
                if child_type in ddt_type_names:
                    ddt_parent_map.setdefault(child_type, []).append(
                        (var.name, tbl_name)
                    )

    return ddt_instance_map, ddt_parent_map


def _host_table_names(meta_data) -> set:
    """Return the set of table names whose type is CCPPType.HOST or CONTROL.

    Used alongside _build_ddt_resolution_maps's own ddt_instance_map: that
    map deliberately includes DDT instances declared in either MODULE or
    HOST tables (a DDT instance can genuinely live in either), but a HOST-
    type table's contents are caller-provided block arguments, not `use`-
    associable -- run_dispatch.py's own real cap generation checks this
    same distinction after resolving a DDT chain (see its own
    "instance_module in meta_data and meta_data[instance_module].getAttr(
    'type') == CCPPType.HOST" check) before deciding whether to emit a
    DdtMember (use-associated) or Block (caller-provided) arg. Callers that
    resolve a DDT chain via ddt_instance_map/ddt_parent_map (e.g.
    suite_cap.py's own --emit-resolved-vars introspection path) need the
    same check to avoid claiming a HOST-table instance is `use`-associable.
    """
    return {
        tbl_name
        for tbl_name, props in meta_data.items()
        if props.getAttr("type") in (CCPPType.HOST, CCPPType.CONTROL)
    }


def _resolve_ddt_access_path(
    ddt_type_name: str,
    ddt_instance_map: dict,
    ddt_parent_map: dict,
    _depth: int = 0,
) -> "tuple[str, str, tuple[str, ...], str | None] | None":
    """Resolve a DDT type name to (instance_var, instance_module, path,
    instance_array_dim_std_name).

    For a type that has a direct module-level instance, path is (). For a
    nested DDT — e.g. type B is a member of type A, and A has a
    module-level instance — path is ("b_member",): the member names from
    the instance down to the type, so a leaf member of B is reached as
    instance_var, then each name in path, then the leaf
    (e.g. phys_state, rad, temperature).

    instance_array_dim_std_name is ddt_instance_map's own per-instance value
    (see _build_ddt_resolution_maps) propagated through unchanged at any
    recursion depth: it describes whether the base instance_var itself is an
    array (real capgen-v1's multi-instance model), which is independent of
    how many nested-member "%"s get prepended to reach a particular leaf.

    Returns None when no reachable module-level instance exists.
    The depth limit guards against circular DDT type definitions.
    """
    if _depth > 8:
        return None
    if ddt_type_name in ddt_instance_map:
        instance_var, instance_module, instance_array_dim = ddt_instance_map[ddt_type_name]
        return instance_var, instance_module, (), instance_array_dim
    for member_var_name, parent_ddt_type in ddt_parent_map.get(ddt_type_name, []):
        result = _resolve_ddt_access_path(
            parent_ddt_type, ddt_instance_map, ddt_parent_map, _depth + 1
        )
        if result is not None:
            instance_var, instance_module, parent_path, instance_array_dim = result
            return (
                instance_var, instance_module,
                (*parent_path, member_var_name),
                instance_array_dim,
            )
    return None


@dataclass(frozen=True)
class MemberRef:
    """A DDT member below an instance variable: the member names from the
    instance down to the leaf, and the leaf's subscripts -- each FullSlice,
    IntLiteral or the local name (str) of an index variable."""

    path: tuple
    subscripts: tuple = ()


def resolve_member(path: tuple, local_name: str, host_var_map: dict) -> tuple:
    """The MemberRef for a DDT member whose .meta local name is
    <local_name> (e.g. "q(:,:,index_of_water_vapor_specific_humidity)"),
    reached through the parent members <path>; and the (local_name,
    module_name) of each index variable its subscripts use.

    Each standard name in a subscript resolves through <host_var_map>
    (standard_name -> (local_name, module_name)); one it lacks stays as
    written.
    """
    parsed = parse_local_name(local_name)
    subscripts = []
    use_vars = []
    for sub in parsed.subscripts:
        if isinstance(sub, Name):
            entry = host_var_map.get(sub.std_name)
            if entry is None:
                subscripts.append(sub.std_name)
            else:
                subscripts.append(entry[0])
                use_vars.append(entry)
        else:
            subscripts.append(sub)
    return MemberRef((*path, parsed.name), tuple(subscripts)), use_vars


def member_subscript_ops(member: MemberRef) -> list:
    """Fresh expression ops for <member>'s subscripts (HostVarRefOp's
    subscript_ops)."""
    ops = []
    for sub in member.subscripts:
        if isinstance(sub, FullSlice):
            ops.append(SliceExprOp())
        elif isinstance(sub, IntLiteral):
            ops.append(arith.ConstantOp(IntegerAttr.from_int_and_width(sub.value, 32)))
        else:
            ops.append(VarRefExprOp(sub, result_type=i32))
    return ops


def member_ref_of(op) -> "MemberRef | None":
    """The MemberRef a HostVarRefOp carries, or None for a plain host
    variable."""
    if op.member_path is None:
        return None
    subscripts = []
    for region in op.member_subscripts:
        sub = region.block.last_op
        if isa(sub, SliceExprOp):
            subscripts.append(FullSlice())
        elif isa(sub, arith.ConstantOp):
            subscripts.append(IntLiteral(sub.value.value.data))
        else:
            subscripts.append(sub.var_name.data)
    return MemberRef(tuple(a.data for a in op.member_path.data), tuple(subscripts))


def host_ref_key(var_name: str, member: "MemberRef | None") -> str:
    """Identity key for a host variable or a DDT member of one, the same
    whether built from metadata (_resolve_host_var_key) or from a
    HostVarRefOp (host_var_ref_key): e.g. "phys_state%q(:, :, index_qv)".
    A key, not Fortran: nothing prints it into a cap."""
    if member is None:
        return var_name
    key = "%".join((var_name, *member.path))
    if member.subscripts:
        key += "(" + ", ".join(_subscript_key(s) for s in member.subscripts) + ")"
    return key


def _subscript_key(sub) -> str:
    if isinstance(sub, FullSlice):
        return ":"
    if isinstance(sub, IntLiteral):
        return str(sub.value)
    return sub


def host_var_ref_key(op) -> str:
    """host_ref_key for a HostVarRefOp."""
    return host_ref_key(op.var_name.data, member_ref_of(op))


def _resolve_host_var_key(arg, ddt_instance_map: dict, ddt_parent_map: dict, host_var_map: dict) -> str:
    """Identity key for a host-matched ArgumentOp, matching exactly what the
    real HostVarRefOp built for the same host var carries (host_ref_key).

    For a plain host var, this is just its bare model_var_name, unchanged.
    For a DDT member (model_var_is_ddt set), model_module_name is the DDT
    TYPE table's name, not the actual Fortran instance variable -- this
    resolves that type name to its module-level instance (following nested
    DDTs via _resolve_ddt_access_path) and the member's subscripts (via
    resolve_member), as run_dispatch.py does when it builds the
    HostVarRefOp. Any code that needs to recognize "is this HostVarRefOp
    the same host var as this metadata arg" must compare against this key,
    not the bare model_var_name -- see gpu_ccpp_cap_pass.py's _ref_key, its
    IR-side counterpart.

    Falls back to the bare model_var_name if no module-level instance is
    reachable (matches run_dispatch.py's own soft-fail behavior for this
    case -- should not happen for an arg host_var_match_pass already
    accepted as DDT-matched).
    """
    host_var = arg.getAttr("model_var_name")
    if not arg.hasAttr("model_var_is_ddt"):
        return host_var
    ddt_type_name = arg.getAttr("model_module_name")
    result = _resolve_ddt_access_path(ddt_type_name, ddt_instance_map, ddt_parent_map)
    if result is None:
        return host_var
    instance_var, _instance_module, path, _instance_array_dim = result
    member, _use_vars = resolve_member(path, host_var, host_var_map)
    return host_ref_key(instance_var, member)


def _merged_phase_intents(scheme_names, meta_data, table_postfix) -> dict:
    """standard_name (or local name) -> the suite-level intent of each
    argument of one phase: the suite cap (suitecap/phase_functions.py)
    combines the intents the phase's schemes declare, and any two different
    ones become "inout". A variable one init scheme writes (out) and a later
    one reads (in) -- cam4's one_mom_clouds, prognostic_cloud_water_init then
    cloud_water_paths_diagnostics_init -- is an inout of the suite
    subroutine, returned in its leading inout section, not a trailing out."""
    merged: dict = {}
    for scheme_name in scheme_names:
        table_name = _resolve_lifecycle_table_name(scheme_name, meta_data, table_postfix)
        if table_name is None:
            continue
        for fn_arg in meta_data[scheme_name].getArgTable(table_name).getFunctionArguments():
            key = (
                fn_arg.getAttr("standard_name").lower()
                if fn_arg.hasAttr("standard_name") else fn_arg.name
            )
            intent = _scheme_intent(fn_arg)
            if key not in merged:
                merged[key] = intent
            elif merged[key] != intent:
                merged[key] = "inout"
    return merged


def _get_suite_lifecycle_ret_info(scheme_names, meta_data, table_postfix):
    """Return [(mlir_type, arg_name, standard_name)] for intent=out scalar args.

    Applies the same filters as suite_cap.py's ``output_arg_list`` so the
    returned types match the actual FuncOp return signature generated by the
    suite cap:
    - suite-level intent=out only (_merged_phase_intents: a variable the
      phase also reads is inout there)
    - Scalar (dimensions = 0 or absent) — array outs are block args, not returns
    - Not allocatable — those become allocatable block args
    - Not interstitial — framework-managed vars are not suite cap outputs
    """
    all_out_args = {}
    merged = _merged_phase_intents(scheme_names, meta_data, table_postfix)
    for scheme_name in scheme_names:
        table_name = _resolve_lifecycle_table_name(scheme_name, meta_data, table_postfix)
        if table_name is None:
            continue
        arg_table = meta_data[scheme_name].getArgTable(table_name)
        for fn_arg in arg_table.getFunctionArguments():
            has_dims = fn_arg.hasAttr("dimensions") and fn_arg.getAttr("dimensions") > 0
            # Reads the durable ownership classification (generate-arg-
            # ownership) rather than re-deriving SuiteOwned-ness here.
            # Missing ownership_kind means the pipeline forgot
            # generate-arg-ownership -- raise rather than silently treating
            # the arg as not-framework-managed, which would let it leak into
            # the lifecycle return signature instead of failing obviously.
            if not fn_arg.hasAttr("ownership_kind"):
                raise ValueError(
                    f"Arg '{fn_arg.name}' in scheme '{scheme_name}' has no "
                    f"ownership_kind set. generate-arg-ownership "
                    f"(ArgOwnershipPass) must run before generate-suite-cap "
                    f"-- check the pass pipeline."
                )
            is_framework_managed = (
                fn_arg.getAttr("ownership_kind") == ArgOwnershipKind.SuiteOwned
            )
            # Deduplicate by standard_name so different local names for the
            # same logical arg (e.g. errflg vs errcode for ccpp_error_code)
            # don't produce duplicate return types.
            _dedup_key = (
                fn_arg.getAttr("standard_name").lower()
                if fn_arg.hasAttr("standard_name")
                else fn_arg.name
            )
            if (
                merged[_dedup_key] == "out"
                and _dedup_key not in all_out_args
                and not has_dims
                and not fn_arg.hasAttr("allocatable")
                and not is_framework_managed
            ):
                all_out_args[_dedup_key] = fn_arg

    result = []
    for arg in all_out_args.values():
        mlir_type = TypeConversions.convert(
            arg.getAttr("type"),
            arg.getAttr("kind") if arg.hasAttr("kind") else None,
            0,
        )
        raw = arg.getAttr("standard_name") if arg.hasAttr("standard_name") else None
        std_name = raw.lower() if raw else None
        result.append((mlir_type, arg.name, std_name))
    return result


def _get_suite_leading_inout_ret_info(scheme_names, meta_data, table_postfix):
    """Return [(arg_name, standard_name)] for ordinary intent=inout scalar args.

    These occupy the LEADING section of the suite cap's own return list (see
    suite_cap.py's ``_assemble_func``: ``inout_return_vals`` is built from
    ``input_arg_list`` filtered to intent=inout, no dims, before any trailing
    intent=out allocs) -- in the callee's own declared dummy-argument order,
    matching this function's own filters:
    - suite-level intent=inout only (_merged_phase_intents)
    - Scalar (dimensions = 0 or absent) -- arrays are always intent(inout)
      regardless of return-list membership, so they need no echo here
    - Not framework-managed (SuiteOwned args never become dummy args at all)

    Used by run_dispatch.py's leading-region copy-back loop to name-resolve
    callee_output_types positions that its errmsg/errflg/ccpp_t special cases
    don't already claim -- e.g. a scheme-declared inout scalar with no
    dedicated framework meaning at all (examples/var_compat's scalar_var/
    tke_inout/tke2_inout). Before this, such a position had no copy-back at
    all, and the wrapper had no way to learn the value needed echoing back,
    so it always declared the argument intent(in) even though the suite
    callee it calls declares it intent(inout) -- invalid Fortran.
    """
    all_inout_args = {}
    merged = _merged_phase_intents(scheme_names, meta_data, table_postfix)
    for scheme_name in scheme_names:
        table_name = _resolve_lifecycle_table_name(scheme_name, meta_data, table_postfix)
        if table_name is None:
            continue
        arg_table = meta_data[scheme_name].getArgTable(table_name)
        for fn_arg in arg_table.getFunctionArguments():
            has_dims = fn_arg.hasAttr("dimensions") and fn_arg.getAttr("dimensions") > 0
            if not fn_arg.hasAttr("ownership_kind"):
                raise ValueError(
                    f"Arg '{fn_arg.name}' in scheme '{scheme_name}' has no "
                    f"ownership_kind set. generate-arg-ownership "
                    f"(ArgOwnershipPass) must run before generate-suite-cap "
                    f"-- check the pass pipeline."
                )
            is_framework_managed = (
                fn_arg.getAttr("ownership_kind") == ArgOwnershipKind.SuiteOwned
            )
            _dedup_key = (
                fn_arg.getAttr("standard_name").lower()
                if fn_arg.hasAttr("standard_name")
                else fn_arg.name
            )
            if (
                merged[_dedup_key] == "inout"
                and _dedup_key not in all_inout_args
                and not has_dims
                and not is_framework_managed
            ):
                all_inout_args[_dedup_key] = fn_arg

    result = []
    for arg in all_inout_args.values():
        raw = arg.getAttr("standard_name") if arg.hasAttr("standard_name") else None
        std_name = raw.lower() if raw else None
        result.append((arg.name, std_name))
    return result


def _collect_host_block_std_names(meta_data) -> set:
    """Standard names declared in HOST/CONTROL-type (not MODULE-type)
    metadata tables -- caller-provided-each-call values with no persisted
    host module storage, so they stay a genuine passthrough block argument
    rather than being promoted to a cap-owned module variable.

    Shared by ccpp_cap.py's _build_cap_var_map and classify_arg_ownership
    below -- previously computed inline only inside _build_cap_var_map; full
    IR unification needs the
    identical set independently, at the same early point ownership
    classification runs, before any suite's subroutine signature exists.

    Includes CONTROL as well as HOST: today this function doesn't
    distinguish genuine host state from framework-injected dispatch
    scalars within a HOST-type table (both get identical Block treatment),
    so adding CONTROL is a pure extension matching that existing behavior,
    not a new redesign.
    """
    host_block_std: set = set()
    for tbl_name, props in meta_data.items():
        if props.getAttr("type") not in (CCPPType.HOST, CCPPType.CONTROL):
            continue
        if tbl_name not in props.arg_tables:
            continue
        for var in props.getArgTable(tbl_name).getFunctionArguments():
            if var.hasAttr("standard_name"):
                host_block_std.add(var.getAttr("standard_name").lower())
    return host_block_std


def classify_arg_ownership(
    arg_op, host_var_map_lc, host_block_std_names,
    host_bound_constituents: frozenset = frozenset(),
) -> ArgOwnershipOp:
    """Classify one ccpp.ArgumentOp into its ownership bucket (see
    ArgOwnershipKind in ccpp.py) -- does the cap own this arg, or does its
    data come from outside?

    The single source of truth for this ownership question -- suite_cap.py's
    SuiteOwned gate and ccpp_cap.py's HostMatched/CapScratch/Block split
    (previously independently (re-)computed heuristics) both
    now read the result of this classification instead. Computed purely from
    this arg's own properties plus module-wide, meta_data-only lookups
    (host_var_map_lc, host_block_std_names, FRAMEWORK_STD_NAME_TO_CAP_VAR,
    and the static CCPP_FRAMEWORK_STD_NAMES/CCPP_ERROR_STD_NAMES sets) -- no
    dependency on any suite's already-built subroutine signature.

    Operates on the real ccpp.ArgumentOp (typed property access: is_interstitial,
    arg_type, dimensions, advected, allocatable, model_var_name, standard_name),
    not the CCPPArgument descriptor's generic hasAttr/getAttr interface --
    the two representations expose the same underlying data differently.

    host_bound_constituents -- std names of the advected args the host cap
    passes as views of its constituent array
    (constituent_cap.host_bound_constituent_std_names). Those are
    CapScratch, like the constituent tendencies; any other advected array
    stays SuiteOwned.

    Returns a constructed, verified (verify() is called before returning)
    ArgOwnershipOp -- not inserted into the module. Callers
    (generate-arg-ownership) copy .ownership_kind onto the real
    ArgumentOp's own `ownership_kind` property, reusing the arg's existing
    `standard_name` rather than storing std_name a second time.
    """
    arg_name = arg_op.arg_name.data

    def _make(kind, std_name=None):
        ownership = ArgOwnershipOp(arg_name, kind, std_name=std_name)
        ownership.verify()
        return ownership

    std_name = arg_op.standard_name.data.lower() if arg_op.standard_name is not None else None

    if arg_op.advected is not None and std_name in host_bound_constituents:
        return _make(ArgOwnershipKind.CapScratch, std_name=std_name)

    is_suite_owned = arg_op.is_interstitial is not None or (
        arg_op.arg_type.data == "real"
        and arg_op.dimensions is not None
        and arg_op.dimensions.data > 0
        and (arg_op.advected is not None or arg_op.allocatable is not None)
    )
    if is_suite_owned:
        return _make(ArgOwnershipKind.SuiteOwned)

    if arg_op.model_var_name is not None:
        # HostVariableMatchPass only ever sets model_var_name when
        # standard_name is present (host_var_match_pass.py's match loop skips
        # any arg with no standard_name before it ever sets model_var_name),
        # so std_name is expected non-None here. Passed through as-is rather
        # than substituted -- if that invariant is ever broken elsewhere,
        # verify() should raise, not be silently masked by a wrong fallback.
        return _make(ArgOwnershipKind.HostMatched, std_name=std_name)

    if std_name is not None and std_name in FRAMEWORK_STD_NAME_TO_CAP_VAR:
        return _make(ArgOwnershipKind.CapScratch, std_name=std_name)

    if std_name is None or (
        std_name in CCPP_FRAMEWORK_STD_NAMES
        or std_name in CCPP_ERROR_STD_NAMES
        or std_name in host_block_std_names
        or std_name in host_var_map_lc
    ):
        return _make(ArgOwnershipKind.Block)

    return _make(ArgOwnershipKind.CapScratch, std_name=std_name)


def _scheme_intent(arg) -> "str | None":
    """The intent the scheme declares for this metadata argument. The suite
    cap merges intents across schemes into the first scheme's argument
    ("in" + "out" -> "inout", suitecap/phase_functions.py) and keeps the
    declared one as declared_intent."""
    for name in ("declared_intent", "intent"):
        if arg.hasAttr(name):
            return arg.getAttr(name)
    return None


def arg_writes(arg) -> bool:
    """Whether a scheme call may write this metadata argument: intent out or
    inout, or no intent declared (assume it does)."""
    return _scheme_intent(arg) != "in"


def arg_overwrites(arg) -> bool:
    """Whether a scheme call writes all of this metadata argument before
    reading it: intent out (the dummy is undefined on entry)."""
    return _scheme_intent(arg) == "out"


def iter_call_guards(block):
    """The error-guarded scheme calls (scf.IfOp) of a suite-cap function
    body *block*, in program order, including those inside subcycle loops
    (SubcycleLoopOp bodies, nested to any depth). GPU sync placement must
    see every call: a sync for a call inside a loop goes inside the loop,
    so it runs on every iteration."""
    for op in block.ops:
        if isa(op, SubcycleLoopOp):
            yield from iter_call_guards(op.body.block)
        elif isa(op, scf.IfOp):
            yield op


def top_level_ancestor(op, block):
    """The op in *block* that is *op* or contains it (e.g. the subcycle
    loop around a call inside it), for directives that must sit in *block*
    itself: a data region spanning calls inside and outside a loop, or a
    reference that must dominate them all."""
    while op is not None and op.parent_block() is not block:
        op = op.parent_op()
    return op


class Touch(NamedTuple):
    """One scheme call's use of a variable that needs GPU synchronization
    (see emit_coalesced_updates).

    category: "present" (the call uses the device copy), "update" (it uses
    the host copy) or "produced" (debug sync after a device write).
    writes: the call may write the variable (arg_writes).
    overwrites: the call writes all it is passed before reading it
    (arg_overwrites).
    section: the value the call is passed for the variable -- the variable
    itself or a section of it, e.g. exner(col_start:col_end, 1:nz) -- when
    it is valid before the call (call_section), else None.
    """

    call_op: object
    category: str
    writes: bool = True
    overwrites: bool = False
    section: object = None


def call_section(if_op, arg_name: str, ref):
    """The value the scheme call guarded by *if_op* passes as *arg_name*,
    when an update before or after *if_op* can use it: *ref* itself, or a
    RankReducingSliceOp defined earlier in *if_op*'s block. None otherwise
    (positional calls, values defined inside the guard, other aliases)."""
    if not isa(if_op, scf.IfOp) or not if_op.true_region.blocks:
        return None
    call_op = next(
        (op for op in if_op.true_region.blocks[0].ops if isa(op, KeywordCallOp)), None
    )
    if call_op is None:
        return None
    names = [name.data for name in call_op.operand_names.data]
    if arg_name not in names:
        return None
    value = call_op.args[names.index(arg_name)]
    if ref is not None and value is ref:
        return value
    owner = value.owner
    block = if_op.parent_block()
    if (
        isa(owner, RankReducingSliceOp)
        and owner.parent_block() is block
        and block.get_operation_index(owner) < block.get_operation_index(if_op)
    ):
        return value
    return None


def _overwritten_section(update_run: list):
    """The section a run of host calls ([Touch, ...]) overwrites before
    reading, or None when the run needs the device copy pulled first.

    The first call must overwrite (intent out) what it is passed, and every
    call in the run must be passed the same section, so that the push after
    the run covers exactly what the host holds new values for: the host copy
    outside that section is stale, and pushing it would clobber the device's.
    """
    first = update_run[0]
    if not first.overwrites or first.section is None:
        return None
    key = _expr_text(first.section)
    for touch in update_run[1:]:
        if touch.section is None:
            return None
        if touch.section is not first.section and (
            key is None or _expr_text(touch.section) != key
        ):
            return None
    return first.section


def emit_coalesced_updates(
    directive: str, resolved_touches: dict, emit_present,
    host_current_at_entry: frozenset = frozenset(),
) -> None:
    """Shared run-coalescing + cross-variable grouping core for
    `update self`/`update device` synchronization, used consistently by
    every GPU-residency ownership kind (HostMatched, CapScratch, and
    SuiteOwned -- see gpu_data_pass.py and suite_cap.py's own callers).

    resolved_touches: {identity: (ref, ordered [Touch, ...])}; a plain
    (call_op, category[, writes, overwrites, section]) tuple is accepted too.
    `ref` must already be an SSA value valid at every point between the
    first and last op in touch_list -- a resolved block arg for
    HostMatched/CapScratch, or (for SuiteOwned, which has no block arg at
    all) a HostVarRefOp the caller has already inserted early enough in
    the function to dominate every touch. A None ref skips that identity
    entirely (mirrors the previous per-caller "if ref is None: continue").

    For each identity, splits its own touches into maximal runs of
    consecutive equal classification -- an interleaved present-classified
    touch genuinely needs the device copy synced before it executes, so it
    breaks an update run rather than being absorbed into it (unchanged
    from the prior _emit_diverged_touches/_inject_suite_owned_gpu_update
    logic). "present" touches are handed to `emit_present(ref, call_op)`
    one at a time; the caller decides how to emit them (gpu_data_pass.py
    collects them and wraps each call in one present region over all its
    variables, never across calls, which could criss-cross -- see its
    _emit_present_regions).

    "update" touches accumulate into a run needing an `update self(...)`
    before the run (pull the latest device value in, since a stretch of
    host-only code is about to read/write it) and, if any call in the run
    writes the variable, an `update device(...)` after it (push the host's
    changes back out; a run that only reads leaves the device copy current).
    A run that starts by overwriting the section it is passed needs no pull;
    its push then covers only that section (_overwritten_section).

    Inside a run, a call that follows a call which may write the variable
    gets that push before it as well (host-scheme-present-coherence): a
    present device copy must be current whenever a host scheme runs,
    because a host scheme may hand the variable to a routine that uses the
    device copy when one is present (CAM-SIMA's history_out_field). Without
    it, uw_vdiff on the GPU wrote stale UW_kvh/UW_kvm/UW_pblh/UW_ustar: the
    diagnostics scheme ran between the host scheme that computed them and
    the run's single push. The extra pushes cost transfers only in runs
    where a host call writes and a later host call in the same run touches
    the variable. Runs are collected across ALL
    identities first, then grouped by the exact (id(first_op), id(last_op))
    boundary they share, so several variables' runs sharing a boundary
    fold into one shared call instead of one each.

    Touches may sit inside subcycle loops (iter_call_guards); a run never
    spans a loop boundary, so its syncs run once per iteration of the loop
    its calls are in.

    A run whose host copy is already current needs no pull: after a run
    that pulled (or found the host current) and pushed its writes, host and
    device agree, and a device call that only reads the variable (writes
    false: intent in) keeps it that way, so the next run skips the pull
    (cam4: a diagnostics scheme reading T on the device no longer forces
    the next CPU scheme to pull T again). A device call that may write, a
    run that pushed only an overwritten section, and any change of block
    between touches (entering or leaving a subcycle loop: writes later in a
    loop body reach the next iteration) make the host copy stale again.

    host_current_at_entry: identities whose device copy is never newer than
    the host copy (no device call writes them; find_device_readonly_host_vars).
    Their host copy counts as current when the function starts and across
    subcycle-loop boundaries, so their runs never pull.

    "device" touches are "present" touches without the emitted assertion:
    the caller already wraps that call in its own data region (a
    constituent view's copy region, gpu_data_pass.py), so the touch only
    ends a host run.
    "produced" touches are a third, distinct kind (debug-sync only -- see
    gpu_data_pass.py's/suite_cap.py's own debug_sync support): a single
    call just *wrote* a device-resident value and nothing needs pushed
    back, so only an `update self(...)` immediately AFTER that one call is
    wanted -- never a `before` sync (there is nothing to pull in before
    the device has computed anything) and never an `update device(...)`
    afterward (there is no host-side modification to push out; doing so
    would just push the same, just-pulled value back, wasted motion at
    best). This is NOT the same shape as an "update" run of length one --
    that would still emit both directions -- so "produced" touches are
    collected and grouped completely separately, keyed by the call alone
    (there is no "before"/"after" pair, just one point), and only ever
    emit `update self(...)`. Multiple different variables produced by the
    exact same call still merge into one shared call, the same free
    cross-variable grouping "update" runs get.
    """
    pulls: list = []  # (ref, first_op, last_op), across every identity
    pushes: list = []  # (ref or section, first_op, last_op), across every identity
    inner_pushes: list = []  # (ref or section, call_op): pushes before a call inside a run
    produced_syncs: list = []  # (ref, call_op), across every identity

    def _close_run(ref, update_run, host_current):
        """Record a finished run of host calls ([Touch, ...]); *host_current*:
        the host copy was current when the run began. Returns whether it
        is current (equal to the device copy) after the run."""
        if not update_run:
            return host_current
        first_op, last_op = update_run[0].call_op, update_run[-1].call_op
        section = _overwritten_section(update_run)
        if section is None and not host_current:
            pulls.append((ref, first_op, last_op))
        target = ref if section is None else section
        if any(touch.writes for touch in update_run):
            pushes.append((target, first_op, last_op))
        # Keep the device copy current at every host call of the run: push
        # before each call that follows a call which may have written it.
        written = False
        for touch in update_run:
            if written:
                inner_pushes.append((target, touch.call_op))
            written = written or touch.writes
        update_run.clear()
        return host_current or section is None

    for identity, (ref, touch_list) in resolved_touches.items():
        if ref is None:
            continue

        never_stale = identity in host_current_at_entry
        update_run: list = []  # [Touch, ...]
        host_current = never_stale  # host copy equals the device copy
        run_host_current = never_stale  # ... when update_run began
        last_block = None
        for touch in (Touch(*t) for t in touch_list):
            block = touch.call_op.parent_block()
            if last_block is not None and block is not last_block:
                # Entering or leaving a subcycle loop body ends a run: a
                # run's pull and push must sit in one block (one
                # iteration). The device copy is current at every run
                # boundary, so values carried from one iteration to the
                # next need nothing more; the host copy is not trusted
                # across the boundary.
                _close_run(ref, update_run, run_host_current)
                host_current = never_stale
            last_block = block
            if touch.category in ("present", "device"):
                if touch.category == "present":
                    emit_present(ref, touch.call_op)
                # "device": a device use whose data region the caller
                # already emits (a constituent view's per-call copy
                # region); it ends a host run like "present", without its
                # own assertion.
                if update_run:
                    host_current = _close_run(ref, update_run, run_host_current)
                if touch.writes:
                    host_current = False
            elif touch.category == "produced":
                _close_run(ref, update_run, run_host_current)
                host_current = False
                produced_syncs.append((ref, touch.call_op))
            else:  # "update"
                if not update_run:
                    run_host_current = host_current
                update_run.append(touch)
        _close_run(ref, update_run, run_host_current)

    def _grouped(entries, key_fn):
        """Group (ref, ...) entries by key_fn's own return, deduping refs
        by identity within each group (see the docstring above for why a
        dup can genuinely occur), preserving first-seen group order."""
        groups: dict = {}
        order: list = []
        for entry in entries:
            ref = entry[0]
            key = key_fn(entry)
            if key not in groups:
                groups[key] = (entry[1:], [], set())
                order.append(key)
            _, refs, seen_ids = groups[key]
            if id(ref) not in seen_ids:
                seen_ids.add(id(ref))
                refs.append(ref)
        return [(groups[key][0], groups[key][1]) for key in order]

    for (first_op, last_op), refs in _grouped(pulls, lambda e: (id(e[1]), id(e[2]))):
        Rewriter.insert_op(
            directive_op(
                directive, AccUpdateSelfOp, {"array_refs": refs},
                OmpTargetUpdateFromOp, {"array_refs": refs},
            ),
            InsertPoint.before(first_op),
        )
    # Push back only what the run wrote.
    for (first_op, last_op), refs in _grouped(pushes, lambda e: (id(e[1]), id(e[2]))):
        Rewriter.insert_op(
            directive_op(
                directive, AccUpdateDeviceOp, {"array_refs": refs},
                OmpTargetUpdateToOp, {"array_refs": refs},
            ),
            InsertPoint.after(last_op),
        )
    for (call_op,), refs in _grouped(inner_pushes, lambda e: id(e[1])):
        Rewriter.insert_op(
            directive_op(
                directive, AccUpdateDeviceOp, {"array_refs": refs},
                OmpTargetUpdateToOp, {"array_refs": refs},
            ),
            InsertPoint.before(call_op),
        )

    for (call_op,), refs in _grouped(produced_syncs, lambda e: id(e[1])):
        Rewriter.insert_op(
            directive_op(
                directive, AccUpdateSelfOp, {"array_refs": refs},
                OmpTargetUpdateFromOp, {"array_refs": refs},
            ),
            InsertPoint.after(call_op),
        )


_UPDATE_OP_TYPES = (AccUpdateSelfOp, AccUpdateDeviceOp, OmpTargetUpdateFromOp, OmpTargetUpdateToOp)


def merge_adjacent_updates(root) -> None:
    """Merge each sequence of adjacent update directives of the same kind
    (``update self``, ``update device`` or their OpenMP forms) under *root*
    into one, so ``update self(a)`` followed by ``update self(b)`` becomes
    ``update self(a, b)``. Run after all syncs are emitted: they come from
    several places (emit_coalesced_updates groups only runs with the same
    first and last call, and the suite-owned and host-variable syncs are
    emitted separately). Adjacent updates of one kind move different data at
    the same point, so merging them changes nothing but the directive count.
    A variable is listed once (by its Fortran text: a section and its whole
    array stay distinct)."""
    blocks = [block for op in root.walk() for region in op.regions for block in region.blocks]
    for block in blocks:
        ops = list(block.ops)
        i = 0
        while i < len(ops):
            kind = type(ops[i])
            if kind not in _UPDATE_OP_TYPES:
                i += 1
                continue
            j = i + 1
            while j < len(ops) and type(ops[j]) is kind:
                j += 1
            if j - i > 1:
                refs, seen = [], set()
                for update in ops[i:j]:
                    for ref in update.arrays:
                        key = _expr_text(ref) or id(ref)
                        if key not in seen:
                            seen.add(key)
                            refs.append(ref)
                Rewriter.insert_op(kind(refs), InsertPoint.before(ops[i]))
                for update in ops[i:j]:
                    update.detach()
                    update.erase()
            i = j


def directive_op(directive: str, acc_cls, acc_kwargs: dict, omp_cls, omp_kwargs: dict):
    """Return the ACC or OMP op for one GPU directive role, given each
    side's already-built kwargs dict and the pass's own `self.directive`
    ('acc' or 'omp'/None -- 'acc' is the default for anything else).

    Shared by gpu_ccpp_cap_pass.py and gpu_data_pass.py's own otherwise-
    independent `if self.directive == "omp": ... else: ...` dispatch
    blocks -- extracted after
    confirming ~10 of the 13 total GPU-directive dispatch sites across the
    two files are genuine 1:1 substitutions (same shape, different op
    class/kwarg names only). The remaining ~3 sites (a call site's own
    copy/copyin/copyout clauses collapsing into OMP's single, coarser
    `tofrom`) keep their own hand-written branch -- ACC's finer-grained
    clauses merge into OMP's differently per call site, so folding them
    into this shared helper would either lose that merge or need a bespoke
    list-combining parameter, defeating the point of sharing this.
    """
    return omp_cls(**omp_kwargs) if directive == "omp" else acc_cls(**acc_kwargs)
