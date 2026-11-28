"""Unit tests for metadata ``dependencies``/``dependencies_path``/``source_path``
tracking (the "dependencies/source_path tracking" backlog entry).

Real capgen-v1 (``metadata/metadata_table.py``'s ``MetadataTable.apply_table_props``)
supports these three ``[ccpp-table-properties]`` keys to locate a scheme's real
Fortran source and any extra files it depends on. xdsl-ccpp previously: accepted
``dependencies`` but never forwarded it anywhere; didn't accept ``source_path``
at all (a real upstream ``.meta`` file declaring it would crash the parser);
and accepted a nonstandard ``relative_path`` key instead of the real
``dependencies_path`` name. This restores the real key names and forwards all
three onto ``TablePropertiesOp``'s IR attributes. At the time this file was
first written, none of the three were consumed anywhere for real file-path
resolution. That's no longer true for ``dependencies_path``:
``ccpp_datatable.py``'s ``_collect_dependencies()`` now joins it with each
dependency via ``os.path.join`` into the generated ``datatable.xml``'s
``<dependencies>`` section (verified against real capgen-v1's own
``ccpp_datafile.py`` reader, and exercised end-to-end by
``examples/capgen``'s real ``temp_set.meta``/``temp_adjust.meta``, which
both declare ``dependencies_path = adjust`` for their shared
``temp_kinds.F90``). ``source_path`` remains a pure IR round-trip with no
consumer anywhere -- this file's own parsing/forwarding tests below are
still the only thing exercising it.
"""

import pytest
from xdsl.utils.hints import isa

from xdsl_ccpp.dialects import ccpp
from xdsl_ccpp.frontend.ccpp_xml import ccppXML, parse_meta_file
from xdsl_ccpp.util.errors import CcppInputError


def _table_properties_op(module):
    for op in module.body.ops:
        if isa(op, ccpp.TablePropertiesOp):
            return op
    raise AssertionError("no ccpp.table_properties op found")


class TestDependenciesParsing:
    def test_single_dependency(self, build_module):
        module = build_module(
            [
                "[ccpp-table-properties]\n"
                "  name = scheme_a\n"
                "  type = scheme\n"
                "  dependencies = util.F90\n"
                "[ccpp-arg-table]\n"
                "  name = scheme_a_run\n"
                "  type = scheme\n"
            ],
            [], None,
        )
        op = _table_properties_op(module)
        deps = op.attributes.get("dependencies")
        assert [d.data for d in deps.data] == ["util.F90"]

    def test_comma_separated_dependencies(self, build_module):
        module = build_module(
            [
                "[ccpp-table-properties]\n"
                "  name = scheme_a\n"
                "  type = scheme\n"
                "  dependencies = foo.F90, bar.F90\n"
                "[ccpp-arg-table]\n"
                "  name = scheme_a_run\n"
                "  type = scheme\n"
            ],
            [], None,
        )
        op = _table_properties_op(module)
        deps = op.attributes.get("dependencies")
        assert [d.data for d in deps.data] == ["foo.F90", "bar.F90"]

    def test_repeated_dependencies_key_accumulates(self, build_module):
        """Real capgen-v1 allows `dependencies` to appear more than once in
        one table-properties block, accumulating rather than overwriting."""
        module = build_module(
            [
                "[ccpp-table-properties]\n"
                "  name = scheme_a\n"
                "  type = scheme\n"
                "  dependencies = foo.F90\n"
                "  dependencies = bar.F90\n"
                "[ccpp-arg-table]\n"
                "  name = scheme_a_run\n"
                "  type = scheme\n"
            ],
            [], None,
        )
        op = _table_properties_op(module)
        deps = op.attributes.get("dependencies")
        assert [d.data for d in deps.data] == ["foo.F90", "bar.F90"]

    def test_empty_dependencies_declares_none(self, build_module):
        """`dependencies =` with nothing after it (real capgen-v1's own
        temp_calc_adjust.meta shape) means "explicitly no dependencies", not
        a single empty-string dependency."""
        module = build_module(
            [
                "[ccpp-table-properties]\n"
                "  name = scheme_a\n"
                "  type = scheme\n"
                "  dependencies =\n"
                "[ccpp-arg-table]\n"
                "  name = scheme_a_run\n"
                "  type = scheme\n"
            ],
            [], None,
        )
        op = _table_properties_op(module)
        assert op.attributes.get("dependencies") is None

    def test_none_sentinel_is_skipped(self, build_module):
        """Real capgen-v1's own "none" sentinel for an explicit empty
        dependency set (distinct from a genuinely empty value)."""
        module = build_module(
            [
                "[ccpp-table-properties]\n"
                "  name = scheme_a\n"
                "  type = scheme\n"
                "  dependencies = none\n"
                "[ccpp-arg-table]\n"
                "  name = scheme_a_run\n"
                "  type = scheme\n"
            ],
            [], None,
        )
        op = _table_properties_op(module)
        assert op.attributes.get("dependencies") is None


