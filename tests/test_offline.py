"""Offline tests: no network, no server. Covers defaults and not-logged-in paths."""
import re
from CatCrypt import CatCrypt

def make():
    return CatCrypt("test-app-id", version="1.0")

def test_hwid_format():
    assert re.fullmatch(r"[0-9a-f]{32}", make().get_hwid())

def test_defaults_not_logged_in():
    c = make()
    assert c.is_paid() is False
    assert c.get_plan() == "free"
    assert c.get_username() == ""
    assert c.get_expires() is None

def test_validate_not_logged_in():
    r = make().validate()
    assert r["ok"] is False
    assert "login" in r["message"].lower()

def test_download_not_logged_in(tmp_path):
    assert make().download_file("file-id", str(tmp_path / "x.bin")) is False
