Technical Contracts
===================

This section is FEMIC's compact technical contract surface.

Use it when you need a fast answer about repo invariants, runtime prerequisites,
path resolution, stage boundaries, canonical artifacts, or restart behavior.

This is intentionally **not** a separate agent-only documentation universe. The
pages here live in the same Sphinx tree as the narrative Guides and API
Reference, and they link back to those deeper pages instead of duplicating them
wholesale.

How to use this section
-----------------------

- Start here when you need the shortest source-of-truth answer for an
  operational seam.
- Follow the linked Guides when you need the full runbook or interpretation
  detail.
- Follow the linked API pages when the question is really about code ownership
  or callable behavior rather than workflow contract.

Contract Pages
--------------

.. toctree::
   :maxdepth: 1

   patchworks-model-semantics
   fresh-tipsy-adapter
   carbon-domain
   repo-runtime-invariants
   instance-and-data-roots
   instance-extension-boundaries
   stage-boundaries-and-canonical-artifacts
   recovery-and-external-runtime-boundaries
   hydrology-domain
   hydrology-data-bundle
   hydrology-disturbance-ledger
   hydrology-tier0-screening
   hydrology-flood-frequency
   hydrology-process-models
   hydrology-surrogate-models
   hydrology-response-bundles
   hydrology-validation-closeout
   lidar-source-and-tile-index
   lidar-materialization
   lidar-terrain-products
   lidar-stream-candidates
   lidar-canopy-products
   lidar-product-bundle
   lidar-ground-bundle
   inventory-als
   climate-contract
   climate-consumer
   disturbance-contract
   efi-model-card
   efi-application
   efi-biomass-curve
   site-index-reconciliation
