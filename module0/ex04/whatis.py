import sys

# No argument: do nothing
if len(sys.argv) == 1:
    pass

# More than one argument
elif len(sys.argv) > 2:
    print("AssertionError: more than one argument is provided")

# Exactly one argument
else:
    try:
        n = int(sys.argv[1])
        if n % 2 == 0:
            print("I'm Even.")
        else:
            print("I'm Odd.")
    except:
        print("AssertionError: argument is not an integer")
