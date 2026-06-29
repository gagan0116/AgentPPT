from typing import List, Dict, Any
import json
from .system import STEP1_SYSTEM_PROMPT, STEP2_SYSTEM_PROMPT
from .presets.project_proposal import PROJECT_PROPOSAL, PresetTemplate

PRESETS = {
    "project-proposal": PROJECT_PROPOSAL
}

class PromptManager:
    def get_preset_template(self, preset_type: str) -> PresetTemplate:
        return PRESETS.get(preset_type, PROJECT_PROPOSAL)

    def build_step1_prompt(
        self, 
        document_text: str, 
        preset_type: str,
        custom_instructions: str | None
    ) -> List[Dict[str, Any]]:
        preset = self.get_preset_template(preset_type)
        
        # Build the preset guide string
        skeleton_str = "\n".join([f"- {slide.title} (Layout: {slide.layout}, Required: {slide.required})\n  Hint: {slide.extraction_hint}" for slide in preset.slide_skeleton])
        
        guide = f"""
Preset Type: {preset.name}
Tone: {preset.tone}
Density: {preset.density}

Expected Slide Skeleton:
{skeleton_str}
"""
        if custom_instructions:
            guide += f"\nUser Custom Instructions (Override above if conflicting):\n{custom_instructions}\n"
            
        system_msg = f"{STEP1_SYSTEM_PROMPT}\n\n{guide}"
        
        return [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": f"Document Text:\n\n{document_text}"}
        ]

    def build_step2_prompt(
        self, 
        document_text: str,
        outline: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        
        outline_str = json.dumps(outline, indent=2)
        
        return [
            {"role": "system", "content": STEP2_SYSTEM_PROMPT},
            {"role": "user", "content": f"Document Text:\n\n{document_text}\n\n---\n\nEdited Outline:\n{outline_str}"}
        ]

prompt_manager = PromptManager()
