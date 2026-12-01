from check_logs import check_row


def test_normal_frame():
    assert check_row(1200, 85, 24.0, "NONE") == []


def test_overheat_boundary():
    # 100 C is normal, above 100 C should flag overheat
    assert check_row(1500, 100, 24.0, "NONE") == []
    res = check_row(1500, 101, 24.0, "P0217")
    assert "High Coolant Temp" in res


def test_overspeed():
    res = check_row(2600, 90, 24.0, "P0219")
    assert "Overspeed Warning" in res


def test_low_voltage():
    res = check_row(1000, 80, 21.5, "P0562")
    assert "Low 24V Battery" in res


def test_corrupted_frame():
    res = check_row(-10, 80, 24.0, "NONE")
    assert res == ["Corrupted CAN frame"]


if __name__ == "__main__":
    test_normal_frame()
    test_overheat_boundary()
    test_overspeed()
    test_low_voltage()
    test_corrupted_frame()
    print("All 5 diagnostic test cases passed.")