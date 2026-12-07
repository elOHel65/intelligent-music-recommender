import math
from typing import Dict, List


def validate_preferences(preferences: Dict) -> Dict:
    """Validate and normalize user music preferences."""

    if not isinstance(preferences, dict):
        raise ValueError("Preferences must be a dictionary.")

    required = ["genre", "mood", "energy", "tempo_bpm"]

    for field in required:
        if field not in preferences:
            raise ValueError(f"Missing required preference: {field}")

    validated = preferences.copy()

    for field in ["genre", "mood"]:
        if not isinstance(validated[field], str):
            raise ValueError(f"{field} must be text.")

        validated[field] = validated[field].strip().lower()

        if not validated[field]:
            raise ValueError(f"{field} cannot be empty.")

    for field in ["energy", "tempo_bpm"]:
        try:
            if isinstance(validated[field], bool):
                raise ValueError

            validated[field] = float(validated[field])

        except (ValueError, TypeError):
            raise ValueError(f"{field} must be a number.")

        if not math.isfinite(validated[field]):
            raise ValueError(f"{field} must be finite.")

    if not 0 <= validated["energy"] <= 1:
        raise ValueError("Energy must be between 0 and 1.")

    if not 20 <= validated["tempo_bpm"] <= 300:
        raise ValueError("Tempo must be between 20 and 300 BPM.")

    return validated


def validate_dataset(songs: List[Dict]) -> None:
    """Prevent recommendations from an empty dataset."""

    if not songs:
        raise ValueError("The song dataset is empty.")