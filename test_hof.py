# Lab 12: Higher Order Functions - verification suite.
#
# Run: python test_hof.py
# Prints the Success Token only if every check below passes - and the
# Purity Clause scan runs FIRST, before any test, per the assignment.

import ast
import base64
import hashlib
import sys

ASSIGNMENT_ID = "LAB12"
SOURCE_FILE = "hof_pipeline.py"


def get_student_id():
    # Prompt for the student's USI username; baked into the Success Token
    # so a copied/shared token decodes to someone else's name, not yours.
    student_id = input("Enter your USI username (e.g. cwill): ").strip()
    while not student_id:
        student_id = input("Username cannot be blank. Enter your USI username: ").strip()
    return student_id


def generate_token(assignment_id, student_id):
    digest = hashlib.sha256(f"CS379-{assignment_id}-{student_id}-VERIFIED".encode()).hexdigest()[:16]
    raw = f"CS379|{assignment_id}|{student_id}|PASS|{digest}"
    return base64.b64encode(raw.encode()).decode()


def print_success_banner(assignment_id):
    student_id = get_student_id()
    token = generate_token(assignment_id, student_id)
    print("\n" + "=" * 60)
    print(f"  ALL CHECKS PASSED -- {assignment_id}")
    print(f"  STUDENT: {student_id}")
    print("  SUCCESS TOKEN (paste this into Blackboard):")
    print(f"  {token}")
    print("=" * 60 + "\n")


def check(label, condition, failures):
    status = "PASS" if condition else "FAIL"
    print(f"  [{status}] {label}")
    if not condition:
        failures.append(label)


def purity_clause_scan():
    # Return the count of ast.Assign nodes found anywhere in the source file.
    with open(SOURCE_FILE, encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=SOURCE_FILE)
    return sum(1 for node in ast.walk(tree) if isinstance(node, ast.Assign))


def main():
    print("Running the Purity Clause scan (before any test)...\n")
    assign_count = purity_clause_scan()
    if assign_count > 0:
        print(f"  [FAIL] found {assign_count} assignment statement(s) in {SOURCE_FILE}")
        print(f"\nThe Purity Clause was violated. Automatic 0 on Part B -- no tests were run, no token issued.")
        return 1
    print(f"  [PASS] zero assignment statements found in {SOURCE_FILE}")

    from hof_pipeline import my_filter, my_map, my_reduce, process_pipeline

    failures = []

    print("\nTesting my_map, my_filter, my_reduce base cases...\n")
    check("my_map on empty sequence returns []", my_map(lambda x: x * 2, []) == [], failures)
    check("my_filter on empty sequence returns []", my_filter(lambda x: x > 0, []) == [], failures)
    check("my_reduce on empty sequence returns initial", my_reduce(lambda a, x: a + x, [], 42) == 42, failures)

    print("\nTesting normal cases...\n")
    check("my_map doubles [1,2,3] -> [2,4,6]", my_map(lambda x: x * 2, [1, 2, 3]) == [2, 4, 6], failures)
    check("my_filter keeps evens from [1,2,3,4,5,6]", my_filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5, 6]) == [2, 4, 6], failures)

    print("\nReplaying the Part A, Question 2 reduce traces...\n")
    check("reduce(add, [1,2,3,4], 0) == 10", my_reduce(lambda acc, x: acc + x, [1, 2, 3, 4], 0) == 10, failures)
    check("reduce(mult, [1,2,3,4], 1) == 24", my_reduce(lambda acc, x: acc * x, [1, 2, 3, 4], 1) == 24, failures)

    if failures:
        print(f"\n{len(failures)} check(s) failed -- fix these before process_pipeline. No token issued.")
        return 1

    print("\nTesting process_pipeline...\n")
    # Celsius readings: None and out-of-range values must be filtered out.
    # Valid: 0, 20, 100 -> Fahrenheit: 32, 68, 212 -> average = 104.0
    readings = [0, None, 20, -50, 100, 2000, None]
    result = process_pipeline(readings)
    check("process_pipeline filters invalid readings, converts C->F, and averages (expect 104.0)", abs(result - 104.0) < 1e-9, failures)
    check("process_pipeline on an all-invalid list returns 0.0 (no divide-by-zero)", process_pipeline([None, -50, 2000]) == 0.0, failures)

    print()
    if failures:
        print(f"{len(failures)} check(s) failed. No token issued.")
        return 1

    print_success_banner(ASSIGNMENT_ID)
    return 0


if __name__ == "__main__":
    sys.exit(main())
