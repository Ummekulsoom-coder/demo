from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

# Database connection
engine = create_engine(
    "mysql+mysqlconnector://root:12345@localhost/speaksmart",
    echo=True
)

Session = sessionmaker(bind=engine)
Base = declarative_base()

# ---------------- USERS TABLE ----------------
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)

    attempts = relationship("Attempt", back_populates="user")

# ---------------- ATTEMPTS TABLE ----------------
class Attempt(Base):
    __tablename__ = "attempts"

    id = Column(Integer, primary_key=True)
    scenario = Column(String(200), nullable=False)
    score = Column(Float)  # Score can be decimal

    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User", back_populates="attempts")

# Create tables
Base.metadata.create_all(engine)

