from results import average_duration, find_fastest, get_failed_titles, summarise, calculate_pass_rate

def test_average_values():
    assert average_duration([100,200])==150

def test_fastest_value():
    assert find_fastest([50,20,10,100,150])==10

def test_fastest_of_empty_list():
    assert find_fastest([]) is None

def test_fastest_of_single_item():
    assert find_fastest([75])==75

def test_failed_titles_when_some_failed():
    items = [
        {"title":"login", "passed":True},
        {"title":"logout", "passed":False}
    ]
    failed = get_failed_titles(items)
    assert failed == ["logout"]

def test_failed_titles_when_all_passed():
    items = [
        {"title":"login", "passed": True},
        {"title":"logout","passed":True}
    ]
    failed = get_failed_titles(items)
    assert failed == []

def test_summarise_counts_passed_and_failed():
    items = [
        {"title":"login", "passed": True},
        {"title":"logout","passed":False},
        {"title":"search","passed":False}
    ]
    summary = summarise(items)
    assert summary == {"total":3, "passed":1, "failed":2}

def test_summarise_empty_list():
    items = []
    summary = summarise(items)
    assert summary == {"total": 0, "passed": 0, "failed": 0}

def test_pass_rate_when_half_passed():
    items = [
        {"title": "login", "passed": True},
        {"title": "logout", "passed": False},
    ]
    assert calculate_pass_rate(items) == 50

def test_pass_rate_when_empty_list():
    items = []
    assert calculate_pass_rate(items) is None