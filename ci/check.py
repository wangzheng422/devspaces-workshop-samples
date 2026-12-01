expected = 4
actual = 5
if actual != expected:
    raise SystemExit(f"Workshop check failed: expected {expected}, got {actual}")
print(f"Workshop check passed: {actual}")
