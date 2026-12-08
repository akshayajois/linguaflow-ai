
from fastapi import APIRouter, HTTPException
from fastapi.responses import PlainTextResponse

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
            request.text,
            request.source_language,
            request.target_language
        )

        return TranslationResponse(
            original_text=request.text,
            translated_text=translated,
            source_language=detected_source,
            target_language=request.target_language,
            provider="Gemini"
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except RuntimeError as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )


@router.post("/translate/stream")
async def translate_stream(request: TranslationRequest):

    try:

        translated, detected_source = await translate_text(
            request.text,
            request.source_language,
            request.target_language
        )

        # Send the complete translation as one response.
        return PlainTextResponse(
            content=translated,
            media_type="text/plain; charset=utf-8"
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except RuntimeError as error:

        raise HTTPException(
            status_code=502,
            detail=str(error)
        )
