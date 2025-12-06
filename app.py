import os
import aiml
from flask import Flask, render_template, request, jsonify
# CAMBIO IMPORTANTE: Usamos deep_translator en lugar de googletrans
from deep_translator import GoogleTranslator

app = Flask(__name__)

# --- CONFIGURACIÓN AIML ---
kernel = aiml.Kernel()
# Asegúrate de que la carpeta se llame 'aiml' y no 'iaml'
startup_path = os.path.join("aiml", "std-startup.xml")

if os.path.exists(startup_path):
    kernel.learn(startup_path)
    kernel.respond("LOAD DATA")
else:
    print("❌ ERROR: No encuentro 'aiml/std-startup.xml'. Revisa tus carpetas.")

# --- FUNCIÓN DE TRADUCCIÓN ROBUSTA ---
def traducir(texto, origen='auto', destino='en'):
    try:
        # Deep Translator es más estable para Python 3.13
        traductor = GoogleTranslator(source=origen, target=destino)
        return traductor.translate(texto)
    except Exception as e:
        print(f"Error traduciendo: {e}")
        return texto # Si falla, devolvemos el texto original

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_response", methods=["POST"])
def chat():
    user_input = request.form["msg"]
    response_text = ""
    
    # 1. TRADUCIR ENTRADA DEL USUARIO A ESPAÑOL (Para el AIML)
    # Asumimos que si no es español, lo traducimos
    aiml_input = traducir(user_input, origen='auto', destino='es')
    print(f"Usuario: {user_input} -> Bot: {aiml_input}")

    # 2. OBTENER RESPUESTA DE AIML
    bot_response = kernel.respond(aiml_input)
    
    if not bot_response:
        bot_response = "Lo siento, no entendí. Escribe MENU."

    # 3. TRADUCIR RESPUESTA AL IDIOMA DEL USUARIO
    # Detectamos idioma simple: si el usuario escribió en inglés, respondemos en inglés
    # (Deep translator no tiene detector automático simple, así que haremos un truco:
    # Si la traducción de entrada fue diferente al original, es que era otro idioma)
    
    final_response = bot_response
    
    # Si el texto original NO es igual al traducido al español, significa que 
    # el usuario NO habló español. Intentamos traducir la respuesta al inglés por defecto
    # o podrías dejarlo siempre en español si prefieres.
    if user_input.lower().strip() != aiml_input.lower().strip():
         # Por simplicidad en esta versión, si no es español, respondemos en Inglés.
         # (Para detectar el idioma exacto con deep-translator se requiere otra lógica, 
         # pero esto solucionará tu tarea de inmediato).
         final_response = traducir(bot_response, origen='es', destino='en')

    return jsonify({"response": final_response, "lang": "detected"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)