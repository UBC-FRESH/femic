"""Optional adapter to the ``fresh-tipsy`` package.

FEMIC consumes ``fresh-tipsy`` through an optional dependency and this thin
adapter. When the extra is absent, every function returns a structured
``unavailable`` payload and FEMIC keeps its existing path; nothing raises.

Install the extra with::

    python -m pip install "femic[fresh-tipsy]"
"""

from __future__ import annotations

import importlib
from pathlib import Path
from typing import Protocol, cast

UNAVAILABLE_CODE = "fresh_tipsy_unavailable"
UNAVAILABLE_MESSAGE = "the fresh-tipsy extra is not installed; FEMIC keeps its existing path"


class _Result(Protocol):
    """A provenance-carrying result from the fresh-tipsy adapter."""

    def as_dict(self) -> dict[str, object]:
        """Return a FEMIC-ready mapping."""
        ...


class _Adapter(Protocol):
    """The fresh-tipsy integration surface FEMIC calls."""

    def query_growth(
        self, catalog: Path, source_root: Path, query: dict[str, object]
    ) -> _Result:
        """Query a precomputed TIPSY growth curve."""
        ...

    def recover_products(
        self, catalog: Path, source_root: Path, query: dict[str, object]
    ) -> _Result:
        """Recover TIPSY product columns."""
        ...

    def run_economics(
        self, catalog: Path, source_root: Path, scenario: dict[str, object]
    ) -> _Result:
        """Run an explicit-input economics scenario."""
        ...

    def asset_provenance(self, catalog: Path, asset_id: str) -> _Result:
        """Return provenance for one catalog asset."""
        ...


def _load_adapter() -> _Adapter | None:
    """Return the fresh-tipsy adapter module, or ``None`` when it is absent.

    Returns
    -------
    _Adapter or None
        The imported adapter, or ``None`` when the optional extra (or one of its
        own dependencies) is not installed.
    """

    try:
        module = importlib.import_module("fresh_tipsy.integrations")
    except ImportError:
        return None
    # The module itself is the adapter surface: it exposes the four functions and
    # a result type whose as_dict() carries provenance.
    return cast(_Adapter, module)


def available() -> bool:
    """Return whether the optional fresh-tipsy adapter can be used.

    Returns
    -------
    bool
        ``True`` when the extra is installed.
    """

    return _load_adapter() is not None


def _unavailable(operation: str) -> dict[str, object]:
    """Return the structured payload for an operation that cannot run."""

    return {
        "status": "unavailable",
        "result": None,
        "provenance": None,
        "evidence": None,
        "warnings": [],
        "error": {"code": UNAVAILABLE_CODE, "message": f"{operation}: {UNAVAILABLE_MESSAGE}"},
        "fresh_tipsy_version": None,
        "data_manifest_sha256": None,
    }


def query_growth(
    catalog: Path, source_root: Path, query: dict[str, object]
) -> dict[str, object]:
    """Query a precomputed TIPSY growth curve through fresh-tipsy.

    Parameters
    ----------
    catalog : Path
        Data manifest path.
    source_root : Path
        TIPSY install root.
    query : dict of str to object
        Growth query fields, for example ``species_code``, ``site_index``,
        ``age``, and ``pnc``.

    Returns
    -------
    dict of str to object
        The adapter payload, or the structured ``unavailable`` payload.
    """

    adapter = _load_adapter()
    if adapter is None:
        return _unavailable("query_growth")
    return adapter.query_growth(catalog, source_root, query).as_dict()


def recover_products(
    catalog: Path, source_root: Path, query: dict[str, object]
) -> dict[str, object]:
    """Recover TIPSY product columns through fresh-tipsy.

    Parameters
    ----------
    catalog : Path
        Data manifest path.
    source_root : Path
        TIPSY install root.
    query : dict of str to object
        Product query fields.

    Returns
    -------
    dict of str to object
        The adapter payload, or the structured ``unavailable`` payload.
    """

    adapter = _load_adapter()
    if adapter is None:
        return _unavailable("recover_products")
    return adapter.recover_products(catalog, source_root, query).as_dict()


def run_economics(
    catalog: Path, source_root: Path, scenario: dict[str, object]
) -> dict[str, object]:
    """Run an explicit-input economics scenario through fresh-tipsy.

    Parameters
    ----------
    catalog : Path
        Data manifest path.
    source_root : Path
        TIPSY install root.
    scenario : dict of str to object
        Economics scenario fields.

    Returns
    -------
    dict of str to object
        The adapter payload, or the structured ``unavailable`` payload.
    """

    adapter = _load_adapter()
    if adapter is None:
        return _unavailable("run_economics")
    return adapter.run_economics(catalog, source_root, scenario).as_dict()


def asset_provenance(catalog: Path, asset_id: str) -> dict[str, object]:
    """Return provenance for one catalog asset through fresh-tipsy.

    Parameters
    ----------
    catalog : Path
        Data manifest path.
    asset_id : str
        Stable asset identifier.

    Returns
    -------
    dict of str to object
        The adapter payload, or the structured ``unavailable`` payload.
    """

    adapter = _load_adapter()
    if adapter is None:
        return _unavailable("asset_provenance")
    return adapter.asset_provenance(catalog, asset_id).as_dict()
