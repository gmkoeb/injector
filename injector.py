from functools import wraps
import inspect
from pyclbr import Class

def inject(class_to_inject: Class) -> Class:
    original_init = class_to_inject.__init__
    signature = inspect.signature(class_to_inject.__init__)

    @wraps(original_init)
    def new_init(self, *args, **kwargs):
        bound = signature.bind_partial(self, *args, **kwargs)
        for name, param in signature.parameters.items():
            if name == "self":
                continue
            if name not in bound.arguments:
                annotation = param.annotation
                if annotation is not inspect._empty and inspect.isclass(annotation):
                    bound.arguments[name] = annotation()
        original_init(**bound.arguments)
    class_to_inject.__init__ = new_init
    return class_to_inject

class InjectedClass2:
    def print_test(self):
        print("Classe injetada 2")

@inject
class InjectedClass:
    def __init__(self, classe_injetada_2: InjectedClass2):
        self.__classe = classe_injetada_2

    def print_test(self):
        print("Classe injetada 1")
        self.__classe.print_test()

@inject
class Test:
    def __init__(self, req_att: int, injected_class: InjectedClass):
        self.__req_att = req_att
        self.__injected_class = injected_class

    def print_attributes(self):
        print(self.__req_att)
        self.__injected_class.print_test()

test = Test(14)
test.print_attributes()