class TestSourcePathAndDependenciesPath:
    def test_source_path_is_accepted_and_forwarded(self, build_module):
        module = build_module(
            [
                "[ccpp-table-properties]\n"
                "  name = scheme_a\n"
                "  type = scheme\n"
                "  source_path = source_dir2\n"
                "[ccpp-arg-table]\n"
                "  name = scheme_a_run\n"
                "  type = scheme\n"
            ],
            [], None,
        )
        op = _table_properties_op(module)
        assert op.attributes.get("source_path").data == "source_dir2"

    def test_dependencies_path_is_accepted_and_forwarded(self, build_module):
        """build_module's own harness never passes meta_file_path through to
        build_meta_ir (it defaults to "", falsy) -- so this deliberately
        exercises only the parser-level acceptance of the raw declared
        string, not real-file resolution. See
        test_explicit_dependencies_path_resolves_against_the_real_meta_file_directory
        below for that."""
        module = build_module(
            [
                "[ccpp-table-properties]\n"
                "  name = scheme_a\n"
                "  type = scheme\n"
                "  dependencies_path = adjust\n"
                "  dependencies = temp_kinds.F90\n"
                "[ccpp-arg-table]\n"
                "  name = scheme_a_run\n"
                "  type = scheme\n"
            ],
            [], None,
        )
        op = _table_properties_op(module)
        assert op.attributes.get("dependencies_path").data == "adjust"
        assert [d.data for d in op.attributes.get("dependencies").data] == ["temp_kinds.F90"]

    def test_explicit_dependencies_path_resolves_against_the_real_meta_file_directory(
        self, tmp_path
    ):
        """cmake-dep-manifest fix: an EXPLICIT dependencies_path (e.g.
        real capgen-v1's own temp_set.meta: dependencies_path = adjust) was
        previously stored verbatim -- meaningless to a downstream consumer
        (e.g. CMake) that doesn't separately know which .meta file it came
        from, since the raw string is relative to THAT .meta file's own
        directory, which varies per table. Must resolve to an absolute path
        the same way the auto-populated (implicit) case already does.
        build_module's own shared harness never passes meta_file_path (see
        the test above) -- call the real production entry point
        (ccpp_dsl.py's own build_meta_ir(meta, meta_file_path=...) call
        shape) directly against a real file on disk instead."""
        subdir = tmp_path / "adjust"
        subdir.mkdir()
        (subdir / "temp_kinds.F90").write_text("module temp_kinds\nend module temp_kinds\n")
        meta_file = tmp_path / "scheme_a.meta"
        meta_file.write_text(
            "[ccpp-table-properties]\n"
            "  name = scheme_a\n"
            "  type = scheme\n"
            "  dependencies_path = adjust\n"
            "  dependencies = temp_kinds.F90\n"
            "[ccpp-arg-table]\n"
            "  name = scheme_a_run\n"
            "  type = scheme\n"
        )
        frontend = ccppXML()
        ir_ops = [
            frontend.build_meta_ir(m, meta_file_path=str(meta_file))
            for m in parse_meta_file(str(meta_file), True)
        ]
        op = next(o for o in ir_ops if isa(o, ccpp.TablePropertiesOp))
        resolved = op.attributes.get("dependencies_path").data
        assert resolved == str(subdir.resolve())
        assert [d.data for d in op.attributes.get("dependencies").data] == ["temp_kinds.F90"]

    def test_relative_path_is_no_longer_a_valid_key(self, build_module):
        """The old, nonstandard key this codebase used to accept in place of
        the real dependencies_path -- confirms it's genuinely gone, not just
        silently ignored."""
        with pytest.raises(CcppInputError, match=r":4: unknown .*'relative_path'"):
            build_module(
                [
                    "[ccpp-table-properties]\n"
                    "  name = scheme_a\n"
                    "  type = scheme\n"
                    "  relative_path = adjust\n"
                    "[ccpp-arg-table]\n"
                    "  name = scheme_a_run\n"
                    "  type = scheme\n"
                ],
                [], None,
            )
