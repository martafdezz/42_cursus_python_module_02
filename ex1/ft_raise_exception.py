def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    temp_value = int(temp_str)
    if temp_value <= 0:
        raise Exception(f"{temp_value}°C is too cold for plants (min 0°C)")
    if temp_value >= 40:
        raise Exception(f"{temp_value}°C is too hot for plants (max 40°C)")
    return temp_value


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
    print()
    value = input_temperature("25")
    print(f"Temperature is now {value}°C")
    print()
    try:
        input_temperature("abc")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
    print()
    try:
        input_temperature("100")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
    print()
    try:
        input_temperature("-50")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")
    print()
    print("All tests completed - program didn't crash!")


test_temperature()
