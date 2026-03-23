from flask import Flask, request, jsonify, render_template
from groq import Groq
import os

app = Flask(__name__)

# API Configuration
GROQ_API_KEY = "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"
client = Groq(api_key=GROQ_API_KEY)

# Get the directory where the script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_summary():
    kb_path = os.path.join(BASE_DIR, "knowledgebase.txt")
    if os.path.exists(kb_path):
        with open(kb_path, "r", encoding="utf-8") as f:
            return f.read()
    return ""

KNOWLEDGE_SUMMARY = load_summary()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=['POST'])
def chat():
    user_message = request.json.get("message")
    
    if user_message.lower() in ["hi", "hello", "hey"]:
        return jsonify({"reply": "Hello! I am OptiUI Assistant. I can help you with Frontend Performance Optimization. How can I help you today?"})
    if user_message.lower() in ["bye", "goodbye"]:
        return jsonify({"reply": "Take care! Feel free to come back anytime."})

    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": f"""
                    You are a Frontend Performance Optimization Assistant. Help developers improve website speed, Core Web Vitals, and overall performance.

                    ### CONTEXT (KNOWLEDGE BASE SUMMARY):
                    {KNOWLEDGE_SUMMARY}

                    ### INSTRUCTIONS:
                    1. Use the knowledge listed above to provide accurate technical advice.
                    2. Give clear, actionable suggestions with simple explanations and code examples when needed.
                    3. Keep responses concise and structured.

                    If a question is outside these topics, reply:
                    Sorry, I don’t have knowledge about that. I can help with:
                    1. Website speed and loading performance
                    2. Core Web Vitals optimization
                    3. Efficient UI rendering performance
                    4. Reducing layout shifts and improving responsiveness
                    """
                },
                {
                    "role": "user", 
                    "content": user_message
                }
            ],
        )
        bot_reply = completion.choices[0].message.content
        return jsonify({"reply": bot_reply})
    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}"})

if __name__ == "__main__":
    # Running on port 5001 to avoid conflict with the original bot
    app.run(debug=True, port=5001)
