from sqlalchemy import Column, Integer, String, TIMESTAMP, DECIMAL, ForeignKey
from sqlalchemy.orm import DeclarativeBase, relationship
from sqlalchemy.sql import func

class Base(DeclarativeBase):
    pass


class Customer(Base):
    __tablename__ = "customers"
    
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)
    created_at = Column(TIMESTAMP, server_default=func.now())
    purchases = relationship("Purchase", back_populates="customer")

    def __repr__(self):
        return f"Customer(id={self.id}, name='{self.name}', email='{self.email}', created_at='{self.created_at}')"


class Purchase(Base):
    __tablename__ = "purchases"
    
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.id"))
    product_name = Column(String)
    amount = Column(DECIMAL)
    purchase_date = Column(TIMESTAMP, server_default=func.now() )
    customer = relationship("Customer", back_populates="purchases")

    def __repr__(self):
        return f"Purchase(id={self.id}, customer_id={self.customer_id}, product_name='{self.product_name}', amount={self.amount}, purchase_date='{self.purchase_date}')"
