
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Date
from sqlalchemy.sql import func
from geoalchemy2 import Geography

from app.db.session import Base


class DonorProfile(Base):
    __tablename__ = "donor_profiles"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    blood_group = Column(String(3), nullable=False)

    is_available = Column(Boolean, default=True)

    last_donation_date = Column(Date, nullable=True)

    location = Column(
        Geography(geometry_type="POINT", srid=4326),
        nullable=True
    )

    last_updated = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
