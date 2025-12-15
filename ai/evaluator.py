"""
Evaluation module for grading user responses using AI
"""
from groq import Groq
from typing import Dict
import config
from utils import extract_json_from_response, validate_evaluation_response


class Evaluator:
    """Evaluate user responses using AI"""
    
    def __init__(self, api_key: str):
        """
        Initialize evaluator
        
        Args:
            api_key: Groq API key
        """
        self.client = Groq(api_key=api_key)
        self.model = config.GROQ_MODEL
    
    def evaluate_answer(
        self, 
        question: str, 
        model_answer: str, 
        user_answer: str
    ) -> Dict[str, any]:
        """
        Evaluate a user's answer against the model answer
        
        Args:
            question: The question being evaluated
            model_answer: The correct/model answer
            user_answer: The user's answer
            
        Returns:
            Dictionary with 'is_correct' (bool) and 'feedback' (str)
            
        Raises:
            Exception: If evaluation fails
        """
        try:
            # Create prompt
            prompt = config.EVALUATION_PROMPT.format(
                question=question,
                model_answer=model_answer,
                user_answer=user_answer
            )
            
            # Call Groq API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "Eres un evaluador educativo experto. Siempre respondes en formato JSON válido."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,  # Lower temperature for more consistent evaluation
                max_tokens=500
            )
            
            # Extract response
            response_text = response.choices[0].message.content
            
            # Parse JSON
            data = extract_json_from_response(response_text)
            
            if not data:
                raise Exception("No se pudo extraer JSON de la respuesta de la IA")
            
            # Validate response
            if not validate_evaluation_response(data):
                raise Exception("La respuesta de la IA no tiene el formato esperado")
            
            return {
                "is_correct": data["is_correct"],
                "feedback": data["feedback"]
            }
            
        except Exception as e:
            raise Exception(f"Error al evaluar respuesta: {str(e)}")
