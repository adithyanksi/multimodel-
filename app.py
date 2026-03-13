from flask import Flask, render_template, request, jsonify
import requests
import json
import os
import random
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY')

OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

AVAILABLE_MODELS = {
    "google/gemini-flash-1.5": "Google Gemini Flash 1.5",
    "openai/gpt-oss-20b:free": "OpenAI GPT-OSS 20B",
}

EMOTIONS = ["happy", "sad", "angry", "excited"]

chat_storage = {}

@app.route('/')
def index():
    """Render the main chat interface"""
    return render_template('index.html', models=AVAILABLE_MODELS)

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages and communicate with OpenRouter"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        selected_model = data.get('model', 'google/gemini-flash-1.5')
        client_session_id = data.get('session_id', None) 
        
        if not user_message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        if selected_model not in AVAILABLE_MODELS:
            selected_model = 'google/gemini-flash-1.5'
        
        if not client_session_id:
            client_session_id = f"sess_{random.randint(10000, 99999)}"
        
        if client_session_id not in chat_storage:
            chat_storage[client_session_id] = []
        
        chat_history = chat_storage[client_session_id]

        # Read emotion.json file to detect user emotion
        # emotion_file_path = os.path.join('data', 'emotion.json')
        emotion_file_path = os.path.join('models', 'fusion_result.json')
        try:
            with open(emotion_file_path, 'r') as f:
                emotion_data = json.load(f)
            detected_emotion = emotion_data.get('emotion', random.choice(EMOTIONS))
        except FileNotFoundError:
            print(f"Warning: {emotion_file_path} not found, using random emotion")
            detected_emotion = random.choice(EMOTIONS)
        except json.JSONDecodeError:
            print(f"Warning: Invalid JSON in {emotion_file_path}, using random emotion")
            detected_emotion = random.choice(EMOTIONS)
        

        # Add user message to history
        chat_history.append({
            'role': 'user',
            'content': user_message,
            'emotion': detected_emotion,
            'timestamp': datetime.now().strftime('%H:%M:%S')
        })
        
        emotion_context = f"""You are an empathetic AI assistant with high EQ. The user is currently feeling {detected_emotion}. 
        Please respond with emotional intelligence, acknowledging their {detected_emotion} state and adapting your tone accordingly.
        Add at least one sentence acknowledging the emotion in your response."""
        
        messages = [{
            "role": "system",
            "content": emotion_context
        }]
        
        # Add recent chat history (last 10 messages)
        for msg in chat_history[-10:]:
            if msg['role'] in ['user', 'assistant']:
                messages.append({"role": msg['role'], "content": msg['content']})
        
        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:5000",
            "X-Title": "Flask Chat App"
        }
        
        payload = {
            "model": selected_model,
            "messages": messages,
            "temperature": 0.8,
            "max_tokens": 1000
        }
        
        response = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            assistant_message = result['choices'][0]['message']['content']
            # Refer https://openrouter.ai/docs/api-reference/chat-completion for response structure
            
            # Add assistant message to history
            chat_history.append({
                'role': 'assistant',
                'content': assistant_message,
                'timestamp': datetime.now().strftime('%H:%M:%S')
            })
            
            return jsonify({
                'response': assistant_message,
                'detected_emotion': detected_emotion,
                'model_used': AVAILABLE_MODELS[selected_model],
                'session_id': client_session_id,
                'status': 'success'
            })
        else:
            error_msg = f"API Error: {response.status_code}"
            try:
                error_details = response.json()
                error_msg += f" - {error_details.get('error', {}).get('message', 'Unknown error')}"
            except:
                error_msg += f" - {response.text}"
            
            return jsonify({'error': error_msg}), 500
            
    except requests.RequestException as e:
        return jsonify({'error': f'Network error: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
