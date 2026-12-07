
import httpx
from fastapi import APIRouter, HTTPException

from app.schemas.translation import (
    TranslationRequest,
    TranslationResponse
)
from app.services.translator import (
    translate_text,
    LANGUAGES
)

router = APIRouter(prefix="/api", tags=["Translation"])


@router.get("/languages")
async def get_languages():
    return [
        {"code": code, "name": name}
        for code, name in LANGUAGES.items()
    ]


@router.post("/translate", response_model=TranslationResponse)
async def translate(request: TranslationRequest):
    try:
        translated, detected_source = await translate_text(
            request.text.strip(),
            request.source_language,
            request.target_language
        )

        return TranslationResponse(
            original_text=request.text,
            translated_text=translated,
            source_language=detected_source,
            target_language=request.target_language,
            provider="MyMemory"
        )

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except httpx.HTTPError:
        raise HTTPException(
            status_code=502,
            detail="Translation provider is temporarily unavailable"
        )

    except RuntimeError as error:
        raise HTTPException(status_code=502, detail=str(error))
