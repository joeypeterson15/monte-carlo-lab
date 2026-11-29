from enum import IntEnum, StrEnum
import pydantic as pd

class KernelNames(StrEnum):
    PI = "pi"

class KernelMetaDataSchema(pd.BaseModel):
    job_id: str
    chunk_id: int
    chunk_size: int
    entropy: int
    retries: int
    timeout: int