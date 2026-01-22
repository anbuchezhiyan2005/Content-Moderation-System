If i was manually moderating content, what steps would i take?
    -> Get content
    -> Find obscene and vulgar words/meanings and the context of it being used in the content
    -> group/classify them as "flagged content" if found eligible for moderation

What information do i need from the user?
    -> User content/message (the entire content object that accounts for text, images, audio etc.)
    
What information should i give back?
    -> If the content is not adhering to compliance, the system would classify it as a "flagged content"
    -> If not, the content is ignored.

What happens between receiving and responding?
    -> The system receives the content in a pipeline (queue)
    -> the content is split into text, image, audio (implemented later as complexity increases) and is passed to an LLM that is capable of context awareness.
    -> The content will be flagged for moderation based on the wordings, context and the meaning by the LLM.
    -> THe system responds back by providing info that this message is flagged with a fitting json format response.


MVP design:

DAY 1 FOCUS: Text Moderation API

Input:
- Content text (string)

Process:
- Use existing AI API (free tier)

Output (JSON):
{
  "flagged": true/false,
  "categories": {
    "hate": true/false,
    "sexual": true/false,
    "violence": true/false,
    "gender_abuse": true/false,
    "gender_discrimination": true/false,
    "racisim": true/false
  },
  "confidence_scores": {
    "hate": 0.85,
    ...
  },
  "explanation": "Flagged for: hate speech (confidence: 85%)"
}

Storage: NONE (stateless API)
Platform's job: Decide what to do with flagged content

Design choices:
-> Since the project is small and highly focused on the API performance, fastAPI is implemented instead of django and flask.
-> to avoid dependency conflicts, the requirements.txt file contains the necessary libraries along with the versions on which the project runs.


