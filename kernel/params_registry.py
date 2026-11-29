import KernelNames
from typing import Annotated, Literal, Union
from pydantic import BaseModel, Field, RootModel


KERNEL_CLASSES : list[type(BaseModel)] = []
def register_params(params: BaseModel):
    KERNEL_CLASSES.append(params]
    return params

@register_params()
class PiParams(BaseModel):
    kernel_name: str = KernelNames.PI
    dummy: str = "dumbo"

def build_params_registry() -> type[BaseModel]:
    Kernel_Params = Annoted[
        Union[tuple(KERNEL_CLASSES)
        Field(discriminator="kernel_name")]
    ]
    class ParamsRegistry = (RootModel[dict[str, Kernel_Params]]):
        pass
    return ParamsRegistry

ParamsRegistry = build_params_registry()
for kernel_class in KERNEL_CLASSES:
    ParamsRegistry[kernel_class.kernel_name] = kernel_class


