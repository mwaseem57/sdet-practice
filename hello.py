tests_run=10
tests_failed=3
tests_passed= tests_run - tests_failed

print(f"{tests_passed} tests passed out of {tests_run}")

print(f"The pass rate is {tests_passed/tests_run * 100}%")
