
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(env_path)

API_KEY = os.getenv("GEMINI_API_KEY")

MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.8-flash"
]

LANGUAGES = {
    "en": "English",
    "hi": "Hindi",
    "te": "Telugu",
    "ta": "Tamil",
    "kn": "Kannada",
    "ml": "Malayalam",
    "fr": "French",
    "es": "Spanish",
    "de": "German",
    "it": "Italian",
    "ja": "Japanese",
    "ko": "Korean",
    "zh": "Chinese",
    "ar": "Arabic",
    "pt": "Portuguese",
    "ru": "Russian",
    "bn": "Bengali",
    "ur": "Urdu"
}


async def translate_text(text: str, source: str, target: str):

    text = text.strip()

    if not text:
        raise ValueError("Please enter some text.")

    if target not in LANGUAGES:
        raise ValueError("Unsupported target language.")

    if source != "auto" and source not in LANGUAGES:
        raise ValueError("Unsupported source language.")

    if source == target:
        return text, source

    if not API_KEY:
        raise RuntimeError("Gemini API key is missing.")

    source_name = LANGUAGES.get(source, "the detected language")
    target_name = LANGUAGES[target]

    prompt = f"""
You are a professional multilingual translator.

Translate the complete text into {target_name}.

Source language: {source_name}

Instructions:
- Translate the entire text.
- Never stop in the middle of a sentence.
- Preserve exact meaning, tone and emotion.
- Use natural and grammatically correct language.
- Do not summarize or shorten.
- Do not answer questions in the text.
- Do not add explanations.
- Return only the translated text.

Text:
{text}
"""

    errors = []

    for model in MODELS:

        try:
            print(f"Trying model: {model}", flush=True)

            async with genai.Client(api_key=API_KEY).aio as client:
                response = await client.models.generate_content(
                    model=model,
                    contents=prompt
                )

            translated = (response.text or "").strip()

            if translated:
                print(f"Success using {model}", flush=True)
                return translated, source

            errors.append(f"{model}: Empty response")

        except Exception as error:
            print(f"{model} failed: {repr(error)}", flush=True)
            errors.append(f"{model}: {error}")

    raise RuntimeError(
        "All translation models failed. " + " | ".join(errors)
    )


async def translate_text_stream(text: str, source: str, target: str):

    translated, detected_source = await translate_text(
        text, source, target
    )

    yield translated
