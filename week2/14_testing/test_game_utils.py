import pytest

from game_utils import total_price, apply_discount, cheap_games, find_price

@pytest.fixture
def games():
    return {"Zelda": 7980, "Tetris": 1500, "Mario": 6500, "Kirby": 3000}


def test_total_price():
    assert total_price(7980, 2) == 15960

def test_apply_discount():
    assert apply_discount(1000, 0.1) == 900

def test_apply_discount_no_discount():
    assert apply_discount(1000, 0) == 1000

def test_apply_discount_half():
    assert apply_discount(7980, 0.5) == 3990

def test_apply_discount_rate_too_big():
    with pytest.raises(ValueError):
        apply_discount(1000, 1.5)

def test_apply_discount_rate_negative():
    with pytest.raises(ValueError, match="0～1"):
        apply_discount(1000, -0.1)

def test_cheap_games(games):
    assert cheap_games(games, 3000) == ["Tetris", "Kirby"]

def test_find_price_found(games):
    assert find_price(games, "Zelda") == 7980

def test_find_price_not_found(games):
    assert find_price(games, "Pokemon") is None

def test_total_price_zero():
    assert total_price(500, 0) == 0