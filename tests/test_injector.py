from injector import inject


class Class2:
    def __init__(self):
        self._att1 = 123
        self._att2 = "Cajuero"


@inject
class Class1:
    def __init__(self, injected_class1: Class2):
        self._injected_class1 = injected_class1


def test_injection():
    test_class = Class1()
    assert test_class._injected_class1._att1 == 123
    assert test_class._injected_class1._att2 == "Cajuero"
