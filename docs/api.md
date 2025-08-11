# ChatBot v1.0 – Flask Web Application

## 📌 Overview
This project is a **simple chatbot web application** built with **Flask**.  
It allows users to send messages to a bot and receive responses in real time, maintaining a **message history of the last 10 messages** (including both user and bot messages).  

The bot responds with predefined answers based on keywords in the user’s input.

---

## 🛠 Features
- Web interface for chatting (served via `index.html`)
- Stores the **last 10 messages** using Python's `deque`
- Predefined keyword-based responses
- JSON-based API endpoint for chat communication
- Includes timestamps for each message

---

## 📂 Project Structure
project/
│── app.py # Main Flask application
│── templates/
│ └── index.html # Frontend chat interface

yaml
Copy
Edit

---

## 📦 Requirements
- Python 3.x
- Flask

Install dependencies:
```bash
pip install flask
🚀 How to Run
Clone the repository:

bash
Copy
Edit
git clone <your_repo_url>
cd <project_folder>
Install dependencies:

bash
Copy
Edit
pip install flask
Run the application:

bash
Copy
Edit
python app.py
Open your browser and visit:

cpp
Copy
Edit
http://127.0.0.1:5000/
📌 API Endpoints
GET /
Renders the chat interface (index.html).

POST /chat
Accepts a user message and returns the bot’s response along with the last 10 messages in history.

Request (JSON):

json
Copy
Edit
{
    "message": "Hello"
}
Response (JSON):

json
Copy
Edit
{
    "response": "Hello! How can I help?",
    "message_history": [
        {
            "text": "Hello",
            "sender": "user",
            "timestamp": "2025-08-11T12:34:56.789123"
        },
        {
            "text": "Hello! How can I help?",
            "sender": "bot",
            "timestamp": "2025-08-11T12:34:56.789456"
        }
    ]
}
🔍 Function Reference
home()
Route: /

Method: GET

Description: Renders the index.html template.

chat()
Route: /chat

Method: POST

Description:

Reads user message from JSON request

Appends it to message_history (max 10 messages)

Generates bot response using generate_bot_response()

Returns bot response and updated message history in JSON format

generate_bot_response(user_message)
Parameters:

user_message (str): Message from the user

Returns: (str) Bot’s response

Logic:

Converts input to lowercase

Searches for keywords:

"hello" → "Hello! How can I help?"

"hi" → "Hi there!"

"how are you" → "I'm a bot, so I'm always good!"

"bye" → "Goodbye! Come back soon!"

"thank" → "You're welcome!"

"name" → "I'm ChatBot v1.0"

Default response: "I didn't understand that. Try asking about greetings, my name, or saying thanks/bye."

📜 Notes
deque(maxlen=10) automatically removes the oldest messages when the limit is reached.

All timestamps are in ISO 8601 format.

The bot logic is keyword-based and does not use AI/NLP.

📄 License
This project is licensed under the MIT License.