import httpx
import pytest

from client import requestmethod
from config import HTTPBIN


def test_status200():
    sta200 = requestmethod(f"{HTTPBIN}/status/200",'get')
    assert sta200.status_code == 200

def test_status404():
    with pytest.raises(httpx.HTTPStatusError) as e:
        sta200 = requestmethod(f"{HTTPBIN}/status/404",'get')
    assert e.value.response.status_code == 404

def test_status500():
    with pytest.raises(httpx.HTTPStatusError) as e:
        sta200 = requestmethod(f"{HTTPBIN}/status/500",'get')
    assert e.value.response.status_code == 500

def test_statusDelay2():
    staD2 = requestmethod(f"{HTTPBIN}/delay/2",'get')
    assert staD2.status_code == 200

def test_statusDelay10():
    with pytest.raises(httpx.TimeoutException):
        staD2 = requestmethod(f"{HTTPBIN}/delay/10",'get')

