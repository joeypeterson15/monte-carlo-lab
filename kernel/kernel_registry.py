import os
import numpy as np
import pydantic as pd, RootModel
from pathlib import Path
# import params_registry
from enum import IntEnum, StrEnum
from pydantic import RootModel
from typing import Annotated, Literal
# TO ADD A NEW KERNEL FUNCTION:
# 1. CREATE NAME IN KERNELNAMES 
# 2. REGISTER THE KERNEL FUNCTION FOR WORKERS TO CALL
# 3. REGISTER THE PARAMS FOR COORDINATOR


class KernelNames(StrEnum):
    PI = "pi"

class KernelMetaDataSchema(pd.BaseModel):
    job_id: str
    chunk_id: int
    chunk_size: int
    entropy: int
    retries: int
    timeout: int



# REGISTRY
KERNEL_REGISTRY= {}
def register_kernel(kernel_name: KernelNames):
    def wrapper(func):
        KERNEL_REGISTRY[kernel_name] = func
        return func
    return wrapper

@register_kernel(KernelNames.PI)
def pi(job) -> int:
    # Create randomized x,y values between (0,1) using seed so the randomization is deterministic. 
    # Its possible for jobs to be retried if the worker takes a long time to process them and lease expires. 
    # So we achieve idempotency if a duplicate job is added to results
    seed_val = job["seed_id"]
    chunk_id
    rng = np.random.default_rng(seed=seed_val)
    values = rng.random(2,n) #2xn array w. 0<=num<=1
    square = 0
    circle = 0
    for i,j in range(len(values[0])):
        x,y = values[0][i], values[1][j]
        mag = np.sqrt(x^2 + y^2)
        if mag <= 1:
            circle += 1
        else:
            square += 1
    return 4 * (circle/square)



# PARAMS
KernelParams = Annotated[
    PiParams,
    Field(discriminator="kernel_name"),
]
class ParamsRegistry = (RootModel[dict[str, KernelParams]]):

def register_params():
    def wrapper(params):
        ParamsRegistry[params.kernel_name] = params
        return params
    return wrapper


@register_params()
class PiParams(pd.BaseModel):
    kernel_name: str = KernelNames.PI
    dummy: str = "dumbo"


