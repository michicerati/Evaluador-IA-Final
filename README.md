# 🎓 Evaluador IA - Aplicación de Evaluación con IA

Aplicación de escritorio que evalúa temas mediante 5 preguntas generadas por IA a partir de documentos PDF.

## 📋 Características

- **📄 Subida de PDF**: Carga un documento PDF con el tema a evaluar
- **🤖 Generación de Preguntas**: IA genera automáticamente 5 preguntas relevantes
- **📝 Evaluación Interactiva**: Interface intuitiva para responder las preguntas
- **🎯 Resultados Detallados**: Calificación automática con retroalimentación por pregunta
- **🎨 Interface Moderna**: Diseño oscuro y profesional con CustomTkinter

## 🚀 Instalación

1. **Instalar dependencias**:
```bash
pip install -r requirements.txt
```

2. **Obtener API Key de Groq** (gratuita):
   - Visita: https://console.groq.com/keys
   - Crea una cuenta y genera una API key
   - La aplicación te pedirá la key al iniciar

## 💻 Uso

1. **Ejecutar la aplicación**:
```bash
python main.py
```

2. **Flujo de la aplicación**:
   - **Paso 1**: Sube un PDF con el tema a evaluar
   - **Paso 2**: La IA generará 5 preguntas basadas en el contenido
   - **Paso 3**: Responde las preguntas en la pantalla de evaluación
   - **Paso 4**: Revisa tus resultados con retroalimentación detallada

## 🏗️ Estructura del Proyecto

```
michelle/
├── main.py                 # Aplicación principal
├── config.py              # Configuración y constantes
├── utils.py               # Funciones auxiliares
├── requirements.txt       # Dependencias
├── ai/                    # Módulos de IA
│   ├── __init__.py
│   ├── pdf_processor.py   # Extracción de texto del PDF
│   ├── question_generator.py  # Generación de preguntas
│   └── evaluator.py       # Evaluación de respuestas
└── screens/               # Pantallas de la UI
    ├── __init__.py
    ├── upload_screen.py   # Pantalla de subida de PDF
    ├── evaluation_screen.py  # Pantalla de evaluación
    └── results_screen.py  # Pantalla de resultados
```

## 🛠️ Tecnologías

- **CustomTkinter**: Interface gráfica moderna
- **Groq AI**: Generación y evaluación con IA (llama-3.1-8b-instant)
- **PyPDF2**: Extracción de texto de PDFs
- **Python 3.8+**

## 📝 Notas

- El PDF debe contener texto extraíble (no imágenes escaneadas)
- Se recomienda PDFs de 1-10 páginas para mejor rendimiento
- Las preguntas se generan en español
- La evaluación es flexible y tolera variaciones en la redacción

## 🎨 Personalización

Puedes personalizar colores y textos en `config.py`:
- Colores del tema
- Fuentes y tamaños
- Modelo de IA
- Prompts de generación y evaluación

## 🤝 Soporte

Para problemas comunes:
- **"El PDF no contiene texto"**: El PDF puede ser escaneado. Usa un PDF con texto seleccionable.
- **"Error de API"**: Verifica tu API key de Groq y conexión a internet.
- **"Error al generar preguntas"**: El texto puede ser muy corto o estar en otro idioma.
