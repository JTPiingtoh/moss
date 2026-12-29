def monitor_preprocessor(source_code: str):
    '''
    Adds the stubforge monitor factory to any functions annoted with: #stubforge.monitor.
    Self inserts into all imported files via the MossLoader.
    '''

    new_code = "import stubforge\nimport loaders\nloaders.install()\n"

    lines = source_code.splitlines()

    for i, line in enumerate(source_code.splitlines()):

        next_line = ""

        try:
            next_line = lines[i+1]
        except IndexError:
            pass
        
        newline: str     

        squished_line = ''.join(line.split())

        if "#stubforge.monitor" in squished_line and next_line[:3] == "def":
            newline = "@stubforge.monitor"
        else:
            newline = line

        new_code += newline + "\n"


    return new_code