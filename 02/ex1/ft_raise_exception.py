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
        except ValueError as e:
            print(f"{e}\n")
        else:
            print(f"Temperature is now {valid_temp}ºC\n")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()
