import os
from flask import Flask, jsonify, render_template
app = Flask(__name__)
@app.get('/')
def index():
    return render_template('index.html', environment=os.getenv('APP_ENV','development'), version=os.getenv('APP_VERSION','0.1.0'))
@app.get('/healthz')
def healthz(): return jsonify(status='ok')
@app.get('/readyz')
def readyz(): return jsonify(status='ready')
@app.get('/api/info')
def info(): return jsonify(application='bank-platform-demo', environment=os.getenv('APP_ENV','development'), version=os.getenv('APP_VERSION','0.1.0'))
