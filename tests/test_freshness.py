"""Expiry rules for today/tonight cards. No network, no full site build."""
import datetime, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import freshness as F

ET = F.ET
NOW = datetime.datetime(2026, 12, 6, 18, 0, tzinfo=ET)

def test_past_countdown_is_archive():
    cd = {"WNBA Finals Game 7 tonight": "2026-10-31T20:00:00-04:00"}
    status, end = F.classify_card("WNBA Finals Game 7 tonight", "Tonight 8 ET", "Game 7 is tonight.", cd, NOW)
    assert status == "archive" and end is not None

def test_open_window_stays_open():
    cd = {"Medicare open enrollment is open": "2026-12-07T23:59:00-05:00"}
    status, end = F.classify_card("Medicare open enrollment is open", "Oct 15 to Dec 7", "Compare plans through Dec 7.", cd, NOW)
    assert status == "open"

def test_pill_date_without_countdown_expires():
    status, end = F.classify_card("NASCAR title down to three", "Sun Nov 8", "Finale at Homestead.", {}, NOW)
    assert status == "archive"
    assert end.date() == datetime.date(2026, 11, 8)

def test_january_date_rolls_forward():
    found = F.explicit_dates("It closes Jan 15.", NOW.date())
    assert datetime.date(2027, 1, 15) in found

def test_recap_title_drops_tonight():
    assert F.recap_title("WNBA Finals Game 7 tonight") == "WNBA Finals Game 7 recap"

def test_strip_live_keeps_open_window_title():
    assert F.strip_live("Medicare open enrollment starts today: a starter guide") == "Medicare open enrollment starts: a starter guide"

def test_banner_has_no_hyphen_or_dash():
    text = re.sub(r"<[^>]+>", "", F.recap_banner("8 Nov 2026", "6 Dec 2026"))
    for ch in "-–—":
        assert ch not in text, ch

def test_background_when_no_clock():
    status, end = F.classify_card("Cats are catching up", "Oct 2026", "More households own kittens.", {}, NOW)
    assert status == "background" and end is None

if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn(); print("ok", name)
    print("ALL FRESHNESS TESTS PASSED")
