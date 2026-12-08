from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Route 1: Serves the main HTML page
@app.route("/")
def home():
    return render_template("index.html")

# Route 2: API endpoint that receives JSON from JS and returns JSON
@app.route("/api/greet", methods=["POST"])
def greet():
    data = request.get_json()
    name = data.get("name", "").strip() or "Stranger"
    return jsonify({
        "message": f"Hello, {name}! This response came from your Python server."
    })

if __name__ == "__main__":
    app.run(debug=True)