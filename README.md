# Stateful Chatbot with Memory

A minimal, clean implementation of a **stateful chatbot** with session memory, vector recall, user profile storage, and conversation summarization.

## Features

- **Session Memory**: Maintains conversation history with sliding window and automatic summarization
- **Vector Recall**: Uses Qdrant vector store (simulated mode by default) for semantic search
- **User Profile Storage**: Remembers user names, preferences, and interests
- **Conversation Summarization**: Automatically summarizes long conversation histories
- **Mock LLM**: Includes a contextual mock language model for demonstration purposes
- **Modular Architecture**: Clean package structure for easy extension and maintenance

## Setup

1. **Clone or download** the repository to your local machine.

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On Linux/macOS:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirement.txt
   ```

4. **Run the demo**:
   ```bash
   python main.py
   ```

## Usage

The demo script (`main.py`) demonstrates the chatbot's capabilities:

```python
from chatbot.core import ChatEngine

# Create a chat engine
engine = ChatEngine(embed_fn=None)

# Set user profile
engine.set_profile("Arbaz", {"likes": ["golang", "kubernetes"]})

# Send messages
response = engine.send("Hi, remember my name and preferences.")
print(response)
```

## Key Components

### ChatEngine
The main class that orchestrates all chatbot functionality:
- Manages user profiles and preferences
- Handles conversation flow and context
- Integrates memory, vector storage, and LLM responses

### SessionMemory
Manages conversation history:
- Maintains a sliding window of recent messages
- Automatically creates summaries of older conversations
- Provides context for generating responses

### QdrantWrapper
Handles vector storage and retrieval:
- Stores conversation messages as embeddings
- Performs semantic search for relevant past conversations
- Currently runs in simulated mode (no external dependencies)

### Mock LLM
A contextual response generator that:
- Analyzes user input and conversation context
- Generates appropriate responses based on user profiles
- Demonstrates how a real LLM would integrate with the system

## Dependencies

- `langchain>=0.0.240` - For memory types and core functionality
- `qdrant-client>=1.15.1` - For vector store operations
- `openai>=0.27.0` - Optional, for real LLM integration
- `sentence-transformers>=2.2.0` - Optional, for real embeddings
- `python-dotenv>=0.21.0` - For environment variable management

## Configuration

The chatbot currently runs in simulated mode by default. To use real services:

1. Create a `.env` file with your API keys:
   ```
   OPENAI_API_KEY=your_openai_key_here
   QDRANT_URL=your_qdrant_url_here
   ```

2. Modify the ChatEngine initialization to use real services instead of mock implementations.

## Example Output

```
User: Hi, remember my name and preferences.
Assistant: Hello! I'll remember that your name is Arbaz and your preferences are {'likes': ['golang', 'kubernetes']}. Nice to meet you!

User: What do you know about me?
Assistant: I know that your name is Arbaz and you like golang, kubernetes. Is there anything else you'd like me to remember about you?

User: Tell me something based on past messages.
Assistant: Based on our conversation, I remember that you're Arbaz and you're interested in golang, kubernetes. How can I help you with those interests today?
```

## Extending the Chatbot

The modular architecture makes it easy to extend:

- **Add real LLM integration**: Replace the mock LLM with OpenAI, Anthropic, or other providers
- **Implement real vector storage**: Configure QdrantWrapper to use actual Qdrant instance
- **Add new memory types**: Extend SessionMemory with additional memory strategies
- **Customize responses**: Modify the mock LLM logic for different response patterns

## License

This project is part of an AI/ML Python workshop and is intended for educational purposes.