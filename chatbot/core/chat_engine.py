from ..memory import SessionMemory
from ..storage import QdrantWrapper

class ChatEngine:
    def __init__(self, embed_fn, llm=None):
        self.memory = SessionMemory(window_size=5)
        self.vector_store = QdrantWrapper(simulated=True)
        self.embed_fn = embed_fn
        self.llm = llm or self._mock_llm

        self.profile = {}  # per session profile

    def set_profile(self, name: str, preferences: dict):
        self.profile["name"] = name
        self.profile["preferences"] = preferences

    def _mock_llm(self, prompt: str) -> str:
        """Mock LLM that generates contextual responses based on the prompt"""
        lines = prompt.split('\n')
        
        # Extract user input (last line before "Assistant:")
        user_input = ""
        for i, line in enumerate(lines):
            if line.startswith("User: "):
                user_input = line[6:]  # Remove "User: " prefix
        
        # Extract profile information
        profile_info = ""
        for line in lines:
            if line.startswith("Profile: "):
                profile_info = line[9:]  # Remove "Profile: " prefix
                break
        
        # Generate contextual response based on user input
        user_lower = user_input.lower()
        
        if "remember" in user_lower and "name" in user_lower:
            if profile_info:
                return f"Hello! I'll remember that your name is {self.profile.get('name', 'there')} and your preferences are {self.profile.get('preferences', {})}. Nice to meet you!"
            else:
                return "Hello! I'll remember your name and preferences. Could you tell me more about yourself?"
        
        elif "what do you know" in user_lower or "know about me" in user_lower:
            if profile_info:
                name = self.profile.get('name', 'there')
                prefs = self.profile.get('preferences', {})
                likes = prefs.get('likes', [])
                if likes:
                    return f"I know that your name is {name} and you like {', '.join(likes)}. Is there anything else you'd like me to remember about you?"
                else:
                    return f"I know that your name is {name}. Could you tell me more about your interests and preferences?"
            else:
                return "I don't have much information about you yet. Could you tell me your name and some things you like?"
        
        elif "past messages" in user_lower or "based on" in user_lower:
            if profile_info:
                name = self.profile.get('name', 'there')
                prefs = self.profile.get('preferences', {})
                likes = prefs.get('likes', [])
                return f"Based on our conversation, I remember that you're {name} and you're interested in {', '.join(likes) if likes else 'various topics'}. How can I help you with those interests today?"
            else:
                return "Based on our conversation, I can see we've been chatting, but I'd love to learn more about you. What would you like to talk about?"
        
        elif "hello" in user_lower or "hi" in user_lower:
            if profile_info:
                name = self.profile.get('name', 'there')
                return f"Hi {name}! How are you doing today? Is there anything specific you'd like to discuss about your interests?"
            else:
                return "Hello! I'm your AI assistant. I'd love to get to know you better. What's your name and what are you interested in?"
        
        else:
            # Generic response for other inputs
            if profile_info:
                name = self.profile.get('name', 'there')
                return f"That's interesting, {name}! Could you tell me more about that? I'm here to help and learn more about you."
            else:
                return "That's an interesting question! I'd love to help you with that. Could you also tell me a bit about yourself so I can provide more personalized responses?"

    def send(self, user_input: str) -> str:
        # get summary + recent history
        summary_text, recent_msgs = self.memory.load_history()
        # vector recall
        relevant = self.vector_store.query(user_input, top_k=2)

        # build prompt
        parts = []
        if self.profile:
            parts.append(f"Profile: {self.profile}")
        if summary_text:
            parts.append(f"Summary: {summary_text}")
        if recent_msgs:
            parts.append("Recent:")
            for msg in recent_msgs:
                parts.append(f"{msg.type}: {msg.content}")
        if relevant:
            parts.append("Relevant past:")
            for item in relevant:
                parts.append(f"- {item['text']}")

        parts.append("User: " + user_input)
        parts.append("Assistant:")

        prompt = "\n".join(parts)
        reply = self.llm(prompt)

        # save memory
        self.memory.save(user_input, reply)
        self.vector_store.upsert(user_input, {"role":"user"})
        self.vector_store.upsert(reply, {"role":"assistant"})

        return reply
