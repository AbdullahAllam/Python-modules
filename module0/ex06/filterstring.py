import sys
from ft_filter import ft_filter


def parse_args(argv):
    """Parse and validate argv, returning (string_s, int_n) or (None, None)."""
    if len(argv) != 3:
        return None, None
    s = argv[1]
    n_str = argv[2]
    try:
        n_val = int(n_str)
    except Exception:
        return None, None
    return s, n_val


def split_words(text):
    """Split a string into words separated by spaces."""
    try:
        return [w for w in text.split(" ") if w != ""]
    except Exception:
        return []


def select_words(words, n_val):
    """Return words with length greater than n_val using ft_filter + lambda."""
    try:
        predicate = lambda w: len(w) > n_val  # required lambda
        return [w for w in ft_filter(predicate, words)]  # list comprehension
    except Exception:
        return []


def main():
    """Program entrypoint: validate args, compute and print result."""
    try:
        s, n_val = parse_args(sys.argv)
        if s is None or n_val is None:
            print("AssertionError: the arguments are bad")
            return

        words = split_words(s)
        result = select_words(words, n_val)
        print(result)
    except Exception:
        return


if __name__ == "__main__":
    main()
