from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hi from Raghav.G, IoT B, roll number: 22011102071"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)
