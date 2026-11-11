# UBC Research Forests GIS intake

Date recorded: 2026-11-10

This is the parent planning note for the shared MKRF/AFRF spatial-data intake.
The detailed MKRF layer plan is in
`external/femic-mkrf-instance/planning/2026-11-10_mkrf_gis_intake_and_model_integration.md`.

## What arrived

Ionut Aron delivered the MKRF GIS package through Basecamp on 2026-11-02 and
added watershed boundaries on 2026-11-04. The package includes BEC, boundary,
contours, lakes, roads, streams, harvesting history, 2016 VRI/VRIMS, DEM,
hillshade, slope, CHM, and 2016 LiDAR.

The private DataLad clean room is the system of record. Raw MKRF payloads must
not be copied into public model repositories. The MKRF intake commits are
`a65a78a` (GIS) and `e2e96dd` (PSP report cards and watershed assessment) in
`ubc-research-forests-data`.

## Current state

- MKRF: all thirteen layers are being downloaded, unpacked, checksummed, and
  summarized. The first-pass footprint check is complete.
- AFRF: the clean room already holds the Knife Creek plot record, 2009/2013/2019
  LiDAR, 2019 rasters, and the Kozak taper package. Ionut's Basecamp AFRF
  uploads were zero-byte and the OneDrive dropbox requires UBC authentication.
  A current AFRF GIS delivery remains open.
- MKRF PSP/inventory: Liam Irwin's 69-page plot report cards (67 PSPs, 15
  measured in 2026, new enhanced inventory expected in a few months) are in the
  clean room. Use them for ALS validation, not as a replacement inventory.
- MKRF watersheds: the draft Statlu assessment recommends ECA targets of 20% for
  North Alouette and 25% for Blaney, and finds roads rather than harvest are the
  dominant current hydrologic risk. The report is still being corrected.
- Mills/destinations: still absent for MKRF. The route model needs destination
  vertices and identities before a haul-cost account can be trusted.

## Shared integration order

1. **Provenance.** Source URL, retrieval date, checksum, CRS, feature/point
   count, and privacy status for every payload.
2. **Boundary and land base.** Official boundary versus compiled fragments;
   document every gap before changing the model.
3. **Roads and destinations.** Build the route graph only after the destination
   layer is known.
4. **Hydrology.** Use streams and watersheds as reviewed screening evidence, not
   as an automatic optimizer constraint.
5. **LiDAR and remote sensing.** Package explicit vintages; run INV-01 and
   tree-scale tests only where the source supports them.
6. **Historical calibration.** Use harvesting and VRI/VRIMS as evidence, not as
   silent curve replacements.
7. **Operational handoff.** Send terrain and road evidence to FHOPS; feed only
   reviewed cost/operability multipliers back to ws4.
8. **Release boundary.** Publish derived, reviewed surfaces with provenance; keep
   raw private payloads in the clean room.

The MKRF analysis layer adds the Pareto scenario space, fire/slash value themes,
road-deactivation cost/benefit, full carbon and lifecycle emissions, detailed
log-sort economics, and creative silviculture. See
`external/femic-mkrf-instance/planning/2026-11-10_mkrf_analysis_and_scenario_roadmap.md`.

The hydrology/ECA and road-closure sprint is queued in
`external/femic-mkrf-instance/planning/2026-11-11_hydrology_eca_and_road_closure_sprint.md`.

The delivered-log prototype is documented in
`external/femic-mkrf-instance/planning/2026-11-11_mkrf_delivered_log_logistics.md`:
the full 2026 destination set, local OSRM routes from the south gate, repaired
grade/value/cost accounts, and delivered net revenue by grade. The corrected
species-weighted menu bridge gives about CAD 188.91/m3 delivered in year 0 and
CAD 90.92/m3 net after removing the embedded 12/m3 haul assumption. The earlier
AMV-only pass was biased low because Chips Ahoy's 2026 receipts were 82%
hemlock.

The private destination portfolio layer is documented in
`external/femic-mkrf-instance/planning/2026-11-11_mkrf_multi_destination_private_overlay.md`.
It uses the 2024/2025 cost sheets and 2026 destination menus in the private
overlay, not public account values. Actual 2026 shares give about CAD 105.31/m3
net over the 100-year horizon; a menu-optimized upper bound gives about CAD
125.49/m3. The gap is destination/sort matching, not tree value.

The hydrology screening pass is complete: 1 m LiDAR DEM -> 5 m flow routing,
3 ha channel threshold, 232.4 km of derived intermittent streams, and 750
candidate road/water crossings (596 on active roads). See
`processed/mkrf/2026-11-11-hydrology/` in the clean room.

## Immediate blockers

- Current AFRF GIS delivery.
- Current MKRF contract terms and effective dates; public destination addresses
  are now geocoded.
- MKRF final watershed assessment and corrected fish values; draft ECA targets
  are 20% North Alouette and 25% Blaney.
- MKRF 2026 PSP remeasurement and the enhanced inventory expected in a few
  months.
- MKRF culvert/cross-drain/road-drainage inventory for the road-density review.
- Review of the high `Unknown` stream-class share before riparian constraints.
- Decision on the 315 ha gap between the official boundary and the compiled
  fragment footprint.
