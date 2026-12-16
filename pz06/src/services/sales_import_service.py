import hashlib
import json

from src.domain.exceptions import ConflictError, ValidationError
from src.domain.rules import validate_month
from src.schemas.sale import SaleCreate
from src.services.sale_service import SaleService


class SalesImportService(SaleService):
    def import_month(self, month: str, rows: list[SaleCreate]) -> dict[str, int | bool]:
        validate_month(month)
        if any(row.month != month for row in rows):
            raise ValidationError("Все продажи должны относиться к месяцу импорта", "month")

        normalized = []
        for row in rows:
            data = row.model_dump(mode="json")
            data.update(revenue=f"{row.revenue:.2f}", cost=f"{row.cost:.2f}")
            normalized.append(json.dumps(data, sort_keys=True))
        checksum = hashlib.sha256("\n".join(sorted(normalized)).encode()).hexdigest()

        with self.uow:
            if self.uow.sales_imports.claim(month, checksum, len(rows)):
                for row in rows:
                    self._add(row)
                return {"imported": len(rows), "repeated": False}

            previous = self.uow.sales_imports.get(month)
            if previous.checksum != checksum:
                raise ConflictError("За этот месяц уже импортирован другой набор продаж")
            return {"imported": previous.row_count, "repeated": True}
