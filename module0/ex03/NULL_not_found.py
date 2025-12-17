def NULL_not_found(object: any) -> int:
    # None
    if object is None:
        print("Nothing: None <class 'NoneType'>")
        return 0

    # NaN (only value in Python where x != x)
    elif object.__class__ == float and object != object:
        print("Cheese: nan <class 'float'>")
        return 0

    # Zero
    elif object.__class__ == int and object == 0:
        print("Zero: 0 <class 'int'>")
        return 0

    # Empty string
    elif object.__class__ == str and object == "":
        print("Empty: <class 'str'>")
        return 0

    # False (must be checked after int, because bool is a subclass of int)
    elif object.__class__ == bool and object is False:
        print("Fake: False <class 'bool'>")
        return 0

    else:
        print("Type not Found")
        return 1
