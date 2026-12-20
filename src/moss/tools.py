from functools import wraps 
import os
from typing import Callable

from moss.helpers import to_camel_case
from moss.parsers import _update_object_index_from_list
from moss.moss_types import *

def monitor(func: Callable):
    @wraps(func)
    def inner(*args, **kwds):

        output = func(*args, **kwds)

        if not isinstance(output, (dict, list)):
            return type(output)

        function_name = func.__name__

        output_type: str

        object_index: ObjectTypeIndex | None = None

        if isinstance(output, list):

            object_index, output_type = _update_object_index_from_list(output, object_index, )
