import httpx
import pytest

from client import requestmethod
from config import GITHUB


def test_ocrocat():
    ocrocat = requestmethod(f"{GITHUB}/users/octocat",'get')
    assert ocrocat.status_code == 200

def test_repos():
    ocrocat = requestmethod(f"{GITHUB}/users/octocat/repos",'get')
    assert ocrocat.status_code == 200

def test_nonusers():
    with pytest.raises(httpx.HTTPStatusError) as e:
        ocrocat = requestmethod(f"{GITHUB}/users/不存在的用户名",'get')
    assert e.value.response.status_code == 404