from client import requestmethod
from config import JSONPLACEHOLDER
import csv


def post():
    post1 = requestmethod(f'{JSONPLACEHOLDER}/posts/1','get')
    print(post1.json())

def comments():
    comments = requestmethod(f"{JSONPLACEHOLDER}/comments",'get',{'postId':1})
    print(comments.json())

def todosCompleted():
    todoscom = requestmethod(f"{JSONPLACEHOLDER}/todos",'get',{'completed':True})
    print(todoscom.json())

if __name__ == '__main__':
    todosCompleted()