from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


engine = create_engine("postgresql://postgres:diyorbekdev123@localhost:5432/deliveryproject",
                       echo=True)

Base = declarative_base()
session = sessionmaker(bind=engine)
