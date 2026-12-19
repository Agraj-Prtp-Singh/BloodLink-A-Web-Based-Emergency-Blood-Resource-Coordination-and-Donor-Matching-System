from app.db.session import engine, Base

from app.models import User, DonorProfile


def init_db():
    Base.metadata.create_all(bind=engine)
    print("BloodLink database tables created successfully!")


if __name__ == "__main__":
    init_db()