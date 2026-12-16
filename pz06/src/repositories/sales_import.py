from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.dialects.sqlite import insert as sqlite_insert

from src.models.sales_import import SalesImport


class SalesImportRepository:
    def __init__(self, session):
        self.session = session

    def claim(self, month: str, checksum: str, row_count: int) -> bool:
        insert = pg_insert if self.session.get_bind().dialect.name == "postgresql" else sqlite_insert
        statement = insert(SalesImport).values(
            month=month, checksum=checksum, row_count=row_count,
        ).on_conflict_do_nothing(index_elements=[SalesImport.month]).returning(SalesImport.month)
        return self.session.scalar(statement) is not None

    def get(self, month: str) -> SalesImport:
        return self.session.get_one(SalesImport, month)
