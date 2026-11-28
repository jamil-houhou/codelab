# TDD: write the tests FIRST, then the code that makes them pass.

# Step 1: the tests (they describe what we want)
def run_tests():
    assert to_grade(18) == "A"
    assert to_grade(15) == "B"
    assert to_grade(11) == "C"
    assert to_grade(7) == "F"
    print("All tests pass!")

# Step 2: the code (written after the tests)
def to_grade(mark):
    if mark >= 16:
        return "A"
    if mark >= 13:
        return "B"
    if mark >= 10:
        return "C"
    return "F"

run_tests()
