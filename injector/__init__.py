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
