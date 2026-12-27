from parking import *

def test_parking_fee_178():
    assert parking_fee(4) == 24
    assert parking_fee(2) == 8
    assert parking_fee(3) == 16
    assert parking_fee(6) == 40
    assert parking_fee(7) == 40
    assert parking_fee(8) == 40
    assert parking_fee(0) == 40
    



