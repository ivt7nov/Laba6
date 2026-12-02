from flask import Blueprint, request, jsonify
from app.services.auth.auth import verify_user, users_by_user_name, generate_user
from app.schemas.auth import LoginRequest, RegistrationRequest
from pydantic import ValidationError

bp = Blueprint("auth", __name__)

@bp.post("/login")
def login():
    try:
        data = LoginRequest(**(request.get_json(silent=True) or {}))
    except ValidationError as e:
        return jsonify({"status": "error", "message": "Помилка валідації", "errors": e.errors()}), 400

    user = verify_user(data.username, data.password)
    if user is None:
        return jsonify({"status": "error", "message": "Невірний логін або пароль"}), 401
    return jsonify({"status": "ok", "data": user}), 200

@bp.post("/registration")
def register():
    try:
        data = RegistrationRequest(**(request.get_json(silent=True) or {}))
    except ValidationError as e:
        return jsonify({"status": "error", "message": "Помилка валідації", "errors": e.errors()}), 400

    user = users_by_user_name(data.username)
    if user is not None:
        return jsonify({"status": "error", "message": "Користувач з таким логіном уже існує"}), 409

    new_user = generate_user(data.username, data.password)
    return jsonify({"status": "ok", "data": new_user}), 201