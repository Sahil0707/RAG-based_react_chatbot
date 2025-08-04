from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Replace this with your actual Supabase connection string
DATABASE_URL = "postgresql://postgres.zxdmznxeygewduxftfyw:sahil0707@aws-0-ap-south-1.pooler.supabase.com:6543/postgres"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()