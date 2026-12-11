"""
Uralla Shire planning controls.

Primary source for R1, R2 and RU5 residential controls:
Uralla Shire Council Development Control Plan, v29.01.2021,
amended March 2021, Chapter 3:
- Table 3.1 Density
- Table 3.2 Setbacks
- Table 3.3 Landscaping
- Table 3.4 Secluded Private Open Space

LEP cross-check:
Uralla Local Environmental Plan 2012, cl 4.4 (Floor space ratio) is
[Not adopted] in the in-force LEP version reviewed (10 Nov 2023 to date,
accessed 1 Oct 2025). Clause 4.1 is a minimum subdivision lot-size
control tied to the Lot Size Map; it is not a universal minimum area
for constructing one dwelling.

The Excel workbook is retained as a supplied source, but its blanks and
mislabelled fields are not silently treated as statutory controls.
"""
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RULES_FILE = BASE_DIR / "data" / "Uralla_House_Rules.xlsx"

DCP_URL = (
    "https://www.uralla.nsw.gov.au/files/assets/public/v/1/council-services/"
    "building-development/uralla-shire-council-development-control-plan-amended-march-2021.pdf"
)
LEP_URL = "https://legislation.nsw.gov.au/view/whole/pdf/inforce/2025-03-13/epi-2012-0119"

REPORT_LABELS = [
    "Minimum Lot Area",
    "Open Space",
    "GFA",
    "Primary Setback",
    "Side Setback",
    "Rear Setback",
    "Secondary Setback",
]

