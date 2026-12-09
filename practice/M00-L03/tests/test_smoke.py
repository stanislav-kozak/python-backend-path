import pytest

from m00_l03 import main


def test_main_prints_greeting(capsys: pytest.CaptureFixture[str]) -> None:
    main()
    assert "m00-l03" in capsys.readouterr().out
