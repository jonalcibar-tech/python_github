def garden_operations(operation_number):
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

                            
def test_error_types():
    for operation_number in range(5):
        print(f"Testing operation {operation_number}...")
        try:
            garden_operations (operation_number)
        except(ZeroDivisionError, FileNotFoundError, TypeError, 
               ValueError) as e:
           print(f"Caught {type(e).__name__}: {e}")
           """.__name__: Es una propiedad interna de Python que saca solo el 
           nombre limpio de ese tipo, sin <class '...'>. Por eso pasa de 
           <class 'ZeroDivisionError'> a ZeroDivisionError. Los dos guiones 
           bajos al principio y al final (llamados dunder, de double 
           underscore) indican que es un dato interno del propio lenguaje."""


def main() -> None:
    test_error_types()

if __name__ == "__main__":
    main()