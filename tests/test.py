from moss.tools import monitor

@monitor
def test(foo):
    return 1

@monitor
def test1(foo):
    return 1