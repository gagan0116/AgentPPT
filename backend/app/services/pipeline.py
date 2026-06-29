import json
from typing import List, Dict, Any, Optional
from langfuse.decorators import observe, langfuse_context
from .llm_service import llm_service
from ..prompts.prompt_manager import prompt_manager
from ..prompts.schemas import OUTLINE_SCHEMA, SLIDE_SPEC_SCHEMA

class PipelineOrchestrator:
    @observe(name="step1_analyze")
    async def step1_analyze(
        self,
        document_id: str,
        document_text: str,
        preset_type: str,
        custom_instructions: Optional[str] = None
    ) -> Dict[str, Any]:
        
        # Link this step to the document's trace/session
        langfuse_context.update_current_trace(
            session_id=document_id,
            user_id=document_id,
            metadata={"preset": preset_type, "step": "1"}
        )
        
        messages = prompt_manager.build_step1_prompt(
            document_text, preset_type, custom_instructions
        )
        
        response_str = await llm_service.chat(
            messages=messages,
            response_format=OUTLINE_SCHEMA,
            temperature=0.2, # Low temp for structured outline
            max_tokens=2048
        )
        
        try:
            return json.loads(response_str)
        except json.JSONDecodeError as e:
            # Simple retry mechanism could be added here
            raise ValueError("LLM returned invalid JSON for outline") from e

    @observe(name="step2_generate")
    async def step2_generate(
        self,
        document_id: str,
        document_text: str,
        outline: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        
        # Link this step to the same document's trace/session
        langfuse_context.update_current_trace(
            session_id=document_id,
            user_id=document_id,
            metadata={"step": "2"}
        )
        
        messages = prompt_manager.build_step2_prompt(document_text, outline)
        
        response_str = await llm_service.chat(
            messages=messages,
            response_format=SLIDE_SPEC_SCHEMA,
            temperature=0.3, # Slightly higher for content writing
            max_tokens=4096
        )
        
        try:
            return json.loads(response_str)
        except json.JSONDecodeError as e:
            raise ValueError("LLM returned invalid JSON for slide spec") from e

pipeline = PipelineOrchestrator()
