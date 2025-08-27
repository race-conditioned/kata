# py: use sqlalchemy orm to define models, insert rows, and query data

from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    age = Column(Integer)
    city = Column(String)

    def __repr__(self):
        return f"<User(name={self.name}, age={self.age}, city={self.city})>"


def main():
    # Create SQLite in-memory DB + session
    engine = create_engine("sqlite:///:memory:", echo=False)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    # Insert users
    session.add_all([
        User(name="Alice", age=30, city="NY"),
        User(name="Bob", age=25, city="SF"),
        User(name="Charlie", age=35, city="LA"),
    ])
    session.commit()

    # Query users
    print("Users older than 28:")
    for user in session.query(User).filter(User.ag

