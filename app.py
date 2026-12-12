from flask import Flask, jsonify

app = Flask(__name__)


def add(a: int, b: int) -> int:
    return a + b


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/add/<int:a>/<int:b>")
def add_route(a: int, b: int):
    return jsonify({"result": add(a, b)}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4000)
