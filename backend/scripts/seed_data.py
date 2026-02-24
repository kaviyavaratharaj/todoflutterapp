from app.core.security import hash_password
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.models.entities import Branch, Device, User, UserRole

Base.metadata.create_all(bind=engine)
db = SessionLocal()

if not db.query(Branch).count():
    branch = Branch(name="Main Supermarket", code="MAIN")
    db.add(branch)
    db.flush()
    admin = User(
        email="admin@supermarket.local",
        full_name="Platform Admin",
        hashed_password=hash_password("Admin@123"),
        role=UserRole.super_admin,
        branch_id=branch.id,
    )
    device = Device(
        device_id="TV-ENTRANCE-01",
        name="Entrance TV",
        location_hint="Front entrance",
        api_key="tv_seed_key_001",
        branch_id=branch.id,
    )
    db.add_all([admin, device])
    db.commit()
    print("Seed data inserted")
else:
    print("Data already exists")
