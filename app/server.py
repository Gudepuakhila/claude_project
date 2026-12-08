from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory

from app.data import PROPERTIES
from app.filters import apply_filters, parse_filters

STATIC_DIR = Path(__file__).parent / "static"


def create_app(properties: list[dict] | None = None) -> Flask:
    app = Flask(__name__, static_folder=None)
    data = PROPERTIES if properties is None else properties

    @app.get("/")
    def index():
        return send_from_directory(STATIC_DIR, "index.html")

    @app.get("/static/<path:filename>")
    def static_files(filename: str):
        return send_from_directory(STATIC_DIR, filename)

    @app.get("/api/search")
    def search():
        try:
            amenities, types = parse_filters(request.args.get("amenities"), request.args.get("types"))
        except ValueError as exc:
            return jsonify(error=str(exc)), 400
        results = apply_filters(data, amenities, types)
        return jsonify(count=len(results), results=results)

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
