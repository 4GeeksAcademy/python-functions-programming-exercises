import pytest


@pytest.mark.it("Declare the function sort_names")
def test_function_exists():
    import app
    assert callable(getattr(app, "sort_names", None))


@pytest.mark.it("The function should return the names in alphabetical order")
def test_sorted_names():
    import app
    assert app.sort_names(["John", "Kenny", "Tom", "Bob", "Dilan"]) == ["Bob", "Dilan", "John", "Kenny", "Tom"]


@pytest.mark.it("The function should work with a different list")
def test_other_names():
    import app
    assert app.sort_names(["Zoe", "Ana", "Mia"]) == ["Ana", "Mia", "Zoe"]
