
from dataclasses import dataclass, field, asdict
from typing import Optional, List, Dict, Any


@dataclass
class PatientProfile:
    primary_complaint: Optional[str] = None
    duration: Optional[str] = None

    associated_symptoms: List[str] = field(default_factory=list)
    medical_history: List[str] = field(default_factory=list)
    medications: List[str] = field(default_factory=list)
    allergies: List[str] = field(default_factory=list)

    vitals: Dict[str, Any] = field(default_factory=dict)
    red_flag_answers: Dict[str, Optional[str]] = field(default_factory=dict)

    missing_information: List[str] = field(default_factory=list)
    answered_fields: List[str] = field(default_factory=list)

    def update(self, field_name: str, value: Any):
        if hasattr(self, field_name):
            setattr(self, field_name, value)
        else:
            raise ValueError(f"Invalid profile field: {field_name}")

    def to_dict(self):
        return asdict(self)

    def get_missing_fields(self):
        fields = [
            "primary_complaint",
            "duration",
            "associated_symptoms",
            "medical_history",
            "medications",
            "allergies"
        ]

        return [
            name for name in fields
            if not getattr(self, name)
        ]
