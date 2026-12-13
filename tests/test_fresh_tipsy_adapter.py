"""Tests for the optional fresh-tipsy adapter."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

from femic import fresh_tipsy


def test_available_matches_the_installed_extra() -> None:
    """The adapter reports whether the optional package is importable."""

    installed = importlib.util.find_spec("fresh_tipsy") is not None
    assert fresh_tipsy.available() is installed


def test_every_operation_returns_a_structured_unavailable_payload(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A missing extra never raises; FEMIC keeps its existing path."""

    monkeypatch.setattr(fresh_tipsy, "_load_adapter", lambda: None)
    catalog = Path("manifest.json")
    source_root = Path("tipsy")
    payloads = [
        fresh_tipsy.query_growth(catalog, source_root, {}),
        fresh_tipsy.recover_products(catalog, source_root, {}),
        fresh_tipsy.run_economics(catalog, source_root, {}),
        fresh_tipsy.asset_provenance(catalog, "asset"),
    ]
    for payload in payloads:
        assert payload["status"] == "unavailable"
        error = payload["error"]
        assert isinstance(error, dict)
        assert error["code"] == fresh_tipsy.UNAVAILABLE_CODE
        assert payload["result"] is None
        assert payload["fresh_tipsy_version"] is None


def test_the_adapter_payload_carries_provenance_when_installed() -> None:
    """A real call returns the adapter payload with its provenance fields."""

    if not fresh_tipsy.available():
        pytest.skip("the fresh-tipsy extra is not installed")
    payload = fresh_tipsy.query_growth(
        Path("missing-manifest.json"),
        Path("missing-install"),
        {"species_code": "PLI", "site_index": 20, "age": 80, "pnc": "N"},
    )
    assert payload["status"] in {"ok", "error"}
    assert "fresh_tipsy_version" in payload
    assert "data_manifest_sha256" in payload
