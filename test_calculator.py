from calculator import add, multiply

def test_add_positive():
    assert add(2, 3) == 5

def test_add_negative():
    # 验证add(-1,1)=0
    assert add(-1, 1) == 0

def test_multiply_positive():
    assert multiply(3, 4) == 12

def test_multiply_zero():
    # 验证multiply(2,0)=0
    assert multiply(2, 0) == 0
