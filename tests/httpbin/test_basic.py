import httpx
import pytest

from client import requestmethod
from config import HTTPBIN


def test_basic():
    basic = requestmethod(f"{HTTPBIN}/basic-auth/user/pass",'get',auth=('user','pass'))
    assert basic.status_code == 200

def test_basicFail():
    with pytest.raises(httpx.HTTPStatusError) as e:
        basic = requestmethod(f"{HTTPBIN}/basic-auth/user/pass",'get',auth=('user','fail'))
    assert e.value.response.status_code == 401