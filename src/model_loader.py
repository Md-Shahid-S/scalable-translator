import yaml
from functools import lru_cache
from transformers import MarianMTModel, MarianTokenizer

# Load config safely
def load_config():
    with open("configs/config.yaml", "r") as f:
        return yaml.safe_load(f)

class ModelLoader:
    def __init__(self):
        self.config = load_config()
        self.model_name = self.config['model']['name']
        self.model = None
        self.tokenizer = None

    def load(self):
        """
        Loads the model and tokenizer. 
        If already loaded, returns existing instances (Singleton logic).
        """
        if self.model is None or self.tokenizer is None:
            print(f"Loading model: {self.model_name}...") # Replace with logger in real prod
            self.tokenizer = MarianTokenizer.from_pretrained(self.model_name)
            self.model = MarianMTModel.from_pretrained(self.model_name, use_safetensors=True)
            print("Model loaded successfully.")
        
        return self.tokenizer, self.model

# Create a global instance to be imported elsewhere
loader = ModelLoader()

@lru_cache(maxsize=1)
def get_model():
    """
    Dependency injection helper.
    Ensures we only ever have ONE model in memory.
    """
    return loader.load()