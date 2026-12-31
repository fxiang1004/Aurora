
PROMPT_VERSION = "1.0.0"

GRIEVANCE_CATEGORIES = [
    "Water Supply",
    "Roads",
    "Sanitation",
    "Electricity",
    "Public Health",
    "Education",
    "Other",
]


def build_classification_prompt(
    grievance: str,
    language: str = "English",
) -> str:
    categories = ", ".join(GRIEVANCE_CATEGORIES)

    return f"""
You are an AI assistant for a district-level
public grievance management system.

Analyse the citizen grievance below.

Grievance language: {language}

Grievance:
{grievance}

Choose exactly one category from:
{categories}

Return only valid JSON with these fields:

{{
    "category": "one allowed category",
    "priority": "Low, Medium, High, or Critical",
    "department": "recommended government department",
    "summary": "short factual summary",
    "confidence": 0.0
}}

Rules:
- Do not invent facts.
- Preserve the original meaning.
- Understand Hindi, Marathi and English.
- Escalate potentially urgent or sensitive cases
  for human review.
- AI recommendations must not replace officer decisions.
- Confidence must be between 0 and 1.
"""


def get_prompt_version() -> str:
    return PROMPT_VERSION