# Verified text transcribed from the official DCP, Chapter 3.
# Keep controls as explanatory text because several are conditional,
# design-based or refer to the NSW Codes SEPP rather than a single number.
OFFICIAL_DCP = {
    "R1": {
        "Minimum Lot Area": (
            "DCP Table 3.1 minimum site area per dwelling: "
            "Small (<55 m²): 130 m²; Medium (55–84 m²): 200 m²; "
            "Large (85–125 m²): 290 m². Extra Large (>125 m²): "
            "the table specifies <50% site cover (it does not give a "
            "numeric minimum site area for this row). This is a dwelling "
            "density control, not the LEP subdivision minimum lot size."
        ),
        "Open Space": (
            "DCP Table 3.3 landscaped area: 45 m² per ground-floor dwelling "
            "(all listed dwelling-size bands). For upper-floor dwellings: "
            "Small 30 m²; Medium 45 m²; Large 100 m²; Extra Large 125 m². "
            "Table 3.4 secluded private "
            "open space: ground floor 24 m² with minimum dimension 3.5 m; "
            "upper floor: 10 m² balcony (minimum depth 2.4 m), or access to "
            "common open space with amenities of at least 15 m² per dwelling. "
            "Secluded private open space must be behind the front building line."
        ),
        "GFA": (
            "No numeric GFA/FAR control identified in the reviewed LEP/DCP "
            "residential controls. Uralla LEP 2012 clause 4.4 (Floor space "
            "ratio) is marked [Not adopted]. DCP Table 3.1 is minimum site "
            "area per dwelling/site-cover guidance, not a GFA limit."
        ),
        "Primary Setback": (
            "DCP Table 3.2: at least the average setback of the two adjoining "
            "dwelling houses within 40 m of the subject lot; if there are not "
            "two dwelling houses within 40 m, minimum 6 m from the primary "
            "street frontage."
        ),
        "Side Setback": (
            "DCP Table 3.2: 900 mm for walls less than 3.5 m high. For walls "
            "equal to or greater than 3.5 m, as per the NSW Codes SEPP. "
            "A build-to-boundary (zero side/rear setback) option is listed "
            "subject to all DCP conditions: wall under 3.5 m, fire-rated, "
            "no windows, maximum 10 m along boundary, no more than 50% of "
            "boundary length or the total adjoining wall length (whichever "
            "is greater), and compliance with DCP overshadowing requirements."
        ),
        "Rear Setback": (
            "DCP Table 3.2: 1.5 m for walls less than 3.5 m high; for walls "
            "equal to or greater than 3.5 m, 2.4 m plus 0.5 m for each metre "
            "the wall is over 3.5 m. The conditional build-to-boundary option "
            "is described under Side Setback."
        ),
        "Secondary Setback": (
            "DCP Table 3.2: secondary street frontage setback, where applicable, "
            "is as per the NSW Codes SEPP. The DCP table does not state a "
            "separate numeric distance for R1."
        ),
    },
    "RU5": {
        "Minimum Lot Area": (
            "DCP Table 3.1 minimum site area per dwelling: "
            "Small (<55 m²): 130 m²; Medium (55–84 m²): 200 m²; "
            "Large (85–125 m²): 290 m². Extra Large (>125 m²): "
            "the table specifies <50% site cover (no numeric minimum site area "
            "is given for this row). This is a dwelling density control, not "
            "the LEP subdivision minimum lot size."
        ),
        "Open Space": (
            "DCP Table 3.3 landscaped area: 45 m² per ground-floor dwelling "
            "(all listed dwelling-size bands). For upper-floor dwellings: "
            "Small 30 m²; Medium 45 m²; Large 100 m²; Extra Large 125 m². "
            "Table 3.4 secluded private "
            "open space: ground floor 24 m² with minimum dimension 3.5 m; "
            "upper floor: 10 m² balcony (minimum depth 2.4 m), or access to "
            "common open space with amenities of at least 15 m² per dwelling. "
            "Secluded private open space must be behind the front building line."
        ),
        "GFA": (
            "No numeric GFA/FAR control identified in the reviewed LEP/DCP "
            "residential controls. Uralla LEP 2012 clause 4.4 (Floor space "
            "ratio) is marked [Not adopted]. DCP Table 3.1 is minimum site "
            "area per dwelling/site-cover guidance, not a GFA limit."
        ),
        "Primary Setback": (
            "DCP Table 3.2: at least the average setback of the two adjoining "
            "dwelling houses within 40 m of the subject lot; if there are not "
            "two dwelling houses within 40 m, minimum 6 m from the primary "
            "street frontage."
        ),
        "Side Setback": (
            "DCP Table 3.2: 900 mm for walls less than 3.5 m high. For walls "
            "equal to or greater than 3.5 m, as per the NSW Codes SEPP. "
            "A conditional build-to-boundary option is available subject to "
            "the DCP requirements for wall height, fire rating, windows, "
            "boundary length and overshadowing."
        ),
        "Rear Setback": (
            "DCP Table 3.2: 1.5 m for walls less than 3.5 m high; for walls "
            "equal to or greater than 3.5 m, 2.4 m plus 0.5 m for each metre "
            "the wall is over 3.5 m. Conditional build-to-boundary provisions "
            "also apply."
        ),
        "Secondary Setback": (
            "DCP Table 3.2: secondary street frontage setback, where applicable, "
            "is as per the NSW Codes SEPP. The DCP table does not state a "
            "separate numeric distance for RU5."
        ),
    },
    "R2": {
        "Minimum Lot Area": (
            "DCP Table 3.1 minimum site area per dwelling: "
            "Small (<55 m²): 182 m²; Medium (55–84 m²): 280 m²; "
            "Large (85–125 m²): 406 m². Extra Large (>125 m²): "
            "the table specifies <30% site cover (no numeric minimum site area "
            "is given for this row). This is a dwelling density control, not "
            "the LEP subdivision minimum lot size."
        ),
        "Open Space": (
            "DCP Table 3.3 landscaped area per ground-floor dwelling: 60 m² "
            "for all listed dwelling-size bands. For upper-floor dwellings: "
            "Small 50 m²; Medium 90 m²; Large 125 m²; Extra Large 150 m². "
            "Table 3.4 secluded private open space: ground floor 30 m² with "
            "minimum dimension 4.5 m, behind the front building line; upper "
            "floor: not applicable."
        ),
        "GFA": (
            "No numeric GFA/FAR control identified in the reviewed LEP/DCP "
            "residential controls. Uralla LEP 2012 clause 4.4 (Floor space "
            "ratio) is marked [Not adopted]. DCP Table 3.1 is minimum site "
            "area per dwelling/site-cover guidance, not a GFA limit."
        ),
        "Primary Setback": (
            "DCP Table 3.2: at least the average setback of the two adjoining "
            "dwelling houses within 40 m of the subject lot; if there are not "
            "two dwelling houses within 40 m, minimum 8 m from the primary "
            "street frontage."
        ),
        "Side Setback": (
            "DCP Table 3.2: 1.6 m for walls less than 3.5 m high. For walls "
            "greater than 3.5 m, as per the NSW Codes SEPP."
        ),
        "Rear Setback": (
            "DCP Table 3.2: 3.2 m for walls less than 3.5 m high; for walls "
            "greater than 3.5 m, 3.2 m plus 0.5 m for each metre the wall is "
            "over 3.5 m."
        ),
        "Secondary Setback": (
            "DCP Table 3.2: minimum 6 m from a secondary street frontage, "
            "where applicable."
        ),
    },
}

