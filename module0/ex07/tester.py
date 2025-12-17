import sys
import subprocess


def run_case(input_text):
    """Run sos.py with one argument and return stdout stripped."""
    try:
        out = subprocess.check_output(
            [sys.executable, "sos.py", input_text],
            stderr=subprocess.STDOUT,
            text=True,
        )
        return out.strip()
    except Exception as exc:
        return f"TESTER ERROR: {exc}"


def test_case(input_text, expected_output):
    """Compare actual output with expected output."""
    actual = run_case(input_text)
    if actual != expected_output:
        print(f"FAIL input={input_text!r}")
        print(f"Expected: {expected_output!r}")
        print(f"Actual:   {actual!r}")
    else:
        print(f"OK   input={input_text!r}")


def main():
    """Run test suite."""
    try:
        cases = [
            ("sos", "... --- ..."),
            ("Hello World", ".... . .-.. .-.. --- / .-- --- .-. .-.. -.."),
            ("123", ".---- ..--- ...--"),
            ("h$llo", "AssertionError: the arguments are bad"),
        ]
        for inp, exp in cases:
            test_case(inp, exp)
    except Exception:
        return


if __name__ == "__main__":
    main()
