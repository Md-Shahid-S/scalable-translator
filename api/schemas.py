from pydantic import BaseModel, Field, validator

class TranslationRequest(BaseModel):
    text: str = Field(..., title="Text to translate", min_length=1, max_length=500)

    @validator('text')
    def text_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError('Text cannot be empty or just whitespace')
        return v

class TranslationResponse(BaseModel):
    original_text: str
    translated_text: str