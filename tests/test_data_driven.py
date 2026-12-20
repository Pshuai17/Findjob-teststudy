import csv

import pytest

from client import requestmethod
from config import JSONPLACEHOLDER

def read_csv():
    with open(r"C:\Users\35505\PycharmProjects\api-test-framework\data\case.csv") as csvfile:
        reader = csv.reader(csvfile)
        return list(reader)[1:]

@pytest.mark.parametrize("url,method,exceped_status",read_csv())
def test_data_driven(url,method,exceped_status):
    driverresp = requestmethod(f"{JSONPLACEHOLDER}{url}",method)
    assert driverresp.status_code == int(exceped_status)
