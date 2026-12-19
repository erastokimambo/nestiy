"""Per-language extractors, incrementally migrated out of nestiy/extract.py.

Dispatch still flows through nestiy.extract (the facade re-exports every
moved name), so importing from nestiy.extract keeps working unchanged.
LANGUAGE_EXTRACTORS is the registry seed; wiring dispatch through it is a
later, separate step. See MIGRATION.md for how to port another language.
"""
from __future__ import annotations

from pathlib import Path
from typing import Callable

from nestiy.extractors.apex import extract_apex
from nestiy.extractors.bash import extract_bash
from nestiy.extractors.blade import extract_blade
from nestiy.extractors.cobol import extract_cobol
from nestiy.extractors.commonlisp import extract_commonlisp
from nestiy.extractors.dart import extract_dart
from nestiy.extractors.dm import extract_dm, extract_dmf, extract_dmi, extract_dmm
from nestiy.extractors.elixir import extract_elixir
from nestiy.extractors.erlang import extract_erlang
from nestiy.extractors.fortran import extract_fortran
from nestiy.extractors.go import extract_go
from nestiy.extractors.json_config import extract_json
from nestiy.extractors.liquid import extract_liquid
from nestiy.extractors.shopify_theme_json import extract_shopify_theme_json
from nestiy.extractors.julia import extract_julia
from nestiy.extractors.markdown import extract_markdown
from nestiy.extractors.objc import extract_objc
from nestiy.extractors.pascal import extract_pascal
from nestiy.extractors.pascal_forms import extract_delphi_form, extract_lazarus_form
from nestiy.extractors.powershell import extract_powershell, extract_powershell_manifest
from nestiy.extractors.r import extract_r
from nestiy.extractors.razor import extract_razor
from nestiy.extractors.rust import extract_rust
from nestiy.extractors.sln import extract_sln
from nestiy.extractors.solidity import extract_solidity
from nestiy.extractors.sql import extract_sql
from nestiy.extractors.terraform import extract_terraform
from nestiy.extractors.verilog import extract_verilog
from nestiy.extractors.vbnet import extract_vbnet
from nestiy.extractors.zig import extract_zig

LANGUAGE_EXTRACTORS: dict[str, Callable[[Path], dict]] = {
    "apex": extract_apex,
    "bash": extract_bash,
    "blade": extract_blade,
    "cobol": extract_cobol,
    "liquid": extract_liquid,
    "shopify_theme_json": extract_shopify_theme_json,
    "commonlisp": extract_commonlisp,
    "dart": extract_dart,
    "delphi_form": extract_delphi_form,
    "dm": extract_dm,
    "dmf": extract_dmf,
    "dmi": extract_dmi,
    "dmm": extract_dmm,
    "elixir": extract_elixir,
    "erlang": extract_erlang,
    "fortran": extract_fortran,
    "go": extract_go,
    "json": extract_json,
    "julia": extract_julia,
    "lazarus_form": extract_lazarus_form,
    "markdown": extract_markdown,
    "objc": extract_objc,
    "pascal": extract_pascal,
    "powershell": extract_powershell,
    "powershell_manifest": extract_powershell_manifest,
    "r": extract_r,
    "razor": extract_razor,
    "rust": extract_rust,
    "sln": extract_sln,
    "solidity": extract_solidity,
    "sql": extract_sql,
    "terraform": extract_terraform,
    "verilog": extract_verilog,
    "vbnet": extract_vbnet,
    "zig": extract_zig,
}
