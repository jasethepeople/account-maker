from unittest.mock import patch

from account_maker.main import main


def test_main_starts_the_web_app_on_configured_host_and_port(monkeypatch):
    monkeypatch.setenv("HOST", "127.0.0.1")
    monkeypatch.setenv("PORT", "5055")
    with patch("account_maker.main.app.run") as run:
        main()
    run.assert_called_once_with(host="127.0.0.1", port=5055, debug=False)


def test_main_accepts_explicit_host_and_port():
    with patch("account_maker.main.app.run") as run:
        main(host="localhost", port=8088)
    run.assert_called_once_with(host="localhost", port=8088, debug=False)
