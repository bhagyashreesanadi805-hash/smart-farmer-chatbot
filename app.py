from flask import Flask, render_template, request, jsonify
from google import genai
import os

app = Flask(__name__)

# Check Gemini API key
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    print("ERROR: GEMINI_API_KEY is missing!")

client = genai.Client(api_key=api_key) if api_key else None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"reply": "Please enter a question."}), 400

    if not client:
        return jsonify({"reply": "Gemini API key is missing."}), 500

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=f"""
You are Smart Farmer Assistant.

Answer the farmer's questions in simple language.
Help with:
- Crops
- Seeds
- Fertilizers
- Irrigation
- Plant diseases
- Farming methods

If the user says hello, greet them politely.

User question: {message}
"""
        )

        answer = response.text

        if not answer:
            answer = "Sorry, I could not generate an answer."

        return jsonify({"reply": answer})

    except Exception as e:
        print("GEMINI ERROR:", repr(e))
        return jsonify({
            "reply": "Gemini error. Please check the Cloud Shell terminal."
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)