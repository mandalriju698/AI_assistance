from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
from groq import Groq   # ✅ changed

app = Flask(__name__)

load_dotenv()

# ✅ Use GROQ API KEY
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.route("/")
def hello_world():
    return render_template("index.html")

# ✅ ASK ROUTE
@app.route("/ask", methods=["POST"])
def ask():
    try:
        question = request.form.get("question")

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # ✅ valid Groq model
            messages=[
                {"role": "system", "content": "Act like a helpful personal assistant"},
                {"role": "user", "content": question}
            ],
            temperature=0.7,
            max_tokens=512
        )

        answer = response.choices[0].message.content
        return jsonify({"response": answer})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ✅ SUMMARIZE ROUTE
@app.route("/summarize", methods=["POST"])
def summarize():
    try:
        email_text = request.form.get("email")

        prompt = f"Summarize the following email in 2-3 sentences:\n{email_text}"

        response = client.chat.completions.create(
            model="llama3-8b-8192",  # ✅ same model
            messages=[
                {"role": "system", "content": "Act like an expert email assistant"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=512
        )

        summary = response.choices[0].message.content
        return jsonify({"response": summary})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)