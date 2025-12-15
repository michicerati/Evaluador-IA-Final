"""
PDF processing module for extracting text from PDFs
"""
import PyPDF2
from typing import Optional


class PDFProcessor:
    """Extract text from PDF files"""
    
    @staticmethod
    def extract_text(pdf_path: str) -> Optional[str]:
        """
        Extract text from a PDF file
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Extracted text or None if extraction fails
            
        Raises:
            Exception: If PDF cannot be read or processed
        """
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                # Check if PDF has pages
                if len(pdf_reader.pages) == 0:
                    raise Exception("El PDF no contiene páginas")
                
                # Extract text from all pages
                text = ""
                for page in pdf_reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                
                # Clean up the text
                text = text.strip()
                
                # Check if we got any text
                if not text or len(text) < 50:
                    raise Exception("El PDF no contiene suficiente texto extraíble. Puede ser un PDF escaneado o con imágenes.")
                
                return text
                
        except FileNotFoundError:
            raise Exception("Archivo PDF no encontrado")
        except PyPDF2.errors.PdfReadError:
            raise Exception("Error al leer el PDF. El archivo puede estar corrupto")
        except Exception as e:
            raise Exception(f"Error al procesar el PDF: {str(e)}")
