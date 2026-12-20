from http import HTTPStatus

import pytest
from httpx import HTTPStatusError

from client import requestmethod
from config import JSONPLACEHOLDER


def test_post():
    post = requestmethod(f'{JSONPLACEHOLDER}/posts','get')
    assert post.status_code == 200
    assert len(post.json()) == 100

def test_post1():
    post1 = requestmethod(f'{JSONPLACEHOLDER}/posts/1','get')
    assert post1.status_code == 200
    assert post1.json()['id'] == 1

def test_post999999():
    with pytest.raises(HTTPStatusError) as e:
        post999999 = requestmethod(f'{JSONPLACEHOLDER}/posts/999999','get')
    assert e.value.response.status_code == 404

def test_postID1():
    postID1 = requestmethod(f'{JSONPLACEHOLDER}/posts','get',{'userId':1})
    assert postID1.status_code == 200
    assert len(postID1.json()) == 10
    assert all(p['userId'] == 1 for p in postID1.json())

def test_pposts():
    body = {'userId':1,'title':'test','body':'test'}
    pposts = requestmethod(f'{JSONPLACEHOLDER}/posts','post',json=body)
    assert pposts.status_code == 201
    assert pposts.json()['title'] == 'test'

def test_postId999():
    postId999 = requestmethod(f'{JSONPLACEHOLDER}/posts','get',{'userId':999})
    assert postId999.status_code == 200
    assert postId999.json() == []

def test_postsPatch():
    postPatch = requestmethod(f'{JSONPLACEHOLDER}/posts/1','patch',json={'title': 'new'})
    assert postPatch.status_code == 200
    assert postPatch.json()['title'] == 'new'
