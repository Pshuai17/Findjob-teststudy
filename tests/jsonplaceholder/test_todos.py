from client import requestmethod
from config import JSONPLACEHOLDER


def test_todosCompleted():
    todoscom = requestmethod(f"{JSONPLACEHOLDER}/todos",'get',{'completed':'true'})
    assert todoscom.status_code == 200
    assert all(isinstance(comp['completed'],bool) for comp in todoscom.json())
    assert len(todoscom.json()) == 90