from dataclasses import dataclass
from typing import List

@dataclass
class SlideGuide:
    title: str
    layout: str
    required: bool
    extraction_hint: str

@dataclass
class PresetTemplate:
    name: str
    description: str
    tone: str
    density: str
    slide_skeleton: List[SlideGuide]

PROJECT_PROPOSAL = PresetTemplate(
    name="Project Proposal",
    description="For project proposals, technical proposals, and initiative pitches",
    tone="Professional, persuasive, data-driven",
    density="medium",  # 3-5 bullets per slide
    slide_skeleton=[
        SlideGuide(title="Title Slide", layout="title-slide", required=True,
                   extraction_hint="Extract project name, team/author, date"),
        SlideGuide(title="Problem Statement", layout="bullets", required=True,
                   extraction_hint="Identify the core problems or pain points"),
        SlideGuide(title="Proposed Solution", layout="bullets", required=True,
                   extraction_hint="Extract the proposed solution and key features"),
        SlideGuide(title="Approach / Methodology", layout="bullets", required=False,
                   extraction_hint="Technical approach, methodology, or strategy"),
        SlideGuide(title="Architecture / Design", layout="two-column", required=False,
                   extraction_hint="System design, architecture, component breakdown"),
        SlideGuide(title="Timeline & Milestones", layout="timeline", required=True,
                   extraction_hint="Key milestones, phases, deadlines"),
        SlideGuide(title="Expected Impact", layout="stats-grid", required=True,
                   extraction_hint="Quantifiable outcomes, metrics, KPIs"),
        SlideGuide(title="Team", layout="bullets", required=False,
                   extraction_hint="Team members, roles, expertise"),
        SlideGuide(title="Next Steps", layout="bullets", required=True,
                   extraction_hint="Immediate next actions, call to action"),
    ]
)
