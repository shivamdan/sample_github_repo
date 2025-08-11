from flask import Flask, request, jsonify, render_template
from datetime import datetime
from collections import deque

app = Flask(__name__)
# Store last 10 messages (FIFO)
message_history = deque(maxlen=10)  # ← This enforces the 10-message limit

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400
    
    # Add user message (automatically removes oldest if >10)
    message_history.append({
        'text': user_message,
        'sender': 'user',
        'timestamp': datetime.now().isoformat()
    })
    
    bot_response = generate_bot_response(user_message)
    
    # Add bot response (counts toward the 10-message limit)
    message_history.append({
        'text': bot_response,
        'sender': 'bot',
        'timestamp': datetime.now().isoformat()
    })
    
    return jsonify({
        'response': bot_response,
        'message_history': list(message_history)  # Convert deque to list for JSON
    })

def generate_bot_response(user_message):
    user_message = user_message.lower()
    
    responses = {
        'hello': "Hello! How can I help?",
        'hi': "Hi there!",
        'how are you': "I'm a bot, so I'm always good!",
        'bye': "Goodbye! Come back soon!",
        'thank': "You're welcome!",
        'name': "I'm ChatBot v1.0"
    }
    
    for keyword, response in responses.items():
        if keyword in user_message:
            return response
    
    return "I didn't understand that. Try asking about greetings, my name, or saying thanks/bye."

if __name__ == '__main__':
    app.run(debug=True)