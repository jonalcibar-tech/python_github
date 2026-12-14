def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    print(f"Age is set to {age}")


def main() -> None:
    try:
        set_age(25)  # Works fine: prints "Age is set to 25"
        set_age(-5)  # Crashes with: ValueError: Age cannot be negative!
        set_age(30)
    except:
        print("¿sigue?")
    finally:
        print(f"{age} fin")

if __name__ ==  "__main__":
    main()