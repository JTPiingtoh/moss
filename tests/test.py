from moss.tools import monitor_factory
import sys
from importlib import import_module

from test2 import goo


_moss_metadata_file = __name__ + "_metadata"


_meta_data_list = []



for module in sys.modules.values():
    try:
        _meta_data_list.append(getattr(module, "_moss_metadata_file"))
    except:
        continue


@monitor_factory(_moss_metadata_file)
def foo():
    return "hello!"

print(_meta_data_list)