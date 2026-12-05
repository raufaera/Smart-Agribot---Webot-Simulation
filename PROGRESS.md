# Implementation log

## 25 November 2026

- Read the seven-page original project brief. Added its inspection, irrigation, mission reporting and comparison experiment to the expanded lifecycle requirements.
- Located the installed Webots R2025a on D: and initialized an isolated Git project and Python 3.13 virtual environment. Hardware inspection returned an i5-8250U, UHD 620 and 7.85 GiB usable physical RAM. The OS reports Windows 11 build 26200. Initial free storage was approximately 20.8 GiB on C: and 29.7 GiB on D:.
- Selected a standard-library runtime with procedural geometry and local textures for offline use.
- Built the 40 x 30 m farm, service docks, rover PROTO, field markers, procedural crops and independent agricultural clock. Tested four crop-specific life cycles and separate nutrient, moisture, light and stress responses.
- Loaded the project in the installed Webots application. Corrected scene fields and transforms, native Python field types, material compatibility, camera classifications and sampling cadence using simulator diagnostics and RGB captures.
- Completed the eight-bed physical showcase. The rover watered two sites, collected 11 units, stopped twice for the cart and returned to charge. Calibrated the optical classifier from two annotated real Webots images.
- Completed the full physical survey with 48 of 48 sites, all seven implements, 39 L of water and 45 harvest units delivered. The farm continued to advance after the stationary rover returned home.
- Reconciled saved navigation, resource and optical data against the event journal. Completed the full kinematic regression, eleven tests and four paired crop-season experiments. Included the recorded evidence and user documentation in the release.

## Manual operation

- Added keyboard driving and a clickable offline control pad with a dedicated Windows launcher. Both drive the four existing wheel motors and use the existing implement, battery and stock models.
- Added range and alignment checks, assisted approach, soil and RGB scans, depot service and handover from the current GPS position. Manual actions and resource use appear in the run journal.
- Verified all 22 panel button callbacks and keyboard hold/release behavior. All 17 automated tests passed.
- Replayed operator inputs through the panel protocol in Webots R2025a. A forward nudge moved the rover, guided approach reached site 01, two scans bracketed one 3 L dose, and the resumed autonomous showcase completed all eight stops and returned to charge. Saved the controller records and unmodified camera frames in evidence/manual-showcase.
