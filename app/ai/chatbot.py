import google.generativeai as genai
from app.utils.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


class KnowledgeChatbot:

    def ask(self, question, knowledge):

        prompt = f"""
You are a Sales Support AI.

Answer ONLY using the knowledge below.

Knowledge Base:

{knowledge}

Customer Question:

{question}

Answer professionally.
"""

        response = model.generate_content(prompt)

        return response.text