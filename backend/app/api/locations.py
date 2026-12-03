from flask import Blueprint, jsonify
from app.db.locations import location_all

bp = Blueprint("locations", __name__)

@bp.get("/all")
def get_locations():
    return jsonify({"data": location_all()}), 200
