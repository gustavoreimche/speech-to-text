import os
import tempfile
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import whisper

app = Flask(__name__)
CORS(app)

# Carregar modelo Whisper (use "tiny", "base", "small", "medium" ou "large")
# Modelos menores são mais rápidos, maiores são mais precisos
print("Carregando modelo Whisper...")
model = whisper.load_model("base")
print("Modelo carregado!")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/transcribe", methods=["POST"])
def transcribe():
    if "audio" not in request.files:
        return jsonify({"error": "Nenhum arquivo de áudio enviado"}), 400

    audio_file = request.files["audio"]

    # Salvar arquivo temporariamente
    with tempfile.NamedTemporaryFile(delete=False, suffix=".webm") as tmp:
        audio_file.save(tmp.name)
        tmp_path = tmp.name

    try:
        # Transcrever com Whisper
        result = model.transcribe(tmp_path, language="pt")
        text = result["text"].strip()
        return jsonify({"text": text, "segments": result.get("segments", [])})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        # Remover arquivo temporário
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


@app.route("/models", methods=["GET"])
def list_models():
    return jsonify({"models": ["tiny", "base", "small", "medium", "large"]})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
