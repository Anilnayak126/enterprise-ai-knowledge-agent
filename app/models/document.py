from  datetime import datetime

from sqlalchemy import DateTime, Integer, String,func
from sqlalchemy.orm import Mapped,mapped_column

from app.core.database import Base



class Document(Base):
    __tablename__ = "documents"

    id : Mapped[int] = mapped_column(

        Integer,
        primary_key=True,
        index=True
    )

    department : Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    filename: Mapped[str] =  mapped_column(
         String(255),
         nullable=False,
    )

    file_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    storage_key: Mapped[str] =  mapped_column(
        String(500),
        unique=True,
        nullable=False,
    )

    status :  Mapped[str] = mapped_column(
        String(50),
        default='uploaded',
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
