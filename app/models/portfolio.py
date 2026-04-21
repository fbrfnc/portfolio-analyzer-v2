# app/models/portfolio.py
from sqlalchemy import Column, Integer, String, Float, Text
from app.data.database import Base
import json
from datetime import date

class PositionDB(Base):
    __tablename__ = "positions"

    id = Column(Integer, primary_key=True, index=True)
    ticker = Column(String, index=True)                    # Ticker o ISIN
    name = Column(String, nullable=False)
    asset_type = Column(String, nullable=False)            # Azione | ETF | Fondo
    quantity = Column(Float, nullable=False)
    cost_basis = Column(Float, nullable=False)             # € o valuta posizione
    currency = Column(String, default="EUR")
    category = Column(String, nullable=True)
    commissions = Column(Float, default=0.0)
    purchase_dates = Column(Text, default="[]")            # JSON list of dates

    def get_purchase_dates(self):
        return json.loads(self.purchase_dates or "[]")

    def set_purchase_dates(self, dates_list):
        self.purchase_dates = json.dumps(dates_list)