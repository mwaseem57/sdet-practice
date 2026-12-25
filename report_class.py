class Report:
    def __init__(self,tests):
        self.tests = tests
    
    def count_failed(self):
        count = 0
        for test in self.tests:
            if not test["passed"]:
                count+=1
        return count

    def count_passed(self):
        count = 0
        for test in self.tests:
            if test["passed"]:
                count+=1
        return count
    
    def failed_titles(self):
        titles = []
        for test in self.tests:
            if not test["passed"]:
                titles.append(test["title"])
        return titles


if __name__ == "__main__":
    report = Report([
    {"title":"login", "passed":True},
    {"title":"logout", "passed":False},
    {"title":"search", "passed":False}
    ])
    print(report.count_failed())
    print(report.count_passed())
    print(report.failed_titles())