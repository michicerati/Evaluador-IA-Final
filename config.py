"""
Configuration file for AI Evaluation App
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# AI Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = "llama-3.1-8b-instant"

# App Configuration
APP_TITLE = "Evaluador IA"
WINDOW_SIZE = "900x700"

# UI Colors (Dark Theme)
PRIMARY_COLOR = "#1f538d"
SECONDARY_COLOR = "#2b2b2b"
BG_COLOR = "#1a1a1a"
TEXT_COLOR = "#ffffff"
ACCENT_COLOR = "#14a44d"
ERROR_COLOR = "#dc4c64"

# Fonts
TITLE_FONT = ("Roboto", 24, "bold")
HEADING_FONT = ("Roboto", 18, "bold")
NORMAL_FONT = ("Roboto", 12)
BUTTON_FONT = ("Roboto", 14, "bold")

# Question Generation Prompt Template
QUESTION_GENERATION_PROMPT = """Eres un experto en evaluación educativa. Analiza el siguiente texto y genera exactamente 5 preguntas de opción múltiple.

Texto a evaluar:
{text}

IMPORTANTE: Responde SOLO con un objeto JSON válido con el siguiente formato:
{{
    "questions": [
        {{
            "question": "Pregunta 1",
            "options": {{
                "A": "Primera opción",
                "B": "Segunda opción",
                "C": "Tercera opción",
                "D": "Cuarta opción"
            }},
            "correct_answer": "A",
            "explanation": "Explicación de por qué A es correcta"
        }},
        {{
            "question": "Pregunta 2",
            "options": {{
                "A": "Primera opción",
                "B": "Segunda opción",
                "C": "Tercera opción",
                "D": "Cuarta opción"
            }},
            "correct_answer": "C",
            "explanation": "Explicación de por qué C es correcta"
        }},
        ... (hasta 5 preguntas)
    ]
}}

Las preguntas deben ser relevantes, de nivel intermedio a avanzado, y evaluar comprensión conceptual.
Las opciones incorrectas deben ser plausibles pero claramente distintas de la correcta."""

# Evaluation is now simple - just compare selected option with correct answer
# No need for complex AI evaluation
