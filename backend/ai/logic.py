import os
import openai
from typing import List, Dict, Any

openai.api_key = os.getenv("OPENAI_API_KEY")

async def summarize_call(transcript: str) -> str:
    response = await openai.ChatCompletion.acreate(
        model="gpt-4-turbo-preview",
        messages=[
            {"role": "system", "content": "You are a professional roofing sales assistant. Summarize the following call transcript, noting intent, objections, and clear next steps."},
            {"role": "user", "content": transcript}
        ]
    )
    return response.choices[0].message.content

async def draft_followup(deal_context: Dict[str, Any]) -> str:
    # Logic to generate personalized follow-up based on deal stage and history
    pass

async def daily_briefing(summary_data: Dict[str, Any]) -> str:
    # Generate founder briefing
    pass
