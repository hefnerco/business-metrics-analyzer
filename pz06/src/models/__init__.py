from .user import User
from .product import Product
from .sale import Sale
from .metric_setting import MetricSetting
from .kpi import Kpi
from .report import Report
from .sales_import import SalesImport
__all__ = ['User','Product','Sale','MetricSetting','Kpi','Report']
# Название из методички; сохраняем таблицу kpi из ПЗ5.
KpiMetric = Kpi
