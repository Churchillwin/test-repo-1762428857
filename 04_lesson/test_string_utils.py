import pytest
from string_utils import StringUtils

utils = StringUtils()


# ---------- TEST capitalize ----------
def test_capitalize_basic():
    assert utils.capitalize("skypro") == "Skypro"


def test_capitalize_empty():
    assert utils.capitalize("") == ""


def test_capitalize_space():
    assert utils.capitalize(" sky") == " sky"


# ---------- TEST trim ----------
def test_trim_left_spaces():
    assert utils.trim("   skypro") == "skypro"


def test_trim_no_spaces():
    assert utils.trim("sky") == "sky"


def test_trim_only_spaces():
    assert utils.trim("     ") == ""


def test_trim_empty():
    assert utils.trim("") == ""


# ---------- TEST contains ----------
def test_contains_symbol_true():
    assert utils.contains("SkyPro", "S") is True


def test_contains_symbol_false():
    assert utils.contains("SkyPro", "U") is False


def test_contains_empty_string():
    assert utils.contains("", "A") is False


def test_contains_none_string():
    with pytest.raises(TypeError):
        utils.contains(None, "A")


# ---------- TEST delete_symbol ----------
def test_delete_symbol_single():
    assert utils.delete_symbol("SkyPro", "k") == "SyPro"


def test_delete_symbol_substring():
    assert utils.delete_symbol("SkyPro", "Pro") == "Sky"


def test_delete_symbol_not_in_string():
    assert utils.delete_symbol("SkyPro", "X") == "SkyPro"


def test_delete_symbol_empty_string():
    assert utils.delete_symbol("", "S") == ""


def test_delete_symbol_none():
    with pytest.raises(TypeError):
        utils.delete_symbol(None, "S")
