"""
AI Evaluation App - Main Application
Evaluates topics from PDF using AI-generated questions
"""
import customtkinter as ctk
from tkinter import messagebox, simpledialog
import threading
from typing import List, Dict
import config
from ai import Evaluator
from screens import UploadScreen, EvaluationScreen, ResultsScreen


class AIEvaluationApp(ctk.CTk):
    """Main application class"""
    
    def __init__(self):
        super().__init__()
        
        # Configure window
        self.title(config.APP_TITLE)
        self.geometry(config.WINDOW_SIZE)
        self.resizable(True, True)
        
        # Set theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Initialize API key
        self.api_key = config.GROQ_API_KEY
        if not self.api_key:
            self.api_key = self._ask_for_api_key()
            if not self.api_key:
                messagebox.showerror(
                    "Error",
                    "Se requiere una API key de Groq para usar la aplicación."
                )
                self.destroy()
                return
        
        # Initialize data
        self.questions: List[Dict[str, str]] = []
        self.user_answers: List[str] = []
        self.evaluator = Evaluator(self.api_key)
        
        # Create screens
        self._create_screens()
        
        # Show upload screen initially
        self.show_upload_screen()
    
    def _ask_for_api_key(self) -> str:
        """Ask user for Groq API key"""
        dialog_text = (
            "Por favor ingresa tu API key de Groq.\n\n"
            "Puedes obtener una gratis en:\n"
            "https://console.groq.com/keys"
        )
        
        api_key = simpledialog.askstring(
            "API Key de Groq",
            dialog_text,
            parent=self
        )
        
        return api_key.strip() if api_key else ""
    
    def _create_screens(self):
        """Create all screens"""
        # Upload screen
        self.upload_screen = UploadScreen(
            self,
            api_key=self.api_key,
            on_questions_generated=self._on_questions_generated
        )
        
        # Evaluation screen
        self.evaluation_screen = EvaluationScreen(
            self,
            on_submit=self._on_evaluation_submitted
        )
        
        # Results screen
        self.results_screen = ResultsScreen(
            self,
            on_restart=self._on_restart
        )
    
    def show_upload_screen(self):
        """Show the upload screen"""
        self._hide_all_screens()
        self.upload_screen.pack(fill="both", expand=True)
    
    def show_evaluation_screen(self):
        """Show the evaluation screen"""
        self._hide_all_screens()
        self.evaluation_screen.pack(fill="both", expand=True)
    
    def show_results_screen(self):
        """Show the results screen"""
        self._hide_all_screens()
        self.results_screen.pack(fill="both", expand=True)
    
    def _hide_all_screens(self):
        """Hide all screens"""
        self.upload_screen.pack_forget()
        self.evaluation_screen.pack_forget()
        self.results_screen.pack_forget()
    
    def _on_questions_generated(self, questions: List[Dict[str, str]]):
        """
        Callback when questions are generated
        
        Args:
            questions: List of question dictionaries
        """
        self.questions = questions
        self.evaluation_screen.load_questions(questions)
        self.show_evaluation_screen()
    
    def _on_evaluation_submitted(self, user_answers: List[str]):
        """
        Callback when evaluation is submitted
        
        Args:
            user_answers: List of user's answers
        """
        self.user_answers = user_answers
        
        # Show processing dialog
        processing_dialog = ctk.CTkToplevel(self)
        processing_dialog.title("Evaluando...")
        processing_dialog.geometry("400x150")
        processing_dialog.transient(self)
        processing_dialog.grab_set()
        
        # Center the dialog
        processing_dialog.update_idletasks()
        x = (self.winfo_width() // 2) - (400 // 2) + self.winfo_x()
        y = (self.winfo_height() // 2) - (150 // 2) + self.winfo_y()
        processing_dialog.geometry(f"+{x}+{y}")
        
        label = ctk.CTkLabel(
            processing_dialog,
            text="🤖 Evaluando tus respuestas con IA...\n\nPor favor espera.",
            font=config.NORMAL_FONT
        )
        label.pack(expand=True, pady=20)
        
        progress = ctk.CTkProgressBar(processing_dialog, width=300)
        progress.pack(pady=10)
        progress.start()
        
        # Evaluate in background thread
        def evaluate():
            try:
                results = self._evaluate_answers()
                self.after(0, lambda: self._show_results(results, processing_dialog))
            except Exception as e:
                self.after(0, lambda: self._show_evaluation_error(str(e), processing_dialog))
        
        thread = threading.Thread(target=evaluate, daemon=True)
        thread.start()
    
    def _evaluate_answers(self) -> List[Dict]:
        """
        Evaluate all answers by comparing with correct answers
        
        Returns:
            List of result dictionaries
        """
        results = []
        
        for i, (question_data, user_answer) in enumerate(zip(self.questions, self.user_answers)):
            # Get correct answer
            correct_answer = question_data["correct_answer"]
            
            # Check if user answer is correct
            is_correct = (user_answer == correct_answer)
            
            # Get explanation if available
            explanation = question_data.get("explanation", "")
            
            # Build feedback
            if is_correct:
                feedback = f"¡Correcto! {explanation}" if explanation else "¡Correcto!"
            else:
                correct_option = question_data["options"][correct_answer]
                feedback = f"Incorrecto. La respuesta correcta es {correct_answer}: {correct_option}"
                if explanation:
                    feedback += f"\n\n{explanation}"
            
            results.append({
                "question": question_data["question"],
                "options": question_data["options"],
                "correct_answer": correct_answer,
                "user_answer": user_answer,
                "is_correct": is_correct,
                "feedback": feedback
            })
        
        return results
    
    def _show_results(self, results: List[Dict], dialog):
        """Show results and close processing dialog"""
        dialog.destroy()
        self.results_screen.display_results(results)
        self.show_results_screen()
    
    def _show_evaluation_error(self, error_message: str, dialog):
        """Show error during evaluation"""
        dialog.destroy()
        messagebox.showerror(
            "Error de Evaluación",
            f"Error al evaluar las respuestas:\n\n{error_message}"
        )
    
    def _on_restart(self):
        """Restart the application"""
        self.questions = []
        self.user_answers = []
        self.upload_screen.reset()
        self.show_upload_screen()


def main():
    """Main entry point"""
    app = AIEvaluationApp()
    app.mainloop()


if __name__ == "__main__":
    main()
