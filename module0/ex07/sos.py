import sys

NESTED_MORSE = {
    " ": "/",
    "A": ".-",
    "B": "-...",
    "C": "-.-.",
    "D": "-..",
    "E": ".",
    "F": "..-.",
    "G": "--.",
    "H": "....",
    "I": "..",
    "J": ".---",
    "K": "-.-",
    "L": ".-..",
    "M": "--",
    "N": "-.",
    "O": "---",
    "P": ".--.",
    "Q": "--.-",
    "R": ".-.",
    "S": "...",
    "T": "-",
    "U": "..-",
    "V": "...-",
    "W": ".--",
    "X": "-..-",
    "Y": "-.--",
    "Z": "--..",
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----.",
}


def is_valid_message(message):
    """Return True if message contains only spaces and alphanumeric chars."""
    try:
        for ch in message:
            if ch != " " and not ch.isalnum():
                return False
        return True
    except Exception:
        return False


def encode_morse(message):
    """Encode a validated message into Morse code, separated by single spaces."""
    try:
        tokens = []
        for ch in message.upper():
            tokens.append(NESTED_MORSE[ch])
        return " ".join(tokens)
    except Exception:
        return ""


def main():
    """Entrypoint: validate args, encode to Morse, print or error."""
    try:
        if len(sys.argv) != 2:
            print("AssertionError: the arguments are bad")
            return

        msg = sys.argv[1]
        if not isinstance(msg, str) or not is_valid_message(msg):
            print("AssertionError: the arguments are bad")
            return

        print(encode_morse(msg))
    except Exception:
        return


if __name__ == "__main__":
    main()
