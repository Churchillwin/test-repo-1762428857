import pytest
from string_utils import StringUtils

utils = StringUtils()

def test_capitilize_positive():
    assert utils.capitilize("тест") == "Тест"

def test_capitilize_empty():
    assert utils.capitilize("") == ""

def test_capitilize_none():
    assert utils.capitilize(None) == ""