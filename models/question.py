from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import json
import os

@dataclass
class Question:
    id: int
    text: str
    options: List[str]
    answer_index: int
    explanation: str = ""
    category: str = ""

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Question":
        return cls(
            id=data.get("id", 0),
            text=data.get("text", ""),
            options=data.get("options", []),
            answer_index=data.get("answer_index", 0),
            explanation=data.get("explanation", ""),
            category=data.get("category", "")
        )

def load_questions_for_course(course_key: str, data_dir: Optional[str] = None) -> List[Question]:
    """Loads questions for a given course key (e.g. 'iot', 'ml', 'dsp', 'routing') from JSON file."""
    if data_dir is None:
        # Default data directory relative to project root
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        data_dir = os.path.join(base_dir, "data")
    
    file_name = f"{course_key.lower().replace(' ', '_')}_questions.json"
    file_path = os.path.join(data_dir, file_name)

    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            questions_raw = data.get("questions", [])
            return [Question.from_dict(q) for q in questions_raw]
    except Exception as e:
        print(f"Error loading questions from {file_path}: {e}")
        return []
