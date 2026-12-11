from flask import Flask, jsonify, render_template, request
import requests
from modules.uralla_data import get_zones, get_rules
from modules.zoning_detector import detect_zone

app = Flask(__name__)
APP_NAME = "BuildCheck – Uralla Shire"

@app.route("/")
def index():
    return render_template("index.html", app_name=APP_NAME)

@app.route("/api/health")
def health():
    return jsonify({"status": "online", "application": APP_NAME})

@app.route("/api/zones")
def zones():
    return jsonify({"ok": True, "zones": get_zones()})

@app.route("/api/rules/<zone_code>")
def rules(zone_code):
    result = get_rules(zone_code)
    return jsonify(result), (200 if result.get("ok") else 404)

@app.route("/api/address/geocode", methods=["POST"])
def address_geocode():
    """Convert a typed Uralla Shire address into coordinates automatically.

    Uses the free OpenStreetMap Nominatim geocoder. The address is scoped to
    Australia and the Uralla NSW locality; users do not need to enter lat/lng.
    """
    payload = request.get_json(silent=True) or {}
    address = (payload.get("address") or "").strip()
    if len(address) < 4:
        return jsonify({"ok": False, "error": "Enter a complete property address."}), 400

    query = address if "uralla" in address.lower() or "nsw" in address.lower() else f"{address}, Uralla NSW, Australia"
    try:
        response = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={"q": query, "format": "jsonv2", "limit": 5,
                    "countrycodes": "au", "addressdetails": 1},
            headers={"User-Agent": "BuildCheck-Uralla/1.0 (local property feasibility app)"},
            timeout=15,
        )
        response.raise_for_status()
        matches = response.json()
    except requests.RequestException:
        return jsonify({"ok": False, "error": "Address lookup service is temporarily unavailable. Please try again, or click the map to place the property."}), 502

    if not matches:
        return jsonify({"ok": False, "error": "Address not found. Try adding the street number and street name, or click the map to place the property."}), 404

    match = matches[0]
    return jsonify({"ok": True, "lat": float(match["lat"]), "lng": float(match["lon"]),
                    "display_name": match.get("display_name", query),
                    "alternatives": len(matches), "geocoder": "OpenStreetMap Nominatim"})

@app.route("/api/address/reverse-geocode", methods=["POST"])
def address_reverse_geocode():
    """Convert a clicked map coordinate into a readable address for the search box."""
    payload = request.get_json(silent=True) or {}
    try:
        lat, lng = float(payload["lat"]), float(payload["lng"])
        if not (-90 <= lat <= 90 and -180 <= lng <= 180):
            raise ValueError("Coordinates are outside valid ranges.")
    except (KeyError, TypeError, ValueError):
        return jsonify({"ok": False, "error": "Valid map coordinates are required."}), 400

    try:
        response = requests.get(
            "https://nominatim.openstreetmap.org/reverse",
            params={"lat": lat, "lon": lng, "format": "jsonv2", "addressdetails": 1},
            headers={"User-Agent": "BuildCheck-Uralla/1.0 (local property feasibility app)"},
            timeout=15,
        )
        response.raise_for_status()
        result = response.json()
    except requests.RequestException:
        return jsonify({"ok": False, "error": "Reverse address lookup is temporarily unavailable."}), 502

    display_name = (result.get("display_name") or "").strip()
    if not display_name:
        return jsonify({"ok": False, "error": "No nearby street address was found for this map point."}), 404

    return jsonify({"ok": True, "display_name": display_name,
                    "lat": lat, "lng": lng, "geocoder": "OpenStreetMap Nominatim"})


@app.route("/api/zoning/lookup", methods=["POST"])
def zoning_lookup():
    payload = request.get_json(silent=True) or {}
    try:
        lat, lng = float(payload["lat"]), float(payload["lng"])
    except (KeyError, TypeError, ValueError):
        return jsonify({"ok": False, "error": "Valid latitude and longitude are required."}), 400
    result = detect_zone(lat, lng)
    if result.get("ok"):
        result["rules"] = get_rules(result["zone_code"])
    return jsonify(result), (200 if result.get("ok") else 404)

if __name__ == "__main__":
    print(f"{APP_NAME} is starting at http://127.0.0.1:5000/")
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)
