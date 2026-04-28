# Smart model selection logic

from app.utils.analyzer import analyze_text


def select_model(text:str, preference: str = "balanced"):
    """
    Decide best model based on Imput + user preference.

    Args:
        text (str)
        preference (str): speed | quality | balanced
    """

    analysis = analyze_text(text)

    word_count = analysis["word_count"]

    # Routing logic
    if preference == "speed":
        return "t5"
    elif preference == "quality":
        return "bart"
    
    #balanced mode(AUTO)
    if word_count < 100:
        return "t5"

    elif word_count < 800:
        return "bart"
    else:
        return "bart"