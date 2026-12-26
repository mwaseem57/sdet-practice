import pytest
from practice import count_duplicates, unique_values

@pytest.mark.parametrize("values,expected",[
    (["a","b","a","c","b"],2),
    (["a","a","a","b"],1),
    (["a","b","c"],0),
    ([],0),
])
def test_count_duplicates(values,expected):
    assert count_duplicates(values)==expected



@pytest.mark.parametrize("val,expected",[
    (["c", "a", "c", "b"], ["c", "a", "b"]),
    (["a","a","a","b"],["a","b"]),
    (["a","b","c"],["a","b","c"]),
    ([],[]),
])
def test_unique_values(val,expected):
    assert unique_values(val)==expected