#Central place to manage all models

from transformers import pipeline

#dictionary to store loaded models
models ={}

def load_model(model_name:str):
    """
    Load model dynamically and cache it

    Why:
    - Avoid loading all models at startup
    - load only when needed -> conserves memory
    """

    if model_name in models:
        return models[model_name]

    #Define available models
    if model_name == "bart":
        model = pipeline("summarization", model="facebook/bart-large-cnn")
    elif model_name == "t5":
        model = pipeline("text2text-generation", model="google/flan-t5-base")
    else:
        raise ValueError(f"Model '{model_name}' not supported")

    models[model_name] = model
    return model