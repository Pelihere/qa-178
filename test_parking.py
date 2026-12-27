from parking import *

def test_parking_fee_178():
    assert parking_fee(4) == 24
    assert parking_fee(2) == 8
    assert parking_fee(3) == 16
    assert parking_fee(6) == 40
    assert parking_fee(7) == 40
    assert parking_fee(8) == 40
    assert parking_fee(0) == 40
    

def test_is_valid_code_178():
    assert is_valid_code("w1d5s4g8a25") == False
    assert is_valid_code("vf1w4 8416") == False
    assert is_valid_code("         ") == False
    assert is_valid_code("4c8w65zxs3487")  == True
    assert is_valid_code("14f5dsv4yh9me7") == False
