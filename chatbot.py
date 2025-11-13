import os

class LongMemoryChatbot:
    def __init__(self, memory_file="memory.txt"):
        self.memory_file = memory_file
        self.memory = self.load_memory()

    def load_memory(self):
        if os.path.exists(self.memory_file):
            with open(self.memory_file, "r") as f:
                return [line.strip() for line in f.readlines()]
        return []

    def save_memory(self):
        with open(self.memory_file, "w") as f:
            for fact in self.memory:
                f.write(fact + "\n")

    def chat(self, message):
        msg = message.lower().strip()

        # SAVE MEMORY
        if msg.startswith("remember"):
            fact = message.split("remember", 1)[1].strip()
            if fact:  # don't save empty memory
                self.memory.append(fact)
                self.save_memory()
                return f"Got it! I’ll remember: {fact}"
            else:
                return "You need to tell me WHAT to remember!"

        # SHOW MEMORY
        elif "what do you remember" in msg:
            return "\n".join(self.memory) if self.memory else "I don’t remember anything yet."

        # DEFAULT REPLY
        else:
            return "Okay, tell me something to remember!"

# 🧠 Run it
bot = LongMemoryChatbot()

while True:
    msg = input("You: ")
    if msg.lower() in ["bye", "exit"]:
        print("Bot: Goodbye!")
        break
    print("Bot:", bot.chat(msg))
