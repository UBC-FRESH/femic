fresh-tipsy adapter
===================

FEMIC consumes ``fresh-tipsy`` through an optional dependency and a thin
adapter. The adapter exists so FEMIC can query precomputed TIPSY tables with
provenance; it never replaces a FEMIC stage.

Install
-------

.. code-block:: bash

   python -m pip install "femic[fresh-tipsy]"

Contract
--------

- ``femic.fresh_tipsy.available()`` reports whether the extra is importable.
- ``query_growth``, ``recover_products``, ``run_economics``, and
  ``asset_provenance`` return the fresh-tipsy payload unchanged when the extra
  is installed.
- When the extra is absent, every function returns a structured ``unavailable``
  payload with ``error.code == "fresh_tipsy_unavailable"``. Nothing raises, and
  FEMIC keeps its existing path.
- Every payload carries ``fresh_tipsy_version`` and ``data_manifest_sha256``
  when the adapter ran, and ``None`` when it did not.

Payload
-------

.. code-block:: text

   status
   result
   provenance
   evidence
   warnings
   error
   fresh_tipsy_version
   data_manifest_sha256

Boundary
--------

The adapter is additive. No FEMIC stage depends on it, and no FEMIC behaviour
changes when the extra is absent. The package boundary decision is recorded in
the fresh-tipsy repository as ADR 0004.
