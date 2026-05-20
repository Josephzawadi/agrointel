from app import db
from datetime import datetime


class Crop(db.Model):

    __tablename__ = "crops"

    id = db.Column(db.Integer, primary_key=True)

    crop_name = db.Column(db.String(120), nullable=False)

    variety = db.Column(db.String(120))

    planting_date = db.Column(db.Date)

    expected_harvest_date = db.Column(db.Date)

    status = db.Column(db.String(50), default="active")

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    farm_id = db.Column(
        db.Integer,
        db.ForeignKey("farms.id"),
        nullable=False
    )

    def to_dict(self):

        return {
            "id": self.id,
            "crop_name": self.crop_name,
            "variety": self.variety,
            "planting_date": self.planting_date,
            "expected_harvest_date": self.expected_harvest_date,
            "status": self.status,
            "farm_id": self.farm_id
        }