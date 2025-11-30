from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({
        "message": "Welcome to Flask App!"
    })

@app.route('/api')
def api():
    return jsonify({
        "message": "Backend API!"
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy"
    })

@app.route('/ready')
def ready():
    return jsonify({
        "status": "ready"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
