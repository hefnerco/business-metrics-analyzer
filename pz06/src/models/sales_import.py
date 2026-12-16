from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from src.database import Base


class SalesImport(Base):
    __tablename__ = "sales_imports"

    month: Mapped[str] = mapped_column(String(7), primary_key=True)
    checksum: Mapped[str] = mapped_column(String(64))
    row_count: Mapped[int]
