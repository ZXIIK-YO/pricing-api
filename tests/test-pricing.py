from app.services import calculate_price

def test_calculate_price():
    assert calculate_price(100, 20) == 120