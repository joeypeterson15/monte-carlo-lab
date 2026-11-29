import KERNEL_REGISTRY from kernel_registry
import ParamsRegistry from params_registry
import KernelNames, KernelMetaDataSchema from params_meta_data
from pydantic import RootModel

def exportSchemaToJSON():
    meta_data = KernelMetaDataSchema()
    meta_data.model_dump_json(indent=2)
    with open("kernel_meta_data.json", "wb") as f:
        f.write(meta_data.model_dump_json(indent=2))

    # names = KernelNames()
    # names.model_dump_json(indent=2)
    # with open("kernel_names.json", "wb") as f:
    #     f.write(kernel_names.dump_json(indent=2))

    params_registry.model_dump_json(indent=2)
    with open("kernel_params_registry.json", "wb") as f:
        f.write(params_registry.model_dump_json(indent=2))


if __name__ == "__main__":
    exportSchemaToJSON()