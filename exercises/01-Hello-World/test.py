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


@pytest.mark.it("Use the print function")
def test_use_print():
    assert re.search(r"\bprint\s*\(", source())


@pytest.mark.it("Print 'Hello World' on the console")
def test_output(capsys):
    run()
    assert "Hello World" in capsys.readouterr().out.splitlines()
