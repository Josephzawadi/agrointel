from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app import db
from app.models.crop_model import Crop
from app.models.farm_model import Farm

crop_bp = Blueprint(
    "crop",
    __name__,
    url_prefix="/api/crops"
)


@crop_bp.route("/", methods=["POST"])
@jwt_required()
def create_crop():

    current_user = get_jwt_identity()

    data = request.get_json()

    farm = Farm.query.filter_by(
        id=data.get("farm_id"),
        user_id=current_user
    ).first()

    if not farm:
        return jsonify({
            "error": "Farm not found"
        }), 404

    crop = Crop(
        crop_name=data.get("crop_name"),
        variety=data.get("variety"),
        planting_date=data.get("planting_date"),
        expected_harvest_date=data.get("expected_harvest_date"),
        farm_id=data.get("farm_id")
    )

    db.session.add(crop)
    db.session.commit()

    return jsonify({
        "message": "Crop created successfully",
        "crop": crop.to_dict()
    }), 201


@crop_bp.route("/", methods=["GET"])
@jwt_required()
def get_crops():

    current_user = get_jwt_identity()

    farms = Farm.query.filter_by(
        user_id=current_user
    ).all()

    farm_ids = [farm.id for farm in farms]

    crops = Crop.query.filter(
        Crop.farm_id.in_(farm_ids)
    ).all()

    return jsonify([
        crop.to_dict() for crop in crops
    ])