from app.core.database import Base,engine

from app.models.document import Document 


def create_tables() -> None: 

    Base.metadata.create_all(bind=engine)
    print("Database tables are created successfully!!")


if __name__ == "__main__":
    create_tables()