from functools import wraps 
import os
from typing import Callable

from moss.helpers import to_camel_case
from moss.parsers import _update_object_index_from_list, _update_object_index_from_dict
from moss.moss_types import *
from dict_prob_policies import DEFAULT_DICT_PROBE_POLICIES

def monitor(func: Callable):
    @wraps(func)
    def inner(*args, **kwds):

        output = func(*args, **kwds)

        if not isinstance(output, (dict, list)):
            return type(output)

        function_name = func.__name__

        output_type: str

        object_index: ObjectTypeIndex = OrderedDict()

        settings = Settings(
            trust_keyvalue_consistency=True,
            max_recursion_depth=30,
            force_rewrite=True,
            trust_list_homogeneity=True,
            dict_probe_policies=DEFAULT_DICT_PROBE_POLICIES
        )

        if isinstance(output, list):

            parent_object_name = to_camel_case(function_name) + "_list"
            object_index, _ = _update_object_index_from_list(
                output, 
                object_index, 
                parent_object_name,
                settings
                )

        elif isinstance(output, dict):

            top_level_object_name = to_camel_case(function_name) + "_dto"
            object_index = _update_object_index_from_dict(
                output,
                object_index,
                top_level_object_name,
                settings
            )

        else:
            pass

        
