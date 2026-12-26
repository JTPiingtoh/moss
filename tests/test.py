from moss.tools import monitor_factory
import sys
import pathlib

from pp import _get_metadata_file

_moss_metadata_file = _get_metadata_file(__file__)

_meta_data_list = [_moss_metadata_file]

for module in sys.modules.values():
    try:
        _meta_data_list.append(getattr(module, "_moss_metadata_file"))
    except:
        continue

@monitor_factory(_moss_metadata_file)
def foo():
    return {"a" : 1, "b" : 2}

foo()

for f in _meta_data_list:

    f.close()