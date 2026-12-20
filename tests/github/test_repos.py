import re

from client import requestmethod
from config import GITHUB


def test_repos():
    repos = requestmethod(f"{GITHUB}/users/octocat/repos",'get',{'per_page':'5','page':'1'})
    assert repos.status_code == 200
    assert len(repos.json()) == 5
    assert "link" in repos.headers

def test_reposlink():
    repos = requestmethod(f"{GITHUB}/users/octocat/repos",'get',{'per_page':'5','page':'1'})
    link = repos.headers['Link']
    m = re.search(r'<([^>]+)>;\s*rel="next"', link)
    next_url = m.group(1)
    next = requestmethod(next_url,'get')
    assert next.status_code == 200