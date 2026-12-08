from flask import Flask, jsonify, request

app = Flask(__name__)

ITEMS = []


def multiply(a: int, b: int) -> int:
    return a * b


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/multiply/<int:a>/<int:b>")
def multiply_route(a: int, b: int):
    return jsonify({"product": multiply(a, b)}), 200


@app.route("/items", methods=["GET", "POST"])
def items():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        name = data.get("name")
        if not name:
            return jsonify({"error": "name is required"}), 400
        item = {"id": len(ITEMS) + 1, "name": name}
        ITEMS.append(item)
        return jsonify(item), 201
    return jsonify({"items": ITEMS}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)