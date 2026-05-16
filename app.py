from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv
import os
import time
import firebase_admin
from firebase_admin import credentials, db
cred = credentials.Certificate("firebase_key.json")
firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://event-gpt-ai-default-rtdb.asia-southeast1.firebasedatabase.app/'
})
from utils.retriever import load_retriever
from utils.prompt import build_prompt
load_dotenv()
api_key = os.getenv("API")
client = genai.Client(api_key=api_key)
retriever = load_retriever()
app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/generate", methods=["POST"])
def generate():

    try:
        data = request.json
        event = data["event"]
        budget = data["budget"]
        event = event.lower().strip()
        event_mapping = {

            "wedding": "Wedding",

            "birthday": "Birthday Party",
            "birthday party": "Birthday Party",

            "college fest": "College Fest",
            "college fests": "College Fest",
            "fest": "College Fest",
            "fests": "College Fest",

            "concert": "Concert",

            "corporate": "Corporate Event",
            "corporate event": "Corporate Event",

            "tech": "Tech Event",
            "tech event": "Tech Event",

            "cultural": "Cultural Event",
            "cultural event": "Cultural Event"
        }
        if event not in event_mapping:

            return jsonify({
                "response": "❌ Invalid event type. Try Wedding, College Fest, Concert, Tech Event, Birthday Party, etc."
            })
        event = event_mapping[event]

        print("Event:", event)
        print("Budget:", budget)
        docs = retriever.invoke(event)

        print("Retriever Working")
        prompt = build_prompt(event, budget, docs)

        print("Prompt Built")
        retries = 3
        result = ""
        for attempt in range(retries):
            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )
                result = response.text
                print("Gemini Response Received")
                break
            except Exception as e:
                error_msg = str(e)
                print("Gemini Error:", error_msg)
                if "503" in error_msg or "UNAVAILABLE" in error_msg:
                    print(f"Retrying... {attempt + 1}")
                    time.sleep(5)
                else:
                    raise e
        if result == "":
            result = "⚠️ AI servers are busy now. Please try again after 1 minute."
        contact_details = """

📞 Contact Organizer

Organizer Name: Event GPT Team
Phone: +91xyz
Email: support@eventgpt.com
"""
        result += contact_details
        ref = db.reference("events")
        ref.push({
            "event": event,
            "budget": budget,
            "result": result
        })
        print("Firebase Stored")
        return jsonify({
            "response": result
        })
    except Exception as e:
        print("ERROR:", str(e))
        return jsonify({
            "response": f"Server Error: {str(e)}"
        }), 500
if __name__ == "__main__":
    app.run(debug=True)