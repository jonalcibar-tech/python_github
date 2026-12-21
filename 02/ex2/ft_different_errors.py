def garden_operations(operation_number):
<<<<<<< HEAD
    try:
        match operation_number:
            case 0:
                int("abc")
            case 1:
                print(123/0)
            case 2:
                open("/non/existing/file")
            case 3:
                print("def" + 3)
            case _:
                print("Operation completed successflly")
    except Exception as e:
            print("Caught ", e.__class__.__name__, ": ", e, sep="")
    return ()


=======
    match operation_number:
        case 0:
                int("abc")
        case 1:
                value = 123/0
        case 2:
                open("/non/existing/file")
        case 3:
                result = "def" + 3
        case _:
            print("Operation completed successflly")
    return()

                            
>>>>>>> d577d830cfccc3ec8fdc2d682ffbf7aef4a6976b
def test_error_types():
    print("=== Garden Error Types Demo ===")
    for operation_number in range(5):
        print(f"Testing operation {operation_number}...")
<<<<<<< HEAD
        garden_operations(operation_number)
    print("All error types tested successfully!")
=======
        try:
            garden_operations (operation_number)
        except(ZeroDivisionError, FileNotFoundError, TypeError, ValueError) as e:
           print(f"Caught {type(e).__name__}: {e}")
>>>>>>> d577d830cfccc3ec8fdc2d682ffbf7aef4a6976b


def main() -> None:
    test_error_types()


if __name__ == "__main__":
    main()
