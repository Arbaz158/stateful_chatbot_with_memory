from chatbot.core import ChatEngine

def demo():
    engine = ChatEngine(embed_fn=None)
    engine.set_profile("Arbaz", {"likes": ["golang", "kubernetes"]})

    inputs = [
        "Hi, remember my name and preferences.",
        "What do you know about me?",
        "Tell me something based on past messages."
    ]

    for inp in inputs:
        print("\nUser:", inp)
        reply = engine.send(inp)
        print("Assistant:", reply)

if __name__ == "__main__":
    demo()
