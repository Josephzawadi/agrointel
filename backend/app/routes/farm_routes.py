from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app import db
from app.models.farm_model import Farm

farm_bp = Blueprint(
    "farm",
    __name__,
    url_prefix="/api/farms"
)


@farm_bp.route("/", methods=["POST"])
@jwt_required()
def create_farm():

    current_user = get_jwt_identity()

    data = request.get_json()

    farm = Farm(
        farm_name=data.get("farm_name"),
        location=data.get("location"),
        size=data.get("size"),
        soil_type=data.get("soil_type"),
        user_id=current_user
    )

    db.session.add(farm)
    db.session.commit()

    return jsonify({
        "message": "Farm created successfully",
        "farm": farm.to_dict()
    }), 201


@farm_bp.route("/", methods=["GET"])
@jwt_required()
def get_farms():

    current_user = get_jwt_identity()

    farms = Farm.query.filter_by(
        user_id=current_user
    ).all()

    return jsonify([
        farm.to_dict() for farm in farms
    ])