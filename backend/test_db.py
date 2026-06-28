import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from db.database import SessionLocal, engine
from db.models import Customer, Base

# Create tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()
customers = db.query(Customer).all()
print(f"✓ Database connected. Customers: {len(customers)}")
db.close()
