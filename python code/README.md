# Generative AI-Based Personalized Memory and Imagination Reconstruction System

A Flask web application that accepts a written memory or imagined scene, refines the text prompt, sends it to a pretrained text-to-image model, displays the generated image, and stores it in a personal gallery.

## Technologies
- Frontend: HTML, CSS, JavaScript
- Backend: Python Flask
- Image generation: Hugging Face Inference Providers (configurable model)
- Gallery: generated PNG files stored locally in `static/generated/`

## Setup on Windows

1. Install Python 3.10 or newer.
2. Open Command Prompt inside this project folder.
3. Create a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

4. Install packages:

   ```bash
   pip install -r requirements.txt
   ```

5. Copy `.env.example` and rename the copy to `.env`.
6. Create a Hugging Face access token with Inference Providers permission and put it in `.env`:

   ```text
   HF_TOKEN=hf_your_actual_token
   HF_MODEL=black-forest-labs/FLUX.1-schnell
   ```

   Keep the token private. Do not put it in JavaScript or upload `.env` to GitHub.

7. Run the application:

   ```bash
   python app.py
   ```

8. Open `http://127.0.0.1:5000` in your browser.

## Demo steps for faculty
1. Enter a memory such as: "A small house beside a lake during a golden sunset, with mountains in the background."
2. Click **Generate Image**.
3. Explain that JavaScript sends the description to the Flask `/generate` route.
4. Flask cleans the text and sends the refined prompt to the pretrained image-generation model.
5. The returned image is saved in `static/generated/` and displayed on the webpage.
6. Open **My Gallery** to show previously generated images.
7. Edit the description and generate again to demonstrate regeneration.

## Important project notes
- The PPT describes the AI model/API as a planned integration and does not name a final model. This sample uses Hugging Face Inference Providers and `black-forest-labs/FLUX.1-schnell` as an implementation choice for the demo. Confirm that the selected model/provider is available to your Hugging Face account.
- Image generation requires an internet connection and a Hugging Face token with inference permission. Provider availability, account credits, and model access may affect generation.
- Prompt refinement here is basic text cleaning plus a short visual instruction. It is not an LLM-based prompt enhancer.
- The gallery is local file storage, not a database or multi-user cloud gallery.
- Cosine similarity, Softmax, and SSIM are not implemented in this starter application. They should only be presented as evaluation concepts unless you add the corresponding evaluation pipeline.
