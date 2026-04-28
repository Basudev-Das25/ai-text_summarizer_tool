#Core summarization logic using HuggingFace
from app.models.model_registry import load_model
from app.services.router import select_model
from app.utils.chunker import split_text
from concurrent.futures import ThreadPoolExecutor
import time

#Load summarization pipeline
#This Load once when server starts -> improved performance



def summarize_chunk(model, text: str, model_name: str):
    """
    Summarize a single chunk with truncation
    """
    
    # Hard safety limit
    text = text[:3000]

    if model_name == "bart":
        text = text[:3000]
        result = model(
            text,
            max_length=200,
            min_length=80,
            do_sample=False,
            truncation=True
        )
        return result[0]["summary_text"]

    elif model_name == "t5":
        text = text[:1000]
        prompt = f"summarize: {text}"
        result = model(prompt, max_length=200)
        return result[0]["generated_text"]

def generate_summary(text:str, model_name: str = "auto", preference: str = "balanced"):
    """
    Generate summary using selected model with smart model routing.
    Main summarization function with chunking support
    Args:
        text (str): Input text to be summarized
        model_name (str): Name of the model to use (default: "auto")
        preference(str): Speed/quality preference ("speed"|"quality"|"balanced")

    Returns:
        dict: Summary result
    """
    #HuggingFace models have token limits -> keep input reasonable
    #BART max input: 1024 tokens

    start_time = time.time()

    #AUTO mode
    if preference == "speed":
        chunk_model_name = "t5"
        final_model_name = "t5"

    elif preference == "quality":
        chunk_model_name = "bart"
        final_model_name = "bart"
    
    else:
        #Balanced or unknown
        chunk_model_name = "bart"
        final_model_name = "bart"

    chunk_model = load_model(chunk_model_name)
    final_model = load_model(final_model_name)

    #Split text
    chunks = split_text(text)

    #Summarize each chunk
    summaries = []
    def process_chunk(chunk):
        return summarize_chunk(chunk_model, chunk, chunk_model_name)
    
    #parallel execution
    with ThreadPoolExecutor() as executor:
        summaries = list(executor.map(process_chunk, chunks))

    #Hierarchical summarization
    grouped = [summaries[i:i+5] for i in range(0, len(summaries), 5)]

    level_2 = []
    for group in grouped:
        group_text = " ".join(group)[:3000]
        level_2.append(summarize_chunk(chunk_model, group_text, chunk_model_name))

    #Final summary
    final_input = " ".join(level_2)[:3000]
    final_summary = summarize_chunk(final_model, final_input, final_model_name)

    end_time = time.time()
    print(f"Processing Time: {end_time - start_time:.2f} seconds")

    return {
        "summary": final_summary,
        "model_used": final_model_name,
        "processing_time": round(end_time -start_time,2)
    }