import pytest


@pytest.mark.it("Declare the function render_person")
def test_function_exists():
    import app
    assert callable(getattr(app, "render_person", None))


@pytest.mark.it("The function should return the sentence with the 5 values that it receives")
def test_returned_sentence():
    import app
    result = app.render_person("Bob", "05/22/1983", "green", 23, "male")
    assert result == "Bob is a 23 years old male born in 05/22/1983 with green eyes"


@pytest.mark.it("The function should work with different values")
def test_other_values():
    import app
    result = app.render_person("Ana", "01/30/1990", "brown", 35, "female")
    assert result == "Ana is a 35 years old female born in 01/30/1990 with brown eyes"
