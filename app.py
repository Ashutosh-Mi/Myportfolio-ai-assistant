from flask import Flask, render_template, request, jsonify

from groq import Groq

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables before importing modules that may rely on them
load_dotenv()

from rag import extract_text, split_text
from vectorstore import add_chunks, search


# CREATE FLASK APP
app = Flask(__name__)


# CREATE GROQ CLIENT
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# LOAD PROFILE CONTENT FROM ALL PDF AND TXT FILES IN THE FOLDER
source_folder = Path('.')
source_files = sorted(source_folder.glob('*.pdf')) + sorted(source_folder.glob('*.txt'))
texts = []
for file_path in source_files:
    try:
        texts.append(extract_text(file_path))
    except Exception as exc:
        print(f"Failed to read {file_path}: {exc}")

if not texts:
    raise FileNotFoundError('No profile source files found. Add at least one .pdf or .txt file.')

text = "\n".join(texts)
chunks = split_text(text)
add_chunks(chunks)


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# CHAT ROUTE
@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"]

    # SEARCH RELEVANT INFO
    relevant_chunks = search(user_message)

    context = "\n".join(relevant_chunks)

    # ASK AI USING CONTEXT
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",

        messages=[
            {
                "role": "system",
                "content": f"""
                You are an AI portfolio assistant.

                Answer questions ONLY using the provided context.

                If answer is not found in context,
                politely say information is unavailable.

                Context:
                {context}
                """
            },

            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    bot_reply = response.choices[0].message.content

    return jsonify({
        "reply": bot_reply
    })


# RUN APP
if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_DEBUG", "False").lower() == "true"
    app.run(debug=debug_mode)
