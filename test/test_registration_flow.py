import pytest

from core import Registration


def test_start_shows_first_step():
    reg = Registration()  # not implemented yet

    reg.start()
    state = reg.state

    assert state["step"] == "UserDetails"
    assert state["progress"] == (1, 3)
    assert state["data"] == {}


def test_pass_first_step_if_valid():
    reg = Registration()
    reg.start()
    reg.next({"firstName": "John", "lastName": "Doe"})
    assert reg.state["data"] == {"UserDetails": {"firstName": "John", "lastName": "Doe"}}

    assert reg.state["step"] == "pin"
    assert reg.state["progress"] == (2, 3)

def test_does_not_pass_first_step_if_not_valid():
    reg = Registration()
    reg.start()
    reg.next({"firstName": "", "lastName": "Doe"})

    assert reg.state["errors"] == "first name is empty"
    assert reg.state["step"] == "UserDetails"

    reg.next({"firstName": "john", "lastName": "Doe"})
    assert "errors" not in reg.state



def test_pass_second_step_if_valid():
    reg = Registration()
    reg.start()
    reg.next({"firstName": "John", "lastName": "Doe"})
    reg.next({"chosen pin": "1234", "confirm pin": "1234"})

    assert reg.state["data"] == {
        "UserDetails": {"firstName": "John", "lastName": "Doe"},
        "pin": {"chosen pin": "1234", "confirm pin": "1234"}
    }

    assert reg.state["step"] == "personalData"
    assert reg.state["progress"] == (3, 3)

def test_registration_successful():
    reg = Registration()
    reg.start()
    reg.next({"firstName": "John", "lastName": "Doe"})
    reg.next({"chosen pin": "1234", "confirm pin": "1234"})
    reg.next({"age": "18", "weight": "80"})

    assert reg.state["step"] == "success"
    assert reg.state["progress"] == (3, 3)
    assert reg.state["data"] == {
        "UserDetails": {"firstName": "John", "lastName": "Doe"},
        "pin": {"chosen pin": "1234", "confirm pin": "1234"},
        "personalData": {"age": "18", "weight": "80"}
    }

def test_back_loads_cached_data():
    reg = Registration()
    reg.start()
    reg.next({"firstName": "John", "lastName": "Doe"})
    reg.next({"chosen pin": "1234", "confirm pin": "1234"})
    assert reg.state["step"] == "personalData"

    reg.back()

    assert reg.state["step"] == "pin"
    assert reg.state["data"]["pin"] == {"chosen pin": "1234", "confirm pin": "1234"}
    assert reg.state["progress"] == (2, 3)
