import pathlib

def _get_metadata_file(file: str):
    return open(pathlib.Path(file).parent.resolve() / ".mossmetadata.json", "w+")
