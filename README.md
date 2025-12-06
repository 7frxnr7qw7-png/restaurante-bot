# 🍷 Chatbot Multilingüe para Restaurante **“Chef Bot”**

<p align="center">
  <img src="https://1000marcas.net/wp-content/uploads/2020/03/Universidad-Del-Valle-de-M%C3%A9xico-Logo.png" alt="Logo UVM" width="300"/>
</p>

Este proyecto corresponde al **trabajo final** de la materia *Ingeniería en Sistemas Basados en el Conocimiento*.  
Consiste en un agente conversacional implementado con **AIML + Python**, capaz de interactuar con los clientes como si fuera un **mesero virtual**, ofreciendo menú, bebidas y tomando órdenes en múltiples idiomas mediante **traducción neuronal en tiempo real**.

---

## 📋 Información del Estudiante

| Campo | Detalle |
|-------|---------|
| **Estudiante** | Enrique Espinosa Sierra |
| **Materia** | Ingeniería en Sistemas Basados en el Conocimiento |
| **Docente** | Mtra. Areli Rosas Navarrete |
| **Institución** | Universidad del Valle de México (UVM) |
| **Fecha** | Diciembre 2025 |

---

## 🚀 Funcionalidades Principales

### 🧠 Cerebro AIML
Organiza la lógica del bot usando archivos `.aiml`, donde se definen:

- Menú  
- Bebidas  
- Comidas  
- Postres  
- Respuestas predefinidas  

---

### 🌐 Soporte Multilingüe (5 idiomas)

El chatbot:

1. Detecta el idioma de entrada.  
2. Traduce al español para procesar la consulta.  
3. Obtiene la respuesta desde AIML.  
4. Traduce nuevamente al idioma del cliente.  

**Idiomas soportados:**

| Idioma | Bandera |
|--------|---------|
| Español | 🇲🇽 |
| Inglés | 🇺🇸 |
| Francés | 🇫🇷 |
| Alemán | 🇩🇪 |
| Portugués | 🇧🇷 |

---

### 💻 Interfaz Web (Flask)
- Moderna y responsiva  
- Desarrollada con **HTML5 + CSS3**  
- Estilo sencillo y profesional  

---

## 🛠️ Tecnologías Utilizadas

- **Python 3.12+**
- **Flask** – Servidor web
- **python-aiml** – Motor AIML
- **deep-translator** – Traducción automática
- **langdetect** – Detección de idioma
- **HTML5 / CSS3** – Interfaz visual

---

## ⚙️ Instalación y Ejecución

### 1. Clonar el repositorio
Descargue o clone el proyecto.

### 2. Crear entorno virtual (Recomendado)

#### Windows:
```bash
python -m venv venv
venv\Scripts\activate

### Mac / Linux:
```bash
python3 -m venv venv
source venv/bin/activate

### 3. Instalar dependencias
```bash
pip install flask python-aiml deep-translator langdetect

### 4. Ejecutar la aplicación 
```bash
python app.py

### 5. Abrir en el navegador
```bash
http://127.0.0.1:5000
