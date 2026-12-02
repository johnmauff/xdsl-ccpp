from dataclasses import dataclass

from xdsl.context import Context
from xdsl.dialects import builtin
from xdsl.passes import ModulePass
from xdsl.utils.hints import isa

from xdsl_ccpp.dialects import ccpp
from xdsl_ccpp.dialects.ccpp import TableTypeKind
from xdsl_ccpp.transforms.constituent_cap import host_bound_constituent_std_names
from xdsl_ccpp.transforms.util.cap_shared import (
    _build_host_var_map,
    _collect_host_block_std_names,
    classify_arg_ownership,
    iter_arg_tables,
    sdf_scheme_names,
)
from xdsl_ccpp.transforms.util.ccpp_descriptors import BuildMetaDataDescriptions
from xdsl_ccpp.transforms.util.ir_utils import find_ccpp_module


@dataclass(frozen=True)
class ArgOwnershipPass(ModulePass):
    """Annotate every SCHEME ccpp.arg op with its ownership_kind (see
    ArgOwnershipKind in ccpp.py) -- does the cap own this arg, or does its
    data come from outside?

    Part of the Phase 7 full IR unification: computes this ownership
    decision durably, once, on the arg
    itself. suite_cap.py's SuiteOwned gate and ccpp_cap.py's
    HostMatched/CapScratch/Block split -- previously two independently
    (re-)computed heuristics for this same question -- both read this
    classification instead of re-deriving it.

    Pipeline position: must run after generate-host-match (needs
    model_var_name to be set to recognize HostMatched args) and before
    generate-suite-cap (the whole point is computing this before any suite's
    subroutine signature exists). Harmless to run even without host
    metadata -- HostMatched simply never triggers, matching how
    generate-host-match itself is conditional on host files being provided.
    """

    name = "generate-arg-ownership"

    def apply(self, ctx: Context, op: builtin.ModuleOp) -> None:
        ccpp_mod = find_ccpp_module(op.body.block.ops)
        if ccpp_mod is None:
            return

        bmdd = BuildMetaDataDescriptions()
        bmdd.traverse(ccpp_mod)
        meta_data = bmdd.meta_data

        host_var_map_lc = _build_host_var_map(meta_data, include_host=False)
        host_block_std_names = _collect_host_block_std_names(meta_data)
        host_bound_constituents = host_bound_constituent_std_names(
            meta_data, sdf_scheme_names(ccpp_mod) or None)

        errors = []
        for _table_prop_op, arg_table_op in iter_arg_tables(ccpp_mod, table_type=TableTypeKind.Scheme):
            table_name = arg_table_op.table_name.data
            for arg_op in arg_table_op.body.ops:
                if not isa(arg_op, ccpp.ArgumentOp):
                    continue
                ownership = classify_arg_ownership(
                    arg_op, host_var_map_lc, host_block_std_names,
                    host_bound_constituents,
                )
                arg_op.properties["ownership_kind"] = ownership.ownership_kind
                # A constituent's data exists only once the constituents are
                # initialized, after the _register phase.
                if (table_name.endswith("_register")
                        and ownership.ownership_kind.data == ccpp.ArgOwnershipKind.CapScratch
                        and arg_op.advected is not None):
                    errors.append(
                        f"  '{table_name}': advected argument "
                        f"'{arg_op.arg_name.data}' ({arg_op.standard_name.data}) -- "
                        f"constituent data is not available in the _register phase."
                    )
                # A constituent tendency is a view of lc_const_tend at its
                # constituent's index, so the constituent must be one the
                # cap registers (as original capgen requires: "No
                # associated state variable for tendency variable").
                std = arg_op.standard_name.data.lower() if arg_op.standard_name else ""
                if (arg_op.constituent is not None
                        and std.startswith("tendency_of_")
                        and std[len("tendency_of_"):] not in host_bound_constituents):
                    errors.append(
                        f"  '{table_name}': constituent tendency "
                        f"'{arg_op.arg_name.data}' ({std}) -- no scheme in the suite "
                        f"declares '{std[len('tendency_of_'):]}' as an advected constituent."
                    )
        if errors:
            raise ValueError("Invalid constituent arguments:\n" + "\n".join(errors))
