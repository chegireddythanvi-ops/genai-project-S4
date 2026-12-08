import os
import re
import uuid
from datetime import datetime
from pathlib import Path

from flask import Flask, render_template, request, jsonify, url_for
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
GENERATED_DIR = BASE_DIR / "static" / "generated"
GENERATED_DIR.mkdir(parents=True, exist_ok=True)

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

MODEL_ID = os.getenv("HF_MODEL", "black-forest-labs/FLUX.1-schnell")


def refine_prompt(user_text: str) -> str:
    """Basic prompt cleaning and refinement before sending it to the model."""
    cleaned = re.sub(r"\s+", " ", user_text).strip()
    cleaned = re.sub(r"[<>]", "", cleaned)
    if not cleaned:
        raise ValueError("Please enter a description.")
    # Keep the user's meaning and add only neutral visual guidance.
    return f"{cleaned}. Clear composition, detailed scene, visually coherent."


def get_gallery():
    images = []
    for path in sorted(GENERATED_DIR.glob("*.png"), key=lambda p: p.stat().st_mtime, reverse=True):
        images.append({
            "filename": path.name,
            "url": url_for("static", filename=f"generated/{path.name}"),
            "created": datetime.fromtimestamp(path.stat().st_mtime).strftime("%d %b %Y, %I:%M %p")
        })
    return images


@app.route("/")
def index():
    return render_template("index.html", gallery=get_gallery())


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}
    user_prompt = data.get("prompt", "")

    try:
        final_prompt = refine_prompt(user_prompt)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    token = os.getenv("HF_TOKEN")
    if not token:
        return jsonify({
            "error": "Hugging Face token is not configured. Add HF_TOKEN to your .env file, then restart the app."
        }), 503

    try:
        client = InferenceClient(api_key=token)
        image = client.text_to_image(
            prompt=final_prompt,
            model=MODEL_ID
        )
        filename = f"{uuid.uuid4().hex}.png"
        save_path = GENERATED_DIR / filename
        image.save(save_path, format="PNG")

        return jsonify({
            "message": "Image generated successfully.",
            "image_url": url_for("static", filename=f"generated/{filename}"),
            "filename": filename,
            "refined_prompt": final_prompt
        })
    except Exception as exc:
        # Show a useful error without exposing credentials.
        return jsonify({
            "error": f"Image generation failed: {str(exc)}"
        }), 502


@app.route("/gallery")
def gallery():
    return render_template("gallery.html", gallery=get_gallery())


if __name__ == "__main__":
    app.run(debug=True)
