import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, VARCHAR, DateTime, Text
from sqlalchemy.sql import func
from app.db.session import Base

class Card(Base):
    __tablename__ = "cards"

    id = Column(Integer, primary_key=True)
    board_id = Column(Integer, ForeignKey("boards.id"))
    list_id = Column(Integer, ForeignKey("lists.id"))
    title = Column(VARCHAR(80))
    description = Column(Text)
    due_date = Column(DateTime)
    user_id = Column(ForeignKey('users.id'))
    created_at = Column(DateTime, server_default=func.now()) 
    #default = func.now, añade automaticamente la fecha del sistema solo cuando se crea una card
    updated_at = Column(DateTime, onupdate=func.now())
    #onupdate = func.now, añade automaticamente la fecha del sistema cuando se actualiza una card