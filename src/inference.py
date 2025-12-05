from src.model_loader import get_model, load_config

config = load_config()

def translate_text(text: str) -> str:
    """
    Takes a raw string, validates it, and returns the translation.
    """
    # 1. Validation (Recruiter requirement: "Doesn't fall over")
    if not text or not isinstance(text, str):
        raise ValueError("Input text must be a non-empty string.")

    if len(text.strip()) == 0:
        return ""

    # 2. Get the cached model
    tokenizer, model = get_model()
    text_with_token = f">>tam<< {text}"

    # 3. Tokenize
    # Truncation=True ensures huge inputs don't crash the server
    inputs = tokenizer(text_with_token, return_tensors="pt", padding=True, truncation=True, max_length=config['model']['max_length'])
    # 4. Inference
    translated_ids = model.generate(
        **inputs, 
        max_length=config['model']['max_length'], 
        num_beams=config['model']['beam_size'], 
        early_stopping=True
    )

    # 5. Decode
    translation = tokenizer.decode(translated_ids[0], skip_special_tokens=True)
    
    return translation