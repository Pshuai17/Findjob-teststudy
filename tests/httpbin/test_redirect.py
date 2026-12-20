import httpx
import pytest

from client import requestmethod
from config import HTTPBIN


def test_redirect():
    redirect = requestmethod(f"{HTTPBIN}/redirect/2",'get')
    assert redirect.status_code == 200

def test_redirectFail():
    with pytest.raises(httpx.HTTPStatusError) as e:
        redirect = requestmethod(f"{HTTPBIN}/redirect/2",'get',follow_redirects=False)
    assert e.value.response.status_code == 302

def test_redirectFailUrl():
    with pytest.raises(httpx.HTTPStatusError) as e:
        redirect = requestmethod(f"{HTTPBIN}/redirect-to?url=https://example.com",'get',follow_redirects=False)
    assert e.value.response.status_code == 302

def test_redirectUrl():
    edirect = requestmethod(f"{HTTPBIN}/redirect-to?url=https://example.com",'get')
    assert edirect.status_code == 200