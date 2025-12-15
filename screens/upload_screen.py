"""
Upload screen for PDF upload and question generation
"""
import customtkinter as ctk
from tkinter import filedialog, messagebox
import threading
from typing import Callable, Optional
import config
from ai import PDFProcessor, QuestionGenerator


class UploadScreen(ctk.CTkFrame):
    """Screen for uploading PDF and generating questions"""
    
    def __init__(self, parent, api_key: str, on_questions_generated: Callable):
        """
        Initialize upload screen
        
        Args:
            parent: Parent widget
            api_key: Groq API key
            on_questions_generated: Callback when questions are generated
        """
        super().__init__(parent, fg_color=config.BG_COLOR)
        
        self.api_key = api_key
        self.on_questions_generated = on_questions_generated
        self.pdf_path: Optional[str] = None
        self.pdf_processor = PDFProcessor()
        self.question_generator = QuestionGenerator(api_key)
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create UI widgets"""
        # Center container
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.place(relx=0.5, rely=0.5, anchor="center")
        
        # Title
        title = ctk.CTkLabel(
            container,
            text="📄 Subir PDF para Evaluación",
            font=config.TITLE_FONT,
            text_color=config.TEXT_COLOR
        )
        title.pack(pady=(0, 30))
        
        # Instructions
        instructions = ctk.CTkLabel(
            container,
            text="Sube un documento PDF con el tema que deseas evaluar.\nLa IA generará 5 preguntas basadas en el contenido.",
            font=config.NORMAL_FONT,
            text_color=config.TEXT_COLOR,
            justify="center"
        )
        instructions.pack(pady=(0, 20))
        
        # File selection frame
        file_frame = ctk.CTkFrame(container, fg_color=config.SECONDARY_COLOR)
        file_frame.pack(pady=20, padx=40, fill="x")
        
        self.file_label = ctk.CTkLabel(
            file_frame,
            text="Ningún archivo seleccionado",
            font=config.NORMAL_FONT,
            text_color="#888888"
        )
        self.file_label.pack(pady=20, padx=20)
        
        # Select file button
        self.select_btn = ctk.CTkButton(
            container,
            text="📁 Seleccionar PDF",
            font=config.BUTTON_FONT,
            fg_color=config.PRIMARY_COLOR,
            hover_color="#164070",
            height=50,
            width=250,
            command=self._select_file
        )
        self.select_btn.pack(pady=10)
        
        # Generate questions button
        self.generate_btn = ctk.CTkButton(
            container,
            text="✨ Generar Preguntas",
            font=config.BUTTON_FONT,
            fg_color=config.ACCENT_COLOR,
            hover_color="#0f8a3d",
            height=50,
            width=250,
            command=self._generate_questions,
            state="disabled"
        )
        self.generate_btn.pack(pady=10)
        
        # Progress label
        self.progress_label = ctk.CTkLabel(
            container,
            text="",
            font=config.NORMAL_FONT,
            text_color=config.ACCENT_COLOR
        )
        self.progress_label.pack(pady=10)
        
        # Progress bar
        self.progress_bar = ctk.CTkProgressBar(
            container,
            width=300,
            height=8,
            progress_color=config.ACCENT_COLOR
        )
        self.progress_bar.pack(pady=5)
        self.progress_bar.set(0)
        self.progress_bar.pack_forget()  # Hide initially
    
    def _select_file(self):
        """Handle file selection"""
        file_path = filedialog.askopenfilename(
            title="Seleccionar PDF",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        
        if file_path:
            self.pdf_path = file_path
            # Get filename without full path
            filename = file_path.split("/")[-1]
            self.file_label.configure(
                text=f"📄 {filename}",
                text_color=config.TEXT_COLOR
            )
            self.generate_btn.configure(state="normal")
    
    def _generate_questions(self):
        """Generate questions from PDF in background thread"""
        if not self.pdf_path:
            messagebox.showerror("Error", "Por favor selecciona un archivo PDF primero")
            return
        
        # Disable buttons
        self.select_btn.configure(state="disabled")
        self.generate_btn.configure(state="disabled")
        
        # Show progress
        self.progress_label.configure(text="⏳ Procesando PDF...")
        self.progress_bar.pack(pady=5)
        self.progress_bar.set(0)
        self.progress_bar.start()
        
        # Run in background thread
        thread = threading.Thread(target=self._process_pdf, daemon=True)
        thread.start()
    
    def _process_pdf(self):
        """Process PDF and generate questions (runs in background thread)"""
        try:
            # Extract text from PDF
            self._update_progress("📖 Extrayendo texto del PDF...", 0.3)
            text = self.pdf_processor.extract_text(self.pdf_path)
            
            # Generate questions
            self._update_progress("🤖 Generando preguntas con IA...", 0.6)
            questions = self.question_generator.generate_questions(text)
            
            # Success
            self._update_progress("✅ ¡Preguntas generadas exitosamente!", 1.0)
            
            # Call callback with questions
            self.after(500, lambda: self.on_questions_generated(questions))
            
        except Exception as e:
            # Error handling
            self.after(0, lambda: self._show_error(str(e)))
    
    def _update_progress(self, message: str, progress: float):
        """Update progress UI from background thread"""
        self.after(0, lambda: self.progress_label.configure(text=message))
        self.after(0, lambda: self.progress_bar.set(progress))
    
    def _show_error(self, error_message: str):
        """Show error message and reset UI"""
        self.progress_bar.stop()
        self.progress_bar.pack_forget()
        self.progress_label.configure(text="")
        
        messagebox.showerror("Error", error_message)
        
        # Re-enable buttons
        self.select_btn.configure(state="normal")
        self.generate_btn.configure(state="normal")
    
    def reset(self):
        """Reset the screen to initial state"""
        self.pdf_path = None
        self.file_label.configure(
            text="Ningún archivo seleccionado",
            text_color="#888888"
        )
        self.generate_btn.configure(state="disabled")
        self.progress_bar.stop()
        self.progress_bar.pack_forget()
        self.progress_label.configure(text="")
        self.select_btn.configure(state="normal")
        self.generate_btn.configure(state="normal")
