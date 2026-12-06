from sqlalchemy.orm import declarative_base
from sqlalchemy import column, Integer, String, Text

Base = declarative_base()

class Review(Base):

    __tablename__ = "reviews"

    id = column(Integer, primary_key = True)
    filename = column(String)
    code = column(Text)
    result = column(Text)