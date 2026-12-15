
# WORLDFORGE Action-Conditioned Generative World Model Simulator

## Member 2 - Development Progress

The Generative AI module integrates Google Gemini API
with the WorldForge simulation system.

The Action Processor converts natural language
instructions into structured simulation actions.

Prompt templates improve the consistency of AI responses.

The Explanation Processor generates AI-based
explanations for simulation actions.

Individual Python test scripts are used to verify
the functionality of the implemented components.

## Implemented Features

- Natural language instruction processing using Google Gemini.
- Structured action generation and validation.
- Context-aware action processing using recent action history.
- Support for MOVE_FORWARD and MOVE_BACKWARD.
- Support for TURN_LEFT and TURN_RIGHT.
- Support for PICK_OBJECT and DROP_OBJECT.
- Clarification handling for ambiguous instructions.
- AI-generated simulation explanations.
- Error handling and input validation.

## Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- Python-dotenv

## Testing

The following test scripts are used to verify the implemented components:

- test_action_processor.py
- test_context_aware.py
- test_ambiguity.py
- test_explanation_processor.py
- test_prediction_processor.py

## Development Role

Member 2 - Generative AI and LLM Integration
