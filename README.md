# fencec

Zero-config, stdlib-only NFZ and geofence compiler for MAVLink (`.fence`) and ArduPilot onboard Lua scripts.

## Usage

```bash
# Emit QGC WPL 110 exclusion fence (.fence)
fencec examples/sample_nfz.geojson --bbox -79.42,43.63,-79.35,43.68 --format fence -o mission.fence

# Emit ArduPilot onboard Lua script
fencec examples/sample_nfz.geojson --bbox -79.42,43.63,-79.35,43.68 --format lua -o nfz_guard.lua

# Run without installing
python -m fencec examples/sample_nfz.geojson --bbox -79.42,43.63,-79.35,43.68 --format fence
```

## Development

```bash
pip install -e .
python -m unittest discover -s tests -v
```

## License

MIT
