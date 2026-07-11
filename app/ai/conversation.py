import google.generativeai as genai

from app.utils.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


class ConversationGenerator:

    def generate(self, lead, knowledge):

        prompt = f"""
You are a professional AI Sales Executive from GrowEasy AI.

Customer:

Name: {lead['Name']}
Company: {lead['Company']}
Industry: {lead['Industry']}

Knowledge Base:

{knowledge}

Generate a realistic sales conversation.

Conversation format:

Agent:
Customer:
Agent:
Customer:
...

The conversation should include:

- Greeting
- Company Introduction
- Requirement gathering
- Objection handling
- Meeting booking
- Professional closing

Keep it around 15-20 exchanges.
"""

        response = model.generate_content(prompt)

        return response.text