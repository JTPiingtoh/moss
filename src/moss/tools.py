from functools import wraps 
import os
from typing import Callable
import json
import inspect
import pathlib
from contextlib import contextmanager

from moss.helpers import to_camel_case
from moss.parsers import _update_object_index_from_list, _update_object_index_from_dict
from moss.moss_types import *
from dict_prob_policies import DEFAULT_DICT_PROBE_POLICIES


def get_func_metadata_file_path(func):

    func_file_parent = pathlib.PurePath(inspect.getfile(func)).parent
    # the function metadata will be stored in a .mossmedata file that sits 
    # in the same dir as the function's file. each file in that dir gets its own .mossfilematadata.metadata
    return

def load_object_index(func: Callable, _metadata_file):

    # test whether metadata exists for file containing function




    # if file exists, open it

    

    return

def monitor_factory(_open_metadata_file):
    def monitor(func: Callable):
        '''
        Monitors the output of a callable. Parses the output and adds to JSON
        '''
        @wraps(func)
        def inner(*args, **kwds):


            # load metadata for this file. Each file gets its own meta data, stored in a JSON file. 
            # The metadata contains a list of callables, their signiture, and the data top level data type they return

            # the object index is a list of every dto that has been previouslt parsed. allows moss to skip parsing objects if it has been seen before 
            object_index = load_object_index(func, _metadata_file)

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

    return monitor


        

        
