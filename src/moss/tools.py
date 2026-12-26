from functools import wraps 
import os
from typing import Callable
import json
import inspect
import pathlib
from contextlib import contextmanager

from moss.helpers import to_camel_case, read_object_index, write_object_index
from moss.parsers import _update_object_index_from_list, _update_object_index_from_dict
from moss.moss_types import *
from moss.dict_prob_policies import DEFAULT_DICT_PROBE_POLICIES



def monitor_factory(_metadata_file):
    def monitor(func: Callable):
        '''
        Monitors the output of a callable. Parses the output and adds to JSON
        '''
        @wraps(func)
        def inner(*args, **kwds):


            # load metadata for this file. Each file gets its own meta data, stored in a JSON file. 
            # The metadata contains a list of callables, their signiture, and the data top level data type they return

            # the object index is a list of every dto that has been previouslt parsed. allows moss to skip parsing objects if it has been seen before 
            object_fields_index: ObjectFieldsIndex = read_object_index(_metadata_file)

            output = func(*args, **kwds)

            if not isinstance(output, (dict, list)):
                return type(output)

            function_name = func.__name__

            settings = Settings(
                trust_keyvalue_consistency=True,
                max_recursion_depth=30,
                force_rewrite=True,
                trust_list_homogeneity=True,
                dict_probe_policies=DEFAULT_DICT_PROBE_POLICIES
            )

            if isinstance(output, list):

                parent_object_name = to_camel_case(function_name) + "_list"
                object_fields_index, _ = _update_object_index_from_list(
                    output, 
                    object_fields_index, 
                    parent_object_name,
                    settings
                    )

            elif isinstance(output, dict):

                top_level_object_name = to_camel_case(function_name) + "_dto"
                object_fields_index = _update_object_index_from_dict(
                    output,
                    object_fields_index,
                    top_level_object_name,
                    settings
                )

            else:
                pass

            print(object_fields_index)
            write_object_index(object_fields_index, _metadata_file)
            
            return output
        return inner
    return monitor


        

        
