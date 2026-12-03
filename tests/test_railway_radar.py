import pytest
from jobs.railway_radar import score

def test_score_low_competition_and_recent():
    # Item with recent time marker (2d) and low reply count (1 repl)
    item = {"t": "2d 1 repl some question about token"}
    s, notes = score(item)
    # Expect positive score (>=3) to be considered hot
    assert s >= 3
    # Notes should contain indicators for recent and low competition
    assert any("天内" in n for n in notes)
    assert any("竞争低" in n for n in notes)

def test_score_high_competition_and_old():
    # Item with older time marker (5d) and many replies (10 repl)
    item = {"t": "5d 10 repl another question"}
    s, notes = score(item)
    # Expect negative score due to being old and high competition
    assert s < 0
    # Notes should contain indicators for old and high competition
    assert any("陈旧" in n for n in notes)
    assert any("已10回复" in n for n in notes)