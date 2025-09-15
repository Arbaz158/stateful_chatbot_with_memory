from langchain_core.messages import HumanMessage, AIMessage
from typing import List

class SessionMemory:
    """Simplified memory implementation without deprecated LangChain classes"""
    
    def __init__(self, window_size: int = 5, summary_length: int = 3):
        self.window_size = window_size
        self.summary_length = summary_length
        self.recent_messages = []  # Store recent messages
        self.summary = ""  # Store conversation summary

    def save(self, user_input: str, ai_reply: str):
        """Save user input and AI reply to memory"""
        # Add to recent messages
        self.recent_messages.append({
            "type": "human",
            "content": user_input
        })
        self.recent_messages.append({
            "type": "ai", 
            "content": ai_reply
        })
        
        # Keep only the most recent messages within window size
        if len(self.recent_messages) > self.window_size * 2:  # *2 because we store both user and AI messages
            self.recent_messages = self.recent_messages[-(self.window_size * 2):]
        
        # Create a simple summary if we have enough messages
        if len(self.recent_messages) >= 6:  # 3 exchanges
            self._update_summary()

    def _update_summary(self):
        """Create a simple summary of the conversation"""
        if len(self.recent_messages) >= 6:
            # Take the first few messages and create a summary
            early_messages = self.recent_messages[:4]  # First 2 exchanges
            summary_parts = []
            for msg in early_messages:
                if msg["type"] == "human":
                    summary_parts.append(f"User mentioned: {msg['content'][:50]}...")
                else:
                    summary_parts.append(f"Assistant responded about: {msg['content'][:50]}...")
            
            self.summary = "Previous conversation: " + " ".join(summary_parts)
            # Remove the summarized messages from recent_messages
            self.recent_messages = self.recent_messages[4:]

    def load_history(self) -> tuple:
        """Returns summary and recent messages for prompt building"""
        # Convert recent messages to the format expected by the chat engine
        recent_msgs = []
        for msg in self.recent_messages:
            if msg["type"] == "human":
                recent_msgs.append(HumanMessage(content=msg["content"]))
            else:
                recent_msgs.append(AIMessage(content=msg["content"]))
        
        return self.summary, recent_msgs
