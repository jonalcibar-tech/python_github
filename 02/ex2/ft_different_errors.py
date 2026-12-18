def garden_operations(operation_number):
    match operation_number:
        case 0:
            try:
                int("abc")
            except:
                raise ValueError()
        case 1:
            try:
                value = 123/0
            except:
                raise ZeroDivisionError()
        case 2:
            try:
                open("/non/existing/file")
            except:
                raise FileNotFoundError()
        case 3:
            try:
                result = "def" + 3
            except:
                raise TypeError()
        case _:
            print("Operation completed successflly")
    return()

                               


def test_error_types():
    for operation_number in range(5):
        print(f"Testing operation {operation_number}...")
        try:
            garden_operations (operation_number)
        except(ValueError, ZeroDivisionError, FileNotFoundError, TypeError) as e:
           print(f"Caught {type(e).__name__}: {e}")


def main() -> None:
    test_error_types()

if __name__ == "__main__":
    main()