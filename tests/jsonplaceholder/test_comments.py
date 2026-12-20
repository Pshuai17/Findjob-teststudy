import httpx
import pytest

from client import requestmethod
from config import JSONPLACEHOLDER


def test_comments():
    comments = requestmethod(f"{JSONPLACEHOLDER}/comments",'get')
    assert comments.status_code == 200
    assert len(comments.json()) == 500

def test_comments1():
    comments = requestmethod(f"{JSONPLACEHOLDER}/comments/1",'get')
    assert comments.status_code == 200
    assert comments.json()['id'] == 1

def test_commentsPostId():
    commentsPostId = requestmethod(f"{JSONPLACEHOLDER}/comments",'get',{'postId':1})
    assert commentsPostId.status_code == 200
    assert all(com['postId'] == 1 for com in commentsPostId.json())

def test_comments999999():
    with pytest.raises(httpx.HTTPStatusError) as e:
        comments999999 = requestmethod(f"{JSONPLACEHOLDER}/comments/99999999",'get')
    assert e.value.response.status_code == 404