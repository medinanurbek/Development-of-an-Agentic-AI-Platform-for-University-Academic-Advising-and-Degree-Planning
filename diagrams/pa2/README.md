# PA2 architecture diagrams

The [architecture chapter](../../docs/pa2/architecture.md) explains each figure, the alternative considered and the proposed implementation. These models apply to the ten-week web release. The [earlier diagrams](../README.md) describe the longer-term diploma.

| ID | View and question | Editable source | Print export |
| --- | --- | --- | --- |
| V1 | Who can exchange information with the application? | [SVG](src/01_context.svg) | [PNG](exports/01_context.png) |
| V2 | Which goals belong to a student or a maintainer? | [SVG](src/02_use_cases.svg) | [PNG](exports/02_use_cases.png) |
| V3 | Which components can change a record? | [SVG](src/03_components.svg) | [PNG](exports/03_components.png) |
| V4 | How does one request use two tools? | [SVG](src/04_sequence.svg) | [PNG](exports/04_sequence.png) |
| V5 | Where can data travel or persist? | [SVG](src/05_deployment.svg) | [PNG](exports/05_deployment.png) |
| V6 | How are records, decisions and sources related? | [SVG](src/06_data_model.svg) | [PNG](exports/06_data_model.png) |
| V7 | When is a plan invalid or unresolved? | [SVG](src/07_plan_activity.svg) | [PNG](exports/07_plan_activity.png) |

Edit the grouped shapes and text in the SVG files. The PNGs are 2× raster exports. Keep the original viewBox and descriptive title. V1–V5 refine the [standards review](../../docs/pa2/standards-evidence.md). V6 and V7 add the logical data structure and plan algorithm.

From the repository root run `npm ci`, `npx playwright install chromium` and `node scripts/export-pa2-diagrams.cjs` to regenerate PNGs. Alternatively, set CHROMIUM_PATH to a compatible local browser executable. Check the exports visually after changing text or fonts. Run `node scripts/check-pa2-architecture.cjs` for local reference checks. These commands use the repository's existing Playwright dependency. They do not require a live model or student records.
