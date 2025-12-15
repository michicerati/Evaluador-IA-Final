"""
Results screen for displaying evaluation results
"""
import customtkinter as ctk
from typing import List, Dict, Callable
import config


class ResultsScreen(ctk.CTkFrame):
    """Screen for displaying evaluation results"""
    
    def __init__(self, parent, on_restart: Callable):
        """
        Initialize results screen
        
        Args:
            parent: Parent widget
            on_restart: Callback when user wants to start over
        """
        super().__init__(parent, fg_color=config.BG_COLOR)
        
        self.on_restart = on_restart
        self.results: List[Dict] = []
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create UI widgets"""
        # Main container with scrolling
        main_container = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent"
        )
        main_container.pack(fill="both", expand=True, padx=40, pady=30)
        
        # Header
        self.title_label = ctk.CTkLabel(
            main_container,
            text="🎯 Resultados de la Evaluación",
            font=config.TITLE_FONT,
            text_color=config.TEXT_COLOR
        )
        self.title_label.pack(pady=(0, 10))
        
        # Score card
        self.score_frame = ctk.CTkFrame(
            main_container,
            fg_color=config.ACCENT_COLOR,
            corner_radius=15,
            height=120
        )
        self.score_frame.pack(fill="x", pady=20)
        self.score_frame.pack_propagate(False)
        
        self.score_label = ctk.CTkLabel(
            self.score_frame,
            text="",
            font=("Roboto", 48, "bold"),
            text_color="white"
        )
        self.score_label.pack(expand=True)
        
        # Results container
        self.results_container = ctk.CTkFrame(
            main_container,
            fg_color="transparent"
        )
        self.results_container.pack(fill="both", expand=True, pady=10)
        
        # Restart button
        self.restart_btn = ctk.CTkButton(
            main_container,
            text="🔄 Nueva Evaluación",
            font=config.BUTTON_FONT,
            fg_color=config.PRIMARY_COLOR,
            hover_color="#164070",
            height=50,
            width=250,
            command=self.on_restart
        )
        self.restart_btn.pack(pady=30)
    
    def display_results(self, results: List[Dict]):
        """
        Display evaluation results
        
        Args:
            results: List of result dictionaries with evaluation data
        """
        self.results = results
        
        # Calculate score
        correct_count = sum(1 for r in results if r.get("is_correct", False))
        total_count = len(results)
        percentage = (correct_count / total_count * 100) if total_count > 0 else 0
        
        # Update score
        self.score_label.configure(
            text=f"{correct_count}/{total_count} Correctas ({percentage:.0f}%)"
        )
        
        # Update score color based on performance
        if percentage >= 80:
            self.score_frame.configure(fg_color=config.ACCENT_COLOR)
        elif percentage >= 60:
            self.score_frame.configure(fg_color="#f39c12")  # Orange
        else:
            self.score_frame.configure(fg_color=config.ERROR_COLOR)
        
        # Clear previous results
        for widget in self.results_container.winfo_children():
            widget.destroy()
        
        # Display each question result
        for i, result in enumerate(results):
            self._create_result_card(i + 1, result)
    
    def _create_result_card(self, question_num: int, result: Dict):
        """
        Create a card for a single question result
        
        Args:
            question_num: Question number
            result: Result dictionary
        """
        is_correct = result.get("is_correct", False)
        
        # Card frame
        card = ctk.CTkFrame(
            self.results_container,
            fg_color=config.SECONDARY_COLOR,
            corner_radius=10,
            border_width=2,
            border_color=config.ACCENT_COLOR if is_correct else config.ERROR_COLOR
        )
        card.pack(fill="x", pady=10)
        
        # Header with question number and status
        header = ctk.CTkFrame(card, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(15, 10))
        
        question_label = ctk.CTkLabel(
            header,
            text=f"Pregunta {question_num}",
            font=config.HEADING_FONT,
            text_color=config.TEXT_COLOR
        )
        question_label.pack(side="left")
        
        status_label = ctk.CTkLabel(
            header,
            text="✅ Correcta" if is_correct else "❌ Incorrecta",
            font=config.NORMAL_FONT,
            text_color=config.ACCENT_COLOR if is_correct else config.ERROR_COLOR
        )
        status_label.pack(side="right")
        
        # Question text
        question_text = ctk.CTkLabel(
            card,
            text=result.get("question", ""),
            font=config.NORMAL_FONT,
            text_color=config.TEXT_COLOR,
            wraplength=750,
            justify="left"
        )
        question_text.pack(fill="x", padx=20, pady=(0, 15), anchor="w")
        
        # User answer section
        user_answer_key = result.get("user_answer", "")
        user_answer_text = ""
        if user_answer_key and "options" in result:
            user_answer_text = f"{user_answer_key}. {result['options'].get(user_answer_key, 'N/A')}"
        
        self._create_answer_section(
            card,
            "Tu respuesta:",
            user_answer_text if user_answer_text else "Sin respuesta",
            is_correct
        )
        
        # Correct answer section
        correct_answer_key = result.get("correct_answer", "")
        correct_answer_text = ""
        if correct_answer_key and "options" in result:
            correct_answer_text = f"{correct_answer_key}. {result['options'].get(correct_answer_key, 'N/A')}"
        
        self._create_answer_section(
            card,
            "Respuesta correcta:",
            correct_answer_text if correct_answer_text else "N/A",
            None
        )
        
        # Feedback section
        if result.get("feedback"):
            feedback_label = ctk.CTkLabel(
                card,
                text="💡 Retroalimentación:",
                font=("Roboto", 12, "bold"),
                text_color=config.TEXT_COLOR
            )
            feedback_label.pack(fill="x", padx=20, pady=(5, 0), anchor="w")
            
            feedback_text = ctk.CTkLabel(
                card,
                text=result.get("feedback", ""),
                font=config.NORMAL_FONT,
                text_color="#bbbbbb",
                wraplength=750,
                justify="left"
            )
            feedback_text.pack(fill="x", padx=20, pady=(5, 15), anchor="w")
    
    def _create_answer_section(
        self, 
        parent, 
        title: str, 
        text: str, 
        is_correct: bool = None
    ):
        """
        Create an answer section
        
        Args:
            parent: Parent widget
            title: Section title
            text: Answer text
            is_correct: Whether the answer is correct (None for model answer)
        """
        title_label = ctk.CTkLabel(
            parent,
            text=title,
            font=("Roboto", 12, "bold"),
            text_color=config.TEXT_COLOR
        )
        title_label.pack(fill="x", padx=20, pady=(5, 0), anchor="w")
        
        # Answer box
        answer_color = "#2d4a2e" if is_correct else ("#4a2d2d" if is_correct is False else "#2d3a4a")
        answer_frame = ctk.CTkFrame(
            parent,
            fg_color=answer_color,
            corner_radius=5
        )
        answer_frame.pack(fill="x", padx=20, pady=(5, 10))
        
        answer_text = ctk.CTkLabel(
            answer_frame,
            text=text,
            font=config.NORMAL_FONT,
            text_color="#eeeeee",
            wraplength=750,
            justify="left"
        )
        answer_text.pack(padx=15, pady=10, anchor="w")
