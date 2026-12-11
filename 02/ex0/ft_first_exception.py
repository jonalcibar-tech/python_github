def input_temperature(temp_str: str = "") -> int:
    return (int(temp_str))


def test_temperature() -> None:
    temp = ("25", "abc")
    for i in temp:
        print(f"temp value :{i}")
        try:
            valid_temp = input_temperature(i)
        except ValueError:
            print(f"{i} is not a valid temperature value")
        else:
            print(f"type of data now: {type(valid_temp)}")
        finally:
            print("ready for a new value")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()
