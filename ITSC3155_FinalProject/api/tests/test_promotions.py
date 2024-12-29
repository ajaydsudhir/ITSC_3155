from fastapi.testclient import TestClient
from ..controllers import promotions as controller
from ..main import app
import pytest
from ..models import promotions as model

# Create a test client for the app
client = TestClient(app)

@pytest.fixture
def db_session(mocker):
    return mocker.Mock()

def test_create_promotion(db_session):
    # Create a sample order
    promotion_data = {
        "promotion_code": "Promo1",
        "discount": 10,
        "expiration": "2024-12-10"
    }

    promotion_object = model.Promotions(**promotion_data)

    # Call the create function
    created_promotion = controller.create(db_session, promotion_object)

    # Assertions
    assert created_promotion is not None
    assert created_promotion.promotion_code == "Promo1"
    assert created_promotion.discount == 10.0
    assert created_promotion.expiration == "2024-12-10"