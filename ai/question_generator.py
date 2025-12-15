"""
Question generation module using Groq AI
"""
from groq import Groq
from typing import List, Dict, Optional
import config
from utils import extract_json_from_response, validate_questions_response, truncate_text


class QuestionGenerator:
    """Generate evaluation questions from text using AI"""
    
    def __init__(self, api_key: str):
        """
        Initialize question generator
        
        Args:
            api_key: Groq API key
        """
        self.client = Groq(api_key=api_key)
        self.model = config.GROQ_MODEL
    
    def generate_questions(self, text: str) -> List[Dict[str, str]]:
        """
        Generate 5 evaluation questions from text
        
        Args:
            text: Text to generate questions from
            
        Returns:
            List of dictionaries with 'question' and 'model_answer' keys
            
        Raises:
            Exception: If question generation fails
        """
        try:
            # Truncate text if too long
            text = truncate_text(text, max_length=3000)
            
            # Create prompt
            prompt = config.QUESTION_GENERATION_PROMPT.format(text=text)
            
            # Call Groq API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "Eres un asistente experto en generar preguntas de evaluación educativa. Siempre respondes en formato JSON válido."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            # Extract response
            response_text = response.choices[0].message.content
            
            # Parse JSON
            data = extract_json_from_response(response_text)
            
            if not data:
                raise Exception("No se pudo extraer JSON de la respuesta de la IA")
            
            # Validate response
            if not validate_questions_response(data):
                raise Exception("La respuesta de la IA no tiene el formato esperado")
            
            return data["questions"]
            
        except Exception as e:
            raise Exception(f"Error al generar preguntas: {str(e)}")
