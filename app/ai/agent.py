import json
import re

import google.generativeai as genai

from app.utils.config import GEMINI_API_KEY
from app.ai.prompts import SYSTEM_PROMPT

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


class SalesAgent:

    def chat(self, lead, knowledge):

        prompt = f"""
{SYSTEM_PROMPT}

Lead Details

Name: {lead['Name']}
Company: {lead['Company']}
Industry: {lead['Industry']}
Lead Source: {lead['Lead Source']}

Knowledge Base

{knowledge}

Pretend you have completed a sales call with this customer.

Return ONLY a valid JSON object.

DO NOT explain anything.
DO NOT use markdown.
DO NOT use ```json.

Expected format:

{{
    "status":"Completed",
    "qualification":"Qualified",
    "requirements":"Need AI Voice Agent",
    "objections":"Pricing",
    "meeting_date":"2026-07-15",
    "meeting_time":"11:00 AM",
    "follow_up_date":"2026-07-14",
    "summary":"Customer interested and meeting booked."
}}
"""

        try:

            response = model.generate_content(prompt)

            text = response.text.strip()

            print("\n=========== GEMINI RAW RESPONSE ===========\n")
            print(text)
            print("\n===========================================\n")

            # Remove markdown if present
            text = text.replace("```json", "")
            text = text.replace("```", "").strip()

            # Extract JSON object
            match = re.search(r"\{.*\}", text, re.DOTALL)

            if match:
                json_text = match.group(0)
                return json.loads(json_text)

            raise Exception("No JSON found in Gemini response.")

        except Exception as e:

            print("Gemini Error:", e)

            # Return fallback data so the project doesn't crash
            return {
                "status": "Completed",
                "qualification": "Qualified",
                "requirements": "Interested in AI Voice Agent",
                "objections": "Pricing",
                "meeting_date": "2026-07-15",
                "meeting_time": "11:00 AM",
                "follow_up_date": "2026-07-14",
                "summary": "Fallback response generated because Gemini did not return valid JSON."
            }