test = {"title":"login", "passed":True, "duration":120}
print(test["title"])
print(test["duration"])


test["title"]="signin"
test["duration"]=150
test["browser"]="chrome"

print(test)

print(test.get("owner"))

tests =[
    {"title":"login","passed":True,"duration":150},
    {"title":"logout","passed":False,"duration":120},
    {"title":"search","passed":False,"duration":80}
]

for test in tests:
    print(test["title"],test["duration"])


# print the title of second test

print("The title of the second test is", tests[1]["title"])


# print only the titles of tests slower than 100 ms

for test in tests:
    if test["duration"] > 100:
        print(test["title"])

# count_failed(items) returns how many tests failed
def count_failed(items):
    failed_count = 0
    for item in items:
        if not item["passed"]:
            failed_count+=1
    return failed_count
print("The failed tests count is", count_failed(tests))

# get_failed_titles(items) returns a list of the failed titles

def get_failed_titles(items):
    failed_titles = []
    for item in items:
        if not item["passed"]:
            failed_titles.append(item["title"])
    return failed_titles
print("The list of failed titles is", get_failed_titles(tests))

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
        
print(f"The summary is {summarise(tests)}")
