"""
usando la raise ValueError de lineas 9 y 12, ValueError estandard:"Caught input_temperature error: invalid
 literal for int() with base 10: <temp_str>"
(que solo se activa cuando se usa un string no convertible a integro (try de linea 22)
se cambia por un error definido dentro del parentesis y que será devuelto en "e")
"""
def input_temperature(temp_str: str = "") -> int:
    if int(temp_str) < 0:
        raise ValueError(f"Caught input_temperature error: {int(temp_str)}ºC"
                         f" is too cold for plants (min 0°C)")
    elif int(temp_str) > 40:
        raise ValueError(f"Caught input_temperature error: {int(temp_str)}°C"
                         f" is too hot for plants (max 40°C)")
    return (int(temp_str))


def test_temperature() -> None:
    temp = ("25", "abc", "100", "-50")
    print("=== Garden Temperature Checker ===")
    for i in temp:
        print(f"Input data is '{i}'")
        try:
            valid_temp = input_temperature(i)
        except ValueError  as e:
            #e, (que puede ser cualquier variable pero se utiliza e por error)
            # adquire el valor de error que devuelve el try.
            print(f"Caught input_temperature error: {e}\n")
        else:
            print(f"Temperature is now {valid_temp}ºC\n")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()


"""
ex1: Agricultural Data
Validation Pipeline

Exercise1
ft_raise_exception

Directory: ex1/
Files to Submit: ft_raise_exception.py
Authorized: int(), print()

You actually need extra control over your data. Even if the temperature is a valid num-
ber, your plants cannot grow if it’s too cold or too hot.

Use your code from Exercise 0 and improve input_temperature() and test_temperature()
as follows:
• In input_temperature:
    ◦ Check if the temperature is reasonable for plants (0 to 40 degrees Celsius,
        limits included)
    ◦ Return the temperature if it’s valid; otherwise, raise an exception.
• In test_temperature:
    ◦ Add new tests with extreme values ("100", "-50")

The main part of your file will call test_temperature().

9

Garden Guardian Data Engineering for Smart Agriculture

Example:
$> python3 ft_raise_exception.py
=== Garden Temperature Checker ===
Input data is '25'
Temperature is now 25°C

Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'

Input data is '100'
Caught input_temperature error: 100°C is too hot for plants (max 40°C)

Input data is '-50'
Caught input_temperature error: -50°C is too cold for plants (min 0°C)

"""