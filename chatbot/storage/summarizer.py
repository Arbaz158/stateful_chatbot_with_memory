from typing import List, Dict
import re

class ConversationSummarizer:
    """Simple conversation summarizer for long chat histories"""
    
    @staticmethod
    def simple_summarize(messages: List[Dict], max_sentences: int = 2) -> str:
        """Create a simple summary from a list of messages"""
        text = " ".join(m["content"] for m in messages)
        sents = re.split(r"(?<=[.!?]) +", text)
        sents = [s.strip() for s in sents if s.strip()]
        sents.sort(key=lambda s: len(s), reverse=True)
        return " ".join(sents[:max_sentences])
