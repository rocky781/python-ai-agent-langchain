"""
Web interface for the AI agent using Flask
"""
from flask import Flask, request, jsonify, render_template_string
from agent import run_agent
from agent_memory import chat_with_memory
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Agent Web Interface</title>
    <style>
        body { font-family: Arial; max-width: 800px; margin: 50px auto; padding: 20px; }
        .chat { height: 400px; overflow-y: scroll; border: 1px solid #ccc; padding: 10px; margin-bottom: 20px; }
        .message { margin: 10px 0; padding: 10px; border-radius: 5px; }
        .user { background-color: #e6f2ff; }
        .agent { background-color: #f2ffe6; }
        input, button { padding: 10px; margin: 5px 0; }
    </style>
</head>
<body>
    <h1>AI Agent</h1>
    <div class="chat" id="chat"></div>
    <input type="text" id="message" placeholder="Enter your message..." style="width: 70%;">
    <button onclick="sendMessage()">Send</button>
    <script>
        function sendMessage() {
            const input = document.getElementById('message');
            const message = input.value;
            if (!message) return;
            
            addMessage('You', message, 'user');
            input.value = '';
            
            fetch('/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({message: message})
            })
            .then(response => response.json())
            .then(data => {
                addMessage('Agent', data.response, 'agent');
            });
        }
        
        function addMessage(sender, text, className) {
            const chat = document.getElementById('chat');
            chat.innerHTML += '<div class="message ' + className + '"><strong>' + sender + ':</strong> ' + text + '</div>';
            chat.scrollTop = chat.scrollHeight;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message', '')
    try:
        response = run_agent(message)
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'response': f'Error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
