from unittest.mock import patch, MagicMock
from utils import get_man_description


def test_get_man_description_parses_output():
    mock_result = MagicMock()
    mock_result.returncode = 0
    mock_result.stdout = "ls (1)               - list directory contents\n"

    with patch("utils.subprocess.run", return_value=mock_result):
        desc = get_man_description("ls")

    assert desc == "list directory contents"


def test_get_man_description_returns_empty_on_failure():
    mock_result = MagicMock()
    mock_result.returncode = 1
    mock_result.stdout = ""

    with patch("utils.subprocess.run", return_value=mock_result):
        desc = get_man_description("nonexistentcmd")

    assert desc == ""


def test_get_man_description_returns_empty_on_timeout():
    import subprocess
    with patch("utils.subprocess.run", side_effect=subprocess.TimeoutExpired("man", 2)):
        desc = get_man_description("slowcmd")

    assert desc == ""


def test_get_man_description_handles_multiple_sections():
    mock_result = MagicMock()
    mock_result.returncode = 0
    mock_result.stdout = (
        "printf (1)           - format and print data\n"
        "printf (3)           - formatted output conversion\n"
    )
    with patch("utils.subprocess.run", return_value=mock_result):
        desc = get_man_description("printf")

    assert desc == "format and print data"
