from calculator import Calculator


def test_add():
    calculator = Calculator(0)
    assert calculator.add(3) == 3


def test_sub():
    calculator = Calculator(11)
    assert calculator.sub(3) == 8


def test_mul():
    calculator = Calculator(100)
    assert calculator.mul(3) == 300


def test_div():
    calculator = Calculator(12)
    assert calculator.div(3) == 4


def test_sqr():
    calculator = Calculator(16)
    assert calculator.sqr() == 4
