
import httpx

API_URL = "https://api.mymemory.translated.net/get"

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
    if target not in LANGUAGES:
        raise ValueError("Unsupported target language")

    if source != "auto" and source not in LANGUAGES:
        raise ValueError("Unsupported source language")

    if source == target:
        return text, source

    langpair = f"{source}|{target}"

    params = {
        "q": text,
        "langpair": langpair
    }

    async with httpx.AsyncClient(timeout=20.0) as client:
        response = await client.get(API_URL, params=params)
        response.raise_for_status()
        data = response.json()

    if data.get("responseStatus") != 200:
        raise RuntimeError("Translation provider could not process the request")

    translated = data.get("responseData", {}).get("translatedText")

    if not translated:
        raise RuntimeError("No translation was returned")

    return translated, source
