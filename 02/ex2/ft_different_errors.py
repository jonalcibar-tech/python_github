def garden_operations(operation_number):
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


def test_error_types():
    print("=== Garden Error Types Demo ===")
    for operation_number in range(5):
        print(f"Testing operation {operation_number}...")
        garden_operations(operation_number)
    print("All error types tested successfully!")


def main() -> None:
    test_error_types()


if __name__ == "__main__":
    main()
