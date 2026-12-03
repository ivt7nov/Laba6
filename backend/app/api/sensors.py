from flask import Blueprint, jsonify, request
from app.db.sensors import (
    sensors_all,
    get_all_measurements_by_sensor,
    get_measurement_by_sensor_from_to,
    sensors_by_location,
)

bp = Blueprint("sensors", __name__)

@bp.get("/all")
def all_sensors():
    return jsonify({"data": sensors_all()}), 200

@bp.get("/all/location/<int:location_id>")
def all_sensors_by_location(location_id):
    return jsonify({"data": sensors_by_location(location_id)}), 200

@bp.get("/sensor")
def measurement_by_sensor_from_to():
    sensor_id = request.args.get("sensor_id", type=int)
    time_from = request.args.get("time_from")
    time_to = request.args.get("time_to")
    return jsonify({"data": get_measurement_by_sensor_from_to(sensor_id, time_from, time_to)}), 200

@bp.get("/sensor/<int:sensor_id>")
def measurements_by_sensor(sensor_id):
    data = get_all_measurements_by_sensor(sensor_id)
    if not data:
        return jsonify({"error": "No measurements for this sensor"}), 404
    return jsonify({"data": data}), 200
