import os
import json
from google import genai
from google.genai import types

def evaluate_answer(question: str, reference_answer: str, student_answer: str, max_marks: int = 10) -> dict:
    """Sends student submission to Gemini API for semantic similarity grading."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return {
            "score": 0.0,
            "semantic_similarity_percentage": 0.0,
            "feedback": "Error: GEMINI_API_KEY environment variable is missing."
        }

    client = genai.Client(api_key=api_key)
    
    prompt = f"""
    You are an automated academic evaluator. Evaluate the student's submission by comparing it semantically against the reference answer.
    
    Question: {question}
    Teacher's Reference Answer: {reference_answer}
    Student Submission: {student_answer}
    Maximum Score: {max_marks}
    
    Evaluate based on conceptual alignment, accuracy, and depth of explanation (ignoring minor formatting/wording variations).
    
    Return your response strictly in the following JSON format:
    {{
        "score": <float between 0 and {max_marks}>,
        "semantic_similarity_percentage": <float between 0 and 100>,
        "feedback": "<constructive explanation of points earned or missed>"
    }}
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )
        return json.loads(response.text)
    except Exception as e:
        return {
            "score": 0.0,
            "semantic_similarity_percentage": 0.0,
            "feedback": f"Evaluation failed due to an error: {str(e)}"
        }
