def test_add_two():
    assert 1 + 1 == 2


def test_dict_contains():
    my_dict = {"a": 1, "b": 2}
    assert "a" in my_dict
    assert "c" not in my_dict