# DCP Chapter 4.7 applies to RU1, RU2, R5, E3 and E4 rural dwellings.
# These are holding-boundary separation controls, not conventional street/side/rear
# setbacks; the same minimum applies to any boundary of the holding.
RURAL_DCP = {
    "RU1": {
        "Minimum Lot Area": "The LEP minimum subdivision lot size is determined by the property's Lot Size Map (LEP clause 4.1). The DCP also requires the dwelling/right-to-build proposal to satisfy the LEP land-size or existing-holding provisions. The supplied zoning GeoPackage does not include the Lot Size Map, so no parcel-specific minimum area can be stated.",
        "Open Space": "No numeric open-space standard is specified in DCP clause 4.7 for rural dwellings. Site-specific landscape, biodiversity, bushfire, wastewater and other constraints still require assessment.",
        "GFA": "No numeric GFA/FAR control identified in the reviewed LEP: clause 4.4 (Floor space ratio) is [Not adopted].",
        "Primary Setback": "DCP clause 4.7: a rural dwelling may not be within 50 m of any boundary of the holding. This is a holding-boundary separation rule, not a separate street-frontage measurement.",
        "Side Setback": "DCP clause 4.7: the dwelling may not be within 50 m of any boundary of the holding. This is not expressed as a separate side-boundary rule.",
        "Rear Setback": "DCP clause 4.7: the dwelling may not be within 50 m of any boundary of the holding. This is not expressed as a separate rear-boundary rule.",
        "Secondary Setback": "DCP clause 4.7: the 50 m separation applies to any boundary of the holding, including a secondary-road boundary; the DCP does not give a separate corner-lot distance.",
    },
    "RU2": {
        "Minimum Lot Area": "The LEP minimum subdivision lot size is determined by the property's Lot Size Map (LEP clause 4.1). The DCP also requires the dwelling/right-to-build proposal to satisfy the LEP land-size or existing-holding provisions. The supplied zoning GeoPackage does not include the Lot Size Map, so no parcel-specific minimum area can be stated.",
        "Open Space": "No numeric open-space standard is specified in DCP clause 4.7 for rural dwellings. Site-specific landscape, biodiversity, bushfire, wastewater and other constraints still require assessment.",
        "GFA": "No numeric GFA/FAR control identified in the reviewed LEP: clause 4.4 (Floor space ratio) is [Not adopted].",
        "Primary Setback": "DCP clause 4.7: a rural dwelling may not be within 50 m of any boundary of the holding. This is a holding-boundary separation rule, not a separate street-frontage measurement.",
        "Side Setback": "DCP clause 4.7: the dwelling may not be within 50 m of any boundary of the holding. This is not expressed as a separate side-boundary rule.",
        "Rear Setback": "DCP clause 4.7: the dwelling may not be within 50 m of any boundary of the holding. This is not expressed as a separate rear-boundary rule.",
        "Secondary Setback": "DCP clause 4.7: the 50 m separation applies to any boundary of the holding, including a secondary-road boundary; the DCP does not give a separate corner-lot distance.",
    },
    "R5": {
        "Minimum Lot Area": "The LEP minimum subdivision lot size is determined by the property's Lot Size Map (LEP clause 4.1). The supplied zoning GeoPackage does not include the Lot Size Map, so a parcel-specific minimum area cannot be calculated from the zoning layer alone.",
        "Open Space": "DCP Tables 3.3 and 3.4 list 'No minimum' for R5 landscaped area and secluded private open space. Other site-specific DCP and environmental constraints may still apply.",
        "GFA": "No numeric GFA/FAR control identified in the reviewed LEP: clause 4.4 (Floor space ratio) is [Not adopted].",
        "Primary Setback": "DCP clause 4.7: a dwelling may not be within 25 m of any boundary of the holding. This is a holding-boundary separation rule, not a separate street-frontage measurement.",
        "Side Setback": "DCP clause 4.7: the dwelling may not be within 25 m of any boundary of the holding. This is not expressed as a separate side-boundary rule.",
        "Rear Setback": "DCP clause 4.7: the dwelling may not be within 25 m of any boundary of the holding. This is not expressed as a separate rear-boundary rule.",
        "Secondary Setback": "DCP clause 4.7: the 25 m separation applies to any boundary of the holding, including a secondary-road boundary; the DCP does not give a separate corner-lot distance.",
    },
    "E3": {
        "Minimum Lot Area": "The LEP minimum subdivision lot size is determined by the property's Lot Size Map (LEP clause 4.1), where applicable. The supplied zoning GeoPackage does not include the Lot Size Map.",
        "Open Space": "No numeric open-space standard is specified for an E3 rural dwelling in DCP clause 4.7.",
        "GFA": "No numeric GFA/FAR control identified in the reviewed LEP: clause 4.4 (Floor space ratio) is [Not adopted].",
        "Primary Setback": "DCP clause 4.7: a dwelling may not be within 25 m of any boundary of the holding.",
        "Side Setback": "DCP clause 4.7: a dwelling may not be within 25 m of any boundary of the holding.",
        "Rear Setback": "DCP clause 4.7: a dwelling may not be within 25 m of any boundary of the holding.",
        "Secondary Setback": "DCP clause 4.7: the 25 m separation applies to any boundary of the holding; no separate corner-lot distance is stated.",
    },
    "E4": {
        "Minimum Lot Area": "The LEP minimum subdivision lot size is determined by the property's Lot Size Map (LEP clause 4.1), where applicable. The supplied zoning GeoPackage does not include the Lot Size Map.",
        "Open Space": "No numeric open-space standard is specified for an E4 rural dwelling in DCP clause 4.7.",
        "GFA": "No numeric GFA/FAR control identified in the reviewed LEP: clause 4.4 (Floor space ratio) is [Not adopted].",
        "Primary Setback": "DCP clause 4.7: a dwelling may not be within 25 m of any boundary of the holding.",
        "Side Setback": "DCP clause 4.7: a dwelling may not be within 25 m of any boundary of the holding.",
        "Rear Setback": "DCP clause 4.7: a dwelling may not be within 25 m of any boundary of the holding.",
        "Secondary Setback": "DCP clause 4.7: the 25 m separation applies to any boundary of the holding; no separate corner-lot distance is stated.",
    },
}

