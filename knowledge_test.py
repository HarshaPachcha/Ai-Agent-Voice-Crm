from app.ai.chatbot import KnowledgeChatbot
from app.ai.knowledge import KnowledgeBase

kb = KnowledgeBase("data/knowledge_base.txt")

chatbot = KnowledgeChatbot()

question = input("Customer: ")

answer = chatbot.ask(
    question,
    kb.load()
)

print("\nAI:")
print(answer)