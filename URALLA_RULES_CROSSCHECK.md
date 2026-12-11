# Uralla rules cross-check – BuildCheck

## Primary sources reviewed
- Uralla Shire Council Development Control Plan, v29.01.2021, amended March 2021.
  Chapter 3 (clauses 3.5–3.8), Tables 3.1–3.4.
  Official PDF: https://www.uralla.nsw.gov.au/files/assets/public/v/1/council-services/building-development/uralla-shire-council-development-control-plan-amended-march-2021.pdf
- Uralla Local Environmental Plan 2012, in-force version reviewed (10 November 2023 to date; source accessed 1 October 2025).
  Clause 4.1 concerns minimum subdivision lot size shown on the Lot Size Map.
  Clause 4.4 (Floor space ratio) is marked [Not adopted].
  Official legislation PDF: https://legislation.nsw.gov.au/view/whole/pdf/inforce/2025-03-13/epi-2012-0119

## Why R1 showed no useful rules
The supplied Excel `Rules` sheet has an `R1` row, but all seven requested report fields are blank in that row. The previous application therefore had no actual R1 values to display. This update adds verified R1 controls from the Council DCP.

## Key corrections to the Excel summary
- The Excel's `MIN. LOT AREA` entries for R2/RU5 are dwelling-size density/site-area standards from DCP Table 3.1, not LEP minimum subdivision lot sizes.
- The Excel repeats those dwelling-size values under `GROSS STRUCTURE AREA OR SIMILAR`. They are not GFA caps. The LEP clause 4.4 floor-space-ratio standard is [Not adopted].
- R1 was blank in the workbook, but the DCP Tables 3.1–3.4 do contain R1 controls.
- The workbook's RU1 50 m and R5 25 m dwelling setbacks are supported by DCP clause 4.7. RU2's corresponding 50 m rule was missing from the workbook and is now added from that clause.
- DCP Chapter 3 expressly applies to R1, R2 and RU5. Do not automatically apply these same controls to R5, rural, business, recreation or environmental zones.
- R1/RU5 primary setbacks depend on the average of nearby adjoining dwellings, with a 6 m fallback where there are not two dwellings within 40 m.
- R1/RU5 secondary street setback is by reference to the NSW Codes SEPP; the DCP does not give a separate number.
- R1/RU5 zero side/rear setback is conditional, not a blanket zero setback.

## R1 controls now displayed in BuildCheck
- Minimum site area per dwelling: 130 m² (<55 m² dwelling), 200 m² (55–84 m²), 290 m² (85–125 m²); for >125 m², Table 3.1 states <50% site cover rather than a numeric minimum area.
- Open space: landscaped area 45 m² per ground-floor dwelling; upper-floor landscaped area 30/45/100/125 m² by dwelling size; secluded private open space 24 m², minimum dimension 3.5 m; upper-floor balcony 10 m², minimum depth 2.4 m, or common open space with amenities at least 15 m²/dwelling.
- GFA: no numeric GFA/FAR standard identified in the reviewed LEP/DCP controls; LEP clause 4.4 is [Not adopted].
- Primary: average of two adjoining dwelling setbacks within 40 m; otherwise minimum 6 m.
- Side: 900 mm for walls under 3.5 m; for walls >=3.5 m, Codes SEPP. Conditional build-to-boundary provision may apply subject to DCP conditions.
- Rear: 1.5 m for walls under 3.5 m; for walls >=3.5 m, 2.4 m + 0.5 m for each metre above 3.5 m.
- Secondary: as per Codes SEPP; no separate numeric R1 distance in DCP Table 3.2.

## Important
This is a preliminary rule lookup, not a legal determination or a parcel-specific planning certificate. Codes SEPP provisions, later amendments, lot-specific LEP maps, overlays, site conditions and development type may change the applicable outcome. The app intentionally does not invent missing values.

## Rural-zone corrections from DCP clause 4.7
- RU1 and RU2 dwellings: at least 50 m from any boundary of the holding; ancillary structures such as sheds, where possible, at least 25 m from any boundary.
- R5, E3 and E4 dwellings: at least 25 m from any boundary of the holding; ancillary structures such as sheds, where possible, at least 15 m from any boundary.
- These are holding-boundary separation provisions. They are not separately specified as front/side/rear/secondary distances.
- DCP Chapter 4.7 requires checking the LEP land-size or existing-holding provisions. The zoning GeoPackage supplied does not include the LEP Lot Size Map, so parcel-specific minimum lot size is not calculated here.

## Other Excel sheets reviewed
- `Zones`: contains the zone codes/names. The zoning GeoPackage uses `SYM_CODE`; the R1 polygons are present in the layer.
- `Ignored Rules`: includes fencing guidance and solar-access guidance. Fencing is outside the seven requested report fields. The DCP solar-access standard (clause 3.12) says at least 50% of secluded private open space should receive sun from 10 am to 3 pm on 21 June. The approximately 4.5 m northern separation is design guidance linked to solar access and site conditions, not a universal side setback; it is therefore not substituted for the Table 3.2 side setback.
- `Imp Links`: the supplied links identify the Uralla LEP and Council DCP sources used for this review.
