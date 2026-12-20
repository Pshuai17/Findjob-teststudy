import httpx
import logging

client = httpx.Client()
def requestmethod(url:str, method:str, params:dict = None, headers:dict = None,json:dict = None,auth:tuple = None,follow_redirects:bool = True):
    last_error = None
    if not url:
        raise ValueError('无请求路径')
    for i in range(1,4):
        try:
            resp = client.request(method, url, params=params, headers=headers,json=json, timeout=3,auth=auth,follow_redirects=follow_redirects)
            resp.raise_for_status()
            return resp
        except httpx.HTTPStatusError as e:
            if e.response.status_code != 500:
                print(f"请求失败，状态码:{e.response.status_code}")
                logging.error(e)
                raise
            print(f"第{i}次请求，请求失败，状态码为:{e.response.status_code}")
            last_error = e
            logging.error(e)
        except httpx.TimeoutException as e:
            print(f"第{i}次请求，请求超时")
            last_error = e
            logging.error(e)
        except httpx.ConnectError as e:
            print(f"第{i}次请求，连接失败")
            last_error = e
            logging.error(e)
    raise last_error