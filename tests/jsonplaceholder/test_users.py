from http.client import HTTPException

import httpx
import pytest
from client import requestmethod
from config import JSONPLACEHOLDER



@pytest.mark.parametrize("userId,excepted_name",[
    (1,'Leanne Graham'),
    (10,'Clementina DuBuque')
])
def test_user_name(userId, excepted_name):
    user1 = requestmethod(f"{JSONPLACEHOLDER}/users/{userId}",'get')
    assert user1.status_code == 200
    assert user1.json()['name'] == excepted_name

def test_user1_id1():
    user1 = requestmethod(f"{JSONPLACEHOLDER}/users/1",'get')
    assert user1.json()['id'] == 1

def test_user10():
    user10 = requestmethod(f"{JSONPLACEHOLDER}/users/10",'get')
    assert user10.status_code == 200
    assert user10.json()['name'] == "Clementina DuBuque"

def test_user9999999():
    with pytest.raises(httpx.HTTPStatusError) as status_err:
        user9999999 = requestmethod(f"{JSONPLACEHOLDER}/users/99999999",'get')
    assert status_err.value.response.status_code == 404

