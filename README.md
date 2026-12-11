# BuildCheck – Uralla Shire (Flask starter)

This is a Flask + HTML + CSS + JavaScript project scaffold, not a Streamlit app. It includes the supplied Uralla zoning GeoPackage and house-rules workbook.

## Launch
1. Extract the ZIP.
2. Double-click `run_app.bat` on Windows. It installs the listed Python packages if missing, opens the browser, and starts Flask.
3. The local app is `http://127.0.0.1:5000/`.

You can also run manually from this folder:

```bash
python -m pip install -r requirements.txt
python app.py
```

## Project structure
- `app.py`: Flask routes and server.
- `templates/index.html`: page markup.
- `static/css/style.css`: styling.
- `static/js/app.js`: map interaction and API calls.
- `modules/zoning_detector.py`: point-in-polygon lookup against the supplied GeoPackage.
- `modules/uralla_data.py`: reads the supplied Excel workbook and returns only the seven requested report controls.
- `data/`: supplied GeoPackage and Excel workbook.
- `outputs/`: reserved for generated reports.

## Current functionality and limitations
- Click the map or enter latitude/longitude, then choose **Find zoning**.
- The API checks the point against the `nsw_zoning_updatedshp` layer and its `SYM_CODE` attribute.
- The matching zone's seven supplied workbook fields are displayed: Minimum Lot Area, Open Space, GFA/Gross Structure Area (source wording), Primary Setback, Side Setback, Rear Setback, Secondary Setback.
- Address text is currently a reference field only. Address geocoding, parcel boundary lookup, original Google Maps integration, AI modules, and PDF generation have not been carried over because the complete original Flask source project (including its modules and frontend assets) was not provided in the uploaded source ZIP. This scaffold deliberately does not pretend those features are already integrated.
- The supplied GeoPackage has 53 polygons and the `SYM_CODE` field. Confirm coverage and verify all detected zones against council mapping, especially near polygon boundaries.
- The workbook may have blank controls. These are shown as “Not supplied in workbook”; the app does not invent rules.
- Leaflet and OpenStreetMap tiles are loaded from the internet, so the map background requires an internet connection. The local Flask server itself runs on your computer.

This is a preliminary planning-screening tool, not a council determination or legal planning advice.
