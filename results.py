def total_duration(items):
    total = 0
    for item in items:
        total += item
    return total



def average_duration(items):
    if not items:
        return None
    avg_duration = total_duration(items)/len(items)
    return avg_duration


def find_fastest(items):
    if not items:
        return None
    fastest = items[0]
    for item in items:
        if item < fastest:
            fastest = item
    return fastest


# get_failed_titles(items) returns a list of the failed titles

def get_failed_titles(items):
    failed_titles = []
    for item in items:
        if not item["passed"]:
            failed_titles.append(item["title"])
    return failed_titles

# summarise(items) returns a dictionary

def summarise(items):
    summary={"total":0,"passed":0,"failed":0}
    for item in items:
        summary["total"]+=1
        if item["passed"]:
            summary["passed"]+=1
        else:
            summary["failed"]+=1
    return summary

def calculate_pass_rate(items):
    if not items:
        return None
    summary = summarise(items)
    return summary["passed"]/summary["total"]*100