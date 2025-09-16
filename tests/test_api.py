
from fastapi.testclient import TestClient
from app.main import app

def test_health():
    c = TestClient(app)
    assert c.get('/health').json()['status']=='ok'

def test_fib():
    c = TestClient(app)
    assert c.get('/fibonacci/0').json()['value']==0
    assert c.get('/fibonacci/7').json()['value']==13