DCP_SOURCE = {
    "title": "Uralla Shire Council Development Control Plan (v29.01.2021, amended March 2021)",
    "chapter": "Chapter 3, clauses 3.5–3.8; Tables 3.1–3.4",
    "url": DCP_URL,
}
LEP_SOURCE = {
    "title": "Uralla Local Environmental Plan 2012",
    "chapter": "Clause 4.1 (minimum subdivision lot size); clause 4.4 (floor space ratio)",
    "url": LEP_URL,
}

def _read_workbook_rules():
    return pd.read_excel(RULES_FILE, sheet_name="Rules", header=0).fillna("")

def get_zones():
    try:
        df = pd.read_excel(RULES_FILE, sheet_name="Zones", header=0).fillna("")
        rows = []
        for _, row in df.iterrows():
            code = str(row.iloc[0]).strip()
            name = str(row.iloc[1]).strip() if len(row) > 1 else ""
            if code and code.lower() != "nan" and code.lower() != "zone":
                rows.append({"code": code, "name": name})
        return rows
    except Exception:
        return []

def get_rules(zone_code):
    code = str(zone_code or "").strip().upper()
    if not code:
        return {"ok": False, "error": "No zone code was supplied."}

    # Official DCP controls take precedence over the user's summary workbook
    # for the residential zones covered by Chapter 3.
    if code in OFFICIAL_DCP:
        controls = [
            {"label": label, "value": OFFICIAL_DCP[code][label]}
            for label in REPORT_LABELS
        ]
        return {
            "ok": True,
            "zone_code": code,
            "controls": controls,
            "sources": [DCP_SOURCE, LEP_SOURCE],
            "note": (
                "Official council DCP/LEP text is used in preference to the "
                "summary workbook where it is available. Controls may be "
                "conditional; see the source clauses and Codes SEPP references."
            ),
            "workbook_review": (
                "The supplied workbook's R1 row is blank. Its R2/RU5 entries "
                "are summaries; the report uses the official DCP wording and "
                "adds omitted distinctions (ground/upper floor, wall height, "
                "adjoining setbacks and conditional boundary build-to)."
            ) if code == "R1" else (
                "The supplied workbook was cross-checked against the official "
                "DCP. The official DCP wording is used for this zone."
            ),
        }

    if code in RURAL_DCP:
        controls = [
            {"label": label, "value": RURAL_DCP[code][label]}
            for label in REPORT_LABELS
        ]
        return {
            "ok": True,
            "zone_code": code,
            "controls": controls,
            "sources": [DCP_SOURCE, LEP_SOURCE],
            "note": (
                "Official DCP rural dwelling controls (Chapter 4.7) and LEP "
                "references are used. The 50 m/25 m controls are measured "
                "from any boundary of the holding, not conventional front/side/"
                "rear setback categories."
            ),
            "workbook_review": (
                "The workbook's RU1 50 m and R5 25 m entries are supported by "
                "DCP clause 4.7. RU2's missing 50 m entry has been filled from "
                "the same clause. The app does not invent a Lot Size Map value."
            ),
        }

    # For zones outside the DCP Chapter 3 residential scope, retain workbook
    # entries only where they are actually present. Never invent a control.
    try:
        df = _read_workbook_rules()
        zone_col = next((c for c in df.columns if str(c).strip().upper() == "ZONE"), None)
        if zone_col is None:
            return {"ok": False, "error": "The Rules sheet has no ZONE column."}
        match = df[df[zone_col].astype(str).str.strip().str.upper() == code]
        row = match.iloc[0] if not match.empty else None
        source_cols = {
            "Minimum Lot Area": "MIN. LOT AREA",
            "Open Space": "OPEN SPACE",
            "GFA": "GROSS STRUCTURE AREA OR SIMILAR",
            "Primary Setback": "PRIMARY ROAD SETBACK",
            "Side Setback": "SIDE SETBACK",
            "Rear Setback": "REAR SETBACK",
            "Secondary Setback": "SECONDARY ROAD SETBACK",
        }
        controls = []
        for label in REPORT_LABELS:
            value = ""
            if row is not None and source_cols[label] in df.columns:
                value = str(row.get(source_cols[label], "")).strip()
                if value.lower() in ("nan", "none"):
                    value = ""
            controls.append({
                "label": label,
                "value": value or "Not specified in the supplied workbook or the reviewed residential DCP tables.",
            })
        return {
            "ok": True,
            "zone_code": code,
            "controls": controls,
            "sources": [LEP_SOURCE],
            "note": (
                "The residential DCP Chapter 3 applies to R1, R2 and RU5. "
                "For this zone, the supplied workbook is shown only where it "
                "contains an entry; missing values are not inferred."
            ),
            "workbook_review": "No official Chapter 3 residential control set has been applied to this zone.",
        }
    except Exception as exc:
        return {"ok": False, "zone_code": code,
                "error": f"Could not read the supplied rules workbook: {exc}"}
