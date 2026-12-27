import pytest
from parking import parking_fee,is_valid_code,member_discount

rate = 7



    
def test_2_hours_197():
    assert parking_fee(2) == 0

def test_3_hours_197():
    assert parking_fee(3) == 7

def test_4_hours_197():
    assert parking_fee(4) == 14

def test_6_hours_197():
    assert parking_fee(6) == 28

def test_7_hours():
    assert parking_fee(7) == 35

def test_10_hours():
    assert parking_fee(10) == 50

def test_0_hours():
    assert parking_fee(0) == 0






def test_len_8_197():
    assert is_valid_code("ABCABC00") == False

def test_len_9_197():
    assert is_valid_code("ABCABCABC") == False

def test_len_13_197():
    assert is_valid_code("ABCABCABCABC0") == False

def test_len_14_197():
    assert is_valid_code("ABCABCABCABC00") == False

def test_len_empty_197():
    assert is_valid_code(" ") == False

def test_len_space_197():
    assert is_valid_code("ABC ABCABCABC") == True





def test_0_view_197():
    assert member_discount(0) == 0 

def test_5_view_197():
    assert member_discount(5) == 0

def test_6_view_197():
    assert member_discount(6) == 10 

def test_15_view_197():
    assert member_discount(15) == 10 

