
from Funtions_MA719 import Std, Most

def test_std():
    assert round(Std([10,20,30]), 2) == 10

def test_std_single_value():
    assert Std([1000]) == 0

def test_most():
    assert Most({'Adelie': 10, 'Chinstrap': 5, 'Gentoo': 150}) == 'Gentoo'

def test_most_empty():
    assert Most({}) is None
