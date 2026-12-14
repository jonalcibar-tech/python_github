def input_temperature(temp_str: str = "") -> int:
    if int(temp_str) < 0:
       raise ValueError(f"Caught input_temperature error: "
              f"{int(temp_str)}°C is too cold for plants (min 0°C)") 
    elif int(temp_str) > 40:
        raise ValueError("Caught input_temperature error: "
              f"{int(temp_str)}°C is too hot for plants (max 40°C)")
    return (int(temp_str))


def test_temperature() -> None:
    temp = ("25", "abc", "100", "-50")
    print("=== Garden Temperature Checker ===")
    for i in temp:
        print(f"Input data is '{i}'")
        try:
            valid_temp = input_temperature(i)
        except ValueError:
            print("Caught input_temperature error: invalid literal for"
                  f" int() with base 10 '{i}'\n")
        else:
            print(f"Temperature is now {valid_temp}ºC\n")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()
