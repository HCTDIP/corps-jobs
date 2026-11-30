import pytest
from jobs.railway_radar import hot_count

def test_hot_count_unique():
    hot = [{"h": "/questions/1"}, {"h": "/questions/2"}]
    new = [{"h": "/questions/2"}, {"h": "/questions/3"}]
    # Expected unique h values: 1,2,3 => count 3
    assert hot_count(hot, new) == 3

def test_hot_count_empty():
    assert hot_count([], []) == 0

def test_hot_count_no_overlap():
    hot = [{"h": "/a"}]
    new = [{"h": "/b"}]
    assert hot_count(hot, new) == 2