from pathlib import Path
import geopandas as gpd
from shapely.geometry import Point

BASE_DIR = Path(__file__).resolve().parents[1]
GPKG_FILE = BASE_DIR / "data" / "Zoning.gpkg"
LAYER_NAME = "nsw_zoning_updatedshp"

def detect_zone(lat: float, lng: float):
    if not (-90 <= lat <= 90 and -180 <= lng <= 180):
        return {"ok": False, "error": "Coordinates are outside valid latitude/longitude ranges."}
    try:
        zones = gpd.read_file(GPKG_FILE, layer=LAYER_NAME)
        if zones.crs is None:
            return {"ok": False, "error": "The zoning layer has no defined CRS."}
        zones = zones.to_crs("EPSG:4326")
        point = Point(lng, lat)
        hits = zones[zones.geometry.covers(point)]
        if hits.empty:
            # If a coordinate falls exactly on/near a boundary, return a clear no-match
            # rather than silently assigning a potentially incorrect zone.
            return {"ok": False, "error": "No zoning polygon contains this coordinate. Check the address/coordinates and zoning coverage."}
        codes = sorted(set(str(v).strip() for v in hits["SYM_CODE"].tolist()))
        return {"ok": True, "zone_code": codes[0], "possible_zone_codes": codes,
                "latitude": lat, "longitude": lng,
                "boundary_match_count": len(codes),
                "warning": "If multiple zones are returned, the point may be on a zone boundary; verify against council mapping." if len(codes) > 1 else "Verify the mapped location before relying on this result."}
    except Exception as exc:
        return {"ok": False, "error": f"Could not read zoning GeoPackage: {exc}"}
