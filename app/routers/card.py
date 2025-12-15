from fastapi import Depends, HTTPException, status, APIRouter
from app.models.card import Card
from sqlalchemy.orm import Session
from .auth import get_db #funcion de jesus de conexion a la BD
from app.schemas.card import CardCreate, CardRead, CardUpdate
from app.models.user import User
from app.auth.jwt_handler import decode_token #funcion de jesus
from app.models.board import Board
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer


router = APIRouter(prefix="/card" # Prefijo base para todos los endpoints de este archivo
                   , tags=["Card"]) 


security = HTTPBearer()
#obtener el usuario apartir del JWT

def get_current_from_header(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
    ):

    token = credentials.credentials  # ← SOLO el token, sin "Bearer"
    print("TOKEN RECIBIDO:", token)

    #try:
    payload = decode_token(token)
    print("PAYLOAD:", payload)
    user_id = payload.get("user_id")
    #except:
    #    raise HTTPException(
    #        status_code=status.HTTP_401_UNAUTHORIZED,
    #        detail="Token inválido o expirado"
    #    )

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario no encontrado"
        )

    return user




@router.post("/", response_model=CardRead)
def create_card(data: CardCreate,
                db: Session = Depends(get_db), 
                current_user: User = Depends(get_current_from_header)):
    """endpoint para crear una tarjeta"""
    card_instance = Card(
        board_id=data.board_id,
        list_id=data.list_id,
        title=data.title,
        description=data.description,
        due_date=data.due_date,
        user_id=current_user.id
    )

    db.add(card_instance)
    db.commit()
    db.refresh(card_instance)
    return card_instance



@router.get("/", response_model=list[CardRead])
def get_cards_board(board_id:int, db: Session = Depends(get_db), current_user: User = Depends(get_current_from_header)):
    """listar tarjetas por tablero"""
    board = db.query(Board).filter(Board.id == board_id).first()

    if not board:
        raise HTTPException(status_code=404, detail="Board not found")

    elif board.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="No tienes permiso para este tablero")
    
    card_instances = db.query(Card).filter(Card.board_id==board_id).all()
    
    return card_instances

@router.get("/{id}", response_model=CardRead)
def get_card(id: int,
             board_id: int,
             db: Session = Depends(get_db),
             current_user: User = Depends(get_current_from_header)
             ):
    """ver una tarjeta en detalle"""
    board = db.query(Board).filter(Board.id == board_id).first()

    if not board:
        raise HTTPException(status_code=404, detail="Board not found")

    elif board.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="No tienes permiso para este tablero")

    card_instance = db.query(Card).filter(Card.id==id, Card.board_id==board_id).first()

    if not card_instance:
        raise HTTPException(status_code=404, detail="card not found")

    return card_instance

@router.patch("/{id}", response_model=CardRead)
def update_card(
    id: int, 
    board_id:int,
    data: CardUpdate, 
    db: Session = Depends(get_db), 
    current_user: User = Depends(get_current_from_header)
    ):
    """actulizar una tarjeta"""

    card_instance = db.query(Card).filter(Card.id==id, Card.board_id==board_id).first()
    if not card_instance:
        raise HTTPException(status_code=404, detail="Card not found")
    
    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(card_instance, key,value)

    db.commit()
    db.refresh(card_instance)

    return card_instance

@router.delete("/{id}")
def delete_card(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_from_header)
):
    """borrar una tarjeta"""
    card = db.query(Card).filter(
        Card.id == id,
        Card.user_id == current_user.id
    ).first()

    if not card:
        raise HTTPException(status_code=404, detail="Card not found")

    db.delete(card)
    db.commit()

    return {"message": "Card deleted"}