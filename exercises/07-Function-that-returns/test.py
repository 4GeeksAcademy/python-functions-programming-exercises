import os
import re
import runpy

import pytest

APP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def source():
    """Return the code of app.py without comments."""
    with open(APP, encoding="utf-8") as file:
        return re.sub(r"#.*", "", file.read())


def run():
    """Execute app.py from scratch and return its variables."""
    return runpy.run_path(APP)


@pytest.mark.it("Call the function dollar_to_euro to convert the dollars to euros")
def test_call_dollar_to_euro():
    assert re.search(r"(?<!def )\bdollar_to_euro\s*\(", source())


@pytest.mark.it("Call the function euro_to_yen to convert the euros to yen")
def test_call_euro_to_yen():
    assert re.search(r"(?<!def )\beuro_to_yen\s*\(", source())


@pytest.mark.it("Print on the console the value of 137 dollars in yen")
def test_output(capsys):
    run()
    numbers = [float(number) for number in re.findall(r"\d+\.\d+|\d+", capsys.readouterr().out)]
    assert any(number == pytest.approx(20159.139, abs=0.01) for number in numbers)
