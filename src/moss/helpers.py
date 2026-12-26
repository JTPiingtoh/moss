import json

from moss.moss_types import *


def to_camel_case(text: str) -> str:
        s = text.replace("-", " ").replace("_", " ")
        s = s.split()
        if len(text) == 0:
            return text
        return s[0] + ''.join(i.capitalize() for i in s[1:])


def sorted_dict_keys(d: dict) -> tuple[DictKey, ...]:

    keys: list[str] = [str(key) for key in d.keys()]

    return tuple(sorted(keys))
    

def retrieve_dto_name_from_dto_index_on_keys(dict_object: dict, object_index: ObjectFieldsIndex) -> DTOName | None:

    keys = sorted_dict_keys(dict_object)

    retrieved_name: DTOName | None = None

    try:
        retrieved_name = object_index[keys].dto_name
    except:
        pass

    return retrieved_name

 
def convert_json_metadata_to_fields_index(name_index: JSONMetadataIndex) -> ObjectFieldsIndex:
    '''
    Convert a dict loaded from a json metadata file into a fields index.
    '''
    fields_index: ObjectFieldsIndex = OrderedDict()
    
    for dto_container in name_index.values():
        fields_index[dto_container.dto_field_names] = dto_container

    return fields_index


def convert_fields_index_to_json_metadata(fields_index: ObjectFieldsIndex) -> JSONMetadataIndex:
    '''
    Convert the objcet fields index into index based on object names. This is so the index can be jsonified.
    '''

    json_metadata_index: JSONMetadataIndex = OrderedDict()
        
    for dto_container in fields_index.values():
        json_metadata_index[dto_container.dto_name] = dto_container

    return json_metadata_index


def read_object_index(_metadata_file):

    try:
        json_metadata_index = json.load(_metadata_file)
        fields_index = convert_json_metadata_to_fields_index(json_metadata_index)
        return fields_index
    except json.JSONDecodeError:
        return OrderedDict()


def write_object_index(index: ObjectFieldsIndex, _metadata_file):
    print("conv" ,convert_fields_index_to_json_metadata(index))
    json.dump(convert_fields_index_to_json_metadata(index), _metadata_file)



def render_typing_py(object_list: list[DTOContainer], func_name: str) -> str:

    typing_py = f"from typing import TypedDict\n\n# Objects for the function {func_name}\n\n"
    for o in object_list:
        typing_py += f'{o.dto_name} = TypedDict("{o.dto_name}", {{\n'

        for field_name, field_type in o.dto_fields:
            typing_py += f'"{field_name} : {field_type},\n'

            typing_py += "})\n\n"

    return typing_py