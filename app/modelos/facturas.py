from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List, TYPE_CHECKING

if TYPE_CHECKING:
    from app.modelos.clientes import Cliente
    from app.modelos.transacciones import Transaccion


class FacturaBase(SQLModel):
    fecha: datetime
    cliente_id: int = Field(foreign_key="cliente.id", ondelete="CASCADE")


class CrearFactura(SQLModel):
    fecha: datetime
    cliente_id: int  


class EditarFactura(SQLModel):
    fecha: datetime
    cliente_id: int


class Factura(FacturaBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    
    cliente: Optional["Cliente"] = Relationship(back_populates="facturas")
    transacciones: List["Transaccion"] = Relationship(back_populates="factura")
