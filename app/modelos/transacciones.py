from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from app.modelos.facturas import Factura


class TransaccionBase(SQLModel):
    cantidad: int
    vr_unitario: float
    descripcion: str
    factura_id: int = Field(foreign_key="factura.id", ondelete="CASCADE")


class TransaccionCrear(TransaccionBase):
    pass


class TransaccionEditar(TransaccionBase):
    pass


class Transaccion(TransaccionBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    factura: Optional["Factura"] = Relationship(back_populates="transacciones")
