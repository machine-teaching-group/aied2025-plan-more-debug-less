import sys
# You can add more test cases as desired.
# Below is two example test cases.
if not isinstance(names(), list):
    print(f"Student's program returns a {type(names())}, but it should return a list.", file=sys.stderr)
    exit(1)

if len(names()) != 4:
    print(f"Student's program returns {len(names())} names, but there should be 4.", file=sys.stderr)
    exit(1)

# ... Add more test cases here

print("Student's program passed all test cases.")
