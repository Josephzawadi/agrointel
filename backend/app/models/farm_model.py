from app import db
from datetime import datetime


class Farm(db.Model):

    __tablename__ = "farms"

    id = db.Column(db.Integer, primary_key=True)

    farm_name = db.Column(db.String(120), nullable=False)

    location = db.Column(db.String(255), nullable=False)

    size = db.Column(db.Float)

    soil_type = db.Column(db.String(120))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    crops = db.relationship(
    "Crop",
    backref="farm",
    lazy=True
)

    def to_dict(self):

        return {
            "id": self.id,
            "farm_name": self.farm_name,
            "location": self.location,
            "size": self.size,
            "soil_type": self.soil_type,
            "user_id": self.user_id
        }