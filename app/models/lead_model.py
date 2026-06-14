from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.config import DATABASE_URL

Base = declarative_base()

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)

class Lead(Base):

    __tablename__ = "leads"

    id = Column(Integer, primary_key=True)

    # Customer details
    name = Column(String)
    phone = Column(String)
    email = Column(String)

    # Property details
    location = Column(String)
    property_type = Column(String)
    budget = Column(String)
    timeline = Column(String)

    category = Column(String)

    # Conversation tracking
    current_step = Column(String, default="name")


Base.metadata.create_all(engine)