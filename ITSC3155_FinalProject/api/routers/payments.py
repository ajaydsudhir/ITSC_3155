from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session
from starlette import status

from ..controllers import payments as controller
from ..schemas.payments import PaymentSchema, PaymentCreate, PaymentUpdate
from ..dependencies.database import get_db

router = APIRouter(
    tags=['Payments'],
    prefix='/payments'
)


@router.post('/', response_model=PaymentCreate)
def create_payment(request: PaymentCreate, db: Session = Depends(get_db)):
    return controller.create(db=db, request=request)

@router.get("/", response_model=list[PaymentSchema])
def real_all_payments(db: Session = Depends(get_db)):
    return controller.read_all(db)

@router.get("/{payment_id}", response_model=PaymentSchema)
def read_one_payment(payment_id: int, db: Session = Depends(get_db)):
    return controller.read_one(db, payment_id=payment_id)

@router.put("/{payment_id}", response_model=PaymentSchema)
def update_payment(payment_id: int, request: PaymentUpdate, db: Session = Depends(get_db)):
    return controller.update(db=db, payment_id=payment_id, request=request)

@router.delete("/{payment_id}")
def delete_payment(payment_id: int, db: Session = Depends(get_db)):
    return controller.delete(db, payment_id=payment_id)

@router.get("/revenue")
def calculate_revenue(start_date: str, end_date: str, db: Session = Depends(get_db)):
    return controller.calculate_total_revenue(db=db, start_date=start_date, end_date=end_date)
