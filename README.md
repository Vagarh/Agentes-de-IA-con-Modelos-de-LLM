# Agentes de IA con Modelos de LLM

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Un framework completo para construir agentes de inteligencia artificial con modelos de lenguaje de gran escala (LLM) usando LangChain y LangGraph.

## 🌟 Características Principales

- **🤖 Múltiples Tipos de Agentes**: SimpleAgent, SearchAgent, ToolAgent
- **🔧 Sistema de Tools Extensible**: Búsqueda web, Python REPL, Wikipedia, y herramientas personalizadas
- **⚙️ Configuración Flexible**: Gestión fácil de API keys y configuraciones
- **📦 Estructura Modular**: Código bien organizado y reutilizable
- **📚 Ejemplos Completos**: Scripts de ejemplo y notebooks Jupyter
- **🔌 Multi-Provider**: Soporte para OpenAI, Google, y otros proveedores de LLM

## 📋 Tabla de Contenidos

- [Instalación](#instalación)
- [Configuración](#configuración)
- [Inicio Rápido](#inicio-rápido)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Uso](#uso)
- [Ejemplos](#ejemplos)
- [Notebooks](#notebooks)
- [Contribuir](#contribuir)
- [Licencia](#licencia)

## 🚀 Instalación

### Requisitos Previos

- Python 3.9 o superior
- pip o poetry para gestión de paquetes

### Instalación Básica

```bash
# Clonar el repositorio
git clone https://github.com/Vagarh/Agentes-de-IA-con-Modelos-de-LLM.git
cd Agentes-de-IA-con-Modelos-de-LLM

# Crear un entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### Instalación como Paquete

```bash
# Instalación en modo desarrollo
pip install -e .

# O instalación con dependencias de desarrollo
pip install -e ".[dev]"
```

## ⚙️ Configuración

### 1. Configurar Variables de Entorno

Crea un archivo `.env` en la raíz del proyecto:

```bash
cp .env.example .env
```

Edita el archivo `.env` con tus API keys:

```env
# Requerido: Al menos una clave de LLM
OPENAI_API_KEY=tu_clave_openai_aqui
GOOGLE_API_KEY=tu_clave_google_aqui

# Opcional: Para funcionalidades de búsqueda
TAVILY_API_KEY=tu_clave_tavily_aqui
SERPAPI_API_KEY=tu_clave_serpapi_aqui

# Opcional: Para bases de datos vectoriales
PINECONE_API_KEY=tu_clave_pinecone_aqui
```

### 2. Obtener API Keys

- **OpenAI**: [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
- **Google AI**: [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey)
- **Tavily**: [https://tavily.com](https://tavily.com)
- **SerpAPI**: [https://serpapi.com](https://serpapi.com)

## 🏃 Inicio Rápido

### Ejemplo Básico

```python
from agentes_ia_llm import SimpleAgent
from agentes_ia_llm.config import get_config

# Cargar configuración
config = get_config()
config.set_env_vars()

# Crear un agente simple
agent = SimpleAgent(temperature=0.7)

# Hacer una pregunta
respuesta = agent.run("¿Qué es la inteligencia artificial?")
print(respuesta)
```

### Agente con Búsqueda

```python
from agentes_ia_llm import SearchAgent
from agentes_ia_llm.config import get_config

config = get_config()
config.set_env_vars()

# Crear agente con capacidad de búsqueda
agent = SearchAgent(verbose=True)

# Preguntar sobre eventos actuales
respuesta = agent.run("¿Cuáles son las últimas noticias en IA?")
print(respuesta)
```

### Agente Multi-Herramienta

```python
from agentes_ia_llm import ToolAgent
from agentes_ia_llm.config import get_config

config = get_config()
config.set_env_vars()

# Crear agente con múltiples herramientas
agent = ToolAgent(verbose=True)

# Consulta compleja que requiere múltiples pasos
respuesta = agent.run(
    "¿Cuál es la población de Tokio? Luego calcula la raíz cuadrada de ese número."
)
print(respuesta)
```

## 📁 Estructura del Proyecto

```
Agentes-de-IA-con-Modelos-de-LLM/
├── src/
│   └── agentes_ia_llm/          # Paquete principal
│       ├── __init__.py
│       ├── agents/              # Implementaciones de agentes
│       │   ├── simple_agent.py
│       │   ├── search_agent.py
│       │   └── tool_agent.py
│       ├── tools/               # Herramientas para agentes
│       │   ├── search_tools.py
│       │   ├── python_tools.py
│       │   └── common.py
│       ├── config/              # Gestión de configuración
│       │   └── settings.py
│       ├── chains/              # Cadenas de LLM
│       │   └── basic_chains.py
│       ├── prompts/             # Plantillas de prompts
│       │   └── templates.py
│       └── utils.py             # Utilidades
├── examples/                    # Ejemplos de uso
│   ├── 01_simple_agent.py
│   ├── 02_search_agent.py
│   ├── 03_tool_agent.py
│   └── 04_custom_tools.py
├── notebooks/                   # Jupyter notebooks
│   ├── Core_Components_of_Agent_Decision_Making_in_LangChain.ipynb
│   ├── LangChain_Prueba01_10_10_2024.ipynb
│   └── workshop_langgraph.ipynb
├── .env.example                 # Plantilla de configuración
├── .gitignore
├── requirements.txt             # Dependencias
├── pyproject.toml              # Configuración del proyecto
├── LICENSE
└── README.md
```

## 💻 Uso

### Tipos de Agentes

#### 1. SimpleAgent

Agente básico para responder preguntas usando un modelo de lenguaje.

```python
from agentes_ia_llm import SimpleAgent

agent = SimpleAgent(temperature=0.7)
respuesta = agent.run("Explica qué es machine learning")
```

#### 2. SearchAgent

Agente con capacidades de búsqueda web para información actualizada.

```python
from agentes_ia_llm import SearchAgent

agent = SearchAgent(verbose=True)
respuesta = agent.run("Noticias recientes sobre tecnología")
```

#### 3. ToolAgent

Agente con múltiples herramientas (búsqueda, Python REPL, Wikipedia).

```python
from agentes_ia_llm import ToolAgent

agent = ToolAgent(verbose=True)
respuesta = agent.run("Busca información sobre Python y resume sus características")
```

### Crear Herramientas Personalizadas

```python
from langchain.agents import Tool
from agentes_ia_llm import ToolAgent

# Definir función personalizada
def mi_funcion(entrada: str) -> str:
    return f"Procesado: {entrada}"

# Crear herramienta
mi_tool = Tool(
    name="MiHerramienta",
    func=mi_funcion,
    description="Descripción de qué hace la herramienta"
)

# Usar con agente
agent = ToolAgent(tools=[mi_tool], verbose=True)
```

### Gestión de Configuración

```python
from agentes_ia_llm.config import Config

# Crear configuración
config = Config()

# Validar API keys
config.validate()

# Establecer variables de entorno
config.set_env_vars()

# Acceder a configuraciones
print(f"Modelo: {config.default_model}")
print(f"Temperatura: {config.temperature}")
```

## 📚 Ejemplos

El directorio `examples/` contiene scripts completos:

```bash
# Agente simple
python examples/01_simple_agent.py

# Agente con búsqueda
python examples/02_search_agent.py

# Agente multi-herramienta
python examples/03_tool_agent.py

# Herramientas personalizadas
python examples/04_custom_tools.py
```

## 📓 Notebooks

Los notebooks de Jupyter en `notebooks/` proporcionan tutoriales interactivos:

- **Core_Components_of_Agent_Decision_Making_in_LangChain.ipynb**: Componentes core de decisión de agentes
- **LangChain_Prueba01_10_10_2024.ipynb**: Pruebas y experimentos con LangChain
- **workshop_langgraph.ipynb**: Workshop sobre construcción de agentes con LangGraph

Para ejecutar los notebooks:

```bash
jupyter notebook notebooks/
```

## 🛠️ Desarrollo

### Ejecutar Tests

```bash
pytest tests/
```

### Formatear Código

```bash
black src/ examples/
```

### Linting

```bash
ruff check src/ examples/
```

## 🤝 Contribuir

Las contribuciones son bienvenidas! Por favor:

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está licenciado bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

## 🙏 Agradecimientos

- [LangChain](https://github.com/langchain-ai/langchain) - Framework para aplicaciones LLM
- [LangGraph](https://github.com/langchain-ai/langgraph) - Construcción de agentes con grafos
- [OpenAI](https://openai.com) - Modelos de lenguaje
- Comunidad de desarrolladores de IA

## 📧 Contacto

Para preguntas o sugerencias, por favor abre un issue en GitHub.

---

**¡Construye agentes inteligentes con facilidad!** 🚀
