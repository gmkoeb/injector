from functools import wraps
import inspect
from typing import Protocol, TypeVar


class Injectable(Protocol):
    def __init__(self) -> None: ...


T = TypeVar("T", bound=Injectable)


def inject(class_to_inject: type[T]) -> type[T]:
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

    setattr(class_to_inject, "__init__", new_init)
    return class_to_inject
