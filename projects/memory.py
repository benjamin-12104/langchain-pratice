# from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory

class Memory:
    def __init__(self):
        self.chat_memory = InMemoryChatMessageHistory()
        
    def add_ai_message(self, message):
        self.chat_memory.add_ai_message(message)

    def add_user_message(self, message):
        self.chat_memory.add_user_message(message)

    def get_history(self):
        return self.chat_memory.messages