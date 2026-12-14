from app.app import app

def test_health():
    c=app.test_client()
    assert c.get('/healthz').status_code == 200
    assert c.get('/readyz').status_code == 200

def test_info():
    r=app.test_client().get('/api/info')
    assert r.status_code == 200
    assert r.json['application'] == 'bank-platform-demo'
