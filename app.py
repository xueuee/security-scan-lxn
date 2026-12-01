from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    try:
        data = request.get_json()
        num1 = float(data["num1"])
        num2 = float(data["num2"])
        operation = data["operation"]
    except (TypeError, ValueError, KeyError):
        return jsonify({"error": "Invalid input"}), 400

    if operation == "add":
        result = num1 + num2
    elif operation == "subtract":
        result = num1 - num2
    elif operation == "multiply":
        result = num1 * num2
    elif operation == "divide":
        if num2 == 0:
            return jsonify({"error": "Cannot divide by zero"}), 400
        result = num1 / num2
    else:
        return jsonify({"error": "Invalid operation"}), 400

    return jsonify({"result": result})


if __name__ == "__main__":
    # Teaching setting: debug mode and all-interfaces binding are fixed in G6.
    app.run(host="0.0.0.0", port=5000, debug=True)
