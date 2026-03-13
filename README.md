# Flask AI Chat Interface

A modern, responsive chat interface built with Flask that integrates with OpenRouter's free Gemini model for AI conversations.

## Features

-  AI-powered chat using multiple free models via OpenRouter
-  Automatic emotion detection and emotionally-aware responses
-  Responsive design that works on desktop and mobile
-  Session-based chat history
-  Working clear chat functionality
-  Model selection dropdown with emotional processing capabilities
-  Fast and lightweight
-  Real-time typing indicators
-  Emotion badges for user messages

## Screenshots

The interface features a modern gradient design with:
- Model selection dropdown in the header for choosing different AI models
- User messages on the right (blue gradient) with emotion badges
- AI responses on the left (white with shadow) showing detected emotions
- Typing indicators when AI is responding
- Emotion-aware responses that adapt to user's detected emotional state
- Clean, intuitive design with working clear functionality

## Setup Instructions

### 1. Prerequisites
- Python 3.7 or higher
- A free OpenRouter account (for API access)

### 2. Installation

1. **Clone or download this project**

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # or
   source venv/bin/activate  # On Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### 3. Get Your Free OpenRouter API Key

1. Visit [OpenRouter](https://openrouter.ai/keys)
2. Sign up for a free account
3. Create a new API key
4. The free tier includes access to Gemini models with generous limits

### 4. Configure Environment Variables

1. **Copy the example environment file:**
   ```bash
   copy .env.example .env  # On Windows
   # or
   cp .env.example .env    # On macOS/Linux
   ```

2. **Edit the `.env` file and add your API key:**
   ```
   OPENROUTER_API_KEY=
   FLASK_SECRET_KEY=
   ```

### 5. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Usage

1. Open your web browser and go to `http://localhost:5000`
2. Select your preferred AI model from the dropdown in the header
3. Start typing your message in the input field at the bottom
4. The system will automatically detect your emotional state (happy, sad, angry, excited)
5. Press Enter or click the send button to send your message
6. The AI will respond with emotional intelligence, adapting to your detected mood
7. User messages show emotion badges, AI responses include emotion-aware content
8. Use the "Clear" button in the header to reset the conversation (now working properly!)

## Available Models

The application includes several free models optimized for emotional processing:
- Google Gemini Flash 1.5 (default)



## API Configuration

The app uses OpenRouter's API with the following configuration:
- **Default Model**: `google/gemini-flash-1.5` (free tier)
- **Endpoint**: `https://openrouter.ai/api/v1/chat/completions`
- **Temperature**: 0.8 (higher for more emotional responses)
- **Max Tokens**: 1000 (reasonable response length)
- **Emotion Detection**: Random selection from [happy, sad, angry, excited]
- **System Prompts**: Emotion-aware context for empathetic responses

## Emotion System

The application features an advanced emotion detection and response system:

### Emotion Detection
- Automatically detects user emotions: **Happy**, **Sad**, **Angry**, **Excited**
- Currently uses random selection (can be enhanced with NLP analysis)
- Each user message is tagged with an emotion badge

### Emotion-Aware Responses
- AI receives emotional context about the user's state
- Responses are tailored to acknowledge and appropriately respond to emotions
- Response format: `[EMOTION] Empathetic response considering user's emotional state`
- Higher temperature settings for more nuanced emotional responses

## Customization

### Change the AI Model
Select from the dropdown in the interface, or edit the default in `app.py`:
```python
# Available models in AVAILABLE_MODELS dictionary
AVAILABLE_MODELS = {
    "google/gemini-flash-1.5": "Google Gemini Flash 1.5",
    "meta-llama/llama-3.2-3b-instruct:free": "Llama 3.2 3B Instruct (Free)",
    # ... add more models
}
```

### Enhance Emotion Detection
Replace the random emotion selection in `app.py`:
```python

detected_emotion = random.choice(EMOTIONS)

```

### Modify Emotion Categories
Edit the emotions list in `app.py`:
```python
EMOTIONS = ["happy", "sad", "angry", "excited", "neutral", "anxious"]
```

### Customize Emotion Badges
Edit the CSS classes in `templates/index.html`:
```css
.emotion-happy { background: #ffeaa7; color: #2d3436; }
.emotion-sad { background: #74b9ff; color: white; }
```