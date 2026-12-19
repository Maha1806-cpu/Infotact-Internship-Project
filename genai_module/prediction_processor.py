from genai_module.gemini_client import generate_response
from genai_module.prompts import build_prediction_prompt


ALLOWED_ACTIONS = {
    "MOVE_FORWARD",
    "MOVE_BACKWARD",
    "TURN_LEFT",
    "TURN_RIGHT",
    "PICK_OBJECT",
    "DROP_OBJECT",
    "STOP"
}

VALID_DIRECTIONS = {
    "NORTH",
    "SOUTH",
    "EAST",
    "WEST"
}


def validate_current_state(current_state: dict) -> bool:
    """Validate the optional simulation state."""

    if not isinstance(current_state, dict):
        return False

    required_keys = {"x", "y", "direction", "holding"}

    if not required_keys.issubset(current_state):
        return False

    if (
        isinstance(current_state["x"], bool)
        or not isinstance(current_state["x"], (int, float))
    ):
        return False

    if (
        isinstance(current_state["y"], bool)
        or not isinstance(current_state["y"], (int, float))
    ):
        return False

    if (
        not isinstance(current_state["direction"], str)
        or current_state["direction"] not in VALID_DIRECTIONS
    ):
        return False

    holding = current_state["holding"]

    if holding is not None and not isinstance(holding, str):
        return False

    return True


def predict_environment_changes(
    action: str,
    parameters: dict,
    current_state: dict = None
) -> str:
    """Predict possible environmental changes using action and state."""

    if not isinstance(action, str) or action not in ALLOWED_ACTIONS:
        return "Invalid or unsupported simulation action."

    if not isinstance(parameters, dict):
        return "Invalid action parameters."

    if current_state is not None and not validate_current_state(current_state):
        return "Invalid simulation state."

    prompt = build_prediction_prompt(
        action,
        parameters,
        current_state
    )

    try:
        response_text = generate_response(prompt)

        if not response_text:
            return "Unable to generate environment prediction."

        return response_text.strip()

    except Exception as error:
        return f"Prediction generation failed: {error}"
