from client import requestmethod
from config import GITHUB


def test_limit():
     limit = requestmethod(f"{GITHUB}/rate_limit",'get')
     assert limit.status_code == 200
     assert limit.json()['resources']["core"]["limit"] > 0
     assert limit.json()['resources']["core"]["remaining"] >= 0