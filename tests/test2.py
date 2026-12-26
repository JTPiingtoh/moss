import pathlib

from moss.tools import monitor_factory


_moss_metadata_file = open(pathlib.Path(__file__).parent.resolve() / ".mossmetadata.json", "w+")


@monitor_factory(_moss_metadata_file)
def goo():
    return 1

