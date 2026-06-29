import json
from typing import List, Dict, Any, Optional
from langfuse.decorators import observe
from langfuse.openai import AsyncAzureOpenAI
from ..config import settings

class LLMService:
    def __init__(self):
        self.client = AsyncAzureOpenAI(
            api_key=settings.OPENAI_API_KEY,
            api_version=settings.OPENAI_API_VERSION,
            azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
        )
        self.deployment = settings.OPENAI_DEPLOYMENT_NAME

    @observe(name="llm_chat")
    async def chat(
        self,
        messages: List[Dict[str, Any]],
        response_format: Optional[Dict[str, Any]] = None,
        temperature: float = 0.3,
        max_tokens: int = 4096
    ) -> str:
        """
        Make a call to Azure OpenAI with Langfuse observability.
        """
        kwargs = {
            "model": self.deployment,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        
        if response_format:
            kwargs["response_format"] = response_format

        response = await self.client.chat.completions.create(**kwargs)
        
        # We assume the content is always a string and JSON parsing happens externally
        content = response.choices[0].message.content
        return content

llm_service = LLMService()
