from collections import OrderedDict
from typing import TypeAlias, TypedDict, Any, Callable
from dataclasses import dataclass

from moss.config import Settings
# This file should NOT import any other file from moss.



# The name of a DTO
DTOName: TypeAlias = str
DictKey: TypeAlias = str
DictValueType: TypeAlias = str

DictFields: TypeAlias = tuple[DictKey, ...]

DictValueTypeTuple: TypeAlias = tuple[DictValueType]

@dataclass
class DTOContainer:
    dto_name: DTOName
    dto_field_names: DictFields
    dto_field_types: DictValueTypeTuple

    @property
    def dto_fields(self):
        return list(zip(self.dto_field_names, self.dto_field_types))

# Inded of object based on their fields. Can be converted to ObjectNameIndex
ObjectFieldsIndex: TypeAlias = OrderedDict[DictFields, DTOContainer]
# Inded of object based on their names. Can be converted to objectFieldIndex
JSONMetadataIndex: TypeAlias = OrderedDict[DTOName, DTOContainer]

DictProbePolicy: TypeAlias = Callable[
    [object, DictKey, ObjectFieldsIndex, "Settings"],
    tuple[ObjectFieldsIndex, DictValueType | None],
]





    

        

