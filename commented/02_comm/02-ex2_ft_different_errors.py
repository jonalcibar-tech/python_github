
def garden_operations(operation_number: int) -> None:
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
        """
        Aquí está la madre del cordero. Si se genera una Exception imprimir
        "Caught "(porque lo pone en el ejemplo del subject y )
        e._class_._name_ es el atributo nombre de la clase
        (en este caso clase errores) de el objeto e (variable que ha adoptado
        el error en Exception), sep="" le die que no meta espacios ni nada
        entre los objetos que imprime entre comas en el print)
        """
    except Exception as e:
        print("Caught ", e.__class__.__name__, ": ", e, sep="")
    return ()


def test_error_types():
    print("=== Garden Error Types Demo ===")
    for operation_number in range(5):
        print(f"Testing operation {operation_number}...")
        garden_operations(operation_number)
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
