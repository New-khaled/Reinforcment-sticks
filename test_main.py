import main
from main import update_all

def test_updates():
    assert (update_all(-2, {2:1, 4:0, 1:2}, {1:[3,3,3], 2:[3,3,3], 3:[3,3,3], 4:[3,3,3]})) == ({1:[3,3,1], 2:[3,1,3], 3:[3,3,3], 4:[1,3,3]})


