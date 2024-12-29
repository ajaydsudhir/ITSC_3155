from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import func
from ..models.payments import Payment
from ..models.orders import Order
from sqlalchemy.exc import SQLAlchemyError


def create(db: Session, request):
    order = db.query(Order).filter(Order.id == request.order_id).first()
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,

        )
    existing_payment = db.query(Payment).filter(Payment.order_id == request.order_id).first()
    if existing_payment:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"A payment for order id {request.order_id} already exists."
        )
    valid_statuses = ["Pending", "Completed", "Failed"]
    if request.transaction_status not in valid_statuses:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Transaction status {request.transaction_status} is not valid. Must be one of {valid_statuses}."
        )

    new_payment = Payment(
        order_id=request.order_id,
        card_info=request.card_info,
        payment_type=request.payment_type,
        transaction_status=request.transaction_status
    )
    try:
        db.add(new_payment)
        db.commit()
        db.refresh(new_payment)
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return new_payment


def read_all(db: Session):
    try:
        result = db.query(Payment).all()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return result


def read_one(db: Session, payment_id):
    try:
        payment = db.query(Payment).filter(Payment.id == payment_id).first()
        if not payment:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Payment not found')
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return payment

def update(db: Session, payment_id, request):
    try:
        payment = db.query(Payment).filter(Payment.id == payment_id)
        if not payment.first():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Payment not found')
        update_data = request.dict(exclude_unset=True)
        payment.update(update_data, synchronize_session=False)
        db.commit()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return payment.first()

def delete(db: Session, payment_id):
    try:
        payment = db.query(Payment).filter(Payment.id == payment_id)
        if not payment.first():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Payment not found')
        payment.delete(synchronize_session=False)
        db.commit()
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

def calculate_total_revenue(db: Session, start_date, end_date):
    try:
        total_revenue = db.query(func.sum(Order.total_price)).join(Payment).filter(
            Payment.transaction_status == 'Completed',
            Order.order_date >= start_date,
            Order.order_date <= end_date
        ).scalar()
        return {"total_revenue": total_revenue or 0}
    except SQLAlchemyError as e:
        error = str(e.__dict__['orig'])
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=error)