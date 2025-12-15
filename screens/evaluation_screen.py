"""
Evaluation screen for answering questions
"""
import customtkinter as ctk
from tkinter import messagebox
from typing import List, Dict, Callable
import config


class EvaluationScreen(ctk.CTkFrame):
    """Screen for answering evaluation questions"""
    
    def __init__(self, parent, on_submit: Callable):
        """
        Initialize evaluation screen
        
        Args:
            parent: Parent widget
            on_submit: Callback when evaluation is submitted with user answers
        """
        super().__init__(parent, fg_color=config.BG_COLOR)
        
        self.on_submit = on_submit
        self.questions: List[Dict[str, str]] = []
        self.current_question_index = 0
        self.user_answers: List[str] = []
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create UI widgets"""
        # Main container
        main_container = ctk.CTkFrame(self, fg_color="transparent")
        main_container.pack(fill="both", expand=True, padx=40, pady=30)
        
        # Header
        header_frame = ctk.CTkFrame(main_container, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 20))
        
        self.title_label = ctk.CTkLabel(
            header_frame,
            text="📝 Evaluación",
            font=config.TITLE_FONT,
            text_color=config.TEXT_COLOR
        )
        self.title_label.pack()
        
        self.question_counter = ctk.CTkLabel(
            header_frame,
            text="Pregunta 1 de 5",
            font=config.NORMAL_FONT,
            text_color="#888888"
        )
        self.question_counter.pack(pady=(5, 0))
        
        # Question card
        self.question_card = ctk.CTkFrame(
            main_container,
            fg_color=config.SECONDARY_COLOR,
            corner_radius=10
        )
        self.question_card.pack(fill="both", expand=True, pady=10)
        
        # Question text
        self.question_label = ctk.CTkLabel(
            self.question_card,
            text="",
            font=config.HEADING_FONT,
            text_color=config.TEXT_COLOR,
            wraplength=700,
            justify="left"
        )
        self.question_label.pack(pady=20, padx=30, anchor="w")
        
        # Radio buttons for options
        self.selected_option = ctk.StringVar(value="")
        self.option_buttons = {}
        
        options_frame = ctk.CTkFrame(self.question_card, fg_color="transparent")
        options_frame.pack(fill="both", expand=True, padx=30, pady=(10, 20))
        
        for option_key in ["A", "B", "C", "D"]:
            btn = ctk.CTkRadioButton(
                options_frame,
                text="",  # Will be set when loading questions
                variable=self.selected_option,
                value=option_key,
                font=config.NORMAL_FONT,
                text_color=config.TEXT_COLOR,
                fg_color=config.PRIMARY_COLOR,
                hover_color="#164070",
                radiobutton_width=20,
                radiobutton_height=20
            )
            btn.pack(anchor="w", pady=10, padx=10)
            self.option_buttons[option_key] = btn
        
        # Navigation buttons
        nav_frame = ctk.CTkFrame(main_container, fg_color="transparent")
        nav_frame.pack(fill="x", pady=20)
        
        self.prev_btn = ctk.CTkButton(
            nav_frame,
            text="⬅️ Anterior",
            font=config.BUTTON_FONT,
            fg_color=config.SECONDARY_COLOR,
            hover_color="#3a3a3a",
            height=45,
            width=150,
            command=self._previous_question
        )
        self.prev_btn.pack(side="left", padx=5)
        
        self.next_btn = ctk.CTkButton(
            nav_frame,
            text="Siguiente ➡️",
            font=config.BUTTON_FONT,
            fg_color=config.PRIMARY_COLOR,
            hover_color="#164070",
            height=45,
            width=150,
            command=self._next_question
        )
        self.next_btn.pack(side="right", padx=5)
        
        self.submit_btn = ctk.CTkButton(
            nav_frame,
            text="✅ Enviar Evaluación",
            font=config.BUTTON_FONT,
            fg_color=config.ACCENT_COLOR,
            hover_color="#0f8a3d",
            height=45,
            width=200,
            command=self._submit_evaluation
        )
        self.submit_btn.pack(side="right", padx=5)
        self.submit_btn.pack_forget()  # Hide initially
    
    def load_questions(self, questions: List[Dict[str, str]]):
        """
        Load questions and reset the screen
        
        Args:
            questions: List of question dictionaries
        """
        self.questions = questions
        self.user_answers = [""] * len(questions)
        self.current_question_index = 0
        self._display_current_question()
    
    def _display_current_question(self):
        """Display the current question"""
        if not self.questions:
            return
        
        # Update counter
        self.question_counter.configure(
            text=f"Pregunta {self.current_question_index + 1} de {len(self.questions)}"
        )
        
        # Update question text
        question_data = self.questions[self.current_question_index]
        question = question_data["question"]
        self.question_label.configure(text=f"{self.current_question_index + 1}. {question}")
        
        # Update options
        options = question_data["options"]
        for option_key in ["A", "B", "C", "D"]:
            option_text = options[option_key]
            self.option_buttons[option_key].configure(
                text=f"{option_key}. {option_text}"
            )
        
        # Load saved answer if exists
        saved_answer = self.user_answers[self.current_question_index]
        if saved_answer:
            self.selected_option.set(saved_answer)
        else:
            self.selected_option.set("")
        
        # Update button visibility
        self.prev_btn.configure(
            state="normal" if self.current_question_index > 0 else "disabled"
        )
        
        # Show submit button on last question
        is_last = self.current_question_index == len(self.questions) - 1
        if is_last:
            self.next_btn.pack_forget()
            self.submit_btn.pack(side="right", padx=5)
        else:
            self.submit_btn.pack_forget()
            self.next_btn.pack(side="right", padx=5)
    
    def _save_current_answer(self):
        """Save the current answer"""
        answer = self.selected_option.get()
        self.user_answers[self.current_question_index] = answer
    
    def _previous_question(self):
        """Go to previous question"""
        if self.current_question_index > 0:
            self._save_current_answer()
            self.current_question_index -= 1
            self._display_current_question()
    
    def _next_question(self):
        """Go to next question"""
        if self.current_question_index < len(self.questions) - 1:
            self._save_current_answer()
            self.current_question_index += 1
            self._display_current_question()
    
    def _submit_evaluation(self):
        """Submit the evaluation"""
        # Save current answer
        self._save_current_answer()
        
        # Check if all questions are answered
        unanswered = []
        for i, answer in enumerate(self.user_answers):
            if not answer:
                unanswered.append(i + 1)
        
        if unanswered:
            questions_str = ", ".join(map(str, unanswered))
            messagebox.showwarning(
                "Preguntas sin responder",
                f"Por favor selecciona una opción para todas las preguntas.\n\nPreguntas sin responder: {questions_str}"
            )
            return
        
        # Confirm submission
        result = messagebox.askyesno(
            "Confirmar envío",
            "¿Estás seguro de que deseas enviar tu evaluación?\n\nNo podrás modificar tus respuestas después."
        )
        
        if result:
            self.on_submit(self.user_answers)
