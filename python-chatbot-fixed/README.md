# Python Chatbot
A lightweight, modular chatbot built in Python with JSON-driven intent recognition and an extendable architecture.

## Features
- Intent recognition using JSON
- Modular architecture for easy updates
- Customizable patterns and responses
- Fallback responses for unknown queries

## Tech Stack
- Python
- JSON (for intents and responses)

## Project Structure
```
python-chatbot/
│
├── chatbot.py          # Main chatbot script
├── intents.json        # Patterns and responses
├── README.md           # Documentation
├── requirements.txt    # Dependencies
```

## Run the Project
```bash
python chatbot.py
```

### Example
```
Chatbot: Hello! Type 'quit' to exit.
You: hi
Chatbot: Hi there!
You: how are you
Chatbot: I'm doing great, thanks for asking!
You: bye
Chatbot: Goodbye!
```

## Future Improvements
- Add NLP (NLTK/spaCy)
- Tkinter GUI
- Flask web app
- API/Telegram integration
