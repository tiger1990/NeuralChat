from flask import Flask, request, jsonify, render_template
import time
from config import MODELS
from openai import OpenAI

# pip install python-dotenv
# create .env file and add your OpenAI API key as:
from dotenv import load_dotenv
#import os
load_dotenv()  # Loads .env file into environment
#Optional: test if key is loaded
#print("OPENAI_API_KEY:", os.getenv("OPENAI_API_KEY"))
# Now OpenAI SDK can read it automatically
# OR 
# if mac set in ./bash_profile or .zshrc:
# export OPENAI_API_KEY=your-api-key-here
# -----------------------------
# 1️⃣ No need of below if above done : Set OpenAI API Key
# -----------------------------
#os.environ["OPENAI_API_KEY"] = "your-api-key-here"

client = OpenAI()
# -----------------------------
# 2️⃣ Flask App
# -----------------------------
app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    user_message = data.get('message')
    model = data.get('model')
    
    if not user_message or not model:
        return jsonify({"error": "Missing message or model selection"}), 400

    if model not in MODELS:
        return jsonify({"error": "Invalid model selection"}), 400

    # System prompt to guide assistant behavior
    system_prompt = "You are an AI assistant helping with customer inquiries. Provide a helpful and concise response."
    start_time = time.time()
    start_time_str = time.strftime('%m %d %Y %H:%M:%S', time.localtime(start_time))

    try:
        # Choose OpenAI model based on selection
        model_cfg = MODELS[model]
        print(model_cfg)
        # Call OpenAI Chat API
        response = client.chat.completions.create(
            model=model_cfg["model_name"],
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            max_tokens=model_cfg["max_tokens"],
            temperature=model_cfg["temperature"]
        )
        answer = response.choices[0].message.content
        result = {
            "response": answer,
            "duration": time.time() - start_time,
            "start_time": start_time_str
        }
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host="127.0.0.1", port=5000)