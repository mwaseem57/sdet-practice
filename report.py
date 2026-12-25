import json
from results import summarise,get_failed_titles, calculate_pass_rate

try:
    with open("report.json") as file:
        tests = json.load(file)
except FileNotFoundError:
    raise SystemExit("Could not find the report.json")


summary = summarise(tests)
print(summary)
print(get_failed_titles(tests))

pass_rate = calculate_pass_rate(tests)
if pass_rate is None:
    print("No tests were run")
else:
    print(f"The pass rate is {pass_rate:.2f}%")